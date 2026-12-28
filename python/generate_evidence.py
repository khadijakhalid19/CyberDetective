#!/usr/bin/env python3
"""CyberDetective — Synthetic Forensic Evidence & Case Generator.

Generates all eight fictional digital forensic cases, writes harmless synthetic
evidence files (plain text, CSV, log, EML simulation exports), computes actual
SHA-256 cryptographic hashes using Python's hashlib, and produces JSON case
packages plus a master hash manifest consumed directly by the static frontend.

Usage:
    python3 python/generate_evidence.py
"""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Any

from case_builders_part1 import build_case_01, build_case_02, build_case_03, build_case_04
from case_builders_part2 import build_case_05, build_case_06, build_case_07, build_case_08

ROOT_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT_DIR / "data"
CASES_DIR = DATA_DIR / "cases"
EVIDENCE_DIR = DATA_DIR / "evidence"


def compute_sha256(file_path: Path) -> str:
    """Compute the actual SHA-256 hex digest for a file on disk."""
    h = hashlib.sha256()
    with file_path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def build_all_cases() -> list[dict[str, Any]]:
    """Generate all eight fictional cases and their synthetic evidence artifacts."""
    CASES_DIR.mkdir(parents=True, exist_ok=True)
    EVIDENCE_DIR.mkdir(parents=True, exist_ok=True)

    builders = [
        build_case_01,
        build_case_02,
        build_case_03,
        build_case_04,
        build_case_05,
        build_case_06,
        build_case_07,
        build_case_08,
    ]
    return [builder(EVIDENCE_DIR) for builder in builders]


def write_outputs(cases: list[dict[str, Any]]) -> dict[str, Any]:
    """Write per-case JSON definitions, the case index manifest, and the SHA-256 hash manifest."""
    index_entries: list[dict[str, Any]] = []
    manifest_files: list[dict[str, Any]] = []
    seen_paths: set[str] = set()

    for case in cases:
        case_path = CASES_DIR / f"{case['id']}.json"
        case_path.write_text(json.dumps(case, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

        index_entries.append(
            {
                "id": case["id"],
                "number": case["number"],
                "title": case["title"],
                "subtitle": case["subtitle"],
                "isTutorial": case["isTutorial"],
                "difficulty": case["difficulty"],
                "estimatedMinutes": case["estimatedMinutes"],
                "organization": case["organization"]["name"],
                "sector": case["organization"]["sector"],
                "timezone": case["timezone"],
                "incidentDate": case["incidentDate"],
                "summary": case["summary"],
                "learningTopics": case["learningTopics"],
                "evidenceCount": len(case["evidence"]),
                "suspectCount": len(case["suspects"]),
                "caseFile": f"data/cases/{case['id']}.json",
            }
        )

        # Register all generated evidence files in the master hash manifest
        for sample in case.get("forensicToolsData", {}).get("sampleFiles", []):
            rel_path = sample["path"]
            if rel_path in seen_paths:
                continue
            seen_paths.add(rel_path)
            abs_path = ROOT_DIR / rel_path
            actual_hash = compute_sha256(abs_path)
            manifest_files.append(
                {
                    "caseId": case["id"],
                    "fileId": sample["id"],
                    "filename": sample["filename"],
                    "path": rel_path,
                    "sizeBytes": abs_path.stat().st_size,
                    "sha256": actual_hash,
                }
            )

        for ev in case.get("evidence", []):
            sample = ev.get("sampleFile")
            if sample and sample["path"] not in seen_paths:
                rel_path = sample["path"]
                seen_paths.add(rel_path)
                abs_path = ROOT_DIR / rel_path
                actual_hash = compute_sha256(abs_path)
                manifest_files.append(
                    {
                        "caseId": case["id"],
                        "fileId": ev["id"],
                        "filename": sample["filename"],
                        "path": rel_path,
                        "sizeBytes": abs_path.stat().st_size,
                        "sha256": actual_hash,
                    }
                )

    index_payload = {
        "schemaVersion": "1.0.0",
        "disclaimer": (
            "All organizations, individuals, domains (.example), IP addresses (RFC 1918 / RFC 5737), "
            "and forensic artifacts in CyberDetective are completely fictional and synthetic."
        ),
        "caseCount": len(index_entries),
        "cases": index_entries,
    }
    (CASES_DIR / "index.json").write_text(json.dumps(index_payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    manifest_payload = {
        "algorithm": "SHA-256",
        "generatedBy": "python/generate_evidence.py",
        "fileCount": len(manifest_files),
        "files": manifest_files,
    }
    (EVIDENCE_DIR / "hash_manifest.json").write_text(
        json.dumps(manifest_payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )
    return {"casesWritten": len(cases), "evidenceFilesHashed": len(manifest_files)}


def main() -> None:
    cases = build_all_cases()
    summary = write_outputs(cases)
    print(
        f"[CyberDetective] Generated {summary['casesWritten']} cases and hashed "
        f"{summary['evidenceFilesHashed']} synthetic evidence files."
    )


if __name__ == "__main__":
    main()
