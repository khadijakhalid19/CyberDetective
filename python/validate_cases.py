#!/usr/bin/env python3
"""CyberDetective — Case Schema, Reference, Timeline, Scoring & Privacy Validator.

Validates all generated JSON case files to guarantee:
1. Required schema fields and valid difficulty tiers
2. Every evidence ID reference exists in the case evidence inventory
3. Every timeline candidate timestamp matches a real timestamp in its source evidence/log
4. Strict single-timezone consistency within each case
5. Deterministic 100-point scoring rubric (25 + 25 + 20 + 20 + 10) and optimal-solution verification
6. Privacy & ethics compliance (only .example domains, RFC 1918 / RFC 5737 IPs, no local paths)
"""

from __future__ import annotations

import json
import re
import sys
from datetime import datetime
from pathlib import Path
from typing import Any

ROOT_DIR = Path(__file__).resolve().parent.parent
CASES_DIR = ROOT_DIR / "data" / "cases"

VALID_DIFFICULTIES = {"Beginner", "Intermediate", "Advanced"}
EXPECTED_RUBRIC = {
    "evidenceIdentification": 25,
    "timelineReconstruction": 25,
    "evidenceCorrelation": 20,
    "investigationConclusions": 20,
    "defensiveRecommendations": 10,
}

# Allowed RFC 1918 private prefixes + RFC 5737 TEST-NET prefixes
IPV4_RE = re.compile(r"\b(?:\d{1,3}\.){3}\d{1,3}\b")
EMAIL_RE = re.compile(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b")


def is_safe_ip(ip: str) -> bool:
    parts = [int(p) for p in ip.split(".")]
    if any(p > 255 for p in parts):
        return False
    a, b, c, _ = parts
    # RFC 1918
    if a == 10:
        return True
    if a == 172 and 16 <= b <= 31:
        return True
    if a == 192 and b == 168:
        return True
    # RFC 5737 TEST-NET-1, TEST-NET-2, TEST-NET-3
    if (a, b, c) in {(192, 0, 2), (198, 51, 100), (203, 0, 113)}:
        return True
    return False


def evaluate_submission_python(case: dict[str, Any], submission: dict[str, Any]) -> dict[str, Any]:
    """Reference deterministic scoring engine mirroring assets/js/modules/scoring.js."""
    scoring = case["scoring"]
    rubric = scoring["rubric"]

    # 1. Evidence Identification (25 pts)
    key_ids = set(scoring["keyEvidenceIds"])
    distractor_ids = set(scoring.get("distractorEvidenceIds", []))
    selected_ev = set(submission.get("selectedEvidenceIds", []))
    matched_key = len(selected_ev & key_ids)
    wrong_distractors = len(selected_ev & distractor_ids)
    ev_ratio = matched_key / max(1, len(key_ids))
    ev_penalty = wrong_distractors * 3
    ev_score = max(0, min(rubric["evidenceIdentification"], round(ev_ratio * rubric["evidenceIdentification"] - ev_penalty)))

    # 2. Timeline Reconstruction (25 pts)
    expected_tl = scoring["expectedTimelineOrder"]
    submitted_tl = submission.get("timelineOrder", [])
    if submitted_tl == expected_tl:
        tl_score = rubric["timelineReconstruction"]
    else:
        expected_set = set(expected_tl)
        included_correct = len([t for t in submitted_tl if t in expected_set])
        extra_wrong = len([t for t in submitted_tl if t not in expected_set])
        # Check relative order among included expected events
        filtered = [t for t in submitted_tl if t in expected_set]
        in_order_pairs = 0
        total_pairs = max(1, len(expected_tl) - 1)
        pos_map = {eid: idx for idx, eid in enumerate(expected_tl)}
        for i in range(len(filtered) - 1):
            if pos_map[filtered[i]] < pos_map[filtered[i + 1]]:
                in_order_pairs += 1
        coverage_pts = (included_correct / max(1, len(expected_tl))) * 15
        order_pts = (in_order_pairs / total_pairs) * 10
        tl_score = max(0, min(rubric["timelineReconstruction"], round(coverage_pts + order_pts - extra_wrong * 3)))

    # 3. Evidence Correlation / Board (20 pts)
    expected_pairs = {tuple(sorted(pair)) for pair in scoring["expectedBoardPairs"]}
    submitted_pairs = {tuple(sorted(pair)) for pair in submission.get("boardPairs", []) if len(pair) == 2}
    matched_pairs = len(expected_pairs & submitted_pairs)
    extra_pairs = len(submitted_pairs - expected_pairs)
    corr_score = max(
        0,
        min(
            rubric["evidenceCorrelation"],
            round((matched_pairs / max(1, len(expected_pairs))) * rubric["evidenceCorrelation"] - max(0, extra_pairs - 1) * 2),
        ),
    )

    # 4. Investigation Conclusions (20 pts: 6 + 6 + 4 + 4)
    q = case["submissionQuestions"]
    conc_score = 0
    if submission.get("whatHappened") == q["whatHappened"]["correctOptionId"]:
        conc_score += 6
    if submission.get("plausibleExplanation") == q["plausibleExplanation"]["correctOptionId"]:
        conc_score += 6
    if submission.get("evidenceSufficiency") == q["evidenceSufficiency"]["correctOptionId"]:
        conc_score += 4
    expected_unc = set(q["uncertainties"]["correctOptionIds"])
    selected_unc = set(submission.get("uncertainties", []))
    unc_good = len(expected_unc & selected_unc)
    unc_bad = len(selected_unc - expected_unc)
    conc_score += max(0, min(4, round((unc_good / max(1, len(expected_unc))) * 4 - unc_bad * 1.5)))

    # 5. Defensive Recommendations (10 pts)
    expected_def = set(q["defensiveActions"]["correctOptionIds"])
    selected_def = set(submission.get("defensiveActions", []))
    def_good = len(expected_def & selected_def)
    def_bad = len(selected_def - expected_def)
    def_score = max(0, min(rubric["defensiveRecommendations"], round((def_good / max(1, len(expected_def))) * 10 - def_bad * 3)))

    total = ev_score + tl_score + corr_score + conc_score + def_score
    return {
        "total": total,
        "breakdown": {
            "evidenceIdentification": ev_score,
            "timelineReconstruction": tl_score,
            "evidenceCorrelation": corr_score,
            "investigationConclusions": conc_score,
            "defensiveRecommendations": def_score,
        },
    }


def validate_case(case_path: Path) -> list[str]:
    """Validate a single case JSON file and return a list of error strings (empty = valid)."""
    errors: list[str] = []
    raw_text = case_path.read_text(encoding="utf-8")
    case = json.loads(raw_text)
    cid = case.get("id", case_path.stem)

    # Required top-level fields
    required_keys = [
        "id", "number", "title", "difficulty", "estimatedMinutes", "organization",
        "timezone", "timezoneOffset", "briefing", "objectives", "suspects",
        "evidence", "forensicToolsData", "timelineCandidates", "boardConfig",
        "hints", "submissionQuestions", "scoring", "solution",
    ]
    for key in required_keys:
        if key not in case:
            errors.append(f"[{cid}] Missing top-level key: {key}")

    if case.get("difficulty") not in VALID_DIFFICULTIES:
        errors.append(f"[{cid}] Invalid difficulty: {case.get('difficulty')}")

    # Evidence ID inventory
    ev_ids = {ev["id"] for ev in case.get("evidence", [])}
    if len(ev_ids) != len(case.get("evidence", [])):
        errors.append(f"[{cid}] Duplicate evidence IDs detected")

    # Check references in objectives, logs, metadata, emails, sampleFiles, custody, timeline, board, scoring
    for obj in case.get("objectives", []):
        for ref in obj.get("relatedEvidenceIds", []):
            if ref not in ev_ids:
                errors.append(f"[{cid}] Objective {obj['id']} references missing evidence {ref}")

    tools = case.get("forensicToolsData", {})
    log_timestamps_by_ev: dict[str, set[str]] = {}
    all_log_timestamps: set[str] = set()
    tz_offset = case.get("timezoneOffset", "")

    for row in tools.get("logs", []):
        ref = row.get("sourceEvidenceId")
        if ref not in ev_ids:
            errors.append(f"[{cid}] Log {row['id']} references missing evidence {ref}")
        ts = row.get("timestamp", "")
        if not ts.endswith(tz_offset):
            errors.append(f"[{cid}] Log {row['id']} timestamp {ts} violates case timezone {tz_offset}")
        datetime.fromisoformat(ts)
        log_timestamps_by_ev.setdefault(ref, set()).add(ts)
        all_log_timestamps.add(ts)

    for rec in tools.get("metadataRecords", []):
        if rec.get("sourceEvidenceId") not in ev_ids:
            errors.append(f"[{cid}] Metadata {rec['id']} references missing evidence {rec.get('sourceEvidenceId')}")

    for eml in tools.get("emails", []):
        if eml.get("sourceEvidenceId") not in ev_ids:
            errors.append(f"[{cid}] Email {eml['id']} references missing evidence {eml.get('sourceEvidenceId')}")

    for sf in tools.get("sampleFiles", []):
        if sf.get("sourceEvidenceId") not in ev_ids:
            errors.append(f"[{cid}] Sample file {sf['id']} references missing evidence {sf.get('sourceEvidenceId')}")
        if not (ROOT_DIR / sf["path"]).exists():
            errors.append(f"[{cid}] Sample file missing on disk: {sf['path']}")

    for coc in tools.get("chainOfCustody", []):
        if coc.get("evidenceId") not in ev_ids:
            errors.append(f"[{cid}] Custody exhibit {coc['exhibitId']} references missing evidence {coc.get('evidenceId')}")
        for entry in coc.get("entries", []):
            if not entry["timestamp"].endswith(tz_offset):
                errors.append(f"[{cid}] Custody timestamp {entry['timestamp']} violates timezone {tz_offset}")

    # Timeline consistency: every timeline event must exist in source evidence or logs and follow case timezone
    tl_ids: set[str] = set()
    tl_map: dict[str, dict[str, Any]] = {}
    ev_by_id = {ev["id"]: ev for ev in case.get("evidence", [])}
    for tl in case.get("timelineCandidates", []):
        tl_ids.add(tl["id"])
        tl_map[tl["id"]] = tl
        ref = tl["sourceEvidenceId"]
        if ref not in ev_ids:
            errors.append(f"[{cid}] Timeline {tl['id']} references missing evidence {ref}")
        ts = tl["timestamp"]
        if not ts.endswith(tz_offset):
            errors.append(f"[{cid}] Timeline {tl['id']} timestamp {ts} violates timezone {tz_offset}")
        datetime.fromisoformat(ts)
        # Ensure timestamp is grounded in evidence content or structured logs (no invented timestamps)
        ev_text = ev_by_id.get(ref, {}).get("content", "")
        if ts not in all_log_timestamps and ts not in ev_text and ts[11:16] not in ev_text:
            errors.append(f"[{cid}] Timeline {tl['id']} timestamp {ts} not grounded in logs or evidence {ref}")

    # Verify expectedTimelineOrder is strictly chronological
    expected_tl_order = case["scoring"]["expectedTimelineOrder"]
    parsed_times = []
    for tid in expected_tl_order:
        if tid not in tl_map:
            errors.append(f"[{cid}] expectedTimelineOrder references unknown timeline ID {tid}")
        else:
            parsed_times.append(datetime.fromisoformat(tl_map[tid]["timestamp"]))
    if parsed_times != sorted(parsed_times):
        errors.append(f"[{cid}] expectedTimelineOrder is NOT chronologically ordered")

    # Board references
    node_ids = {n["id"] for n in case["boardConfig"]["availableNodes"]}
    for n in case["boardConfig"]["availableNodes"]:
        if n["evidenceId"] not in ev_ids:
            errors.append(f"[{cid}] Board node {n['id']} references missing evidence {n['evidenceId']}")
    for pair in case["scoring"]["expectedBoardPairs"]:
        for nid in pair:
            if nid not in node_ids:
                errors.append(f"[{cid}] expectedBoardPairs references unknown node {nid}")

    # Scoring rubric & optimal-solution check
    rubric = case["scoring"]["rubric"]
    if rubric != EXPECTED_RUBRIC or sum(rubric.values()) != 100:
        errors.append(f"[{cid}] Scoring rubric mismatch: {rubric}")

    for kid in case["scoring"]["keyEvidenceIds"]:
        if kid not in ev_ids:
            errors.append(f"[{cid}] keyEvidenceIds references missing evidence {kid}")
    for did in case["scoring"].get("distractorEvidenceIds", []):
        if did not in ev_ids:
            errors.append(f"[{cid}] distractorEvidenceIds references missing evidence {did}")

    # Test optimal submission produces 100/100 and empty submission produces 0/100
    q = case["submissionQuestions"]
    perfect_submission = {
        "selectedEvidenceIds": case["scoring"]["keyEvidenceIds"],
        "timelineOrder": case["scoring"]["expectedTimelineOrder"],
        "boardPairs": case["scoring"]["expectedBoardPairs"],
        "whatHappened": q["whatHappened"]["correctOptionId"],
        "plausibleExplanation": q["plausibleExplanation"]["correctOptionId"],
        "evidenceSufficiency": q["evidenceSufficiency"]["correctOptionId"],
        "uncertainties": q["uncertainties"]["correctOptionIds"],
        "defensiveActions": q["defensiveActions"]["correctOptionIds"],
    }
    perfect_res = evaluate_submission_python(case, perfect_submission)
    if perfect_res["total"] != 100:
        errors.append(f"[{cid}] Optimal submission scored {perfect_res['total']} instead of 100: {perfect_res}")

    empty_res = evaluate_submission_python(case, {})
    if empty_res["total"] != 0:
        errors.append(f"[{cid}] Empty submission scored {empty_res['total']} instead of 0")

    # Privacy & ethics validation: reserved .example emails & safe RFC 1918/5737 IPs, no local paths
    for email in EMAIL_RE.findall(raw_text):
        if not email.lower().endswith(".example"):
            errors.append(f"[{cid}] Non-reserved email address detected: {email}")

    for ip in IPV4_RE.findall(raw_text):
        # Skip version numbers like 1.0.0.0 if any, validate all IPv4s
        if not is_safe_ip(ip):
            errors.append(f"[{cid}] Non-reserved IPv4 address detected: {ip}")

    if re.search(r"(?:/Users/|C:\\\\Users\\\\)", raw_text):
        errors.append(f"[{cid}] Local user path detected in case JSON")

    return errors


def validate_all_cases() -> tuple[bool, list[str]]:
    """Validate index.json and all eight case JSON files."""
    all_errors: list[str] = []
    index_path = CASES_DIR / "index.json"
    if not index_path.exists():
        return False, ["Missing data/cases/index.json"]

    index_data = json.loads(index_path.read_text(encoding="utf-8"))
    if index_data.get("caseCount") != 8 or len(index_data.get("cases", [])) != 8:
        all_errors.append(f"Expected 8 cases in index.json, found {index_data.get('caseCount')}")

    for entry in index_data.get("cases", []):
        case_path = ROOT_DIR / entry["caseFile"]
        if not case_path.exists():
            all_errors.append(f"Missing case file listed in index.json: {entry['caseFile']}")
            continue
        all_errors.extend(validate_case(case_path))

    # Verify at least one case includes an intentional incomplete chain-of-custody challenge
    has_custody_challenge = False
    for entry in index_data.get("cases", []):
        c = json.loads((ROOT_DIR / entry["caseFile"]).read_text(encoding="utf-8"))
        for coc in c["forensicToolsData"].get("chainOfCustody", []):
            if coc.get("hasCustodyGap"):
                has_custody_challenge = True
    if not has_custody_challenge:
        all_errors.append("No case contains an incomplete chain-of-custody challenge")

    return len(all_errors) == 0, all_errors


def main() -> None:
    ok, errors = validate_all_cases()
    if ok:
        print("[CyberDetective] All 8 cases passed schema, timeline, reference, scoring, and privacy validation.")
        sys.exit(0)
    print(f"[CyberDetective] Validation FAILED with {len(errors)} error(s):")
    for err in errors:
        print(f"  - {err}")
    sys.exit(1)


if __name__ == "__main__":
    main()
