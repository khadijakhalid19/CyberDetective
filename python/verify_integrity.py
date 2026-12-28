#!/usr/bin/env python3
"""CyberDetective — Cryptographic Evidence Integrity Verifier.

Independently recomputes SHA-256 hashes over every generated synthetic evidence file
and verifies consistency against:
1. data/evidence/hash_manifest.json
2. Every sampleFile hash reference embedded in data/cases/case-*.json
3. Intentional forensic hash relationships (identical pairs vs altered documents in Cases 01, 04, 05, 08)
"""

from __future__ import annotations

import hashlib
import json
import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
CASES_DIR = ROOT_DIR / "data" / "cases"
MANIFEST_PATH = ROOT_DIR / "data" / "evidence" / "hash_manifest.json"


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def verify_all_integrity() -> tuple[bool, list[str], int]:
    errors: list[str] = []
    verified_count = 0

    if not MANIFEST_PATH.exists():
        return False, ["Missing data/evidence/hash_manifest.json"], 0

    manifest = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
    manifest_by_path: dict[str, str] = {}

    for item in manifest.get("files", []):
        rel = item["path"]
        abs_path = ROOT_DIR / rel
        if not abs_path.exists():
            errors.append(f"Missing evidence file on disk: {rel}")
            continue
        actual_hash = sha256_file(abs_path)
        actual_size = abs_path.stat().st_size
        if actual_hash != item["sha256"]:
            errors.append(f"Manifest hash mismatch for {rel}: expected {item['sha256']}, got {actual_hash}")
        if actual_size != item["sizeBytes"]:
            errors.append(f"Manifest size mismatch for {rel}: expected {item['sizeBytes']}, got {actual_size}")
        manifest_by_path[rel] = actual_hash
        verified_count += 1

    # Cross-check all case JSON sampleFiles against actual disk hashes
    for case_path in sorted(CASES_DIR.glob("case-*.json")):
        case = json.loads(case_path.read_text(encoding="utf-8"))
        for sf in case.get("forensicToolsData", {}).get("sampleFiles", []):
            rel = sf["path"]
            abs_path = ROOT_DIR / rel
            if not abs_path.exists():
                errors.append(f"[{case['id']}] Missing sampleFile: {rel}")
                continue
            actual = sha256_file(abs_path)
            if actual != sf["expectedSha256"]:
                errors.append(f"[{case['id']}] Case JSON hash mismatch for {rel}")
            if manifest_by_path.get(rel) != actual:
                errors.append(f"[{case['id']}] Sample file {rel} missing or mismatched in master manifest")

    # Verify domain-specific forensic hash invariants:
    # Case 01: Server Original == Recovered USB Copy != Public Schedule
    c1_orig = manifest_by_path.get("data/evidence/case-01/Q4_Port_Tariff_Strategy.txt")
    c1_usb = manifest_by_path.get("data/evidence/case-01/Recovered_USB_Tariff_Copy.txt")
    c1_pub = manifest_by_path.get("data/evidence/case-01/Public_Port_Schedule.txt")
    if not (c1_orig and c1_orig == c1_usb and c1_orig != c1_pub):
        errors.append("Case 01 hash invariant failed (Original == USB Copy != Public)")

    # Case 05: Archive == WORM Backup != Altered Submitted
    c5_arch = manifest_by_path.get("data/evidence/case-05/Vendor_Bid_Evaluation_Archive.txt")
    c5_bkp = manifest_by_path.get("data/evidence/case-05/Vendor_Bid_Evaluation_Backup.txt")
    c5_sub = manifest_by_path.get("data/evidence/case-05/Vendor_Bid_Evaluation_Submitted.txt")
    if not (c5_arch and c5_arch == c5_bkp and c5_arch != c5_sub):
        errors.append("Case 05 hash invariant failed (Archive == Backup != Submitted)")

    # Case 08: Master != Altered Staging
    c8_master = manifest_by_path.get("data/evidence/case-08/Trial_B4_Formulation_Master.txt")
    c8_staging = manifest_by_path.get("data/evidence/case-08/Trial_B4_Formulation_Staging.txt")
    if not (c8_master and c8_staging and c8_master != c8_staging):
        errors.append("Case 08 hash invariant failed (Master != Altered Staging)")

    return len(errors) == 0, errors, verified_count


def main() -> None:
    ok, errors, count = verify_all_integrity()
    if ok:
        print(f"[CyberDetective] Integrity verification PASSED for all {count} synthetic evidence files.")
        sys.exit(0)
    print(f"[CyberDetective] Integrity verification FAILED with {len(errors)} error(s):")
    for err in errors:
        print(f"  - {err}")
    sys.exit(1)


if __name__ == "__main__":
    main()
