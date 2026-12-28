"""Automated pytest suite for CyberDetective Python generators, case validation,
cryptographic SHA-256 integrity, deterministic scoring boundaries, malformed-data
handling, privacy/ethics compliance, and GitHub Pages readiness.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT_DIR / "python"))

import validate_cases  # noqa: E402
import verify_integrity  # noqa: E402


def load_case(case_id: str) -> dict:
    return json.loads((ROOT_DIR / "data" / "cases" / f"{case_id}.json").read_text(encoding="utf-8"))


def test_all_eight_cases_pass_full_validation():
    ok, errors = validate_cases.validate_all_cases()
    assert ok, f"Case validation errors: {errors}"


def test_all_synthetic_evidence_sha256_integrity():
    ok, errors, count = verify_integrity.verify_all_integrity()
    assert ok, f"Integrity errors: {errors}"
    assert count >= 15


def test_case_index_lists_eight_unique_cases():
    index_data = json.loads((ROOT_DIR / "data" / "cases" / "index.json").read_text(encoding="utf-8"))
    assert index_data["caseCount"] == 8
    ids = [c["id"] for c in index_data["cases"]]
    assert ids == [f"case-0{i}" for i in range(1, 9)]


def test_case_05_altered_document_hashes_and_custody_gap():
    c5 = load_case("case-05")
    samples = {s["filename"]: s["expectedSha256"] for s in c5["forensicToolsData"]["sampleFiles"]}
    assert samples["Vendor_Bid_Evaluation_Archive.txt"] == samples["Vendor_Bid_Evaluation_Backup.txt"]
    assert samples["Vendor_Bid_Evaluation_Archive.txt"] != samples["Vendor_Bid_Evaluation_Submitted.txt"]
    gaps = [ex for ex in c5["forensicToolsData"]["chainOfCustody"] if ex["hasCustodyGap"]]
    assert len(gaps) == 1
    assert gaps[0]["exhibitId"] == "EX-05-B"


def test_scoring_boundaries_and_penalties_across_all_cases():
    for i in range(1, 9):
        case = load_case(f"case-0{i}")
        q = case["submissionQuestions"]

        # Perfect solve -> 100
        perfect = {
            "selectedEvidenceIds": case["scoring"]["keyEvidenceIds"],
            "timelineOrder": case["scoring"]["expectedTimelineOrder"],
            "boardPairs": case["scoring"]["expectedBoardPairs"],
            "whatHappened": q["whatHappened"]["correctOptionId"],
            "plausibleExplanation": q["plausibleExplanation"]["correctOptionId"],
            "evidenceSufficiency": q["evidenceSufficiency"]["correctOptionId"],
            "uncertainties": q["uncertainties"]["correctOptionIds"],
            "defensiveActions": q["defensiveActions"]["correctOptionIds"],
        }
        res_perfect = validate_cases.evaluate_submission_python(case, perfect)
        assert res_perfect["total"] == 100

        # Empty solve -> 0
        res_empty = validate_cases.evaluate_submission_python(case, {})
        assert res_empty["total"] == 0

        # Reversed timeline must score strictly less than 25
        reversed_tl = dict(perfect)
        reversed_tl["timelineOrder"] = list(reversed(case["scoring"]["expectedTimelineOrder"]))
        res_rev = validate_cases.evaluate_submission_python(case, reversed_tl)
        assert res_rev["breakdown"]["timelineReconstruction"] < 25

        # Partial board links must score between 0 and 20
        partial_board = dict(perfect)
        partial_board["boardPairs"] = case["scoring"]["expectedBoardPairs"][:1]
        res_pb = validate_cases.evaluate_submission_python(case, partial_board)
        assert 0 < res_pb["breakdown"]["evidenceCorrelation"] < 20


def test_validator_rejects_malformed_and_unsafe_case_data(tmp_path: Path):
    c1 = load_case("case-01")
    # Inject broken evidence ref, wrong timezone, and non-reserved email
    c1["objectives"][0]["relatedEvidenceIds"].append("EV-99-MISSING")
    c1["forensicToolsData"]["logs"][0]["timestamp"] = "2026-11-12T08:32:14+00:00"
    c1["briefing"] += " Contact synthetic@not-example-domain.invalid at 8.8.8.8."
    bad_file = tmp_path / "case-bad.json"
    bad_file.write_text(json.dumps(c1), encoding="utf-8")

    errors = validate_cases.validate_case(bad_file)
    joined = "\n".join(errors)
    assert "EV-99-MISSING" in joined
    assert "violates case timezone" in joined
    assert "Non-reserved email" in joined
    assert "Non-reserved IPv4" in joined


def test_github_pages_static_compatibility():
    assert (ROOT_DIR / "index.html").exists()
    assert (ROOT_DIR / ".nojekyll").exists()
    assert (ROOT_DIR / "assets" / "vendor" / "chart.umd.min.js").exists()

    html = (ROOT_DIR / "index.html").read_text(encoding="utf-8")
    # Must not rely on external CDNs or absolute root paths
    assert "https://" not in html
    assert "http://" not in html
    assert 'src="assets/vendor/chart.umd.min.js"' in html
    assert 'src="assets/js/app.js"' in html
