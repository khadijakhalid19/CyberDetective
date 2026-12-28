"""Case builders for Cases 05 through 08.

All organizations, individuals, domains (.example), IP addresses (RFC 1918 / RFC 5737),
and forensic artifacts are completely synthetic and created strictly for education.
"""

from __future__ import annotations

from pathlib import Path
from typing import Any

from case_builders_part1 import format_log_table_text, write_sample_file


def build_case_05(evidence_dir: Path) -> dict[str, Any]:
    """Case 05: Altered Evidence (Intermediate)."""
    case_id = "case-05"

    original_report = (
        "HORIZON PROCUREMENT AUTHORITY (FICTIONAL AUDIT ARTIFACT)\n"
        "Document: Vendor Bid Evaluation Summary — Tender #HPA-2026-18\n"
        "Committee Freeze Timestamp: 2026-11-28 13:00 UTC\n"
        "Final Technical & Cost Scores:\n"
        "  - Vendor Alpha Solutions: 91.5 / 100 (RECOMMENDED AWARD)\n"
        "  - Vendor Beta Logistics:  84.0 / 100\n"
        "Committee Chair Sign-Off: Dr. Salma Al-Khatib\n"
    )
    altered_report = (
        "HORIZON PROCUREMENT AUTHORITY (FICTIONAL AUDIT ARTIFACT)\n"
        "Document: Vendor Bid Evaluation Summary — Tender #HPA-2026-18\n"
        "Committee Freeze Timestamp: 2026-11-28 13:00 UTC\n"
        "Final Technical & Cost Scores:\n"
        "  - Vendor Alpha Solutions: 83.5 / 100\n"
        "  - Vendor Beta Logistics:  92.0 / 100 (RECOMMENDED AWARD)\n"
        "Committee Chair Sign-Off: Dr. Salma Al-Khatib\n"
    )

    archive_file = write_sample_file(evidence_dir, case_id, "Vendor_Bid_Evaluation_Archive.txt", original_report)
    backup_file = write_sample_file(evidence_dir, case_id, "Vendor_Bid_Evaluation_Backup.txt", original_report)
    submitted_file = write_sample_file(evidence_dir, case_id, "Vendor_Bid_Evaluation_Submitted.txt", altered_report)

    logs = [
        {
            "id": "LOG-05-01",
            "timestamp": "2026-11-28T13:00:12+00:00",
            "user": "s.alkhatib",
            "device": "PROC-SRV-01",
            "eventType": "File Finalize",
            "outcome": "Success",
            "details": f"Committee froze Vendor_Bid_Evaluation_Archive.txt and logged SHA-256 manifest ({archive_file['sha256'][:16]}...).",
            "sourceEvidenceId": "EV-05-01",
        },
        {
            "id": "LOG-05-02",
            "timestamp": "2026-11-28T13:05:00+00:00",
            "user": "svc_immutable_bkp",
            "device": "BKP-WORM-01",
            "eventType": "Immutable Backup",
            "outcome": "Success",
            "details": "Write-Once-Read-Many snapshot captured Vendor_Bid_Evaluation_Backup.txt.",
            "sourceEvidenceId": "EV-05-02",
        },
        {
            "id": "LOG-05-03",
            "timestamp": "2026-11-28T15:18:44+00:00",
            "user": "e.mansour",
            "device": "PROC-WS-06",
            "eventType": "File Modify",
            "outcome": "Success",
            "details": "Edited local submission copy Vendor_Bid_Evaluation_Submitted.txt (bytes changed from 332 to 332, score values altered).",
            "sourceEvidenceId": "EV-05-03",
        },
        {
            "id": "LOG-05-04",
            "timestamp": "2026-11-28T15:24:10+00:00",
            "user": "e.mansour",
            "device": "PROC-WS-06",
            "eventType": "Portal Upload",
            "outcome": "Success",
            "details": "Uploaded Vendor_Bid_Evaluation_Submitted.txt to Board Award Portal.",
            "sourceEvidenceId": "EV-05-03",
        },
        {
            "id": "LOG-05-05",
            "timestamp": "2026-11-28T16:00:00+00:00",
            "user": "j.analyst",
            "device": "PROC-WS-06",
            "eventType": "Evidence Collection",
            "outcome": "Warning",
            "details": "Exhibit EX-05-B (USB copy of submitted file) collected; subsequent 4h15m transfer to vault lacks custodian handover entry.",
            "sourceEvidenceId": "EV-05-04",
        },
    ]

    return {
        "id": case_id,
        "number": "05",
        "title": "Altered Evidence",
        "subtitle": "Document Integrity Verification, Metadata & Broken Chain of Custody",
        "isTutorial": False,
        "difficulty": "Intermediate",
        "estimatedMinutes": 20,
        "organization": {
            "name": "Horizon Procurement Authority",
            "domain": "horizon-procure.example",
            "sector": "Public Procurement & Audit",
            "fictionalNotice": "All procurement records, hashes, and custody chains are synthetic educational artifacts.",
        },
        "timezone": "UTC",
        "timezoneOffset": "+00:00",
        "incidentDate": "2026-11-28",
        "summary": "Two copies of a tender evaluation award document display conflicting winner scores, and one seized exhibit suffers a 4-hour chain-of-custody gap.",
        "briefing": (
            "Before finalizing Tender #HPA-2026-18, the Board Audit Committee noticed that the submitted evaluation report "
            "(Vendor_Bid_Evaluation_Submitted.txt) recommends Vendor Beta Logistics, whereas the Committee Chair recalls "
            "awarding the bid to Vendor Alpha Solutions. Use the File Integrity Laboratory (real SHA-256 hashing), Metadata "
            "Inspector, and Chain-of-Custody Viewer to prove whether the document was altered, identify the custody flaw in "
            "Exhibit EX-05-B, and determine how corroborating immutable backups affect evidentiary reliability."
        ),
        "learningTopics": [
            "SHA-256 Cryptographic Hashing",
            "File Integrity Verification",
            "Document Metadata Analysis",
            "Chain of Custody Gaps",
        ],
        "objectives": [
            {"id": "obj-05-1", "text": "Compute real SHA-256 hashes of Archive, Backup, and Submitted files in the File Integrity Laboratory.", "relatedEvidenceIds": ["EV-05-01", "EV-05-02"]},
            {"id": "obj-05-2", "text": "Compare original creation/modification metadata against the 13:00 UTC committee freeze timestamp.", "relatedEvidenceIds": ["EV-05-03"]},
            {"id": "obj-05-3", "text": "Inspect Exhibit EX-05-B in the Chain-of-Custody Viewer and identify the 4-hour undocumented gap.", "relatedEvidenceIds": ["EV-05-04"]},
        ],
        "suspects": [
            {
                "id": "SUS-05-EMAD",
                "name": "Emad Mansour",
                "role": "Procurement Submissions Coordinator",
                "account": "e.mansour",
                "device": "PROC-WS-06",
                "department": "Procurement Operations",
                "background": "Responsible for uploading finalized committee reports to the Board Award Portal.",
                "alibiOrContext": "Claims he uploaded the exact document the Chair emailed him and suggests a 'formatting glitch' changed the file.",
            },
            {
                "id": "SUS-05-SALMA",
                "name": "Dr. Salma Al-Khatib",
                "role": "Evaluation Committee Chair",
                "account": "s.alkhatib",
                "device": "PROC-WS-01",
                "department": "Audit Committee",
                "background": "Finalized the evaluation summary at 13:00 UTC and archived its SHA-256 manifest.",
                "alibiOrContext": "States Vendor Alpha scored 91.5 and the committee never revised scores after 13:00 UTC.",
            },
        ],
        "evidence": [
            {
                "id": "EV-05-01",
                "name": "Committee Archival Manifest & Original Report",
                "type": "file_metadata",
                "categoryLabel": "Integrity Manifest",
                "acquiredAt": "2026-11-28T13:00:12+00:00",
                "source": "PROC-SRV-01 Signed Manifest",
                "description": "Original evaluation report frozen by committee at 13:00 UTC with recorded SHA-256 digest.",
                "integrityStatus": "Verified (Matches WORM Backup)",
                "content": (
                    f"Filename: Vendor_Bid_Evaluation_Archive.txt\n"
                    f"Recorded Freeze SHA-256: {archive_file['sha256']}\n"
                    f"Size: {archive_file['sizeBytes']} bytes\n"
                    "Recommended Award at 13:00 UTC: Vendor Alpha Solutions (91.5 / 100)."
                ),
                "sampleFile": archive_file,
                "relevance": "key",
                "relevanceNote": "Provides the authoritative baseline hash recorded at committee freeze time.",
            },
            {
                "id": "EV-05-02",
                "name": "Immutable WORM Backup Copy & Submitted Report",
                "type": "document",
                "categoryLabel": "Document Pair",
                "acquiredAt": "2026-11-28T16:10:00+00:00",
                "source": "BKP-WORM-01 & Board Award Portal",
                "description": "Contains both the write-once backup copy and the portal-submitted file for SHA-256 comparison.",
                "integrityStatus": "Hash Discrepancy Detected — Verify in Lab",
                "content": (
                    "Open the File Integrity Laboratory to compute and compare actual SHA-256 hashes for:\n"
                    "1. Vendor_Bid_Evaluation_Archive.txt\n"
                    "2. Vendor_Bid_Evaluation_Backup.txt\n"
                    "3. Vendor_Bid_Evaluation_Submitted.txt\n"
                    "Observe how even though the submitted file has nearly identical length, changing the scores completely transforms the SHA-256 digest (avalanche effect)."
                ),
                "sampleFile": submitted_file,
                "relevance": "key",
                "relevanceNote": "Proves mathematically via SHA-256 that the submitted version differs from both the archive and immutable WORM backup.",
            },
            {
                "id": "EV-05-03",
                "name": "Workstation File Modification & Portal Upload Audit",
                "type": "file_access_record",
                "categoryLabel": "File Access Record",
                "acquiredAt": "2026-11-28T16:20:00+00:00",
                "source": "PROC-WS-06 & Board Portal Audit Log",
                "description": "File edit and upload trail showing changes made more than two hours after the 13:00 UTC freeze.",
                "integrityStatus": "Verified",
                "content": (
                    "2026-11-28T15:18:44+00:00 | MODIFY | User: e.mansour | Host: PROC-WS-06 | File: Vendor_Bid_Evaluation_Submitted.txt\n"
                    "2026-11-28T15:24:10+00:00 | UPLOAD | User: e.mansour | Host: PROC-WS-06 | Target: Board Award Portal\n"
                    "Note: e.mansour's workstation required smartcard unlock at 15:14:02 UTC."
                ),
                "relevance": "key",
                "relevanceNote": "Shows the submitted copy was edited on PROC-WS-06 at 15:18 UTC under e.mansour before upload at 15:24 UTC.",
            },
            {
                "id": "EV-05-04",
                "name": "Chain-of-Custody Log (Exhibit EX-05-B — Incomplete)",
                "type": "chain_of_custody",
                "categoryLabel": "Chain of Custody",
                "acquiredAt": "2026-11-28T20:20:00+00:00",
                "source": "Procurement Internal Audit Vault",
                "description": "Custody log for Exhibit EX-05-B (USB copy of submitted file) containing an undocumented 4-hour 15-minute gap.",
                "integrityStatus": "Incomplete Custody Record (Gap Detected)",
                "content": (
                    "16:00:00 UTC — Junior Analyst J. Patel copied Vendor_Bid_Evaluation_Submitted.txt onto USB Exhibit EX-05-B.\n"
                    "[MISSING RECORD: 16:00 UTC to 20:15 UTC — No custodian name, no tamper-evident seal ID, no storage location logged.]\n"
                    "20:15:00 UTC — Vault Clerk R. Nabil received EX-05-B from an unsealed envelope left on the intake desk."
                ),
                "relevance": "key",
                "relevanceNote": "Core Chain-of-Custody challenge: Exhibit EX-05-B's custody chain is compromised, reducing its standalone legal admissibility — so investigators must rely on the verified portal audit log and immutable WORM backup.",
            },
            {
                "id": "EV-05-05",
                "name": "Routine Printer Paper Reorder Invoice",
                "type": "document",
                "categoryLabel": "Administrative Record",
                "acquiredAt": "2026-11-28T16:30:00+00:00",
                "source": "Office Administration",
                "description": "Unrelated office supplies invoice from 27 Nov 2026.",
                "integrityStatus": "Verified",
                "content": "Invoice #SUP-4410: 20 boxes of A4 paper delivered to Procurement Reception.",
                "relevance": "distractor",
                "relevanceNote": "Plausible administrative clutter unrelated to Tender #HPA-2026-18.",
            },
        ],
        "forensicToolsData": {
            "logs": logs,
            "metadataRecords": [
                {
                    "id": "META-05-01",
                    "sourceEvidenceId": "EV-05-01",
                    "filename": archive_file["filename"],
                    "originalMetadata": {
                        "fileType": "Plain Text Evaluation Report (.txt)",
                        "fileSizeBytes": archive_file["sizeBytes"],
                        "createdAt": "2026-11-28T11:45:00+00:00",
                        "modifiedAt": "2026-11-28T13:00:12+00:00",
                        "sourceLocation": "\\\\PROC-SRV-01\\Archive\\Tender-18\\Vendor_Bid_Evaluation_Archive.txt",
                        "author": "Dr. Salma Al-Khatib (s.alkhatib)",
                        "lastModifiedBy": "Dr. Salma Al-Khatib (s.alkhatib)",
                    },
                    "caseAnnotations": {
                        "collectionMethod": "Hashed at committee freeze time",
                        "analystObservation": "Matches WORM immutable backup hash identically.",
                        "isFictionalAnnotation": True,
                    },
                },
                {
                    "id": "META-05-02",
                    "sourceEvidenceId": "EV-05-03",
                    "filename": submitted_file["filename"],
                    "originalMetadata": {
                        "fileType": "Plain Text Evaluation Report (.txt)",
                        "fileSizeBytes": submitted_file["sizeBytes"],
                        "createdAt": "2026-11-28T15:15:20+00:00",
                        "modifiedAt": "2026-11-28T15:18:44+00:00",
                        "sourceLocation": "Board Award Portal / Upload #9941",
                        "author": "Dr. Salma Al-Khatib (copied template)",
                        "lastModifiedBy": "Emad Mansour (e.mansour)",
                    },
                    "caseAnnotations": {
                        "collectionMethod": "Exported directly from Board Award Portal server (verified chain)",
                        "analystObservation": "LastModifiedBy is e.mansour at 15:18:44 UTC, 2h18m after committee freeze.",
                        "isFictionalAnnotation": True,
                    },
                },
            ],
            "emails": [],
            "sampleFiles": [
                {
                    "id": "FILE-05-01",
                    "label": "Frozen Committee Archive: Vendor_Bid_Evaluation_Archive.txt",
                    "filename": archive_file["filename"],
                    "path": archive_file["path"],
                    "sourceEvidenceId": "EV-05-01",
                    "expectedSha256": archive_file["sha256"],
                    "sizeBytes": archive_file["sizeBytes"],
                    "description": "Original evaluation summary archived at 13:00 UTC.",
                },
                {
                    "id": "FILE-05-02",
                    "label": "Immutable WORM Backup: Vendor_Bid_Evaluation_Backup.txt",
                    "filename": backup_file["filename"],
                    "path": backup_file["path"],
                    "sourceEvidenceId": "EV-05-02",
                    "expectedSha256": backup_file["sha256"],
                    "sizeBytes": backup_file["sizeBytes"],
                    "description": "Write-once backup snapshot captured at 13:05 UTC.",
                },
                {
                    "id": "FILE-05-03",
                    "label": "Portal Submitted Version: Vendor_Bid_Evaluation_Submitted.txt",
                    "filename": submitted_file["filename"],
                    "path": submitted_file["path"],
                    "sourceEvidenceId": "EV-05-02",
                    "expectedSha256": submitted_file["sha256"],
                    "sizeBytes": submitted_file["sizeBytes"],
                    "description": "Altered file uploaded to the Board Award Portal at 15:24 UTC.",
                },
            ],
            "chainOfCustody": [
                {
                    "exhibitId": "EX-05-A",
                    "evidenceId": "EV-05-01",
                    "itemDescription": "Immutable WORM Backup & Portal Server Direct Export",
                    "hasCustodyGap": False,
                    "gapExplanation": "Continuous signed chain of custody with immediate SHA-256 verification.",
                    "entries": [
                        {
                            "timestamp": "2026-11-28T16:10:00+00:00",
                            "action": "Acquired from WORM & Portal",
                            "fromCustodian": "BKP-WORM-01 / Board Portal",
                            "toCustodian": "Lead Forensic Auditor M. Al-Jaber",
                            "location": "Horizon Audit Server Room",
                            "sealOrHash": archive_file["sha256"][:16] + "...",
                            "notes": "Read-only server export; SHA-256 digests recorded at collection.",
                        },
                        {
                            "timestamp": "2026-11-28T16:35:00+00:00",
                            "action": "Logged into Evidence Vault",
                            "fromCustodian": "Lead Forensic Auditor M. Al-Jaber",
                            "toCustodian": "Vault Clerk R. Nabil",
                            "location": "Evidence Vault #02",
                            "sealOrHash": "Seal #HPA-7714 / Hash Re-Verified",
                            "notes": "Dual signature verified; unbroken custody.",
                        },
                    ],
                },
                {
                    "exhibitId": "EX-05-B",
                    "evidenceId": "EV-05-04",
                    "itemDescription": "USB Copy of Submitted Report Collected from PROC-WS-06",
                    "hasCustodyGap": True,
                    "gapExplanation": (
                        "CRITICAL CUSTODY GAP (4 hours 15 minutes): Between 16:00 UTC and 20:15 UTC, Exhibit EX-05-B "
                        "had no documented custodian, no tamper-evident seal, and no acquisition hash before being left "
                        "in an unsealed envelope. In formal proceedings, opposing counsel could challenge EX-05-B's integrity; "
                        "investigators must disclose this defect and rely on properly preserved primary sources (EX-05-A)."
                    ),
                    "entries": [
                        {
                            "timestamp": "2026-11-28T16:00:00+00:00",
                            "action": "Copied to USB",
                            "fromCustodian": "PROC-WS-06",
                            "toCustodian": "Junior Analyst J. Patel",
                            "location": "Procurement Floor 2",
                            "sealOrHash": "NOT RECORDED (Omission)",
                            "notes": "No SHA-256 hash logged at collection; no tamper bag used.",
                        },
                        {
                            "timestamp": "2026-11-28T20:15:00+00:00",
                            "action": "Found at Vault Intake",
                            "fromCustodian": "UNKNOWN (Unsealed desk envelope)",
                            "toCustodian": "Vault Clerk R. Nabil",
                            "location": "Evidence Vault #02",
                            "sealOrHash": "UNSEALED — 4h15m Unaccounted Gap",
                            "notes": "Missing transfer signature from J. Patel; integrity during 16:00–20:15 cannot be attested.",
                        },
                    ],
                },
            ],
        },
        "timelineCandidates": [
            {"id": "TL-05-01", "timestamp": "2026-11-28T13:00:12+00:00", "label": "Committee freezes Vendor_Bid_Evaluation_Archive.txt and records SHA-256", "sourceEvidenceId": "EV-05-01", "isKeyEvent": True, "explanation": "Original unmodified baseline."},
            {"id": "TL-05-02", "timestamp": "2026-11-28T13:05:00+00:00", "label": "Immutable WORM backup captures identical Vendor_Bid_Evaluation_Backup.txt", "sourceEvidenceId": "EV-05-02", "isKeyEvent": True, "explanation": "Corroborating immutable copy."},
            {"id": "TL-05-03", "timestamp": "2026-11-28T15:18:44+00:00", "label": "Vendor_Bid_Evaluation_Submitted.txt modified on PROC-WS-06 under e.mansour", "sourceEvidenceId": "EV-05-03", "isKeyEvent": True, "explanation": "Post-freeze unauthorized alteration."},
            {"id": "TL-05-04", "timestamp": "2026-11-28T15:24:10+00:00", "label": "Altered evaluation report uploaded to Board Award Portal", "sourceEvidenceId": "EV-05-03", "isKeyEvent": True, "explanation": "Submission of modified scores."},
            {"id": "TL-05-05", "timestamp": "2026-11-28T16:00:00+00:00", "label": "Exhibit EX-05-B collected without hash/seal, starting a 4h15m custody gap", "sourceEvidenceId": "EV-05-04", "isKeyEvent": True, "explanation": "Evidentiary handling failure that must be disclosed."},
        ],
        "boardConfig": {
            "availableNodes": [
                {"id": "N-05-ARCH", "label": "Archive & WORM Backup (Matching SHA-256)", "type": "document", "evidenceId": "EV-05-01", "x": 110, "y": 100},
                {"id": "N-05-EMAD", "label": "Emad Mansour (PROC-WS-06)", "type": "suspect", "evidenceId": "EV-05-03", "x": 380, "y": 100},
                {"id": "N-05-SUB", "label": "Submitted Report (Different SHA-256)", "type": "document", "evidenceId": "EV-05-02", "x": 640, "y": 100},
                {"id": "N-05-COC", "label": "Exhibit EX-05-B (4h15m Custody Gap)", "type": "evidence", "evidenceId": "EV-05-04", "x": 380, "y": 280},
            ],
            "starterNodeIds": ["N-05-ARCH", "N-05-SUB", "N-05-COC"],
            "expectedLinks": [
                {"from": "N-05-EMAD", "to": "N-05-SUB", "description": "Modified at 15:18 UTC and uploaded to Board Portal"},
                {"from": "N-05-ARCH", "to": "N-05-SUB", "description": "SHA-256 mismatch proves scores changed after 13:00 freeze"},
                {"from": "N-05-SUB", "to": "N-05-COC", "description": "Secondary USB copy EX-05-B suffers undocumented 4h15m custody gap"},
            ],
        },
        "hints": [
            {"level": 1, "title": "Hash All Three Files in the Integrity Lab", "text": "Open the File Integrity Laboratory and calculate SHA-256 hashes for Archive, Backup, and Submitted files to see which two match."},
            {"level": 2, "title": "Inspect Metadata LastModifiedBy", "text": "Use the Metadata Inspector to compare modification time and LastModifiedBy against the 13:00 UTC committee freeze."},
            {"level": 3, "title": "Inspect Exhibit EX-05-B Custody", "text": "Open the Chain-of-Custody Viewer and look at the gap between 16:00 UTC and 20:15 UTC on EX-05-B."},
        ],
        "submissionQuestions": {
            "whatHappened": {
                "prompt": "What do the SHA-256 hashes, metadata, and audit logs demonstrate?",
                "options": [
                    {"id": "a", "text": "A harmless formatting glitch occurred, leaving all SHA-256 hashes identical."},
                    {"id": "b", "text": "Vendor_Bid_Evaluation_Submitted.txt was altered at 15:18 UTC under e.mansour after the 13:00 UTC freeze, reversing the winning vendor from Alpha to Beta — proven by SHA-256 comparison against the Archive and immutable WORM Backup."},
                    {"id": "c", "text": "Dr. Salma Al-Khatib altered the archive file after 16:00 UTC."},
                    {"id": "d", "text": "Because Exhibit EX-05-B had a custody gap, there is zero proof the document changed."},
                ],
                "correctOptionId": "b",
            },
            "plausibleExplanation": {
                "prompt": "How does the 4h15m chain-of-custody gap on Exhibit EX-05-B impact the investigation?",
                "options": [
                    {"id": "a", "text": "It should be hidden from the final report so the case looks stronger."},
                    {"id": "b", "text": "It weakens or invalidates Exhibit EX-05-B as standalone court evidence, so investigators must transparently report the handling error and rely on properly preserved primary artifacts (EX-05-A: WORM backup, manifest, and portal audit logs)."},
                    {"id": "c", "text": "Chain of custody does not matter as long as SHA-256 exists somewhere."},
                    {"id": "d", "text": "It proves the Vault Clerk altered the evaluation scores."},
                ],
                "correctOptionId": "b",
            },
            "evidenceSufficiency": {
                "prompt": "Is the available evidence sufficient to prove document alteration and establish motive?",
                "options": [
                    {"id": "full", "text": "Yes — it proves both alteration and financial bribery by Vendor Beta."},
                    {"id": "partial", "text": "Partially — SHA-256 and server logs strongly prove post-freeze document alteration via e.mansour's account, while motive or any external collusion with Vendor Beta is NOT proven and EX-05-B's custody gap must be disclosed."},
                    {"id": "none", "text": "No — no document alteration can be proven."},
                ],
                "correctOptionId": "partial",
            },
            "uncertainties": {
                "prompt": "Select all remaining uncertainties and evidentiary caveats:",
                "options": [
                    {"id": "u1", "text": "Exhibit EX-05-B has an undocumented 4h15m custody gap and missing collection hash, limiting its evidentiary admissibility."},
                    {"id": "u2", "text": "Motive (whether bribery, personal bias, or external coercion involving Vendor Beta) is not proven by technical file logs."},
                    {"id": "u3", "text": "Whether the Archive and WORM Backup files share the same SHA-256 hash."},
                ],
                "correctOptionIds": ["u1", "u2"],
            },
            "defensiveActions": {
                "prompt": "Select the highest-priority corrective and preventive measures:",
                "options": [
                    {"id": "d1", "text": "Require cryptographic digital signatures and automated SHA-256 verification on Board Award Portal uploads."},
                    {"id": "d2", "text": "Enforce strict chain-of-custody SOPs requiring collection hashing, tamper-evident bags, and dual-signed handovers."},
                    {"id": "d3", "text": "Implement separation of duties so the uploader cannot edit frozen committee evaluation files."},
                    {"id": "d4", "text": "Omit the EX-05-B custody gap from the audit report to simplify proceedings."},
                ],
                "correctOptionIds": ["d1", "d2", "d3"],
            },
        },
        "scoring": {
            "maxScore": 100,
            "rubric": {
                "evidenceIdentification": 25,
                "timelineReconstruction": 25,
                "evidenceCorrelation": 20,
                "investigationConclusions": 20,
                "defensiveRecommendations": 10,
            },
            "keyEvidenceIds": ["EV-05-01", "EV-05-02", "EV-05-03", "EV-05-04"],
            "distractorEvidenceIds": ["EV-05-05"],
            "expectedTimelineOrder": ["TL-05-01", "TL-05-02", "TL-05-03", "TL-05-04", "TL-05-05"],
            "expectedBoardPairs": [
                ["N-05-EMAD", "N-05-SUB"],
                ["N-05-ARCH", "N-05-SUB"],
                ["N-05-SUB", "N-05-COC"],
            ],
        },
        "solution": {
            "headline": "Cryptographically Proven Post-Freeze Alteration With Disclosed Custody Defect on Secondary Exhibit",
            "walkthrough": [
                "Live SHA-256 hashing in the File Integrity Laboratory proves Vendor_Bid_Evaluation_Archive.txt and Vendor_Bid_Evaluation_Backup.txt produce identical digests, while Vendor_Bid_Evaluation_Submitted.txt produces a completely different digest.",
                "Metadata and server logs (EV-05-03) confirm e.mansour modified the submitted copy at 15:18:44 UTC — over two hours after the 13:00 UTC committee freeze — and uploaded it at 15:24:10 UTC.",
                "Chain-of-Custody review exposes a 4h15m undocumented gap and missing collection hash on USB Exhibit EX-05-B. Ethically and forensically, investigators must disclose this defect and base findings on properly preserved primary sources (EX-05-A).",
            ],
            "alternativeExplanationsConsidered": [
                "'Formatting glitch' claimed by e.mansour — disproved because specific numerical scores and the award recommendation text were rewritten.",
                "Alleged bribery by Vendor Beta — unproven speculation beyond the technical record.",
            ],
            "evidenceLimitations": [
                "Exhibit EX-05-B cannot stand alone due to the 4h15m custody gap.",
                "Technical logs prove alteration, not motive or external conspiracy.",
            ],
            "learningRecommendations": [
                "Even a single-character change triggers the SHA-256 avalanche effect, making unauthorized tampering detectable.",
                "Never conceal chain-of-custody errors; transparency preserves forensic credibility.",
            ],
        },
    }


def build_case_06(evidence_dir: Path) -> dict[str, Any]:
    """Case 06: The Data Leak (Intermediate-Advanced)."""
    case_id = "case-06"

    portfolio_csv = (
        "AccountRef,Segment,Region,AdvisoryTier\n"
        "PF-SYN-1001,Institutional,Gulf-North,Tier-1\n"
        "PF-SYN-1002,SovereignSim,Gulf-Central,Tier-1\n"
        "PF-SYN-1003,EndowmentSim,MENA-East,Tier-1\n"
    )
    template_csv = (
        "AccountRef,Segment,Region,AdvisoryTier\n"
        "SAMPLE-0000,ExampleSegment,ExampleRegion,Tier-X\n"
    )
    portfolio_file = write_sample_file(evidence_dir, case_id, "Client_Portfolio_Tier1.csv", portfolio_csv)
    template_file = write_sample_file(evidence_dir, case_id, "Portfolio_Template_Sample.csv", template_csv)

    logs = [
        {
            "id": "LOG-06-01",
            "timestamp": "2026-12-01T09:15:30+00:00",
            "user": "d.aziz",
            "device": "CRM-APP-01",
            "eventType": "File Export",
            "outcome": "Success",
            "details": "Exported anonymized handover template Portfolio_Template_Sample.csv (98 bytes, non-sensitive).",
            "sourceEvidenceId": "EV-06-01",
        },
        {
            "id": "LOG-06-02",
            "timestamp": "2026-12-01T10:42:18+00:00",
            "user": "h.nasser",
            "device": "CLOUD-SYNC-01",
            "eventType": "File Upload",
            "outcome": "Success",
            "details": "Saved live Client_Portfolio_Tier1.csv into Share_External_Audit instead of Share_Internal_Review.",
            "sourceEvidenceId": "EV-06-02",
        },
        {
            "id": "LOG-06-03",
            "timestamp": "2026-12-01T11:09:41+00:00",
            "user": "ext_auditor_04",
            "device": "CLOUD-SYNC-01",
            "eventType": "HTTPS Download",
            "outcome": "Success",
            "details": "Downloaded Client_Portfolio_Tier1.csv from Share_External_Audit via external IP 192.0.2.118 (stale audit permission never revoked after Aug 2026).",
            "sourceEvidenceId": "EV-06-03",
        },
        {
            "id": "LOG-06-04",
            "timestamp": "2026-12-01T14:05:00+00:00",
            "user": "sec_monitor",
            "device": "TI-ALERT-01",
            "eventType": "Leak Alert",
            "outcome": "Warning",
            "details": "Threat-intel monitor spotted Client_Portfolio_Tier1.csv excerpt on an external text paste site.",
            "sourceEvidenceId": "EV-06-05",
        },
    ]

    return {
        "id": case_id,
        "number": "06",
        "title": "The Data Leak",
        "subtitle": "Resisting Confirmation Bias: Departing Employee vs. Misconfigured Permissions",
        "isTutorial": False,
        "difficulty": "Intermediate",
        "estimatedMinutes": 25,
        "organization": {
            "name": "Pearl Financial Advisory",
            "domain": "pearl-advisory.example",
            "sector": "Financial Advisory (Fictional)",
            "fictionalNotice": "All client codes, staff names, and cloud folders are synthetic training data.",
        },
        "timezone": "UTC",
        "timezoneOffset": "+00:00",
        "incidentDate": "2026-12-01",
        "summary": "A confidential Tier-1 client summary surfaced externally; management suspects a departing analyst, but permission and cloud logs reveal a different story.",
        "briefing": (
            "On 1 December 2026 at 14:05 UTC, Pearl Financial Advisory's security monitor detected excerpts of "
            "Client_Portfolio_Tier1.csv on an external paste notice. Because Junior Analyst Dana Aziz (d.aziz) submitted her "
            "resignation earlier that week and exported a CSV from the CRM that morning, leadership immediately suspected "
            "malicious insider exfiltration. Test that hypothesis rigorously against access permission records, cloud-sync "
            "file uploads, network download logs, and email context."
        ),
        "learningTopics": [
            "Insider Risk Triage",
            "Access Permission Audits",
            "Confirmation Bias Prevention",
            "Multi-Source Data Correlation",
        ],
        "objectives": [
            {"id": "obj-06-1", "text": "Verify exactly which file Dana Aziz exported from CRM-APP-01 at 09:15 UTC.", "relatedEvidenceIds": ["EV-06-01"]},
            {"id": "obj-06-2", "text": "Inspect Share_External_Audit access permissions and identify stale external contractor access.", "relatedEvidenceIds": ["EV-06-04"]},
            {"id": "obj-06-3", "text": "Correlate h.nasser's 10:42 folder misplacement with ext_auditor_04's 11:09 external download.", "relatedEvidenceIds": ["EV-06-02", "EV-06-03"]},
        ],
        "suspects": [
            {
                "id": "SUS-06-DANA",
                "name": "Dana Aziz",
                "role": "Departing Financial Analyst",
                "account": "d.aziz",
                "device": "ADV-WS-19",
                "department": "Client Analytics",
                "background": "Gave two weeks' notice on 29 Nov 2026; flagged by leadership due to morning CRM export.",
                "alibiOrContext": "Exported only an anonymized empty template for her replacement handover.",
            },
            {
                "id": "SUS-06-HASSAN",
                "name": "Hassan Nasser",
                "role": "Senior Advisory Manager",
                "account": "h.nasser",
                "device": "ADV-LAP-03",
                "department": "Private Advisory",
                "background": "Authorized owner of Client_Portfolio_Tier1.csv.",
                "alibiOrContext": "Accidentally saved the live Tier-1 CSV into Share_External_Audit instead of Share_Internal_Review.",
            },
            {
                "id": "SUS-06-EXT",
                "name": "Stale External Account (ext_auditor_04)",
                "role": "Former Q3 External Audit Contractor",
                "account": "ext_auditor_04",
                "device": "External IP 192.0.2.118",
                "department": "Third-Party Audit Firm (Engagement Ended Aug 2026)",
                "background": "Retained Read/Download permissions on Share_External_Audit due to missed offboarding.",
                "alibiOrContext": "Downloaded Client_Portfolio_Tier1.csv 27 minutes after it appeared in the shared folder.",
            },
        ],
        "evidence": [
            {
                "id": "EV-06-01",
                "name": "CRM Export Audit Log (d.aziz)",
                "type": "file_access_record",
                "categoryLabel": "File Access Record",
                "acquiredAt": "2026-12-01T14:25:00+00:00",
                "source": "CRM-APP-01 Export Audit",
                "description": "Detailed record of Dana Aziz's 09:15 UTC CSV export.",
                "integrityStatus": "Verified",
                "content": (
                    f"2026-12-01T09:15:30+00:00 | User: d.aziz | File: Portfolio_Template_Sample.csv | Rows: 1 (Synthetic Placeholder) | SHA-256: {template_file['sha256']}\n"
                    "Permission Check: d.aziz does NOT hold access rights to Client_Portfolio_Tier1.csv."
                ),
                "sampleFile": template_file,
                "relevance": "key",
                "relevanceNote": "Exonerates Dana Aziz — she lacked access to Tier-1 records and exported only a placeholder handover template.",
            },
            {
                "id": "EV-06-02",
                "name": "Cloud-Sync Folder Activity Log (CLOUD-SYNC-01)",
                "type": "file_access_record",
                "categoryLabel": "Cloud File Log",
                "acquiredAt": "2026-12-01T14:30:00+00:00",
                "source": "CLOUD-SYNC-01 Audit Stream",
                "description": "Upload record showing Client_Portfolio_Tier1.csv saved to Share_External_Audit.",
                "integrityStatus": "Verified",
                "content": (
                    f"2026-12-01T10:42:18+00:00 | UPLOAD | User: h.nasser | Folder: /Share_External_Audit/ | File: Client_Portfolio_Tier1.csv | SHA-256: {portfolio_file['sha256']}\n"
                    "Note: Adjacent folder in sync client UI is named /Share_Internal_Review/."
                ),
                "sampleFile": portfolio_file,
                "relevance": "key",
                "relevanceNote": "Shows how the live confidential CSV entered an externally shared folder via accidental misplacement.",
            },
            {
                "id": "EV-06-03",
                "name": "Network & Cloud External Download Summary",
                "type": "network_summary",
                "categoryLabel": "Network Summary",
                "acquiredAt": "2026-12-01T14:35:00+00:00",
                "source": "CLOUD-SYNC-01 Gateway Logs",
                "description": "External HTTPS download of Client_Portfolio_Tier1.csv from Share_External_Audit.",
                "integrityStatus": "Verified",
                "content": (
                    "2026-12-01T11:09:41+00:00 | HTTPS GET 200 | Account: ext_auditor_04 | Source IP: 192.0.2.118 | File: /Share_External_Audit/Client_Portfolio_Tier1.csv\n"
                    "No other external downloads of this file occurred before the 14:05 paste alert."
                ),
                "relevance": "key",
                "relevanceNote": "Directly links stale external contractor account ext_auditor_04 to downloading the misplaced file.",
            },
            {
                "id": "EV-06-04",
                "name": "Access Permission Matrix (CLOUD-SYNC-01)",
                "type": "access_permission",
                "categoryLabel": "Access Permissions",
                "acquiredAt": "2026-12-01T14:40:00+00:00",
                "source": "Identity & Access Governance Export",
                "description": "Current ACL entries for Share_External_Audit and Share_Internal_Review.",
                "integrityStatus": "Verified",
                "content": (
                    "Folder: /Share_Internal_Review/ -> Advisory_Managers (RW); d.aziz (No Access)\n"
                    "Folder: /Share_External_Audit/ -> Advisory_Managers (RW); ext_auditor_04 (Read/Download — LAST REVIEWED: 2026-06-15; Q3 Audit Closed: 2026-08-31)\n"
                    "Finding: ext_auditor_04's external access was never revoked during Q3 audit offboarding."
                ),
                "relevance": "key",
                "relevanceNote": "Reveals the root governance failure: stale over-privileged contractor access combined with similar folder naming.",
            },
            {
                "id": "EV-06-05",
                "name": "Incident Alert & Manager Statement",
                "type": "witness_statement",
                "categoryLabel": "Witness Statement",
                "acquiredAt": "2026-12-01T15:00:00+00:00",
                "source": "Security Desk Interview",
                "description": "Statements from Hassan Nasser and Security Operations.",
                "integrityStatus": "Documented",
                "content": (
                    "[Hassan Nasser]: 'I was preparing for the 11:00 review call and dragged Client_Portfolio_Tier1.csv into Share_External_Audit by mistake because both folders start with Share_. I had no idea an external auditor still had access!'\n"
                    "[SOC Note]: 'We cannot confirm from cloud logs whether the original auditor himself used ext_auditor_04 or whether that stale contractor account was itself compromised by a third party.'"
                ),
                "relevance": "key",
                "relevanceNote": "Documents accidental misplacement and highlights the key attribution uncertainty around ext_auditor_04.",
            },
            {
                "id": "EV-06-06",
                "name": "HR Resignation Notice (d.aziz)",
                "type": "document",
                "categoryLabel": "HR Record",
                "acquiredAt": "2026-12-01T14:15:00+00:00",
                "source": "HR Case Attachment",
                "description": "Standard two-week resignation email from Dana Aziz dated 29 Nov 2026.",
                "integrityStatus": "Verified",
                "content": "Standard voluntary resignation notice; confirms handover checklist includes creating an anonymized CRM template.",
                "relevance": "distractor",
                "relevanceNote": "Triggered management's confirmation bias, yet actually corroborates Dana's benign handover work.",
            },
        ],
        "forensicToolsData": {
            "logs": logs,
            "metadataRecords": [
                {
                    "id": "META-06-01",
                    "sourceEvidenceId": "EV-06-02",
                    "filename": portfolio_file["filename"],
                    "originalMetadata": {
                        "fileType": "Comma-Separated Values (.csv)",
                        "fileSizeBytes": portfolio_file["sizeBytes"],
                        "createdAt": "2026-12-01T10:35:00+00:00",
                        "modifiedAt": "2026-12-01T10:42:18+00:00",
                        "sourceLocation": "CLOUD-SYNC-01:/Share_External_Audit/Client_Portfolio_Tier1.csv",
                        "author": "Hassan Nasser (h.nasser)",
                        "lastModifiedBy": "Hassan Nasser (h.nasser)",
                    },
                    "caseAnnotations": {
                        "collectionMethod": "Cloud storage forensic snapshot",
                        "analystObservation": "Hash differs completely from Dana Aziz's Portfolio_Template_Sample.csv.",
                        "isFictionalAnnotation": True,
                    },
                }
            ],
            "emails": [],
            "sampleFiles": [
                {
                    "id": "FILE-06-01",
                    "label": "Leaked Tier-1 Dataset: Client_Portfolio_Tier1.csv",
                    "filename": portfolio_file["filename"],
                    "path": portfolio_file["path"],
                    "sourceEvidenceId": "EV-06-02",
                    "expectedSha256": portfolio_file["sha256"],
                    "sizeBytes": portfolio_file["sizeBytes"],
                    "description": "Synthetic Tier-1 portfolio file saved into Share_External_Audit.",
                },
                {
                    "id": "FILE-06-02",
                    "label": "Dana's Handover Template: Portfolio_Template_Sample.csv",
                    "filename": template_file["filename"],
                    "path": template_file["path"],
                    "sourceEvidenceId": "EV-06-01",
                    "expectedSha256": template_file["sha256"],
                    "sizeBytes": template_file["sizeBytes"],
                    "description": "Non-sensitive single-row placeholder CSV exported by Dana Aziz.",
                },
            ],
            "chainOfCustody": [
                {
                    "exhibitId": "EX-06-A",
                    "evidenceId": "EV-06-02",
                    "itemDescription": "CLOUD-SYNC-01 Audit Logs, ACL Snapshot & CSV Samples",
                    "hasCustodyGap": False,
                    "gapExplanation": "Complete verified custody trail.",
                    "entries": [
                        {
                            "timestamp": "2026-12-01T14:30:00+00:00",
                            "action": "Exported & Hashed",
                            "fromCustodian": "CLOUD-SYNC-01 API Audit",
                            "toCustodian": "Analyst L. Al-Dosari",
                            "location": "Pearl Advisory SOC",
                            "sealOrHash": portfolio_file["sha256"][:16] + "...",
                            "notes": "Read-only export verified.",
                        }
                    ],
                }
            ],
        },
        "timelineCandidates": [
            {"id": "TL-06-01", "timestamp": "2026-12-01T09:15:30+00:00", "label": "Dana Aziz exports anonymized Portfolio_Template_Sample.csv", "sourceEvidenceId": "EV-06-01", "isKeyEvent": False, "explanation": "Benign handover export unrelated to the Tier-1 leak."},
            {"id": "TL-06-02", "timestamp": "2026-12-01T10:42:18+00:00", "label": "Hassan Nasser mistakenly uploads Client_Portfolio_Tier1.csv to Share_External_Audit", "sourceEvidenceId": "EV-06-02", "isKeyEvent": True, "explanation": "Accidental file misplacement into an externally shared folder."},
            {"id": "TL-06-03", "timestamp": "2026-12-01T11:09:41+00:00", "label": "Stale account ext_auditor_04 downloads Client_Portfolio_Tier1.csv from 192.0.2.118", "sourceEvidenceId": "EV-06-03", "isKeyEvent": True, "explanation": "Unauthorized external retrieval enabled by unrevoked permissions."},
            {"id": "TL-06-04", "timestamp": "2026-12-01T14:05:00+00:00", "label": "Security monitor detects Tier-1 portfolio excerpt on external paste site", "sourceEvidenceId": "EV-06-05", "isKeyEvent": True, "explanation": "Discovery of external exposure."},
        ],
        "boardConfig": {
            "availableNodes": [
                {"id": "N-06-HASSAN", "label": "Hassan Nasser (h.nasser)", "type": "suspect", "evidenceId": "EV-06-02", "x": 110, "y": 100},
                {"id": "N-06-FOLDER", "label": "Share_External_Audit (Stale ACL)", "type": "device", "evidenceId": "EV-06-04", "x": 380, "y": 100},
                {"id": "N-06-FILE", "label": "Client_Portfolio_Tier1.csv", "type": "document", "evidenceId": "EV-06-02", "x": 380, "y": 280},
                {"id": "N-06-EXT", "label": "ext_auditor_04 (192.0.2.118)", "type": "suspect", "evidenceId": "EV-06-03", "x": 650, "y": 100},
                {"id": "N-06-DANA", "label": "Dana Aziz (Cleared — Template Only)", "type": "suspect", "evidenceId": "EV-06-01", "x": 110, "y": 280},
            ],
            "starterNodeIds": ["N-06-FOLDER", "N-06-FILE", "N-06-DANA"],
            "expectedLinks": [
                {"from": "N-06-HASSAN", "to": "N-06-FOLDER", "description": "Mistakenly uploaded Tier-1 CSV to Share_External_Audit"},
                {"from": "N-06-FOLDER", "to": "N-06-FILE", "description": "Exposed Tier-1 CSV due to unrevoked contractor ACL"},
                {"from": "N-06-EXT", "to": "N-06-FOLDER", "description": "Downloaded Tier-1 CSV via stale ext_auditor_04 permission"},
            ],
        },
        "hints": [
            {"level": 1, "title": "Verify Dana's Export Before Assuming Guilt", "text": "Compare EV-06-01 (Portfolio_Template_Sample.csv) with EV-06-02 (Client_Portfolio_Tier1.csv) and check Dana's ACL in EV-06-04."},
            {"level": 2, "title": "Audit Folder Permissions", "text": "EV-06-04 reveals who still had Read/Download access to Share_External_Audit three months after the Q3 audit closed."},
            {"level": 3, "title": "Assess Account Attribution Uncertainty", "text": "Read the SOC note in EV-06-05: do logs prove whether the former auditor personally leaked the file or if their stale account was compromised?"},
        ],
        "submissionQuestions": {
            "whatHappened": {
                "prompt": "What caused the exposure of Client_Portfolio_Tier1.csv?",
                "options": [
                    {"id": "a", "text": "Departing analyst Dana Aziz stole the Tier-1 dataset during her resignation notice period."},
                    {"id": "b", "text": "Senior Manager Hassan Nasser accidentally uploaded Client_Portfolio_Tier1.csv into Share_External_Audit, where stale unrevoked contractor account ext_auditor_04 downloaded it 27 minutes later."},
                    {"id": "c", "text": "CRM-APP-01 was breached externally via SQL injection."},
                    {"id": "d", "text": "No confidential data was actually downloaded externally."},
                ],
                "correctOptionId": "b",
            },
            "plausibleExplanation": {
                "prompt": "Why is blaming Dana Aziz a classic forensic error in this scenario?",
                "options": [
                    {"id": "a", "text": "Because resigning employees never pose insider risk."},
                    {"id": "b", "text": "Focusing on Dana's resignation reflects confirmation bias; technical ACLs and file logs prove she lacked access to Tier-1 data and only exported an anonymized handover template."},
                    {"id": "c", "text": "Because CSV files cannot be hashed or traced."},
                    {"id": "d", "text": "Because Hassan Nasser's upload happened before Dana's export."},
                ],
                "correctOptionId": "b",
            },
            "evidenceSufficiency": {
                "prompt": "Is the available evidence sufficient to prove whether the former auditor personally posted the data online?",
                "options": [
                    {"id": "full", "text": "Yes — the ext_auditor_04 login conclusively proves the individual auditor posted the paste."},
                    {"id": "partial", "text": "Partially — the exposure path (misplaced file + stale ACL + ext_auditor_04 download) is clearly proven, but logs cannot determine whether the former auditor personally acted or whether that stale account was compromised."},
                    {"id": "none", "text": "No — the exposure path cannot be determined from the logs."},
                ],
                "correctOptionId": "partial",
            },
            "uncertainties": {
                "prompt": "Select all remaining uncertainties supported by the case file:",
                "options": [
                    {"id": "u1", "text": "Whether ext_auditor_04 was operated by the former contractor personally or by an unauthorized third party using compromised credentials."},
                    {"id": "u2", "text": "Whether anyone else viewed the external paste before it was reported at 14:05 UTC."},
                    {"id": "u3", "text": "Whether Dana Aziz exported Portfolio_Template_Sample.csv or Client_Portfolio_Tier1.csv."},
                ],
                "correctOptionIds": ["u1", "u2"],
            },
            "defensiveActions": {
                "prompt": "Select the highest-priority defensive remediations:",
                "options": [
                    {"id": "d1", "text": "Immediately revoke ext_auditor_04 and implement time-bound expiration + quarterly access reviews for all external guest accounts."},
                    {"id": "d2", "text": "Apply DLP sensitivity labels that block confidential Tier-1 files from syncing to external folders."},
                    {"id": "d3", "text": "Clearly separate internal and external collaboration portals/naming to prevent accidental drag-and-drop misplacement."},
                    {"id": "d4", "text": "Terminate Dana Aziz's employment immediately based on her CRM template export."},
                ],
                "correctOptionIds": ["d1", "d2", "d3"],
            },
        },
        "scoring": {
            "maxScore": 100,
            "rubric": {
                "evidenceIdentification": 25,
                "timelineReconstruction": 25,
                "evidenceCorrelation": 20,
                "investigationConclusions": 20,
                "defensiveRecommendations": 10,
            },
            "keyEvidenceIds": ["EV-06-01", "EV-06-02", "EV-06-03", "EV-06-04", "EV-06-05"],
            "distractorEvidenceIds": ["EV-06-06"],
            "expectedTimelineOrder": ["TL-06-02", "TL-06-03", "TL-06-04"],
            "expectedBoardPairs": [
                ["N-06-HASSAN", "N-06-FOLDER"],
                ["N-06-FOLDER", "N-06-FILE"],
                ["N-06-EXT", "N-06-FOLDER"],
            ],
        },
        "solution": {
            "headline": "Accidental Misplacement Combined With Stale Third-Party Permissions (Departing Employee Cleared)",
            "walkthrough": [
                "CRM logs (EV-06-01) and ACLs (EV-06-04) immediately exonerate departing employee Dana Aziz: she had no access to Tier-1 records and exported only a 1-row placeholder template.",
                "Cloud-sync logs (EV-06-02) show Senior Manager Hassan Nasser accidentally saved Client_Portfolio_Tier1.csv into Share_External_Audit at 10:42:18 UTC.",
                "Access records (EV-06-04) reveal stale contractor account ext_auditor_04 retained Read/Download permissions three months after the Q3 audit ended, downloading the file at 11:09:41 UTC from 192.0.2.118.",
                "Investigators must still note uncertainty over whether the former auditor personally acted or whether the stale external account was compromised.",
            ],
            "alternativeExplanationsConsidered": [
                "Malicious departing insider (Dana Aziz) — disproved by access controls and file hash comparison.",
                "Compromised stale contractor account vs malicious former contractor — both remain plausible pending third-party audit firm inquiry.",
            ],
            "evidenceLimitations": [
                "Logs confirm account ext_auditor_04 downloaded the file, not who controlled the external endpoint 192.0.2.118.",
            ],
            "learningRecommendations": [
                "Test every initial management theory against technical logs to avoid confirmation bias.",
                "Third-party offboarding and stale permissions are among the most common real-world data leak root causes.",
            ],
        },
    }


def build_case_07(evidence_dir: Path) -> dict[str, Any]:
    """Case 07: Locked Down (Advanced — Strictly Defensive Ransomware Simulation)."""
    case_id = "case-07"

    sim_note = (
        "=== FICTIONAL EDUCATIONAL SIMULATION ARTIFACT (NOT REAL MALWARE) ===\n"
        "Simulated Notice File: README_RECOVERY_SIM.txt\n"
        "Notice: Files on MFG-FILE-01 have been renamed with .locked_sim extensions in this tabletop exercise.\n"
        "Do NOT pay simulated ransom demands. Follow NIST SP 800-61 incident containment, evidence preservation, and verified offline recovery.\n"
    )
    note_file = write_sample_file(evidence_dir, case_id, "README_RECOVERY_SIM.txt", sim_note)

    bkp_manifest = (
        "RED SEA MANUFACTURING CORP — OFFLINE IMMUTABLE BACKUP MANIFEST\n"
        "Backup Media: BKP-OFFLINE-02 (Air-Gapped Tape / WORM Vault)\n"
        "Completed: 2026-12-05 01:00:00 UTC+03:00 (Prior to 02:14 Intrusion)\n"
        "Integrity Status: Clean & Verified Pre-Incident Snapshot\n"
    )
    bkp_file = write_sample_file(evidence_dir, case_id, "BKP_OFFLINE_02_Manifest.txt", bkp_manifest)

    logs = [
        {
            "id": "LOG-07-01",
            "timestamp": "2026-12-05T01:00:00+03:00",
            "user": "svc_offline_bkp",
            "device": "BKP-OFFLINE-02",
            "eventType": "Offline Backup",
            "outcome": "Success",
            "details": "Air-gapped immutable backup snapshot completed cleanly and disconnected from network.",
            "sourceEvidenceId": "EV-07-04",
        },
        {
            "id": "LOG-07-02",
            "timestamp": "2026-12-05T02:14:33+03:00",
            "user": "vpn_vendor_maint",
            "device": "VPN-EDGE-01",
            "eventType": "VPN Logon",
            "outcome": "Success",
            "details": "Shared vendor maintenance account (no MFA) authenticated from external IP 198.51.100.203.",
            "sourceEvidenceId": "EV-07-01",
        },
        {
            "id": "LOG-07-03",
            "timestamp": "2026-12-05T03:05:19+03:00",
            "user": "vpn_vendor_maint",
            "device": "FW-CORE-01",
            "eventType": "Internal SMB Scan",
            "outcome": "Warning",
            "details": "Lateral port 445 enumeration across 10.40.2.0/24 targeting MFG-FILE-01 and MFG-APP-03.",
            "sourceEvidenceId": "EV-07-02",
        },
        {
            "id": "LOG-07-04",
            "timestamp": "2026-12-05T04:22:07+03:00",
            "user": "svc_print_admin",
            "device": "MFG-FILE-01",
            "eventType": "Privilege Escalation",
            "outcome": "Success",
            "details": "Over-privileged domain service account svc_print_admin authenticated to MFG-FILE-01 from jump host.",
            "sourceEvidenceId": "EV-07-01",
        },
        {
            "id": "LOG-07-05",
            "timestamp": "2026-12-05T05:50:11+03:00",
            "user": "svc_print_admin",
            "device": "MFG-FILE-01",
            "eventType": "Mass File Rename",
            "outcome": "Warning",
            "details": "4,820 production CAD and ERP export files renamed with .locked_sim extension; README_RECOVERY_SIM.txt written.",
            "sourceEvidenceId": "EV-07-03",
        },
        {
            "id": "LOG-07-06",
            "timestamp": "2026-12-05T06:02:45+03:00",
            "user": "svc_print_admin",
            "device": "BKP-NAS-01",
            "eventType": "Backup Tamper",
            "outcome": "Warning",
            "details": "Online SMB-mounted backup volume BKP-NAS-01 snapshots deleted via compromised service credentials.",
            "sourceEvidenceId": "EV-07-04",
        },
    ]

    return {
        "id": case_id,
        "number": "07",
        "title": "Locked Down",
        "subtitle": "Defensive Ransomware Incident Investigation, Preservation & Recovery",
        "isTutorial": False,
        "difficulty": "Advanced",
        "estimatedMinutes": 25,
        "organization": {
            "name": "Red Sea Manufacturing Corp",
            "domain": "redsea-mfg.example",
            "sector": "Industrial Manufacturing (Fictional)",
            "fictionalNotice": "Strictly defensive educational simulation. Contains zero malware or destructive functionality.",
        },
        "timezone": "UTC+03:00",
        "timezoneOffset": "+03:00",
        "incidentDate": "2026-12-05",
        "summary": "A simulated ransomware event locked production file shares on MFG-FILE-01; reconstruct the intrusion chain, protect volatile evidence, and prioritize safe recovery.",
        "briefing": (
            "At 06:18 UTC+03:00 on 5 December 2026, plant operators at Red Sea Manufacturing Corp discovered that files on "
            "MFG-FILE-01 bore a '.locked_sim' extension alongside a simulated ransom notice (README_RECOVERY_SIM.txt). "
            "A panicked IT technician proposes immediately formatting MFG-FILE-01 and restoring from the online NAS backup. "
            "Stop and investigate defensively! Reconstruct the initial entry vector, lateral movement, backup impact, evidence "
            "preservation requirements, and safe containment/recovery priorities."
        ),
        "learningTopics": [
            "Defensive Ransomware Investigation",
            "Volatile Evidence Preservation",
            "Containment & Eradication Order",
            "Offline Backup Integrity & Recovery",
        ],
        "objectives": [
            {"id": "obj-07-1", "text": "Trace initial entry and privilege escalation across VPN-EDGE-01, FW-CORE-01, and MFG-FILE-01.", "relatedEvidenceIds": ["EV-07-01", "EV-07-02"]},
            {"id": "obj-07-2", "text": "Differentiate compromised online backup BKP-NAS-01 from clean air-gapped BKP-OFFLINE-02.", "relatedEvidenceIds": ["EV-07-04"]},
            {"id": "obj-07-3", "text": "Explain why immediate disk formatting destroys forensic evidence and identify unresolved host scope (MFG-APP-03).", "relatedEvidenceIds": ["EV-07-02", "EV-07-05"]},
        ],
        "suspects": [
            {
                "id": "SUS-07-ACTOR",
                "name": "External Intrusion Source (198.51.100.203)",
                "role": "Simulated External Threat Actor",
                "account": "Abused vpn_vendor_maint & svc_print_admin",
                "device": "External IP 198.51.100.203",
                "department": "External",
                "background": "Entered via shared vendor VPN account lacking MFA and pivoted internally.",
                "alibiOrContext": "No vendor maintenance window was scheduled on 5 Dec 2026.",
            },
            {
                "id": "SUS-07-TECH",
                "name": "Internal IT Shift Technician (Well-Meaning Error Risk)",
                "role": "Night Shift Systems Operator",
                "account": "t.nabil",
                "device": "OPS-CONSOLE-01",
                "department": "Plant IT Operations",
                "background": "First responder who proposed immediate server wipe before forensic imaging.",
                "alibiOrContext": "Not malicious — illustrates how hurried recovery can accidentally destroy vital forensic evidence.",
            },
        ],
        "evidence": [
            {
                "id": "EV-07-01",
                "name": "VPN Gateway & Domain Privilege Authentication Logs",
                "type": "authentication_log",
                "categoryLabel": "Authentication Log",
                "acquiredAt": "2026-12-05T06:40:00+03:00",
                "source": "SIEM Central Collector (Immutable Copy)",
                "description": "Initial access via vpn_vendor_maint and subsequent privilege use of svc_print_admin.",
                "integrityStatus": "Verified",
                "content": (
                    "2026-12-05T02:14:33+03:00 | VPN_LOGIN | vpn_vendor_maint | Src: 198.51.100.203 | MFA: Disabled | Note: No scheduled vendor ticket.\n"
                    "2026-12-05T04:22:07+03:00 | PRIV_LOGON | svc_print_admin | Target: MFG-FILE-01 | Role: Domain Admin (Over-Privileged Legacy Service Account)"
                ),
                "relevance": "key",
                "relevanceNote": "Pinpoints both the unauthenticated-MFA vendor entry point and over-privileged service account abuse.",
            },
            {
                "id": "EV-07-02",
                "name": "Internal Firewall & Lateral Movement Summary (FW-CORE-01)",
                "type": "network_summary",
                "categoryLabel": "Network Summary",
                "acquiredAt": "2026-12-05T06:45:00+03:00",
                "source": "FW-CORE-01 Flow Export",
                "description": "Internal SMB scanning and connections toward both MFG-FILE-01 and MFG-APP-03.",
                "integrityStatus": "Verified",
                "content": (
                    "2026-12-05T03:05:19+03:00 | SMB/445 Scan | Src: VPN Pool 10.40.90.5 -> Subnet 10.40.2.0/24\n"
                    "Targets contacted on TCP/445 & TCP/3389: MFG-FILE-01 (10.40.2.10) AND MFG-APP-03 (10.40.2.18).\n"
                    "Status Note: MFG-APP-03 has NOT yet been forensically triaged for persistence or staging."
                ),
                "relevance": "key",
                "relevanceNote": "Shows lateral reconnaissance and flags MFG-APP-03 as an unresolved secondary host requiring triage before full restoration.",
            },
            {
                "id": "EV-07-03",
                "name": "MFG-FILE-01 Mass Rename Alert & Simulated Notice",
                "type": "file_access_record",
                "categoryLabel": "File Activity & Notice",
                "acquiredAt": "2026-12-05T06:50:00+03:00",
                "source": "MFG-FILE-01 EDR Alert Stream",
                "description": "Record of simulated .locked_sim mass rename event and harmless training text notice.",
                "integrityStatus": "Verified (Harmless Text Simulation)",
                "content": (
                    "2026-12-05T05:50:11+03:00 | MASS_RENAME | Account: svc_print_admin | Count: 4,820 files -> *.locked_sim\n"
                    "Simulated Note Created: README_RECOVERY_SIM.txt\n"
                    "Business Impact: Plant CAD drawing share halted; industrial PLC control network (air-gapped OT VLAN) remains unaffected."
                ),
                "sampleFile": note_file,
                "relevance": "key",
                "relevanceNote": "Establishes business impact scope (IT file share affected, air-gapped OT controls safe) and timestamp of impact.",
            },
            {
                "id": "EV-07-04",
                "name": "Backup Integrity & Tamper Audit (NAS vs. Offline Vault)",
                "type": "document",
                "categoryLabel": "Backup Audit",
                "acquiredAt": "2026-12-05T06:55:00+03:00",
                "source": "Backup Operations Console",
                "description": "Comparison of online BKP-NAS-01 and air-gapped BKP-OFFLINE-02 status.",
                "integrityStatus": "Verified",
                "content": (
                    "1) BKP-OFFLINE-02 (Air-Gapped Immutable): Completed cleanly at 2026-12-05T01:00:00+03:00 (1h14m BEFORE intrusion). SHA-256 manifest verified intact.\n"
                    "2) BKP-NAS-01 (Online SMB-Mounted): Snapshots deleted at 2026-12-05T06:02:45+03:00 by svc_print_admin — UNUSABLE."
                ),
                "sampleFile": bkp_file,
                "relevance": "key",
                "relevanceNote": "Proves BKP-NAS-01 was wiped while air-gapped BKP-OFFLINE-02 provides a clean, pre-intrusion recovery point.",
            },
            {
                "id": "EV-07-05",
                "name": "Incident Commander Brief & Evidence Preservation Notice",
                "type": "witness_statement",
                "categoryLabel": "IR Briefing",
                "acquiredAt": "2026-12-05T07:05:00+03:00",
                "source": "Crisis Response Bridge",
                "description": "Operational pressure to wipe MFG-FILE-01 immediately vs. forensic preservation guidance.",
                "integrityStatus": "Documented",
                "content": (
                    "[Shift Tech]: 'Can I format MFG-FILE-01 right now and restore backups so the morning shift can resume?'\n"
                    "[Incident Lead]: 'Wait — if we format immediately without network isolation and forensic capture (memory/logs/disk image), we lose proof of how svc_print_admin was escalated and whether data exfiltration occurred prior to 05:50.'"
                ),
                "relevance": "key",
                "relevanceNote": "Teaches defensive IR priorities: isolate first, preserve forensic artifacts, verify eradication on MFG-APP-03, and restore cleanly from offline backups.",
            },
            {
                "id": "EV-07-06",
                "name": "Cafeteria POS Maintenance Log",
                "type": "document",
                "categoryLabel": "Facility Record",
                "acquiredAt": "2026-12-05T07:10:00+03:00",
                "source": "Facilities Desk",
                "description": "Routine evening card-terminal reboot on isolated guest VLAN.",
                "integrityStatus": "Verified",
                "content": "2026-12-04T22:00:00+03:00 | Cafeteria terminal rebooted on Guest VLAN 99. No connectivity to corporate AD.",
                "relevance": "distractor",
                "relevanceNote": "Isolated guest network event unrelated to the corporate VPN intrusion.",
            },
        ],
        "forensicToolsData": {
            "logs": logs,
            "metadataRecords": [
                {
                    "id": "META-07-01",
                    "sourceEvidenceId": "EV-07-04",
                    "filename": bkp_file["filename"],
                    "originalMetadata": {
                        "fileType": "Backup Verification Manifest (.txt)",
                        "fileSizeBytes": bkp_file["sizeBytes"],
                        "createdAt": "2026-12-05T01:00:05+03:00",
                        "modifiedAt": "2026-12-05T01:00:05+03:00",
                        "sourceLocation": "BKP-OFFLINE-02:/manifests/2026-12-05.txt",
                        "author": "svc_offline_bkp",
                        "lastModifiedBy": "svc_offline_bkp",
                    },
                    "caseAnnotations": {
                        "collectionMethod": "Verified air-gapped manifest read-only copy",
                        "analystObservation": "Created 74 minutes before initial VPN intrusion at 02:14:33.",
                        "isFictionalAnnotation": True,
                    },
                }
            ],
            "emails": [],
            "sampleFiles": [
                {
                    "id": "FILE-07-01",
                    "label": "Air-Gapped Backup Manifest: BKP_OFFLINE_02_Manifest.txt",
                    "filename": bkp_file["filename"],
                    "path": bkp_file["path"],
                    "sourceEvidenceId": "EV-07-04",
                    "expectedSha256": bkp_file["sha256"],
                    "sizeBytes": bkp_file["sizeBytes"],
                    "description": "Pre-incident offline backup verification manifest.",
                },
                {
                    "id": "FILE-07-02",
                    "label": "Harmless Simulation Note: README_RECOVERY_SIM.txt",
                    "filename": note_file["filename"],
                    "path": note_file["path"],
                    "sourceEvidenceId": "EV-07-03",
                    "expectedSha256": note_file["sha256"],
                    "sizeBytes": note_file["sizeBytes"],
                    "description": "Plain-text tabletop simulation notice (contains zero executable code).",
                },
            ],
            "chainOfCustody": [
                {
                    "exhibitId": "EX-07-A",
                    "evidenceId": "EV-07-01",
                    "itemDescription": "SIEM Immutable Log Bundle & BKP-OFFLINE-02 Manifest",
                    "hasCustodyGap": False,
                    "gapExplanation": "Preserved via central SIEM WORM storage prior to host containment.",
                    "entries": [
                        {
                            "timestamp": "2026-12-05T06:40:00+03:00",
                            "action": "Preserved from SIEM",
                            "fromCustodian": "SIEM Central Collector",
                            "toCustodian": "IR Lead F. Al-Suwaidi",
                            "location": "Red Sea IR War Room",
                            "sealOrHash": bkp_file["sha256"][:16] + "...",
                            "notes": "Preserved before host isolation and triage.",
                        }
                    ],
                }
            ],
        },
        "timelineCandidates": [
            {"id": "TL-07-01", "timestamp": "2026-12-05T01:00:00+03:00", "label": "Air-gapped BKP-OFFLINE-02 completes clean pre-incident backup", "sourceEvidenceId": "EV-07-04", "isKeyEvent": True, "explanation": "Establishes clean recovery baseline."},
            {"id": "TL-07-02", "timestamp": "2026-12-05T02:14:33+03:00", "label": "Shared non-MFA vpn_vendor_maint logs in from 198.51.100.203", "sourceEvidenceId": "EV-07-01", "isKeyEvent": True, "explanation": "Initial entry vector."},
            {"id": "TL-07-03", "timestamp": "2026-12-05T03:05:19+03:00", "label": "Lateral SMB/RDP scan targets MFG-FILE-01 and MFG-APP-03", "sourceEvidenceId": "EV-07-02", "isKeyEvent": True, "explanation": "Internal reconnaissance across corporate subnet."},
            {"id": "TL-07-04", "timestamp": "2026-12-05T04:22:07+03:00", "label": "Over-privileged svc_print_admin accesses MFG-FILE-01", "sourceEvidenceId": "EV-07-01", "isKeyEvent": True, "explanation": "Privilege escalation step."},
            {"id": "TL-07-05", "timestamp": "2026-12-05T05:50:11+03:00", "label": "Mass .locked_sim file rename hits 4,820 files on MFG-FILE-01", "sourceEvidenceId": "EV-07-03", "isKeyEvent": True, "explanation": "Simulated ransomware impact phase."},
            {"id": "TL-07-06", "timestamp": "2026-12-05T06:02:45+03:00", "label": "Online backup snapshots on BKP-NAS-01 deleted by svc_print_admin", "sourceEvidenceId": "EV-07-04", "isKeyEvent": True, "explanation": "Attempted recovery inhibition against online NAS."},
        ],
        "boardConfig": {
            "availableNodes": [
                {"id": "N-07-VPN", "label": "vpn_vendor_maint (198.51.100.203)", "type": "event", "evidenceId": "EV-07-01", "x": 100, "y": 100},
                {"id": "N-07-SVC", "label": "svc_print_admin (Over-Privileged)", "type": "suspect", "evidenceId": "EV-07-01", "x": 360, "y": 100},
                {"id": "N-07-FILE01", "label": "MFG-FILE-01 (.locked_sim Impact)", "type": "device", "evidenceId": "EV-07-03", "x": 640, "y": 100},
                {"id": "N-07-APP03", "label": "MFG-APP-03 (Untriaged Lateral Target)", "type": "device", "evidenceId": "EV-07-02", "x": 360, "y": 280},
                {"id": "N-07-NAS", "label": "BKP-NAS-01 (Online — Wiped)", "type": "evidence", "evidenceId": "EV-07-04", "x": 640, "y": 280},
                {"id": "N-07-OFF", "label": "BKP-OFFLINE-02 (Clean Air-Gapped)", "type": "evidence", "evidenceId": "EV-07-04", "x": 100, "y": 280},
            ],
            "starterNodeIds": ["N-07-VPN", "N-07-FILE01", "N-07-OFF"],
            "expectedLinks": [
                {"from": "N-07-VPN", "to": "N-07-SVC", "description": "Lateral pivot led to abuse of over-privileged svc_print_admin"},
                {"from": "N-07-VPN", "to": "N-07-APP03", "description": "Scanned MFG-APP-03 on SMB/RDP (requires triage)"},
                {"from": "N-07-SVC", "to": "N-07-FILE01", "description": "Triggered mass .locked_sim rename across 4,820 files"},
                {"from": "N-07-SVC", "to": "N-07-NAS", "description": "Deleted online SMB-mounted backup snapshots"},
            ],
        },
        "hints": [
            {"level": 1, "title": "Trace Entry to Impact", "text": "Follow timestamps from 02:14 (vpn_vendor_maint) -> 03:05 (SMB scan) -> 04:22 (svc_print_admin) -> 05:50 (MFG-FILE-01) -> 06:02 (BKP-NAS-01)."},
            {"level": 2, "title": "Compare Both Backups", "text": "EV-07-04 explains why BKP-NAS-01 cannot be used and why BKP-OFFLINE-02 is clean."},
            {"level": 3, "title": "Check Secondary Host Scope", "text": "In EV-07-02, notice a second server contacted during lateral scanning that hasn't been triaged yet!"},
        ],
        "submissionQuestions": {
            "whatHappened": {
                "prompt": "How did the simulated ransomware incident unfold?",
                "options": [
                    {"id": "a", "text": "A cafeteria POS terminal infected the air-gapped industrial PLC network."},
                    {"id": "b", "text": "An external actor entered via shared non-MFA vendor VPN credentials (vpn_vendor_maint), scanned internal SMB hosts, escalated via over-privileged svc_print_admin, locked MFG-FILE-01 files, and wiped online BKP-NAS-01 snapshots while air-gapped BKP-OFFLINE-02 stayed intact."},
                    {"id": "c", "text": "The night shift technician accidentally deleted BKP-OFFLINE-02."},
                    {"id": "d", "text": "No lateral movement or backup tampering occurred."},
                ],
                "correctOptionId": "b",
            },
            "plausibleExplanation": {
                "prompt": "Why must investigators STOP the shift technician from immediately wiping MFG-FILE-01?",
                "options": [
                    {"id": "a", "text": "Because wiping would prevent paying the ransom."},
                    {"id": "b", "text": "Immediate formatting destroys volatile memory and disk forensic evidence needed to confirm escalation vectors, check for pre-encryption data exfiltration, and verify eradication on MFG-APP-03 before clean recovery from BKP-OFFLINE-02."},
                    {"id": "c", "text": "Because MFG-FILE-01 can simply be restored from BKP-NAS-01."},
                    {"id": "d", "text": "Because VPN logs are stored exclusively on MFG-FILE-01."},
                ],
                "correctOptionId": "b",
            },
            "evidenceSufficiency": {
                "prompt": "Is the available evidence sufficient to declare the entire corporate network clean and ready for immediate full restoration?",
                "options": [
                    {"id": "full", "text": "Yes — isolating MFG-FILE-01 guarantees zero remaining attacker persistence."},
                    {"id": "partial", "text": "Partially — the entry vector, impact, and clean offline backup are identified, but MFG-APP-03 triage and pre-encryption data exfiltration checks remain incomplete."},
                    {"id": "none", "text": "No — we have no idea how the intrusion began."},
                ],
                "correctOptionId": "partial",
            },
            "uncertainties": {
                "prompt": "Select all remaining uncertainties that must be investigated before full recovery:",
                "options": [
                    {"id": "u1", "text": "Whether the actor established persistence or staged tools on secondary target MFG-APP-03."},
                    {"id": "u2", "text": "Whether confidential manufacturing data was exfiltrated externally before the 05:50 rename phase."},
                    {"id": "u3", "text": "Whether BKP-OFFLINE-02 completed before the 02:14 intrusion."},
                ],
                "correctOptionIds": ["u1", "u2"],
            },
            "defensiveActions": {
                "prompt": "Select the proper defensive containment and recovery sequence:",
                "options": [
                    {"id": "d1", "text": "Isolate MFG-FILE-01 and MFG-APP-03 at the network level while preserving memory/disk forensic images."},
                    {"id": "d2", "text": "Disable vpn_vendor_maint, rotate svc_print_admin and domain admin credentials, and enforce MFA + least privilege."},
                    {"id": "d3", "text": "Verify integrity of clean air-gapped BKP-OFFLINE-02 and restore only onto freshly rebuilt, verified infrastructure."},
                    {"id": "d4", "text": "Format MFG-FILE-01 immediately without preserving evidence or checking MFG-APP-03."},
                ],
                "correctOptionIds": ["d1", "d2", "d3"],
            },
        },
        "scoring": {
            "maxScore": 100,
            "rubric": {
                "evidenceIdentification": 25,
                "timelineReconstruction": 25,
                "evidenceCorrelation": 20,
                "investigationConclusions": 20,
                "defensiveRecommendations": 10,
            },
            "keyEvidenceIds": ["EV-07-01", "EV-07-02", "EV-07-03", "EV-07-04", "EV-07-05"],
            "distractorEvidenceIds": ["EV-07-06"],
            "expectedTimelineOrder": ["TL-07-01", "TL-07-02", "TL-07-03", "TL-07-04", "TL-07-05", "TL-07-06"],
            "expectedBoardPairs": [
                ["N-07-VPN", "N-07-SVC"],
                ["N-07-VPN", "N-07-APP03"],
                ["N-07-SVC", "N-07-FILE01"],
                ["N-07-SVC", "N-07-NAS"],
            ],
        },
        "solution": {
            "headline": "Non-MFA Vendor VPN Intrusion Escalated via Service Account — Preserve Evidence & Recover via Air-Gapped Backup",
            "walkthrough": [
                "Air-gapped backup BKP-OFFLINE-02 finished cleanly at 01:00 UTC+03:00 — 74 minutes before initial entry.",
                "At 02:14, an external actor authenticated via shared non-MFA vpn_vendor_maint from 198.51.100.203, scanned SMB/RDP targets (MFG-FILE-01 and MFG-APP-03) at 03:05, escalated to over-privileged svc_print_admin at 04:22, locked 4,820 files on MFG-FILE-01 at 05:50, and wiped online NAS snapshots (BKP-NAS-01) at 06:02.",
                "Proper defensive IR isolates affected systems WITHOUT wiping forensic artifacts, resets compromised credentials, triages MFG-APP-03 for persistence, and rebuilds cleanly from verified air-gapped BKP-OFFLINE-02.",
            ],
            "alternativeExplanationsConsidered": [
                "OT/PLC compromise — ruled out because the industrial OT control network is air-gapped and unaffected.",
                "Online NAS recovery — impossible because BKP-NAS-01 snapshots were wiped at 06:02.",
            ],
            "evidenceLimitations": [
                "MFG-APP-03 has not yet been forensically inspected for persistence.",
                "NetFlow/proxy egress volume must be checked to determine whether pre-encryption data exfiltration occurred.",
            ],
            "learningRecommendations": [
                "Always isolate and preserve volatile/disk evidence before rebuilding compromised hosts.",
                "Immutable air-gapped backups and least-privilege service accounts dramatically limit ransomware impact.",
            ],
        },
    }


def build_case_08(evidence_dir: Path) -> dict[str, Any]:
    """Case 08: Digital Footprints (Advanced Capstone)."""
    case_id = "case-08"

    master_formula = (
        "GULF BIOTECH INNOVATIONS (FICTIONAL RESEARCH ARTIFACT)\n"
        "Document: Trial B4 Formulation Notes — Master Reference\n"
        "Buffer Ratio: 14.2 mM Citrate-Saline (Stabilizer Code: GBT-04)\n"
        "Storage Temp: 2-8 C | Classification: Highly Confidential\n"
    )
    altered_staging = (
        "GULF BIOTECH INNOVATIONS (FICTIONAL RESEARCH ARTIFACT)\n"
        "Document: Trial B4 Formulation Notes — Staging Copy\n"
        "Buffer Ratio: 18.9 mM Citrate-Saline (Stabilizer Code: GBT-04)\n"
        "Storage Temp: 2-8 C | Classification: Highly Confidential\n"
    )
    calibration_script = (
        "GULF BIOTECH LAB CALIBRATION PROFILE (BENIGN STANDARD FILE)\n"
        "Spectrometer Baseline: 450nm | Intern Check: Passed\n"
    )

    master_file = write_sample_file(evidence_dir, case_id, "Trial_B4_Formulation_Master.txt", master_formula)
    staging_file = write_sample_file(evidence_dir, case_id, "Trial_B4_Formulation_Staging.txt", altered_staging)
    calib_file = write_sample_file(evidence_dir, case_id, "Lab_Calibration_Profile.txt", calibration_script)

    phish_eml = (
        "Return-Path: <orders@biochem-supply-portal.example>\n"
        "Received: from relay7.biochem-supply-portal.example (203.0.113.195)\n"
        "    by mx.gulf-biotech.example with ESMTPS; Tue, 08 Dec 2026 10:12:04 +0000\n"
        "Authentication-Results: mx.gulf-biotech.example;\n"
        "    spf=fail smtp.mailfrom=biochem-supply-portal.example;\n"
        "    dkim=fail (body hash did not verify);\n"
        "    dmarc=fail (p=none) header.from=biochem-supply.example\n"
        "From: \"BioChem Supplier Billing\" <invoices@biochem-supply.example>\n"
        "To: Fatima Al-Harbi <f.alharbi@gulf-biotech.example>\n"
        "Reply-To: verify@biochem-supply-portal.example\n"
        "Date: Tue, 08 Dec 2026 10:12:00 +0000\n"
        "Subject: Overdue Reagent Shipment #BC-8812 — Confirm Portal Login\n"
        "Message-ID: <bc8812.1012@relay7.biochem-supply-portal.example>\n\n"
        "Dear Procurement,\n"
        "Please verify your Gulf BioTech SSO credentials to release cold-chain reagent shipment #BC-8812:\n"
        "https://sso.biochem-supply-portal.example/confirm\n"
    )
    phish_file = write_sample_file(evidence_dir, case_id, "Supplier_Phish_Email.eml.txt", phish_eml)

    logs = [
        {
            "id": "LOG-08-01",
            "timestamp": "2026-12-08T10:12:04+00:00",
            "user": "f.alharbi",
            "device": "MX-GBT-01",
            "eventType": "Email Delivery",
            "outcome": "Warning",
            "details": "Delivered spoofed supplier email from 203.0.113.195 (SPF=fail, DKIM=fail, DMARC=fail).",
            "sourceEvidenceId": "EV-08-01",
        },
        {
            "id": "LOG-08-02",
            "timestamp": "2026-12-08T10:19:30+00:00",
            "user": "f.alharbi",
            "device": "PROC-WS-02",
            "eventType": "Web Proxy POST",
            "outcome": "Success",
            "details": "Submitted credentials to https://sso.biochem-supply-portal.example/confirm (203.0.113.195).",
            "sourceEvidenceId": "EV-08-02",
        },
        {
            "id": "LOG-08-03",
            "timestamp": "2026-12-08T11:05:14+00:00",
            "user": "f.alharbi",
            "device": "VPN-GBT-01",
            "eventType": "VPN Logon",
            "outcome": "Success",
            "details": "External IP 203.0.113.199 authenticated as f.alharbi via legacy web-VPN endpoint.",
            "sourceEvidenceId": "EV-08-02",
        },
        {
            "id": "LOG-08-04",
            "timestamp": "2026-12-08T11:14:22+00:00",
            "user": "f.alharbi",
            "device": "BIO-FS-01",
            "eventType": "File Read",
            "outcome": "Success",
            "details": "Accessed \\\\BIO-FS-01\\Trials\\Trial_B4_Formulation_Master.txt (stale read permission from 2025 project).",
            "sourceEvidenceId": "EV-08-03",
        },
        {
            "id": "LOG-08-05",
            "timestamp": "2026-12-08T11:18:05+00:00",
            "user": "f.alharbi",
            "device": "FW-EGRESS-01",
            "eventType": "Outbound HTTPS Upload",
            "outcome": "Warning",
            "details": "4.2 MB encrypted POST transfer from VPN session 10.88.5.19 to 203.0.113.199.",
            "sourceEvidenceId": "EV-08-04",
        },
        {
            "id": "LOG-08-06",
            "timestamp": "2026-12-08T11:21:40+00:00",
            "user": "f.alharbi",
            "device": "BIO-FS-01",
            "eventType": "File Modify",
            "outcome": "Success",
            "details": "Modified \\\\BIO-FS-01\\Staging\\Trial_B4_Formulation_Staging.txt (buffer ratio changed from 14.2 to 18.9 mM).",
            "sourceEvidenceId": "EV-08-05",
        },
        {
            "id": "LOG-08-07",
            "timestamp": "2026-12-08T14:02:11+00:00",
            "user": "s.malik",
            "device": "LAB-WS-04",
            "eventType": "File Copy",
            "outcome": "Success",
            "details": "Copied approved Lab_Calibration_Profile.txt to spectrometer utility folder (verified benign calibration task).",
            "sourceEvidenceId": "EV-08-07",
        },
    ]

    return {
        "id": case_id,
        "number": "08",
        "title": "Digital Footprints",
        "subtitle": "Multi-Source Correlation, Contradictory Witnesses & Evidence Synthesis",
        "isTutorial": False,
        "difficulty": "Advanced",
        "estimatedMinutes": 30,
        "organization": {
            "name": "Gulf BioTech Innovations",
            "domain": "gulf-biotech.example",
            "sector": "Biotechnology Research (Fictional)",
            "fictionalNotice": "Capstone fictional scenario combining all forensic disciplines taught in CyberDetective.",
        },
        "timezone": "UTC",
        "timezoneOffset": "+00:00",
        "incidentDate": "2026-12-08",
        "summary": "A complex multi-stage compromise of clinical trial formulation notes involving spear-phishing, stale permissions, file tampering, an incomplete USB custody record, and contradictory witness statements.",
        "briefing": (
            "Gulf BioTech Innovations suspects unauthorized access to Trial B4 clinical formulation data. Lab Manager "
            "Dr. Omar confidently accuses Lab Intern Sami Malik (s.malik), claiming he saw Sami copying files on LAB-WS-04 "
            "at 14:00 UTC and insisting no phishing email was involved. Your capstone mission is to synthesize ALL forensic "
            "tools — Email Header Inspector, Log Analyzer, Metadata Inspector, File Integrity Lab (SHA-256), and Chain-of-Custody "
            "Viewer — to reconcile contradictory witness statements, reconstruct the true multi-stage intrusion, evaluate a "
            "defective USB custody record, and write an evidence-based forensic report."
        ),
        "learningTopics": [
            "Comprehensive Multi-Source Correlation",
            "Contradictory Witness Evaluation",
            "Phishing + Stale ACL + Integrity Synthesis",
            "Evidence-Based Reporting Under Uncertainty",
        ],
        "objectives": [
            {"id": "obj-08-1", "text": "Test Dr. Omar's accusation against Sami Malik using LAB-WS-04 logs, badge records, and Lab_Calibration_Profile.txt.", "relatedEvidenceIds": ["EV-08-06", "EV-08-07"]},
            {"id": "obj-08-2", "text": "Trace the actual attack chain: spoofed supplier email -> f.alharbi phishing POST -> external VPN login -> stale read permission -> 4.2 MB upload.", "relatedEvidenceIds": ["EV-08-01", "EV-08-02", "EV-08-03", "EV-08-04"]},
            {"id": "obj-08-3", "text": "Verify via SHA-256 in the File Integrity Lab that Trial_B4_Formulation_Staging.txt was altered relative to the Master copy.", "relatedEvidenceIds": ["EV-08-05"]},
            {"id": "obj-08-4", "text": "Identify the missing acquisition hash on secondary exhibit EX-08-USB in the Chain-of-Custody Viewer.", "relatedEvidenceIds": ["EV-08-08"]},
        ],
        "suspects": [
            {
                "id": "SUS-08-EXT",
                "name": "External Threat Actor (203.0.113.195 / .199)",
                "role": "Simulated Spear-Phishing & Intrusion Actor",
                "account": "Spoofed biochem-supply.example; abused f.alharbi",
                "device": "External IPs 203.0.113.195 & 203.0.113.199",
                "department": "External",
                "background": "Harvested Procurement Specialist Fatima Al-Harbi's credentials via spoofed supplier email.",
                "alibiOrContext": "Authenticated via legacy web-VPN at 11:05 UTC, exfiltrated 4.2 MB, and altered the staging file at 11:21 UTC.",
            },
            {
                "id": "SUS-08-FATIMA",
                "name": "Fatima Al-Harbi",
                "role": "Procurement Specialist",
                "account": "f.alharbi",
                "device": "PROC-WS-02",
                "department": "Procurement",
                "background": "Targeted by urgent cold-chain reagent spear-phishing email; unknowingly retained 2025 Trials read access.",
                "alibiOrContext": "Was in an on-site supplier meeting from 10:50 to 11:45 UTC (confirmed by conference log).",
            },
            {
                "id": "SUS-08-SAMI",
                "name": "Sami Malik",
                "role": "Biochemistry Lab Intern",
                "account": "s.malik",
                "device": "LAB-WS-04",
                "department": "Research Lab",
                "background": "Accused by Lab Manager Dr. Omar after being seen copying a file at 14:02 UTC.",
                "alibiOrContext": "Logs and Supervisor Nurse/Tech statement confirm he only copied the standard Lab_Calibration_Profile.txt.",
            },
        ],
        "evidence": [
            {
                "id": "EV-08-01",
                "name": "Spear-Phishing Supplier Email & Headers (f.alharbi)",
                "type": "email_header",
                "categoryLabel": "Email & Headers",
                "acquiredAt": "2026-12-08T15:10:00+00:00",
                "source": "MX-GBT-01 Quarantine Export",
                "description": "Spoofed BioChem Supplier Billing email failing SPF, DKIM, and DMARC.",
                "integrityStatus": "Verified",
                "content": phish_eml,
                "sampleFile": phish_file,
                "relevance": "key",
                "relevanceNote": "Proves initial social-engineering delivery at 10:12:04 UTC despite Dr. Omar claiming no email was involved.",
            },
            {
                "id": "EV-08-02",
                "name": "Web Proxy & Legacy VPN Authentication Logs",
                "type": "authentication_log",
                "categoryLabel": "Authentication Log",
                "acquiredAt": "2026-12-08T15:15:00+00:00",
                "source": "SWG-01 & VPN-GBT-01",
                "description": "Credential POST at 10:19:30 followed by external VPN login from 203.0.113.199 at 11:05:14 UTC.",
                "integrityStatus": "Verified",
                "content": (
                    "2026-12-08T10:19:30+00:00 | PROXY POST | f.alharbi | PROC-WS-02 -> https://sso.biochem-supply-portal.example/confirm\n"
                    "2026-12-08T11:05:14+00:00 | VPN LOGIN  | f.alharbi | External IP: 203.0.113.199 | Legacy Web-VPN (No MFA) | Tunnel: 10.88.5.19\n"
                    "Context: Fatima Al-Harbi was physically in Meeting Room C from 10:50 to 11:45 UTC."
                ),
                "relevance": "key",
                "relevanceNote": "Links phishing submission directly to external account takeover while Fatima was in a meeting.",
            },
            {
                "id": "EV-08-03",
                "name": "Trial Share File Access & Permission Audit (BIO-FS-01)",
                "type": "access_permission",
                "categoryLabel": "Access & Permissions",
                "acquiredAt": "2026-12-08T15:20:00+00:00",
                "source": "BIO-FS-01 ACL & File Audit",
                "description": "Stale 2025 project permission allowed f.alharbi to read Trial_B4_Formulation_Master.txt and edit Staging.",
                "integrityStatus": "Verified",
                "content": (
                    "2026-12-08T11:14:22+00:00 | READ | User: f.alharbi | Tunnel IP: 10.88.5.19 | File: \\\\BIO-FS-01\\Trials\\Trial_B4_Formulation_Master.txt\n"
                    "ACL Note: f.alharbi transferred from Clinical Operations to Procurement in Jan 2026, but legacy Trials/Staging permissions were never removed."
                ),
                "relevance": "key",
                "relevanceNote": "Explains how a compromised Procurement account reached confidential clinical trial files.",
            },
            {
                "id": "EV-08-04",
                "name": "Perimeter Firewall Egress Summary (FW-EGRESS-01)",
                "type": "network_summary",
                "categoryLabel": "Network Summary",
                "acquiredAt": "2026-12-08T15:25:00+00:00",
                "source": "FW-EGRESS-01 Flow Collector",
                "description": "4.2 MB encrypted outbound HTTPS upload from VPN session 10.88.5.19 to 203.0.113.199.",
                "integrityStatus": "Verified",
                "content": (
                    "2026-12-08T11:18:05+00:00 | HTTPS POST | Src: 10.88.5.19 (f.alharbi VPN) -> Dst: 203.0.113.199 | Bytes Out: 4,404,019 (~4.2 MB)\n"
                    "Limitation: Payload was TLS-encrypted without SSL inspection, so exact files inside the 4.2 MB archive cannot be inspected directly from flow logs."
                ),
                "relevance": "key",
                "relevanceNote": "Strong circumstantial indicator of data exfiltration right after reading Trial B4, while teaching the limitation of encrypted flow logs.",
            },
            {
                "id": "EV-08-05",
                "name": "Trial B4 Master vs. Staging Integrity & Metadata Pair",
                "type": "file_metadata",
                "categoryLabel": "File Integrity & Metadata",
                "acquiredAt": "2026-12-08T15:30:00+00:00",
                "source": "BIO-FS-01 File Snapshot",
                "description": "Master reference file and altered staging copy modified at 11:21:40 UTC under f.alharbi.",
                "integrityStatus": "Hash Mismatch — Inspect in Integrity Lab",
                "content": (
                    f"Master SHA-256:  {master_file['sha256']}\n"
                    f"Staging SHA-256: {staging_file['sha256']}\n"
                    "Modification Time on Staging: 2026-12-08T11:21:40+00:00 (Buffer ratio altered from 14.2 mM to 18.9 mM). Verify both hashes in the File Integrity Lab."
                ),
                "sampleFile": staging_file,
                "relevance": "key",
                "relevanceNote": "Proves integrity tampering on the staging formulation copy at 11:21:40 UTC (sabotage or anti-forensics; exact intent uncertain).",
            },
            {
                "id": "EV-08-06",
                "name": "Contradictory Witness Statements (Dr. Omar vs. Lab Tech Maya)",
                "type": "witness_statement",
                "categoryLabel": "Witness Statements",
                "acquiredAt": "2026-12-08T16:00:00+00:00",
                "source": "Corporate Investigation Interviews",
                "description": "Conflicting human accounts regarding Intern Sami Malik and the cause of the incident.",
                "integrityStatus": "Documented (Contradictory — Verify via Logs)",
                "content": (
                    "[Dr. Omar, Lab Manager]: 'I walked past LAB-WS-04 around 14:00 UTC and saw intern Sami Malik copying trial files! Nobody in our company fell for any email scam — this is clearly an intern leak.'\n\n"
                    "[Maya Al-Naimi, Senior Lab Tech]: 'I asked Sami to copy the standard Lab_Calibration_Profile.txt onto LAB-WS-04 at 14:00 for spectrometer setup. Sami does not even have read permission for the Trials folder!'\n\n"
                    "[Fatima Al-Harbi]: 'I did receive an urgent supplier email about reagent #BC-8812 at 10:15 and logged in on the link before heading into my 10:50 meeting.'"
                ),
                "relevance": "key",
                "relevanceNote": "Demonstrates why technical logs override mistaken eyewitness assumptions.",
            },
            {
                "id": "EV-08-07",
                "name": "LAB-WS-04 Intern Calibration Copy & ACL Check (s.malik)",
                "type": "file_access_record",
                "categoryLabel": "File Access Record",
                "acquiredAt": "2026-12-08T15:35:00+00:00",
                "source": "LAB-WS-04 Audit Export",
                "description": "Proves Sami Malik only copied benign Lab_Calibration_Profile.txt and had zero Trials access.",
                "integrityStatus": "Verified",
                "content": (
                    f"2026-12-08T14:02:11+00:00 | COPY | User: s.malik | File: Lab_Calibration_Profile.txt | SHA-256: {calib_file['sha256']}\n"
                    "ACL Verification: s.malik -> \\\\BIO-FS-01\\Trials\\ = ACCESS DENIED (0 access attempts recorded)."
                ),
                "sampleFile": calib_file,
                "relevance": "supporting",
                "relevanceNote": "Definitively clears Sami Malik and refutes Dr. Omar's mistaken accusation.",
            },
            {
                "id": "EV-08-08",
                "name": "Secondary USB Exhibit Chain-of-Custody (EX-08-USB — Defective)",
                "type": "chain_of_custody",
                "categoryLabel": "Chain of Custody",
                "acquiredAt": "2026-12-08T16:20:00+00:00",
                "source": "Lab Security Intake",
                "description": "Custody log for an unlabeled USB found in the breakroom; lacks acquisition hash and write-blocker use.",
                "integrityStatus": "Defective Custody (Inconclusive Exhibit)",
                "content": (
                    "Dr. Omar handed over an unlabeled USB drive found in the breakroom after opening it on his personal laptop without a write-blocker or hash calculation.\n"
                    "Forensic Impact: Exhibit EX-08-USB is contaminated and inadmissible; exclude it from primary conclusions."
                ),
                "relevance": "supporting",
                "relevanceNote": "Tests whether investigators properly exclude contaminated evidence with broken custody.",
            },
        ],
        "forensicToolsData": {
            "logs": logs,
            "metadataRecords": [
                {
                    "id": "META-08-01",
                    "sourceEvidenceId": "EV-08-05",
                    "filename": master_file["filename"],
                    "originalMetadata": {
                        "fileType": "Plain Text Formulation Note (.txt)",
                        "fileSizeBytes": master_file["sizeBytes"],
                        "createdAt": "2026-11-30T09:00:00+00:00",
                        "modifiedAt": "2026-12-04T16:15:00+00:00",
                        "sourceLocation": "\\\\BIO-FS-01\\Trials\\Trial_B4_Formulation_Master.txt",
                        "author": "Dr. Omar (o.rashid)",
                        "lastModifiedBy": "Dr. Omar (o.rashid)",
                    },
                    "caseAnnotations": {
                        "collectionMethod": "Read-only hash snapshot from BIO-FS-01",
                        "analystObservation": "Master file remains unmodified; only read at 11:14:22 UTC.",
                        "isFictionalAnnotation": True,
                    },
                },
                {
                    "id": "META-08-02",
                    "sourceEvidenceId": "EV-08-05",
                    "filename": staging_file["filename"],
                    "originalMetadata": {
                        "fileType": "Plain Text Formulation Note (.txt)",
                        "fileSizeBytes": staging_file["sizeBytes"],
                        "createdAt": "2026-12-04T16:20:00+00:00",
                        "modifiedAt": "2026-12-08T11:21:40+00:00",
                        "sourceLocation": "\\\\BIO-FS-01\\Staging\\Trial_B4_Formulation_Staging.txt",
                        "author": "Dr. Omar (o.rashid)",
                        "lastModifiedBy": "Fatima Al-Harbi (f.alharbi — compromised VPN session)",
                    },
                    "caseAnnotations": {
                        "collectionMethod": "Forensic capture from BIO-FS-01 Staging share",
                        "analystObservation": "Buffer ratio changed from 14.2 mM to 18.9 mM during the external VPN session.",
                        "isFictionalAnnotation": True,
                    },
                },
            ],
            "emails": [
                {
                    "id": "EML-08-01",
                    "sourceEvidenceId": "EV-08-01",
                    "subject": "Overdue Reagent Shipment #BC-8812 — Confirm Portal Login",
                    "headers": {
                        "From": "\"BioChem Supplier Billing\" <invoices@biochem-supply.example>",
                        "To": "Fatima Al-Harbi <f.alharbi@gulf-biotech.example>",
                        "Reply-To": "verify@biochem-supply-portal.example",
                        "Return-Path": "<orders@biochem-supply-portal.example>",
                        "Date": "Tue, 08 Dec 2026 10:12:00 +0000",
                        "Message-ID": "<bc8812.1012@relay7.biochem-supply-portal.example>",
                        "Received": ["from relay7.biochem-supply-portal.example (203.0.113.195) by mx.gulf-biotech.example; Tue, 08 Dec 2026 10:12:04 +0000"],
                        "SPF": "fail (203.0.113.195 unauthorized)",
                        "DKIM": "fail (body hash did not verify)",
                        "DMARC": "fail (p=none allowed delivery)",
                    },
                    "body": "Dear Procurement, Please verify your Gulf BioTech SSO credentials to release cold-chain reagent shipment #BC-8812: https://sso.biochem-supply-portal.example/confirm",
                }
            ],
            "sampleFiles": [
                {
                    "id": "FILE-08-01",
                    "label": "Master Reference: Trial_B4_Formulation_Master.txt",
                    "filename": master_file["filename"],
                    "path": master_file["path"],
                    "sourceEvidenceId": "EV-08-05",
                    "expectedSha256": master_file["sha256"],
                    "sizeBytes": master_file["sizeBytes"],
                    "description": "Unmodified master formulation file on BIO-FS-01.",
                },
                {
                    "id": "FILE-08-02",
                    "label": "Altered Staging Copy: Trial_B4_Formulation_Staging.txt",
                    "filename": staging_file["filename"],
                    "path": staging_file["path"],
                    "sourceEvidenceId": "EV-08-05",
                    "expectedSha256": staging_file["sha256"],
                    "sizeBytes": staging_file["sizeBytes"],
                    "description": "Staging formulation file modified at 11:21:40 UTC.",
                },
                {
                    "id": "FILE-08-03",
                    "label": "Intern's Benign File: Lab_Calibration_Profile.txt",
                    "filename": calib_file["filename"],
                    "path": calib_file["path"],
                    "sourceEvidenceId": "EV-08-07",
                    "expectedSha256": calib_file["sha256"],
                    "sizeBytes": calib_file["sizeBytes"],
                    "description": "Routine spectrometer calibration profile copied by Sami Malik at 14:02 UTC.",
                },
            ],
            "chainOfCustody": [
                {
                    "exhibitId": "EX-08-A",
                    "evidenceId": "EV-08-05",
                    "itemDescription": "BIO-FS-01 Master & Staging Snapshots + MX/VPN/Firewall Logs",
                    "hasCustodyGap": False,
                    "gapExplanation": "Properly acquired with read-only exports and SHA-256 verification.",
                    "entries": [
                        {
                            "timestamp": "2026-12-08T15:30:00+00:00",
                            "action": "Forensic Export & Hash",
                            "fromCustodian": "BIO-FS-01 / SIEM",
                            "toCustodian": "Senior Investigator A. Al-Kuwari",
                            "location": "Gulf BioTech Forensics Lab",
                            "sealOrHash": master_file["sha256"][:16] + "...",
                            "notes": "Verified SHA-256 recorded for both Master and Staging files.",
                        }
                    ],
                },
                {
                    "exhibitId": "EX-08-USB",
                    "evidenceId": "EV-08-08",
                    "itemDescription": "Unlabeled Breakroom USB Drive Handed In by Dr. Omar",
                    "hasCustodyGap": True,
                    "gapExplanation": (
                        "CONTAMINATED EXHIBIT: Dr. Omar plugged the unlabeled USB directly into his personal laptop "
                        "without a hardware write-blocker or acquisition hash before handing it to Security. File access "
                        "timestamps were altered upon mounting, rendering EX-08-USB forensically unreliable and inconclusive."
                    ),
                    "entries": [
                        {
                            "timestamp": "2026-12-08T14:40:00+00:00",
                            "action": "Found & Mounted Without Write-Blocker",
                            "fromCustodian": "Breakroom Table",
                            "toCustodian": "Dr. Omar (Personal Laptop)",
                            "location": "Lab Wing",
                            "sealOrHash": "NONE — Metadata Contaminated",
                            "notes": "Opened directly without forensic imaging or hash logging.",
                        },
                        {
                            "timestamp": "2026-12-08T16:20:00+00:00",
                            "action": "Turned In to Security",
                            "fromCustodian": "Dr. Omar",
                            "toCustodian": "Security Intake",
                            "location": "Lab Security Desk",
                            "sealOrHash": "Excluded From Primary Attribution",
                            "notes": "Logged as contaminated secondary item.",
                        },
                    ],
                },
            ],
        },
        "timelineCandidates": [
            {"id": "TL-08-01", "timestamp": "2026-12-08T10:12:04+00:00", "label": "Spoofed BioChem supplier phishing email delivered to f.alharbi", "sourceEvidenceId": "EV-08-01", "isKeyEvent": True, "explanation": "Initial phishing delivery (SPF/DKIM/DMARC fail)."},
            {"id": "TL-08-02", "timestamp": "2026-12-08T10:19:30+00:00", "label": "Fatima Al-Harbi submits SSO credentials to lookalike supplier portal", "sourceEvidenceId": "EV-08-02", "isKeyEvent": True, "explanation": "Credential compromise."},
            {"id": "TL-08-03", "timestamp": "2026-12-08T11:05:14+00:00", "label": "External IP 203.0.113.199 logs into legacy web-VPN as f.alharbi", "sourceEvidenceId": "EV-08-02", "isKeyEvent": True, "explanation": "Unauthorized remote access while Fatima is in a meeting."},
            {"id": "TL-08-04", "timestamp": "2026-12-08T11:14:22+00:00", "label": "Compromised session reads Trial_B4_Formulation_Master.txt via stale ACL", "sourceEvidenceId": "EV-08-03", "isKeyEvent": True, "explanation": "Access to restricted clinical trial data."},
            {"id": "TL-08-05", "timestamp": "2026-12-08T11:18:05+00:00", "label": "4.2 MB encrypted HTTPS POST sent from VPN tunnel to 203.0.113.199", "sourceEvidenceId": "EV-08-04", "isKeyEvent": True, "explanation": "Likely data exfiltration event."},
            {"id": "TL-08-06", "timestamp": "2026-12-08T11:21:40+00:00", "label": "Trial_B4_Formulation_Staging.txt altered (buffer ratio 14.2 -> 18.9 mM)", "sourceEvidenceId": "EV-08-05", "isKeyEvent": True, "explanation": "Integrity tampering on staging formulation file."},
            {"id": "TL-08-07", "timestamp": "2026-12-08T14:02:11+00:00", "label": "Intern Sami Malik copies benign Lab_Calibration_Profile.txt", "sourceEvidenceId": "EV-08-07", "isKeyEvent": False, "explanation": "Authorized routine lab task misinterpreted by Dr. Omar."},
        ],
        "boardConfig": {
            "availableNodes": [
                {"id": "N-08-PHISH", "label": "Spoofed Supplier Email (203.0.113.195)", "type": "email", "evidenceId": "EV-08-01", "x": 90, "y": 90},
                {"id": "N-08-FATIMA", "label": "f.alharbi (Stale 2025 Trials ACL)", "type": "suspect", "evidenceId": "EV-08-03", "x": 350, "y": 90},
                {"id": "N-08-IP199", "label": "External IP 203.0.113.199 (Web-VPN)", "type": "event", "evidenceId": "EV-08-02", "x": 630, "y": 90},
                {"id": "N-08-TRIAL", "label": "Trial B4 Master & Altered Staging", "type": "document", "evidenceId": "EV-08-05", "x": 630, "y": 270},
                {"id": "N-08-EXFIL", "label": "4.2 MB Encrypted Upload (11:18 UTC)", "type": "event", "evidenceId": "EV-08-04", "x": 350, "y": 270},
                {"id": "N-08-SAMI", "label": "Sami Malik (Cleared — Calibration Only)", "type": "suspect", "evidenceId": "EV-08-07", "x": 90, "y": 270},
            ],
            "starterNodeIds": ["N-08-PHISH", "N-08-TRIAL", "N-08-SAMI"],
            "expectedLinks": [
                {"from": "N-08-PHISH", "to": "N-08-FATIMA", "description": "Harvested f.alharbi SSO credentials via spoofed supplier link"},
                {"from": "N-08-FATIMA", "to": "N-08-IP199", "description": "Compromised credentials used from 203.0.113.199 on legacy web-VPN"},
                {"from": "N-08-IP199", "to": "N-08-TRIAL", "description": "Read Trial B4 Master via stale ACL and tampered with Staging copy"},
                {"from": "N-08-IP199", "to": "N-08-EXFIL", "description": "Sent 4.2 MB encrypted HTTPS POST to 203.0.113.199"},
            ],
        },
        "hints": [
            {"level": 1, "title": "Test Dr. Omar's Eyewitness Claim First", "text": "Compare Dr. Omar's statement (EV-08-06) with Maya's statement and LAB-WS-04 audit records (EV-08-07)."},
            {"level": 2, "title": "Follow Fatima's Credentials End-to-End", "text": "Inspect EV-08-01 in the Email Header Inspector, then follow EV-08-02 -> EV-08-03 -> EV-08-04 -> EV-08-05."},
            {"level": 3, "title": "Verify Both SHA-256 and Custody Defects", "text": "Hash Master vs Staging in the Integrity Lab, and inspect EX-08-USB in the Chain-of-Custody Viewer."},
        ],
        "submissionQuestions": {
            "whatHappened": {
                "prompt": "Which synthesis accurately reconciles all technical logs and witness statements?",
                "options": [
                    {"id": "a", "text": "Intern Sami Malik stole Trial B4 at 14:00 UTC as Dr. Omar witnessed."},
                    {"id": "b", "text": "An external actor spear-phished Procurement Specialist f.alharbi (SPF/DKIM/DMARC fail), logged into legacy web-VPN from 203.0.113.199 while Fatima was in a meeting, leveraged her stale 2025 Trials permission to read Trial B4 Master, uploaded 4.2 MB externally, and altered Trial_B4_Formulation_Staging.txt — while Sami Malik was performing a benign calibration task."},
                    {"id": "c", "text": "Fatima Al-Harbi deliberately sabotaged the staging formula during her 11:00 meeting."},
                    {"id": "d", "text": "The contaminated breakroom USB EX-08-USB proves Sami Malik exfiltrated the clinical trial."},
                ],
                "correctOptionId": "b",
            },
            "plausibleExplanation": {
                "prompt": "How should the final forensic report handle Dr. Omar's testimony and Exhibit EX-08-USB?",
                "options": [
                    {"id": "a", "text": "Trust Dr. Omar over the server logs because he is the Lab Manager."},
                    {"id": "b", "text": "Document objectively that technical logs and ACLs refute Dr. Omar's accusation against Sami Malik, and explicitly exclude contaminated Exhibit EX-08-USB due to lack of write-blocking and acquisition hashing."},
                    {"id": "c", "text": "Discard all email and firewall logs because EX-08-USB had a custody defect."},
                    {"id": "d", "text": "Accuse Dr. Omar of planting the breakroom USB drive."},
                ],
                "correctOptionId": "b",
            },
            "evidenceSufficiency": {
                "prompt": "What are the exact boundaries of what the verified evidence proves versus leaves uncertain?",
                "options": [
                    {"id": "full", "text": "It proves the exact identity of the external attacker and every file inside the encrypted 4.2 MB upload."},
                    {"id": "partial", "text": "It strongly proves the spear-phishing vector, unauthorized VPN session, Trial B4 Master read, Staging file alteration (SHA-256), and Sami's innocence — while exact contents of the TLS-encrypted 4.2 MB upload, attacker identity, and motive behind the staging edit remain uncertain."},
                    {"id": "none", "text": "Contradictory witnesses make it impossible to establish any facts."},
                ],
                "correctOptionId": "partial",
            },
            "uncertainties": {
                "prompt": "Select all legitimate uncertainties and evidence limitations:",
                "options": [
                    {"id": "u1", "text": "Because the 11:18 UTC 4.2 MB HTTPS upload was TLS-encrypted without SSL inspection, its exact file payload cannot be directly inspected from firewall flow logs."},
                    {"id": "u2", "text": "Whether the staging buffer alteration (14.2 -> 18.9 mM) was intentional research sabotage or an anti-forensic distraction cannot be conclusively proven."},
                    {"id": "u3", "text": "Exhibit EX-08-USB was mounted without a write-blocker or acquisition hash, making its forensic provenance inconclusive."},
                    {"id": "u4", "text": "Whether Sami Malik had read permissions on \\\\BIO-FS-01\\Trials\\."},
                ],
                "correctOptionIds": ["u1", "u2", "u3"],
            },
            "defensiveActions": {
                "prompt": "Select the highest-priority comprehensive defensive actions:",
                "options": [
                    {"id": "d1", "text": "Disable legacy non-MFA web-VPN, reset f.alharbi's credentials, and enforce DMARC p=quarantine/reject."},
                    {"id": "d2", "text": "Implement role-change access revocation (joiner-mover-leaver governance) to eliminate stale cross-department permissions."},
                    {"id": "d3", "text": "Restore Trial_B4_Formulation_Staging.txt from verified Master/backup hashes and train staff never to plug suspect USBs into personal laptops."},
                    {"id": "d4", "text": "Revoke Sami Malik's internship based on Dr. Omar's initial eyewitness claim."},
                ],
                "correctOptionIds": ["d1", "d2", "d3"],
            },
        },
        "scoring": {
            "maxScore": 100,
            "rubric": {
                "evidenceIdentification": 25,
                "timelineReconstruction": 25,
                "evidenceCorrelation": 20,
                "investigationConclusions": 20,
                "defensiveRecommendations": 10,
            },
            "keyEvidenceIds": ["EV-08-01", "EV-08-02", "EV-08-03", "EV-08-04", "EV-08-05", "EV-08-06"],
            "distractorEvidenceIds": [],
            "expectedTimelineOrder": ["TL-08-01", "TL-08-02", "TL-08-03", "TL-08-04", "TL-08-05", "TL-08-06"],
            "expectedBoardPairs": [
                ["N-08-PHISH", "N-08-FATIMA"],
                ["N-08-FATIMA", "N-08-IP199"],
                ["N-08-IP199", "N-08-TRIAL"],
                ["N-08-IP199", "N-08-EXFIL"],
            ],
        },
        "solution": {
            "headline": "Spear-Phishing Account Takeover Exploiting Stale Permissions, Encrypted Egress & Staging Sabotage",
            "walkthrough": [
                "Technical logs (EV-08-07) and Maya's testimony refute Dr. Omar's accusation: intern Sami Malik lacked Trials permissions and only copied benign Lab_Calibration_Profile.txt at 14:02 UTC.",
                "Email headers (EV-08-01) expose a spoofed BioChem supplier phishing email delivered to Fatima Al-Harbi at 10:12:04 UTC (SPF/DKIM/DMARC all failed under p=none).",
                "Proxy and VPN logs (EV-08-02) trace Fatima's 10:19:30 credential submission to an external legacy web-VPN login from 203.0.113.199 at 11:05:14 UTC while Fatima was physically in Meeting Room C.",
                "Because Fatima's 2025 Trials ACL was never revoked after transferring to Procurement (EV-08-03), the external actor read Trial_B4_Formulation_Master.txt at 11:14:22, uploaded 4.2 MB encrypted to 203.0.113.199 at 11:18:05 (EV-08-04), and altered Trial_B4_Formulation_Staging.txt at 11:21:40 (confirmed by SHA-256 mismatch in EV-08-05).",
                "Secondary USB exhibit EX-08-USB must be excluded because Dr. Omar mounted it without write-blocking or hashing (EV-08-08).",
            ],
            "alternativeExplanationsConsidered": [
                "Intern Sami Malik leaking files — disproved by ACLs, hash of Lab_Calibration_Profile.txt, and Maya's statement.",
                "Fatima Al-Harbi acting maliciously — contradicted by phishing email, proxy POST, external IP 203.0.113.199, and her meeting attendance.",
            ],
            "evidenceLimitations": [
                "TLS-encrypted 4.2 MB egress flow prevents inspecting exact uploaded file contents directly from firewall logs.",
                "Contaminated breakroom USB EX-08-USB cannot support conclusions.",
                "Attacker's motive for changing 14.2 mM to 18.9 mM (sabotage vs distraction) cannot be proven from logs alone.",
            ],
            "learningRecommendations": [
                "Always verify eyewitness accounts against objective technical artifacts and permissions.",
                "Combine email forensics, authentication triage, ACL audits, SHA-256 hashing, and chain-of-custody hygiene into one coherent, bounded narrative.",
            ],
        },
    }
