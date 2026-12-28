"""Shared helpers and case builders for Cases 01 through 04.

All organizations, individuals, domains (.example), IP addresses (RFC 1918 / RFC 5737),
and forensic artifacts are completely synthetic and created strictly for education.
"""

from __future__ import annotations

import hashlib
from pathlib import Path
from typing import Any


def write_sample_file(evidence_dir: Path, case_id: str, filename: str, content: str) -> dict[str, Any]:
    """Write a benign synthetic text/CSV/log artifact and return its actual SHA-256 metadata."""
    case_dir = evidence_dir / case_id
    case_dir.mkdir(parents=True, exist_ok=True)
    file_path = case_dir / filename
    encoded = content.replace("\r\n", "\n").encode("utf-8")
    file_path.write_bytes(encoded)
    digest = hashlib.sha256(encoded).hexdigest()
    return {
        "filename": filename,
        "path": f"data/evidence/{case_id}/{filename}",
        "sha256": digest,
        "sizeBytes": len(encoded),
    }


def format_log_table_text(rows: list[dict[str, Any]]) -> str:
    """Render structured log rows as a clean plain-text forensic log excerpt."""
    lines = ["TIMESTAMP | USER | DEVICE | EVENT_TYPE | OUTCOME | DETAILS"]
    lines.append("-" * 92)
    for row in rows:
        lines.append(
            f"{row['timestamp']} | {row['user']} | {row['device']} | "
            f"{row['eventType']} | {row['outcome']} | {row['details']}"
        )
    return "\n".join(lines) + "\n"


def build_case_01(evidence_dir: Path) -> dict[str, Any]:
    """Case 01: The Missing File (Beginner / Tutorial)."""
    case_id = "case-01"

    doc_content = (
        "MERIDIAN MARITIME LOGISTICS (FICTIONAL TRAINING DOCUMENT)\n"
        "Document: Q4 Port Tariff Strategy — Draft v3\n"
        "Classification: Internal Confidential\n"
        "Owner: Nadia Al-Mansoor, Senior Pricing Analyst\n"
        "Last Approved Update: 2026-11-12 16:30 UTC+03:00\n\n"
        "1. Berth Handling Adjustments: +3.5% container throughput tiering.\n"
        "2. Cold-Chain Surcharge: Proposed seasonal rebate for regional partners.\n"
        "3. Commercial Note: Do not distribute outside Pricing Committee before Q4 board review.\n"
    )
    doc_file = write_sample_file(evidence_dir, case_id, "Q4_Port_Tariff_Strategy.txt", doc_content)

    usb_copy_file = write_sample_file(evidence_dir, case_id, "Recovered_USB_Tariff_Copy.txt", doc_content)

    template_content = (
        "MERIDIAN MARITIME LOGISTICS (FICTIONAL TRAINING DOCUMENT)\n"
        "Document: Public Port Schedule Summary\n"
        "Classification: Public\n"
        "Berth A-04 weekly arrival window: Mondays 06:00-14:00 UTC+03:00.\n"
    )
    public_file = write_sample_file(evidence_dir, case_id, "Public_Port_Schedule.txt", template_content)

    auth_logs = [
        {
            "id": "LOG-01-01",
            "timestamp": "2026-11-12T08:32:14+03:00",
            "user": "n.almansoor",
            "device": "FIN-WS-014",
            "eventType": "Interactive Logon",
            "outcome": "Success",
            "details": "Workstation login via domain credential (LogonID 0x4A910).",
            "sourceEvidenceId": "EV-01-01",
        },
        {
            "id": "LOG-01-02",
            "timestamp": "2026-11-12T16:30:05+03:00",
            "user": "n.almansoor",
            "device": "FIN-WS-014",
            "eventType": "File Modify",
            "outcome": "Success",
            "details": "Saved Q4_Port_Tariff_Strategy.txt to \\\\FS-FIN-01\\Confidential\\Pricing.",
            "sourceEvidenceId": "EV-01-02",
        },
        {
            "id": "LOG-01-03",
            "timestamp": "2026-11-12T18:10:22+03:00",
            "user": "n.almansoor",
            "device": "BADGE-GATE-MAIN",
            "eventType": "Physical Badge Exit",
            "outcome": "Success",
            "details": "Employee badge #MML-2041 exited HQ Main Lobby Security Gate.",
            "sourceEvidenceId": "EV-01-04",
        },
        {
            "id": "LOG-01-04",
            "timestamp": "2026-11-12T18:12:00+03:00",
            "user": "n.almansoor",
            "device": "FIN-WS-014",
            "eventType": "Session State",
            "outcome": "Info",
            "details": "Idle screen-lock policy disabled by temporary presentation exemption; session remained unlocked.",
            "sourceEvidenceId": "EV-01-01",
        },
        {
            "id": "LOG-01-05",
            "timestamp": "2026-11-12T18:36:40+03:00",
            "user": "t.farouk",
            "device": "BADGE-DOOR-FL3",
            "eventType": "Physical Badge Entry",
            "outcome": "Success",
            "details": "Contractor badge #CON-088 entered Floor 3 Finance Wing (after-hours printer maintenance ticket closed at 17:30).",
            "sourceEvidenceId": "EV-01-04",
        },
        {
            "id": "LOG-01-06",
            "timestamp": "2026-11-12T18:41:18+03:00",
            "user": "n.almansoor",
            "device": "FIN-WS-014",
            "eventType": "USB Device Mount",
            "outcome": "Success",
            "details": "Removable volume E: mounted — Kingston DataTraveler 3.0 (Serial: KDT-8841A-SIM).",
            "sourceEvidenceId": "EV-01-03",
        },
        {
            "id": "LOG-01-07",
            "timestamp": "2026-11-12T18:42:51+03:00",
            "user": "n.almansoor",
            "device": "FIN-WS-014",
            "eventType": "File Copy",
            "outcome": "Success",
            "details": "Copied Q4_Port_Tariff_Strategy.txt (441 bytes) from \\\\FS-FIN-01\\Confidential\\Pricing to E:\\Export\\Q4_Port_Tariff_Strategy.txt.",
            "sourceEvidenceId": "EV-01-02",
        },
        {
            "id": "LOG-01-08",
            "timestamp": "2026-11-12T18:44:09+03:00",
            "user": "n.almansoor",
            "device": "FIN-WS-014",
            "eventType": "USB Device Eject",
            "outcome": "Success",
            "details": "Removable volume E: safely removed (Serial: KDT-8841A-SIM).",
            "sourceEvidenceId": "EV-01-03",
        },
        {
            "id": "LOG-01-09",
            "timestamp": "2026-11-12T18:51:04+03:00",
            "user": "t.farouk",
            "device": "BADGE-DOOR-FL3",
            "eventType": "Physical Badge Exit",
            "outcome": "Success",
            "details": "Contractor badge #CON-088 exited Floor 3 Finance Wing.",
            "sourceEvidenceId": "EV-01-04",
        },
        {
            "id": "LOG-01-10",
            "timestamp": "2026-11-12T19:00:02+03:00",
            "user": "svc_backup",
            "device": "FS-FIN-01",
            "eventType": "Scheduled Backup",
            "outcome": "Success",
            "details": "Nightly incremental backup of Finance share completed without errors.",
            "sourceEvidenceId": "EV-01-07",
        },
        {
            "id": "LOG-01-11",
            "timestamp": "2026-11-12T14:20:11+03:00",
            "user": "a.hassan",
            "device": "FIN-WS-009",
            "eventType": "File Read",
            "outcome": "Success",
            "details": "Opened Public_Port_Schedule.txt from public intranet share.",
            "sourceEvidenceId": "EV-01-08",
        },
    ]

    log_file = write_sample_file(evidence_dir, case_id, "FIN_WS_014_Audit_Export.log", format_log_table_text(auth_logs))

    return {
        "id": case_id,
        "number": "01",
        "title": "The Missing File",
        "subtitle": "Unauthorized Copy of Q4 Port Tariff Strategy",
        "isTutorial": True,
        "difficulty": "Beginner",
        "estimatedMinutes": 15,
        "organization": {
            "name": "Meridian Maritime Logistics",
            "domain": "meridian-logistics.example",
            "sector": "Maritime Shipping & Port Operations",
            "fictionalNotice": "All people, devices, and records in this scenario are entirely fictional.",
        },
        "timezone": "UTC+03:00",
        "timezoneOffset": "+03:00",
        "incidentDate": "2026-11-12",
        "summary": "A confidential Q4 port tariff proposal was copied to a removable USB drive from a Finance workstation after business hours.",
        "briefing": (
            "At 08:00 UTC+03:00 on 13 November 2026, Meridian Maritime Logistics' Data Loss Prevention (DLP) monitor "
            "flagged an after-hours copy of Q4_Port_Tariff_Strategy.txt to a removable USB drive from workstation FIN-WS-014. "
            "Because the Windows session belonged to Senior Pricing Analyst Nadia Al-Mansoor (n.almansoor), management initially "
            "assumed she copied the document herself. Your task as trainee digital forensic investigator is to examine all logs, "
            "badge records, USB events, file metadata, and witness statements before drawing any conclusion."
        ),
        "learningTopics": [
            "Authentication Logs",
            "File Activity Records",
            "Removable Storage Evidence",
            "Event Correlation",
            "Alternative Explanations",
        ],
        "objectives": [
            {"id": "obj-01-1", "text": "Verify whether the active Windows account owner was physically present during the 18:42 file copy.", "relatedEvidenceIds": ["EV-01-01", "EV-01-04"]},
            {"id": "obj-01-2", "text": "Correlate USB mount/eject events with the file copy timestamp on FIN-WS-014.", "relatedEvidenceIds": ["EV-01-02", "EV-01-03"]},
            {"id": "obj-01-3", "text": "Confirm using SHA-256 hashing whether the recovered USB copy matches the confidential server file.", "relatedEvidenceIds": ["EV-01-05"]},
            {"id": "obj-01-4", "text": "Identify remaining evidentiary gaps (such as missing corridor CCTV) instead of overstating attribution.", "relatedEvidenceIds": ["EV-01-06"]},
        ],
        "suspects": [
            {
                "id": "SUS-01-NADIA",
                "name": "Nadia Al-Mansoor",
                "role": "Senior Pricing Analyst",
                "account": "n.almansoor",
                "device": "FIN-WS-014",
                "department": "Finance & Pricing",
                "background": "Author and legitimate owner of Q4_Port_Tariff_Strategy.txt.",
                "alibiOrContext": "States she rushed out just after 18:05 for a family appointment and may have forgotten to lock her computer.",
            },
            {
                "id": "SUS-01-TARIQ",
                "name": "Tariq Farouk",
                "role": "External Print & Office Systems Contractor",
                "account": "t.farouk (Badge #CON-088)",
                "device": "No domain workstation assigned",
                "department": "Vendor Contractor",
                "background": "Completed a Floor 3 printer toner replacement ticket earlier in the afternoon (closed at 17:30).",
                "alibiOrContext": "Re-entered Floor 3 at 18:36 saying he returned to collect a forgotten screwdriver.",
            },
            {
                "id": "SUS-01-ALI",
                "name": "Ali Hassan",
                "role": "Operations Coordinator",
                "account": "a.hassan",
                "device": "FIN-WS-009",
                "department": "Port Operations",
                "background": "Works on Floor 3; accessed public port schedules earlier in the day.",
                "alibiOrContext": "Left at 17:00 UTC+03:00 per reception sign-out sheet.",
            },
        ],
        "evidence": [
            {
                "id": "EV-01-01",
                "name": "Workstation Authentication & Session Log (FIN-WS-014)",
                "type": "authentication_log",
                "categoryLabel": "Authentication Log",
                "acquiredAt": "2026-11-13T08:15:00+03:00",
                "source": "FIN-WS-014 Security Event Export",
                "description": "Windows logon, screen-lock status, and active session records for FIN-WS-014 on 12 Nov 2026.",
                "integrityStatus": "Verified",
                "content": (
                    "2026-11-12T08:32:14+03:00 | Interactive Logon | User: n.almansoor | LogonID: 0x4A910 | Status: Success\n"
                    "2026-11-12T18:12:00+03:00 | Session State | User: n.almansoor | Notice: Screen-lock idle timeout bypassed due to active presentation mode exemption. No lock event recorded between 16:30 and 19:15.\n"
                    "Note: No new credential authentication occurred between 18:10 and 18:55; all actions ran inside the existing unlocked interactive session."
                ),
                "sampleFile": log_file,
                "relevance": "key",
                "relevanceNote": "Establishes that n.almansoor's session remained unlocked with no fresh login at 18:42.",
            },
            {
                "id": "EV-01-02",
                "name": "File Share Activity Record (FS-FIN-01)",
                "type": "file_access_record",
                "categoryLabel": "File Access Record",
                "acquiredAt": "2026-11-13T08:20:00+03:00",
                "source": "FS-FIN-01 File Audit Service",
                "description": "Read, modify, and copy operations targeting \\\\FS-FIN-01\\Confidential\\Pricing.",
                "integrityStatus": "Verified",
                "content": (
                    "2026-11-12T16:30:05+03:00 | MODIFY | User: n.almansoor | Host: FIN-WS-014 | File: Q4_Port_Tariff_Strategy.txt\n"
                    "2026-11-12T18:42:51+03:00 | COPY_TO_REMOVABLE | User: n.almansoor | Host: FIN-WS-014 | Source: \\\\FS-FIN-01\\Confidential\\Pricing\\Q4_Port_Tariff_Strategy.txt | Dest: E:\\Export\\Q4_Port_Tariff_Strategy.txt\n"
                    "Observation: File size copied matches original server file exactly."
                ),
                "relevance": "key",
                "relevanceNote": "Pinpoints the exact 18:42:51 unauthorized copy to removable drive E:.",
            },
            {
                "id": "EV-01-03",
                "name": "USB Removable Storage Event Record (FIN-WS-014)",
                "type": "usb_record",
                "categoryLabel": "USB Record",
                "acquiredAt": "2026-11-13T08:25:00+03:00",
                "source": "FIN-WS-014 PnP / USBSTOR Log",
                "description": "Hardware insertion and removal history for USB mass storage devices on FIN-WS-014.",
                "integrityStatus": "Verified",
                "content": (
                    "Device: Kingston DataTraveler 3.0\n"
                    "Serial Number: KDT-8841A-SIM (Not listed in Corporate Asset Registry)\n"
                    "Mount Time: 2026-11-12T18:41:18+03:00 (Assigned Volume E:)\n"
                    "Eject Time: 2026-11-12T18:44:09+03:00\n"
                    "Duration Connected: 2 minutes 51 seconds"
                ),
                "relevance": "key",
                "relevanceNote": "Shows an unregistered personal USB device mounted 93 seconds before the copy and ejected right after.",
            },
            {
                "id": "EV-01-04",
                "name": "Physical Building Badge Access Log",
                "type": "access_permission",
                "categoryLabel": "Physical Access Log",
                "acquiredAt": "2026-11-13T08:30:00+03:00",
                "source": "HQ Physical Security Access Controller",
                "description": "Turnstile and Floor 3 Finance Wing badge swipes between 17:00 and 19:30 UTC+03:00.",
                "integrityStatus": "Verified",
                "content": (
                    "2026-11-12T17:28:11+03:00 | EXIT  | Badge #CON-088 (t.farouk) | Floor 3 Finance Wing\n"
                    "2026-11-12T18:10:22+03:00 | EXIT  | Badge #MML-2041 (n.almansoor) | HQ Main Lobby Security Gate\n"
                    "2026-11-12T18:36:40+03:00 | ENTRY | Badge #CON-088 (t.farouk) | Floor 3 Finance Wing\n"
                    "2026-11-12T18:51:04+03:00 | EXIT  | Badge #CON-088 (t.farouk) | Floor 3 Finance Wing\n"
                    "Note: Floor 3 Finance Wing requires a badge swipe for entry and exit. No other badges entered Floor 3 between 18:10 and 19:00."
                ),
                "relevance": "key",
                "relevanceNote": "Proves Nadia left the building 32 minutes before the copy while contractor Tariq was the sole badged entrant on Floor 3 during the 18:41-18:44 window.",
            },
            {
                "id": "EV-01-05",
                "name": "Confidential Document & Recovered USB File Metadata",
                "type": "file_metadata",
                "categoryLabel": "File Metadata",
                "acquiredAt": "2026-11-13T08:40:00+03:00",
                "source": "FS-FIN-01 & Lost-and-Found Turn-In Sample",
                "description": "Metadata and verifiable sample copies of Q4_Port_Tariff_Strategy.txt and a recovered USB export found in a Floor 3 lounge locker.",
                "integrityStatus": "Verified (SHA-256 available in Integrity Lab)",
                "content": (
                    f"Server Original: Q4_Port_Tariff_Strategy.txt ({doc_file['sizeBytes']} bytes)\n"
                    f"Recorded SHA-256: {doc_file['sha256']}\n"
                    f"Recovered USB Sample: Recovered_USB_Tariff_Copy.txt ({usb_copy_file['sizeBytes']} bytes)\n"
                    "Use the File Integrity Laboratory to independently compute and compare both SHA-256 digests."
                ),
                "sampleFile": doc_file,
                "relevance": "supporting",
                "relevanceNote": "Allows cryptographic SHA-256 confirmation that the recovered USB file is byte-for-byte identical to the confidential tariff document.",
            },
            {
                "id": "EV-01-06",
                "name": "Witness Statements & Security Desk Note",
                "type": "witness_statement",
                "categoryLabel": "Witness Statement",
                "acquiredAt": "2026-11-13T09:10:00+03:00",
                "source": "Corporate Security Interview Summary",
                "description": "Statements from Nadia Al-Mansoor, Tariq Farouk, and the Floor 3 Security Supervisor.",
                "integrityStatus": "Documented (Human recollection — verify against logs)",
                "content": (
                    "[Nadia Al-Mansoor]: 'I received an urgent call at 18:05 and rushed out without locking my workstation. I had disabled auto-lock earlier for a board dry-run.'\n\n"
                    "[Tariq Farouk]: 'I realized I left a tool near the Floor 3 copier, badged back in briefly around 18:35, picked it up, and left. I did not touch any employee PC.'\n\n"
                    "[Security Supervisor]: 'Corridor camera CAM-FL3-02 was offline for firmware replacement from 16:00 to 21:00 on 12 Nov, so we have no visual footage of FIN-WS-014. Also, cleaning staff do not have Floor 3 entry until 20:00.'"
                ),
                "relevance": "key",
                "relevanceNote": "Explains why FIN-WS-014 was unlocked and documents the critical CCTV limitation preventing 100% visual attribution.",
            },
            {
                "id": "EV-01-07",
                "name": "Nightly Automated Backup Summary (FS-FIN-01)",
                "type": "network_summary",
                "categoryLabel": "System Backup Log",
                "acquiredAt": "2026-11-13T08:45:00+03:00",
                "source": "Backup Appliance BKP-01",
                "description": "Routine 19:00 UTC+03:00 incremental backup report for the Finance file server.",
                "integrityStatus": "Verified",
                "content": (
                    "2026-11-12T19:00:02+03:00 | Job: FIN_NIGHTLY_INC | Account: svc_backup | Files Scanned: 14,209 | Errors: 0\n"
                    "Status: Completed normally within scheduled maintenance window."
                ),
                "relevance": "distractor",
                "relevanceNote": "Routine scheduled backup occurring after the incident; plausible noise with no connection to the USB copy.",
            },
            {
                "id": "EV-01-08",
                "name": "Intranet Public Schedule Access Record",
                "type": "document",
                "categoryLabel": "Document Access",
                "acquiredAt": "2026-11-13T08:50:00+03:00",
                "source": "Intranet Portal Access Log",
                "description": "Midday access record for Public_Port_Schedule.txt by Ali Hassan.",
                "integrityStatus": "Verified",
                "content": (
                    "2026-11-12T14:20:11+03:00 | User: a.hassan | Host: FIN-WS-009 | File: Public_Port_Schedule.txt | Classification: Public\n"
                    "Note: Routine operational access during standard business hours."
                ),
                "sampleFile": public_file,
                "relevance": "distractor",
                "relevanceNote": "Benign daytime access to a public file by another employee; unrelated to the confidential copy.",
            },
            {
                "id": "EV-01-09",
                "name": "Chain-of-Custody Record (Case 01 Exhibits)",
                "type": "chain_of_custody",
                "categoryLabel": "Chain of Custody",
                "acquiredAt": "2026-11-13T09:15:00+03:00",
                "source": "Digital Forensics Evidence Vault",
                "description": "Complete acquisition and transfer log for Case 01 digital artifacts.",
                "integrityStatus": "Complete & Verified",
                "content": "All Case 01 logs and sample files were acquired using read-only exports with documented custodians and SHA-256 hashes.",
                "relevance": "supporting",
                "relevanceNote": "Demonstrates a properly maintained chain of custody as a baseline for beginners.",
            },
        ],
        "forensicToolsData": {
            "logs": auth_logs,
            "metadataRecords": [
                {
                    "id": "META-01-01",
                    "sourceEvidenceId": "EV-01-05",
                    "filename": "Q4_Port_Tariff_Strategy.txt",
                    "originalMetadata": {
                        "fileType": "Plain Text Document (.txt)",
                        "fileSizeBytes": doc_file["sizeBytes"],
                        "createdAt": "2026-11-10T10:15:00+03:00",
                        "modifiedAt": "2026-11-12T16:30:05+03:00",
                        "sourceLocation": "\\\\FS-FIN-01\\Confidential\\Pricing\\Q4_Port_Tariff_Strategy.txt",
                        "author": "Nadia Al-Mansoor (n.almansoor)",
                        "lastModifiedBy": "Nadia Al-Mansoor (n.almansoor)",
                    },
                    "caseAnnotations": {
                        "collectionMethod": "Logical read-only copy from FS-FIN-01",
                        "analystObservation": "Last modification occurred at 16:30:05, more than two hours before the 18:42:51 copy event.",
                        "isFictionalAnnotation": True,
                    },
                },
                {
                    "id": "META-01-02",
                    "sourceEvidenceId": "EV-01-08",
                    "filename": "Public_Port_Schedule.txt",
                    "originalMetadata": {
                        "fileType": "Plain Text Document (.txt)",
                        "fileSizeBytes": public_file["sizeBytes"],
                        "createdAt": "2026-11-01T09:00:00+03:00",
                        "modifiedAt": "2026-11-11T11:05:00+03:00",
                        "sourceLocation": "\\\\INTRANET-01\\Public\\Schedules\\Public_Port_Schedule.txt",
                        "author": "Port Operations Desk",
                        "lastModifiedBy": "Ali Hassan (a.hassan)",
                    },
                    "caseAnnotations": {
                        "collectionMethod": "Baseline public file sample",
                        "analystObservation": "Publicly available document; included as a non-sensitive comparison control.",
                        "isFictionalAnnotation": True,
                    },
                },
            ],
            "emails": [],
            "sampleFiles": [
                {
                    "id": "FILE-01-01",
                    "label": "Server Original: Q4_Port_Tariff_Strategy.txt",
                    "filename": doc_file["filename"],
                    "path": doc_file["path"],
                    "sourceEvidenceId": "EV-01-05",
                    "expectedSha256": doc_file["sha256"],
                    "sizeBytes": doc_file["sizeBytes"],
                    "description": "Original confidential tariff strategy file stored on FS-FIN-01.",
                },
                {
                    "id": "FILE-01-02",
                    "label": "Recovered USB Sample: Recovered_USB_Tariff_Copy.txt",
                    "filename": usb_copy_file["filename"],
                    "path": usb_copy_file["path"],
                    "sourceEvidenceId": "EV-01-05",
                    "expectedSha256": usb_copy_file["sha256"],
                    "sizeBytes": usb_copy_file["sizeBytes"],
                    "description": "File recovered from an unclaimed USB drive turned in near Floor 3.",
                },
                {
                    "id": "FILE-01-03",
                    "label": "Control Sample: Public_Port_Schedule.txt",
                    "filename": public_file["filename"],
                    "path": public_file["path"],
                    "sourceEvidenceId": "EV-01-08",
                    "expectedSha256": public_file["sha256"],
                    "sizeBytes": public_file["sizeBytes"],
                    "description": "Benign public schedule document for hash comparison practice.",
                },
            ],
            "chainOfCustody": [
                {
                    "exhibitId": "EX-01-A",
                    "evidenceId": "EV-01-03",
                    "itemDescription": "FIN-WS-014 Security & USB Event Log Export + Recovered USB Copy",
                    "hasCustodyGap": False,
                    "gapExplanation": "Complete custody chain with continuous handover signatures and SHA-256 verification.",
                    "entries": [
                        {
                            "timestamp": "2026-11-13T08:15:00+03:00",
                            "action": "Collected",
                            "fromCustodian": "FIN-WS-014 (Read-Only Export)",
                            "toCustodian": "Analyst S. Al-Kuwari",
                            "location": "Meridian HQ Floor 3",
                            "sealOrHash": doc_file["sha256"][:16] + "...",
                            "notes": "Exported via write-protected collection kit; SHA-256 computed immediately.",
                        },
                        {
                            "timestamp": "2026-11-13T08:55:00+03:00",
                            "action": "Transferred to Evidence Vault",
                            "fromCustodian": "Analyst S. Al-Kuwari",
                            "toCustodian": "Evidence Custodian M. Rashid",
                            "location": "Forensics Lab Locker #04",
                            "sealOrHash": "Tamper-Seal #MML-9012 / Hash Verified",
                            "notes": "Dual-signed transfer log; hash re-verified upon intake.",
                        },
                    ],
                }
            ],
        },
        "timelineCandidates": [
            {
                "id": "TL-01-01",
                "timestamp": "2026-11-12T18:10:22+03:00",
                "label": "Nadia Al-Mansoor exits HQ Main Lobby Security Gate",
                "sourceEvidenceId": "EV-01-04",
                "isKeyEvent": True,
                "explanation": "Confirms Nadia left the building before the USB copy occurred.",
            },
            {
                "id": "TL-01-02",
                "timestamp": "2026-11-12T18:36:40+03:00",
                "label": "Contractor Tariq Farouk badges into Floor 3 Finance Wing",
                "sourceEvidenceId": "EV-01-04",
                "isKeyEvent": True,
                "explanation": "Places Tariq on Floor 3 shortly before USB insertion.",
            },
            {
                "id": "TL-01-03",
                "timestamp": "2026-11-12T18:41:18+03:00",
                "label": "Unregistered Kingston USB (KDT-8841A-SIM) mounted on FIN-WS-014",
                "sourceEvidenceId": "EV-01-03",
                "isKeyEvent": True,
                "explanation": "USB inserted while n.almansoor's session remained unlocked.",
            },
            {
                "id": "TL-01-04",
                "timestamp": "2026-11-12T18:42:51+03:00",
                "label": "Q4_Port_Tariff_Strategy.txt copied to removable drive E:",
                "sourceEvidenceId": "EV-01-02",
                "isKeyEvent": True,
                "explanation": "The unauthorized file copy event itself.",
            },
            {
                "id": "TL-01-05",
                "timestamp": "2026-11-12T18:51:04+03:00",
                "label": "Contractor Tariq Farouk exits Floor 3 Finance Wing",
                "sourceEvidenceId": "EV-01-04",
                "isKeyEvent": True,
                "explanation": "Leaves Floor 3 roughly seven minutes after the USB was ejected.",
            },
            {
                "id": "TL-01-06",
                "timestamp": "2026-11-12T19:00:02+03:00",
                "label": "Scheduled nightly backup svc_backup runs on FS-FIN-01",
                "sourceEvidenceId": "EV-01-07",
                "isKeyEvent": False,
                "explanation": "Routine benign system event; not part of the incident chain.",
            },
            {
                "id": "TL-01-07",
                "timestamp": "2026-11-12T14:20:11+03:00",
                "label": "Ali Hassan opens Public_Port_Schedule.txt",
                "sourceEvidenceId": "EV-01-08",
                "isKeyEvent": False,
                "explanation": "Unrelated routine access to a public file.",
            },
        ],
        "boardConfig": {
            "availableNodes": [
                {"id": "N-01-NADIA", "label": "Nadia Al-Mansoor (n.almansoor)", "type": "suspect", "evidenceId": "EV-01-01", "x": 110, "y": 90},
                {"id": "N-01-WS14", "label": "Workstation FIN-WS-014 (Unlocked)", "type": "device", "evidenceId": "EV-01-01", "x": 380, "y": 90},
                {"id": "N-01-TARIQ", "label": "Tariq Farouk (Badge #CON-088)", "type": "suspect", "evidenceId": "EV-01-04", "x": 110, "y": 270},
                {"id": "N-01-USB", "label": "Kingston USB (KDT-8841A-SIM)", "type": "evidence", "evidenceId": "EV-01-03", "x": 380, "y": 270},
                {"id": "N-01-DOC", "label": "Q4_Port_Tariff_Strategy.txt", "type": "document", "evidenceId": "EV-01-02", "x": 650, "y": 180},
                {"id": "N-01-BKP", "label": "Nightly Backup (svc_backup)", "type": "event", "evidenceId": "EV-01-07", "x": 650, "y": 340},
            ],
            "starterNodeIds": ["N-01-NADIA", "N-01-WS14", "N-01-DOC"],
            "expectedLinks": [
                {"from": "N-01-NADIA", "to": "N-01-WS14", "description": "Left unlocked session active on FIN-WS-014"},
                {"from": "N-01-TARIQ", "to": "N-01-WS14", "description": "Present on Floor 3 during FIN-WS-014 USB activity"},
                {"from": "N-01-WS14", "to": "N-01-USB", "description": "Mounted Kingston USB during 18:41–18:44"},
                {"from": "N-01-USB", "to": "N-01-DOC", "description": "Received exact copy of Q4_Port_Tariff_Strategy.txt"},
            ],
        },
        "hints": [
            {"level": 1, "title": "Compare Physical vs. Digital Timestamps", "text": "Check the Physical Building Badge Access Log (EV-01-04) and compare Nadia's exit time against the 18:42 file copy."},
            {"level": 2, "title": "Inspect Session Lock State", "text": "In EV-01-01, notice whether a fresh password login happened at 18:42 or whether an earlier session stayed unlocked."},
            {"level": 3, "title": "Check Evidence Limitations", "text": "Read the Security Supervisor's note in EV-01-06. Without corridor CCTV or USB ownership proof, state what is supported versus what remains uncertain."},
        ],
        "submissionQuestions": {
            "whatHappened": {
                "prompt": "What does the evidence most accurately show occurred on 12 November 2026?",
                "options": [
                    {"id": "a", "text": "Nadia Al-Mansoor stayed late and intentionally copied the pricing strategy onto her personal USB drive."},
                    {"id": "b", "text": "Q4_Port_Tariff_Strategy.txt was copied onto an unregistered USB drive via Nadia's unlocked FIN-WS-014 session more than 30 minutes after Nadia exited the building."},
                    {"id": "c", "text": "The nightly backup process svc_backup accidentally wrote confidential files to a USB port."},
                    {"id": "d", "text": "Ali Hassan remotely copied the pricing document while accessing the public port schedule."},
                ],
                "correctOptionId": "b",
            },
            "plausibleExplanation": {
                "prompt": "Which explanation best fits all correlated records while avoiding unsupported leaps?",
                "options": [
                    {"id": "a", "text": "Because the account was n.almansoor, Nadia is automatically responsible regardless of badge logs."},
                    {"id": "b", "text": "Contractor Tariq Farouk had the strongest documented physical opportunity on Floor 3 during the 18:41–18:44 window using the unlocked workstation, though physical tailgating or an unbadged individual cannot be ruled out without CCTV."},
                    {"id": "c", "text": "Tariq Farouk is proven guilty beyond all doubt because he badged into Floor 3."},
                    {"id": "d", "text": "No file was actually copied because the server file's modification timestamp stayed at 16:30."},
                ],
                "correctOptionId": "b",
            },
            "evidenceSufficiency": {
                "prompt": "Is the currently available evidence sufficient to prove individual guilt beyond doubt?",
                "options": [
                    {"id": "full", "text": "Yes — the logs and badge swipes conclusively prove who physically plugged in the USB drive."},
                    {"id": "partial", "text": "Partially — the evidence confirms an unauthorized copy via an unlocked session and places one contractor on Floor 3, but missing CCTV and unattributed USB ownership prevent conclusive attribution."},
                    {"id": "none", "text": "No — the logs contradict each other and show no copy occurred."},
                ],
                "correctOptionId": "partial",
            },
            "uncertainties": {
                "prompt": "Select all legitimate uncertainties or evidence limitations present in this case:",
                "options": [
                    {"id": "u1", "text": "Corridor camera CAM-FL3-02 was offline for firmware updates, leaving no visual record of FIN-WS-014."},
                    {"id": "u2", "text": "Physical ownership of the unregistered Kingston USB drive (KDT-8841A-SIM) has not been independently established."},
                    {"id": "u3", "text": "Badge logs only show who swiped at the door and cannot completely rule out tailgating or someone already inside Floor 3."},
                    {"id": "u4", "text": "The file hash of the recovered USB copy did not match the server original."},
                ],
                "correctOptionIds": ["u1", "u2", "u3"],
            },
            "defensiveActions": {
                "prompt": "Select the most appropriate defensive recommendations to prevent recurrence:",
                "options": [
                    {"id": "d1", "text": "Enforce mandatory automatic workstation screen-lock policies without unmanaged exemptions."},
                    {"id": "d2", "text": "Restrict unauthorized removable USB mass storage via endpoint device control policies."},
                    {"id": "d3", "text": "Revoke temporary contractor Floor 3 badge access immediately after maintenance ticket closure."},
                    {"id": "d4", "text": "Disable nightly backups on FS-FIN-01 to reduce file activity logs."},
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
            "keyEvidenceIds": ["EV-01-01", "EV-01-02", "EV-01-03", "EV-01-04", "EV-01-06"],
            "distractorEvidenceIds": ["EV-01-07", "EV-01-08"],
            "expectedTimelineOrder": ["TL-01-01", "TL-01-02", "TL-01-03", "TL-01-04", "TL-01-05"],
            "expectedBoardPairs": [
                ["N-01-NADIA", "N-01-WS14"],
                ["N-01-TARIQ", "N-01-WS14"],
                ["N-01-WS14", "N-01-USB"],
                ["N-01-USB", "N-01-DOC"],
            ],
        },
        "solution": {
            "headline": "Unauthorized USB Copy via Unlocked Workstation After Owner Exited Building",
            "walkthrough": [
                "Badge access logs (EV-01-04) show Nadia Al-Mansoor exited the HQ main security gate at 18:10:22 UTC+03:00 — 31 minutes before the USB device was connected.",
                "Workstation session records (EV-01-01) confirm FIN-WS-014 stayed unlocked with no new credential authentication due to a presentation-mode screen-lock exemption.",
                "At 18:36:40, contractor Tariq Farouk re-entered Floor 3 after his maintenance ticket had closed; at 18:41:18 an unregistered Kingston USB (KDT-8841A-SIM) was mounted and at 18:42:51 Q4_Port_Tariff_Strategy.txt was copied to E:\\Export\\.",
                "SHA-256 verification in the File Integrity Laboratory confirms Recovered_USB_Tariff_Copy.txt matches the original confidential server document byte-for-byte.",
                "However, because corridor CCTV was offline and USB ownership/tailgating cannot be completely ruled out, a disciplined forensic report identifies Tariq as a person of interest with opportunity rather than declaring conclusive guilt.",
            ],
            "alternativeExplanationsConsidered": [
                "Account owner copying the file herself — contradicted by building exit badge logs 31 minutes prior.",
                "Routine automated backup causing the alert — ruled out because svc_backup ran at 19:00 on FS-FIN-01 without touching removable media.",
                "Possible tailgating or an unbadged individual already on Floor 3 — cannot be fully excluded without CCTV.",
            ],
            "evidenceLimitations": [
                "Corridor camera CAM-FL3-02 was offline during the incident window.",
                "No biometric or physical custody proof ties KDT-8841A-SIM directly to an individual.",
            ],
            "learningRecommendations": [
                "Always correlate digital account attribution with physical access and session state logs.",
                "Distinguish between 'account used' and 'person seated at the keyboard'.",
            ],
        },
    }


def build_case_02(evidence_dir: Path) -> dict[str, Any]:
    """Case 02: The Suspicious Email (Beginner)."""
    case_id = "case-02"

    phish_eml = (
        "Return-Path: <bounce@payroll-verify-crescent.example>\n"
        "Received: from mail-relay09.payroll-verify-crescent.example (198.51.100.44)\n"
        "    by mx1.crescent-health.example with ESMTPS; Tue, 17 Nov 2026 09:14:08 +0000\n"
        "Authentication-Results: mx1.crescent-health.example;\n"
        "    spf=fail (sender IP 198.51.100.44 not authorized for crescent-health.example) smtp.mailfrom=payroll-verify-crescent.example;\n"
        "    dkim=none;\n"
        "    dmarc=fail (p=NONE) header.from=crescent-health.example\n"
        "From: \"Samir Khoury (CFO)\" <s.khoury@crescent-health.example>\n"
        "To: Layla Hassan <l.hassan@crescent-health.example>\n"
        "Reply-To: payroll-desk@payroll-verify-crescent.example\n"
        "Date: Tue, 17 Nov 2026 09:14:02 +0000\n"
        "Subject: URGENT: Mandatory Payroll Portal Re-Verification Before 10:00 UTC\n"
        "Message-ID: <99412.urgent@mail-relay09.payroll-verify-crescent.example>\n\n"
        "Hi Layla,\n"
        "Please sign in immediately to verify November clinic payroll disbursements at:\n"
        "https://portal.payroll-verify-crescent.example/login\n"
        "Failure to confirm before 10:00 UTC will delay staff salaries.\n"
        "- Samir Khoury, CFO\n"
    )
    phish_file = write_sample_file(evidence_dir, case_id, "Suspicious_Payroll_Email.eml.txt", phish_eml)

    legit_eml = (
        "Return-Path: <it-notices@crescent-health.example>\n"
        "Received: from mail-int01.crescent-health.example (10.12.0.25)\n"
        "    by mx1.crescent-health.example with ESMTPS; Tue, 17 Nov 2026 08:05:11 +0000\n"
        "Authentication-Results: mx1.crescent-health.example;\n"
        "    spf=pass smtp.mailfrom=crescent-health.example;\n"
        "    dkim=pass header.d=crescent-health.example header.s=selector2026;\n"
        "    dmarc=pass (p=NONE) header.from=crescent-health.example\n"
        "From: IT Service Desk <it-notices@crescent-health.example>\n"
        "To: All Staff <all-staff@crescent-health.example>\n"
        "Reply-To: it-notices@crescent-health.example\n"
        "Date: Tue, 17 Nov 2026 08:05:10 +0000\n"
        "Subject: Planned Clinic Printer Maintenance Window (Saturday)\n"
        "Message-ID: <20261117080510.774@crescent-health.example>\n\n"
        "Hello everyone, printer maintenance is scheduled for Saturday 06:00-08:00 UTC.\n"
    )
    legit_file = write_sample_file(evidence_dir, case_id, "Legitimate_IT_Notice.eml.txt", legit_eml)

    logs = [
        {
            "id": "LOG-02-01",
            "timestamp": "2026-11-17T08:05:11+00:00",
            "user": "it-notices",
            "device": "MX1-MAIL",
            "eventType": "Email Delivery",
            "outcome": "Success",
            "details": "Delivered Planned Clinic Printer Maintenance email (SPF=pass, DKIM=pass, DMARC=pass).",
            "sourceEvidenceId": "EV-02-05",
        },
        {
            "id": "LOG-02-02",
            "timestamp": "2026-11-17T09:14:08+00:00",
            "user": "l.hassan",
            "device": "MX1-MAIL",
            "eventType": "Email Delivery",
            "outcome": "Warning",
            "details": "External email claiming From s.khoury@crescent-health.example delivered despite SPF=fail, DKIM=none, DMARC=fail (p=none).",
            "sourceEvidenceId": "EV-02-01",
        },
        {
            "id": "LOG-02-03",
            "timestamp": "2026-11-17T09:24:19+00:00",
            "user": "l.hassan",
            "device": "HR-WS-004",
            "eventType": "Web Proxy POST",
            "outcome": "Success",
            "details": "HTTP POST form submission to https://portal.payroll-verify-crescent.example/login (198.51.100.44).",
            "sourceEvidenceId": "EV-02-03",
        },
        {
            "id": "LOG-02-04",
            "timestamp": "2026-11-17T09:27:44+00:00",
            "user": "l.hassan",
            "device": "LEGACY-PAYROLL-01",
            "eventType": "Portal Login",
            "outcome": "Success",
            "details": "Successful authentication from external IP 198.51.100.47 (no MFA enforced on legacy portal).",
            "sourceEvidenceId": "EV-02-02",
        },
        {
            "id": "LOG-02-05",
            "timestamp": "2026-11-17T09:33:10+00:00",
            "user": "l.hassan",
            "device": "HR-WS-004",
            "eventType": "Helpdesk Report",
            "outcome": "Info",
            "details": "Layla called Samir Khoury to confirm; learned he never sent the email and alerted Security.",
            "sourceEvidenceId": "EV-02-04",
        },
        {
            "id": "LOG-02-06",
            "timestamp": "2026-11-17T09:42:00+00:00",
            "user": "s.khoury",
            "device": "CFO-LAPTOP-01",
            "eventType": "Webmail Login",
            "outcome": "Success",
            "details": "Routine login from clinic HQ network 10.12.4.18 (MFA verified).",
            "sourceEvidenceId": "EV-02-06",
        },
    ]

    return {
        "id": case_id,
        "number": "02",
        "title": "The Suspicious Email",
        "subtitle": "Spoofed Executive Payroll Notice & Legacy Portal Sign-In",
        "isTutorial": False,
        "difficulty": "Beginner",
        "estimatedMinutes": 15,
        "organization": {
            "name": "Crescent Health Clinic Network",
            "domain": "crescent-health.example",
            "sector": "Healthcare Administration",
            "fictionalNotice": "All organizations, emails, and headers are synthetic training artifacts.",
        },
        "timezone": "UTC",
        "timezoneOffset": "+00:00",
        "incidentDate": "2026-11-17",
        "summary": "An HR coordinator reported an urgent payroll email appearing to come from the CFO, followed minutes later by an external portal login.",
        "briefing": (
            "At 09:33 UTC on 17 November 2026, HR Coordinator Layla Hassan contacted the Crescent Health Clinic Network "
            "security desk after noticing that an urgent 'payroll re-verification' email allegedly sent by CFO Samir Khoury "
            "had redirected her to an unfamiliar webpage. Examine the email headers, authentication controls (SPF, DKIM, DMARC), "
            "web proxy entries, and legacy payroll portal logs to determine whether the CFO's mailbox was compromised or spoofed, "
            "what happened to Layla's account, and what remains unknown."
        ),
        "learningTopics": [
            "Email Header Forensics",
            "SPF / DKIM / DMARC",
            "Phishing Indicators",
            "Sender Verification",
            "Incident Documentation",
        ],
        "objectives": [
            {"id": "obj-02-1", "text": "Inspect the suspicious email headers and compare them against a legitimate internal email.", "relatedEvidenceIds": ["EV-02-01", "EV-02-05"]},
            {"id": "obj-02-2", "text": "Determine whether CFO Samir Khoury's actual email account was compromised or spoofed externally.", "relatedEvidenceIds": ["EV-02-01", "EV-02-06"]},
            {"id": "obj-02-03", "text": "Correlate the web proxy form submission with the external login on LEGACY-PAYROLL-01.", "relatedEvidenceIds": ["EV-02-02", "EV-02-03"]},
            {"id": "obj-02-04", "text": "Document what the portal logs cannot tell us about data exposure.", "relatedEvidenceIds": ["EV-02-02", "EV-02-04"]},
        ],
        "suspects": [
            {
                "id": "SUS-02-EXT",
                "name": "Unidentified External Sender (198.51.100.44 / .47)",
                "role": "External Threat Actor (Simulated)",
                "account": "payroll-verify-crescent.example",
                "device": "External mail relay & IP 198.51.100.47",
                "department": "External",
                "background": "Operated a lookalike domain mimicking crescent-health.example.",
                "alibiOrContext": "Headers show mail originated outside the clinic's authorized mail infrastructure.",
            },
            {
                "id": "SUS-02-SAMIR",
                "name": "Samir Khoury",
                "role": "Chief Financial Officer",
                "account": "s.khoury@crescent-health.example",
                "device": "CFO-LAPTOP-01",
                "department": "Executive Leadership",
                "background": "Named in the forged From header of the suspicious email.",
                "alibiOrContext": "Confirmed by phone he sent no payroll verification email; mail server shows no sent item from his mailbox.",
            },
            {
                "id": "SUS-02-LAYLA",
                "name": "Layla Hassan",
                "role": "HR Coordinator",
                "account": "l.hassan@crescent-health.example",
                "device": "HR-WS-004",
                "department": "Human Resources",
                "background": "Targeted recipient who reported the suspicious message promptly after verifying by phone.",
                "alibiOrContext": "Admitted submitting her portal password before realizing the page looked wrong.",
            },
        ],
        "evidence": [
            {
                "id": "EV-02-01",
                "name": "Reported Payroll Email & Raw Headers",
                "type": "email_header",
                "categoryLabel": "Email & Headers",
                "acquiredAt": "2026-11-17T09:40:00+00:00",
                "source": "MX1-MAIL Quarantine Export",
                "description": "Full synthetic headers and body of the reported urgent payroll verification email.",
                "integrityStatus": "Verified",
                "content": phish_eml,
                "sampleFile": phish_file,
                "relevance": "key",
                "relevanceNote": "Shows forged From header, mismatched Return-Path/Reply-To, and failed SPF/DKIM/DMARC checks.",
            },
            {
                "id": "EV-02-02",
                "name": "Legacy Payroll Portal Authentication Log",
                "type": "authentication_log",
                "categoryLabel": "Authentication Log",
                "acquiredAt": "2026-11-17T09:45:00+00:00",
                "source": "LEGACY-PAYROLL-01 Audit Export",
                "description": "Portal sign-in records for l.hassan on 17 Nov 2026.",
                "integrityStatus": "Verified",
                "content": (
                    "2026-11-17T09:27:44+00:00 | User: l.hassan | Source IP: 198.51.100.47 | Auth: Password-Only (MFA Not Enabled) | Result: Success\n"
                    "Session Duration: 4 minutes 12 seconds (logged out at 09:31:56 UTC)\n"
                    "Audit Limitation: Granular page-view and CSV export auditing was NOT enabled on LEGACY-PAYROLL-01."
                ),
                "relevance": "key",
                "relevanceNote": "Confirms unauthorized external login 3 minutes after credential submission AND documents the export-logging blind spot.",
            },
            {
                "id": "EV-02-03",
                "name": "Outbound Web Proxy Activity Summary (HR-WS-004)",
                "type": "network_summary",
                "categoryLabel": "Network Summary",
                "acquiredAt": "2026-11-17T09:48:00+00:00",
                "source": "Corporate Web Proxy SWG-01",
                "description": "HTTP/HTTPS requests initiated from Layla Hassan's workstation HR-WS-004.",
                "integrityStatus": "Verified",
                "content": (
                    "2026-11-17T09:23:55+00:00 | GET  | https://portal.payroll-verify-crescent.example/login | 200 OK | Dst: 198.51.100.44\n"
                    "2026-11-17T09:24:19+00:00 | POST | https://portal.payroll-verify-crescent.example/login | 302 Found | Dst: 198.51.100.44"
                ),
                "relevance": "key",
                "relevanceNote": "Corroborates that the user visited the lookalike domain and submitted a POST request at 09:24:19 UTC.",
            },
            {
                "id": "EV-02-04",
                "name": "HR & CFO Incident Interview Notes",
                "type": "witness_statement",
                "categoryLabel": "Witness Statement",
                "acquiredAt": "2026-11-17T10:05:00+00:00",
                "source": "Incident Response Intake Log",
                "description": "Statements collected from Layla Hassan and CFO Samir Khoury.",
                "integrityStatus": "Documented",
                "content": (
                    "[Layla Hassan]: 'The email appeared to come from Samir with a 10:00 deadline. I clicked the link and typed my payroll password, then the page just reloaded strangely so I phoned Samir at 09:33.'\n\n"
                    "[Samir Khoury]: 'I was in a board meeting from 08:30 to 09:30 and sent no payroll emails. IT confirmed my Sent Items folder has no such message.'"
                ),
                "relevance": "key",
                "relevanceNote": "Confirms phishing credential entry and verifies the CFO did not initiate the email.",
            },
            {
                "id": "EV-02-05",
                "name": "Baseline Legitimate Internal Email (IT Notice)",
                "type": "email_header",
                "categoryLabel": "Email & Headers",
                "acquiredAt": "2026-11-17T09:50:00+00:00",
                "source": "MX1-MAIL Reference Sample",
                "description": "Authenticated internal IT maintenance announcement sent earlier the same morning.",
                "integrityStatus": "Verified",
                "content": legit_eml,
                "sampleFile": legit_file,
                "relevance": "supporting",
                "relevanceNote": "Provides a clean SPF/DKIM/DMARC baseline for comparison in the Email Header Inspector.",
            },
            {
                "id": "EV-02-06",
                "name": "CFO Mailbox Audit Summary",
                "type": "authentication_log",
                "categoryLabel": "Authentication Log",
                "acquiredAt": "2026-11-17T09:55:00+00:00",
                "source": "Mail Server Audit Log",
                "description": "Sign-in and outbound message summary for s.khoury@crescent-health.example.",
                "integrityStatus": "Verified",
                "content": (
                    "2026-11-17T09:42:00+00:00 | User: s.khoury | IP: 10.12.4.18 (HQ LAN) | MFA: Passed | Status: Success\n"
                    "Outbound messages sent between 08:00 and 09:45 UTC: 0.\n"
                    "Conclusion: No evidence of unauthorized access to s.khoury's mailbox."
                ),
                "relevance": "supporting",
                "relevanceNote": "Rules out compromise of the CFO's real mailbox; confirms external header spoofing.",
            },
            {
                "id": "EV-02-07",
                "name": "Clinic Reception Visitor Sign-In Sheet",
                "type": "document",
                "categoryLabel": "Administrative Record",
                "acquiredAt": "2026-11-17T10:10:00+00:00",
                "source": "Main Clinic Lobby",
                "description": "Routine patient and delivery sign-in log for 17 Nov 2026 morning.",
                "integrityStatus": "Verified",
                "content": "Three scheduled courier deliveries between 08:15 and 09:40 UTC; no visitors accessed IT or HR offices.",
                "relevance": "distractor",
                "relevanceNote": "Physical lobby log unrelated to the external email phishing incident.",
            },
        ],
        "forensicToolsData": {
            "logs": logs,
            "metadataRecords": [
                {
                    "id": "META-02-01",
                    "sourceEvidenceId": "EV-02-01",
                    "filename": phish_file["filename"],
                    "originalMetadata": {
                        "fileType": "RFC 5322 Email Export (.eml.txt)",
                        "fileSizeBytes": phish_file["sizeBytes"],
                        "createdAt": "2026-11-17T09:14:08+00:00",
                        "modifiedAt": "2026-11-17T09:14:08+00:00",
                        "sourceLocation": "MX1-MAIL:/quarantine/2026-11-17/99412.eml",
                        "author": "Claimed: s.khoury@crescent-health.example (Unverified)",
                        "lastModifiedBy": "Mail Gateway Export",
                    },
                    "caseAnnotations": {
                        "collectionMethod": "Raw RFC 5322 export prior to user deletion",
                        "analystObservation": "From header is user-controlled and easily spoofed when DMARC policy is p=none.",
                        "isFictionalAnnotation": True,
                    },
                }
            ],
            "emails": [
                {
                    "id": "EML-02-01",
                    "sourceEvidenceId": "EV-02-01",
                    "subject": "URGENT: Mandatory Payroll Portal Re-Verification Before 10:00 UTC",
                    "headers": {
                        "From": "\"Samir Khoury (CFO)\" <s.khoury@crescent-health.example>",
                        "To": "Layla Hassan <l.hassan@crescent-health.example>",
                        "Reply-To": "payroll-desk@payroll-verify-crescent.example",
                        "Return-Path": "<bounce@payroll-verify-crescent.example>",
                        "Date": "Tue, 17 Nov 2026 09:14:02 +0000",
                        "Message-ID": "<99412.urgent@mail-relay09.payroll-verify-crescent.example>",
                        "Received": [
                            "from mail-relay09.payroll-verify-crescent.example (198.51.100.44) by mx1.crescent-health.example with ESMTPS; Tue, 17 Nov 2026 09:14:08 +0000"
                        ],
                        "SPF": "fail (sender IP 198.51.100.44 not authorized for crescent-health.example)",
                        "DKIM": "none (no cryptographic signature present)",
                        "DMARC": "fail (domain policy p=none allowed delivery to inbox)",
                    },
                    "body": (
                        "Hi Layla,\n"
                        "Please sign in immediately to verify November clinic payroll disbursements at:\n"
                        "https://portal.payroll-verify-crescent.example/login\n"
                        "Failure to confirm before 10:00 UTC will delay staff salaries.\n"
                        "- Samir Khoury, CFO"
                    ),
                },
                {
                    "id": "EML-02-02",
                    "sourceEvidenceId": "EV-02-05",
                    "subject": "Planned Clinic Printer Maintenance Window (Saturday)",
                    "headers": {
                        "From": "IT Service Desk <it-notices@crescent-health.example>",
                        "To": "All Staff <all-staff@crescent-health.example>",
                        "Reply-To": "it-notices@crescent-health.example",
                        "Return-Path": "<it-notices@crescent-health.example>",
                        "Date": "Tue, 17 Nov 2026 08:05:10 +0000",
                        "Message-ID": "<20261117080510.774@crescent-health.example>",
                        "Received": [
                            "from mail-int01.crescent-health.example (10.12.0.25) by mx1.crescent-health.example with ESMTPS; Tue, 17 Nov 2026 08:05:11 +0000"
                        ],
                        "SPF": "pass (internal relay authorized)",
                        "DKIM": "pass (valid RSA signature for crescent-health.example)",
                        "DMARC": "pass (alignment verified)",
                    },
                    "body": "Hello everyone, printer maintenance is scheduled for Saturday 06:00-08:00 UTC.",
                },
            ],
            "sampleFiles": [
                {
                    "id": "FILE-02-01",
                    "label": "Reported Email Export: Suspicious_Payroll_Email.eml.txt",
                    "filename": phish_file["filename"],
                    "path": phish_file["path"],
                    "sourceEvidenceId": "EV-02-01",
                    "expectedSha256": phish_file["sha256"],
                    "sizeBytes": phish_file["sizeBytes"],
                    "description": "Preserved raw email export for integrity hashing.",
                },
                {
                    "id": "FILE-02-02",
                    "label": "Baseline Email Export: Legitimate_IT_Notice.eml.txt",
                    "filename": legit_file["filename"],
                    "path": legit_file["path"],
                    "sourceEvidenceId": "EV-02-05",
                    "expectedSha256": legit_file["sha256"],
                    "sizeBytes": legit_file["sizeBytes"],
                    "description": "Authenticated internal email reference export.",
                },
            ],
            "chainOfCustody": [
                {
                    "exhibitId": "EX-02-A",
                    "evidenceId": "EV-02-01",
                    "itemDescription": "Preserved EML export of reported payroll phishing message",
                    "hasCustodyGap": False,
                    "gapExplanation": "Properly preserved with SHA-256 hash immediately upon intake.",
                    "entries": [
                        {
                            "timestamp": "2026-11-17T09:40:00+00:00",
                            "action": "Exported & Hashed",
                            "fromCustodian": "MX1-MAIL Gateway",
                            "toCustodian": "SOC Analyst R. Tariq",
                            "location": "Crescent SOC",
                            "sealOrHash": phish_file["sha256"][:16] + "...",
                            "notes": "Preserved full headers prior to mailbox purge.",
                        }
                    ],
                }
            ],
        },
        "timelineCandidates": [
            {"id": "TL-02-01", "timestamp": "2026-11-17T09:14:08+00:00", "label": "Spoofed CFO payroll email delivered to l.hassan (SPF/DMARC fail)", "sourceEvidenceId": "EV-02-01", "isKeyEvent": True, "explanation": "Initial phishing delivery."},
            {"id": "TL-02-02", "timestamp": "2026-11-17T09:24:19+00:00", "label": "HR-WS-004 sends POST credentials to portal.payroll-verify-crescent.example", "sourceEvidenceId": "EV-02-03", "isKeyEvent": True, "explanation": "Credential harvesting submission."},
            {"id": "TL-02-03", "timestamp": "2026-11-17T09:27:44+00:00", "label": "External IP 198.51.100.47 logs into LEGACY-PAYROLL-01 as l.hassan", "sourceEvidenceId": "EV-02-02", "isKeyEvent": True, "explanation": "Unauthorized account takeover on legacy portal."},
            {"id": "TL-02-04", "timestamp": "2026-11-17T09:33:10+00:00", "label": "Layla verifies with CFO by phone and alerts Security", "sourceEvidenceId": "EV-02-04", "isKeyEvent": True, "explanation": "Incident discovery and escalation."},
            {"id": "TL-02-05", "timestamp": "2026-11-17T08:05:11+00:00", "label": "Routine IT printer maintenance notice delivered", "sourceEvidenceId": "EV-02-05", "isKeyEvent": False, "explanation": "Benign baseline email, not part of the attack."},
        ],
        "boardConfig": {
            "availableNodes": [
                {"id": "N-02-EXT", "label": "External Domain (payroll-verify-crescent.example)", "type": "email", "evidenceId": "EV-02-01", "x": 110, "y": 90},
                {"id": "N-02-LAYLA", "label": "Layla Hassan (HR-WS-004)", "type": "suspect", "evidenceId": "EV-02-03", "x": 380, "y": 90},
                {"id": "N-02-PORTAL", "label": "LEGACY-PAYROLL-01", "type": "device", "evidenceId": "EV-02-02", "x": 640, "y": 90},
                {"id": "N-02-IP47", "label": "External IP 198.51.100.47", "type": "event", "evidenceId": "EV-02-02", "x": 380, "y": 270},
                {"id": "N-02-SAMIR", "label": "CFO Samir Khoury (Spoofed Identity)", "type": "suspect", "evidenceId": "EV-02-06", "x": 110, "y": 270},
            ],
            "starterNodeIds": ["N-02-EXT", "N-02-LAYLA", "N-02-PORTAL"],
            "expectedLinks": [
                {"from": "N-02-EXT", "to": "N-02-LAYLA", "description": "Delivered spoofed payroll phishing email & received form POST"},
                {"from": "N-02-EXT", "to": "N-02-SAMIR", "description": "Impersonated CFO From address without compromising his mailbox"},
                {"from": "N-02-IP47", "to": "N-02-PORTAL", "description": "Authenticated as l.hassan 3 minutes after phishing POST"},
            ],
        },
        "hints": [
            {"level": 1, "title": "Use the Email Header Inspector", "text": "Compare Return-Path, Reply-To, Message-ID, SPF, DKIM, and DMARC between EV-02-01 and the legitimate IT notice in EV-02-05."},
            {"level": 2, "title": "Check the CFO's Real Account", "text": "EV-02-06 reveals whether Samir Khoury's mailbox actually sent any messages that morning."},
            {"level": 3, "title": "Look for Logging Blind Spots", "text": "Read the bottom line of EV-02-02 carefully — does the legacy portal record which payroll files were viewed or exported?"},
        ],
        "submissionQuestions": {
            "whatHappened": {
                "prompt": "What happened in this incident?",
                "options": [
                    {"id": "a", "text": "CFO Samir Khoury's mailbox was hijacked and used to send internal phishing links."},
                    {"id": "b", "text": "An external spoofed phishing email impersonating the CFO bypassed delivery because DMARC was set to p=none; Layla submitted credentials on a lookalike site, enabling an external login to LEGACY-PAYROLL-01."},
                    {"id": "c", "text": "The IT Service Desk maintenance email contained a phishing payload."},
                    {"id": "d", "text": "No compromise occurred because Layla reported the email within 20 minutes."},
                ],
                "correctOptionId": "b",
            },
            "plausibleExplanation": {
                "prompt": "Why was the spoofed email able to reach Layla's inbox despite failing authentication checks?",
                "options": [
                    {"id": "a", "text": "SPF and DKIM passed because the attacker used an internal IP address."},
                    {"id": "b", "text": "Although SPF failed and DKIM was absent, the organization's DMARC policy was configured to p=none (monitor only), so the gateway still delivered the spoofed From header."},
                    {"id": "c", "text": "Email headers cannot be inspected by receiving mail servers."},
                    {"id": "d", "text": "Layla manually whitelisted payroll-verify-crescent.example."},
                ],
                "correctOptionId": "b",
            },
            "evidenceSufficiency": {
                "prompt": "Is the available evidence sufficient to confirm whether payroll records were downloaded during the 4-minute unauthorized session?",
                "options": [
                    {"id": "full", "text": "Yes — the portal login proves all employee salaries were stolen."},
                    {"id": "partial", "text": "Partially — unauthorized account access is confirmed, but lack of page-view and export logging on LEGACY-PAYROLL-01 means data exposure cannot be confirmed or ruled out."},
                    {"id": "none", "text": "No — there is no evidence of any unauthorized login."},
                ],
                "correctOptionId": "partial",
            },
            "uncertainties": {
                "prompt": "Select all remaining uncertainties documented in the case evidence:",
                "options": [
                    {"id": "u1", "text": "LEGACY-PAYROLL-01 lacked granular view/export logging, so exact actions during the 4-minute session are unknown."},
                    {"id": "u2", "text": "Whether the external actor reused the harvested password on other services is not yet confirmed from these logs alone."},
                    {"id": "u3", "text": "Whether CFO Samir Khoury's email address appeared in the From header."},
                ],
                "correctOptionIds": ["u1", "u2"],
            },
            "defensiveActions": {
                "prompt": "Select the highest-priority defensive improvements:",
                "options": [
                    {"id": "d1", "text": "Reset l.hassan's credentials immediately, revoke active sessions, and enforce MFA on LEGACY-PAYROLL-01."},
                    {"id": "d2", "text": "Transition DMARC from p=none to p=quarantine or p=reject after verifying legitimate senders."},
                    {"id": "d3", "text": "Enable detailed audit logging for data views and exports on the payroll portal."},
                    {"id": "d4", "text": "Delete the phishing email permanently without preserving headers or logs."},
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
            "keyEvidenceIds": ["EV-02-01", "EV-02-02", "EV-02-03", "EV-02-04", "EV-02-06"],
            "distractorEvidenceIds": ["EV-02-07"],
            "expectedTimelineOrder": ["TL-02-01", "TL-02-02", "TL-02-03", "TL-02-04"],
            "expectedBoardPairs": [
                ["N-02-EXT", "N-02-LAYLA"],
                ["N-02-EXT", "N-02-SAMIR"],
                ["N-02-IP47", "N-02-PORTAL"],
            ],
        },
        "solution": {
            "headline": "External Header Spoofing & Phishing Compromise of Legacy Payroll Account",
            "walkthrough": [
                "Inspecting EV-02-01 shows From: s.khoury@crescent-health.example, while Return-Path, Reply-To, and Message-ID belong to payroll-verify-crescent.example and SPF/DMARC failed.",
                "CFO mailbox logs (EV-02-06) confirm zero outbound emails from Samir Khoury, ruling out CFO account compromise.",
                "Proxy logs (EV-02-03) record Layla submitting a POST request at 09:24:19 UTC, followed 3 minutes later by an external password-only login from 198.51.100.47 on LEGACY-PAYROLL-01 (EV-02-02).",
                "Because LEGACY-PAYROLL-01 did not log granular record views or exports, investigators must clearly document the uncertainty around potential payroll data viewing during the 4-minute session.",
            ],
            "alternativeExplanationsConsidered": [
                "Compromised CFO mailbox — ruled out by EV-02-06 and failed external SPF/Received chain.",
                "Benign VPN access by Layla — contradicted by her statement and simultaneous HQ workstation session.",
            ],
            "evidenceLimitations": [
                "No page-view or export audit logs exist on LEGACY-PAYROLL-01.",
                "Header fields such as Display Name and From can be forged and must be cross-checked with Received hops and authentication results.",
            ],
            "learningRecommendations": [
                "Always inspect Return-Path, Received hops, SPF, DKIM, and DMARC together rather than trusting the From display header.",
                "Recognize when missing application logs limit impact assessment.",
            ],
        },
    }


def build_case_03(evidence_dir: Path) -> dict[str, Any]:
    """Case 03: Midnight Login (Beginner-Intermediate)."""
    case_id = "case-03"

    sim_file = write_sample_file(
        evidence_dir,
        case_id,
        "Grid_Simulation_Params.txt",
        (
            "AL-NOOR ENERGY RESEARCH LAB (FICTIONAL DATASET)\n"
            "File: Grid_Simulation_Params.txt\n"
            "Project: Solar Storage Load Balancing Model v2.4\n"
            "Inverter Efficiency Target: 97.4%\n"
            "Peak Load Window: 13:00-16:30 UTC+03:00\n"
        ),
    )

    logs = [
        {
            "id": "LOG-03-01",
            "timestamp": "2026-11-20T23:55:10+03:00",
            "user": "m.qasim",
            "device": "VPN-GW-01",
            "eventType": "VPN Logon",
            "outcome": "Success",
            "details": "Authenticated from residential ISP 192.0.2.31 (MFA Push Approved); authorized overtime ticket #OT-882.",
            "sourceEvidenceId": "EV-03-05",
        },
        {
            "id": "LOG-03-02",
            "timestamp": "2026-11-21T00:15:00+03:00",
            "user": "svc_backup",
            "device": "RES-SRV-02",
            "eventType": "Service Logon",
            "outcome": "Success",
            "details": "Automated backup agent from internal host 10.20.4.15 per change ticket CHG-2026-412.",
            "sourceEvidenceId": "EV-03-04",
        },
        {
            "id": "LOG-03-03",
            "timestamp": "2026-11-21T00:28:12+03:00",
            "user": "r.haddad",
            "device": "VPN-GW-01",
            "eventType": "VPN Logon",
            "outcome": "Failure",
            "details": "Invalid password from external IP 203.0.113.84 (Attempt 1/4).",
            "sourceEvidenceId": "EV-03-01",
        },
        {
            "id": "LOG-03-04",
            "timestamp": "2026-11-21T00:29:45+03:00",
            "user": "r.haddad",
            "device": "VPN-GW-01",
            "eventType": "VPN Logon",
            "outcome": "Failure",
            "details": "Invalid password from external IP 203.0.113.84 (Attempt 3/4).",
            "sourceEvidenceId": "EV-03-01",
        },
        {
            "id": "LOG-03-05",
            "timestamp": "2026-11-21T00:34:06+03:00",
            "user": "r.haddad",
            "device": "VPN-GW-01",
            "eventType": "VPN Logon",
            "outcome": "Success",
            "details": "Legacy PPTP fallback profile accepted password without MFA from 203.0.113.84.",
            "sourceEvidenceId": "EV-03-01",
        },
        {
            "id": "LOG-03-06",
            "timestamp": "2026-11-21T00:41:29+03:00",
            "user": "r.haddad",
            "device": "RES-SRV-02",
            "eventType": "File Read",
            "outcome": "Success",
            "details": "Downloaded Grid_Simulation_Params.txt over SMB from VPN tunnel IP 10.20.99.14.",
            "sourceEvidenceId": "EV-03-02",
        },
        {
            "id": "LOG-03-07",
            "timestamp": "2026-11-21T01:02:18+03:00",
            "user": "r.haddad",
            "device": "VPN-GW-01",
            "eventType": "VPN Logoff",
            "outcome": "Info",
            "details": "Session terminated from 203.0.113.84 (total duration 28m 12s).",
            "sourceEvidenceId": "EV-03-01",
        },
    ]
    log_export = write_sample_file(evidence_dir, case_id, "Midnight_Auth_Export.log", format_log_table_text(logs))

    return {
        "id": case_id,
        "number": "03",
        "title": "Midnight Login",
        "subtitle": "After-Hours Authentication Triage & Alternative Explanations",
        "isTutorial": False,
        "difficulty": "Beginner",
        "estimatedMinutes": 20,
        "organization": {
            "name": "Al-Noor Energy Research Lab",
            "domain": "alnoor-energy.example",
            "sector": "Renewable Energy Research",
            "fictionalNotice": "Synthetic research lab scenario for digital forensics education.",
        },
        "timezone": "UTC+03:00",
        "timezoneOffset": "+03:00",
        "incidentDate": "2026-11-21",
        "summary": "Three different accounts authenticated outside normal working hours — separate benign maintenance and approved overtime from genuine unauthorized access.",
        "briefing": (
            "Al-Noor Energy Research Lab's SIEM raised an after-hours authentication alert covering 23:50 on 20 November "
            "through 01:15 UTC+03:00 on 21 November 2026. Three accounts appeared in the alert window: m.qasim, svc_backup, "
            "and r.haddad. Do not assume every midnight login is malicious! Correlate authentication logs, file access records, "
            "change tickets, and HR travel schedules to isolate which session was unauthorized and evaluate alternative explanations."
        ),
        "learningTopics": [
            "Authentication Log Triage",
            "Access Records",
            "False-Positive Filtering",
            "Alternative Explanations",
        ],
        "objectives": [
            {"id": "obj-03-1", "text": "Separate legitimate scheduled/approved after-hours logins from anomalous authentication.", "relatedEvidenceIds": ["EV-03-01", "EV-03-04", "EV-03-05"]},
            {"id": "obj-03-2", "text": "Evaluate whether Dr. Rami Haddad could plausibly have logged in himself at 00:34 UTC+03:00.", "relatedEvidenceIds": ["EV-03-01", "EV-03-03"]},
            {"id": "obj-03-3", "text": "Identify which research file was accessed during the suspicious VPN session.", "relatedEvidenceIds": ["EV-03-02"]},
        ],
        "suspects": [
            {
                "id": "SUS-03-RAMI",
                "name": "Dr. Rami Haddad",
                "role": "Lead Grid Modeling Researcher",
                "account": "r.haddad",
                "device": "RES-LAP-12",
                "department": "Grid Systems",
                "background": "Primary author of Grid_Simulation_Params.txt.",
                "alibiOrContext": "Scheduled on an international flight without inflight internet from 22:45 to 04:30 UTC+03:00.",
            },
            {
                "id": "SUS-03-MAHA",
                "name": "Maha Qasim",
                "role": "Energy Data Analyst",
                "account": "m.qasim",
                "device": "RES-LAP-07",
                "department": "Analytics",
                "background": "Logged in via VPN at 23:55 UTC+03:00.",
                "alibiOrContext": "Had written manager approval (#OT-882) to finish a morning presentation and passed MFA.",
            },
            {
                "id": "SUS-03-EXT",
                "name": "Unknown Actor at 203.0.113.84",
                "role": "External Unverified Source",
                "account": "Used r.haddad via legacy VPN fallback",
                "device": "External IP 203.0.113.84",
                "department": "External",
                "background": "Submitted three failed password attempts before succeeding on a legacy non-MFA VPN profile.",
                "alibiOrContext": "Source of the compromised password is not established in the VPN logs.",
            },
        ],
        "evidence": [
            {
                "id": "EV-03-01",
                "name": "VPN Gateway Authentication Log (VPN-GW-01)",
                "type": "authentication_log",
                "categoryLabel": "Authentication Log",
                "acquiredAt": "2026-11-21T07:30:00+03:00",
                "source": "VPN-GW-01 RADIUS Export",
                "description": "Failed and successful remote VPN authentication events during the midnight alert window.",
                "integrityStatus": "Verified",
                "content": (
                    "2026-11-21T00:28:12+03:00 | FAIL | r.haddad | Src: 203.0.113.84 | Reason: Bad Password\n"
                    "2026-11-21T00:29:45+03:00 | FAIL | r.haddad | Src: 203.0.113.84 | Reason: Bad Password\n"
                    "2026-11-21T00:34:06+03:00 | SUCCESS | r.haddad | Src: 203.0.113.84 | Profile: Legacy-PPTP-Fallback (MFA Disabled) | Tunnel IP: 10.20.99.14\n"
                    "2026-11-21T01:02:18+03:00 | LOGOFF | r.haddad | Src: 203.0.113.84"
                ),
                "sampleFile": log_export,
                "relevance": "key",
                "relevanceNote": "Shows repeated failures followed by a non-MFA legacy VPN login from external IP 203.0.113.84.",
            },
            {
                "id": "EV-03-02",
                "name": "Research File Server Access Log (RES-SRV-02)",
                "type": "file_access_record",
                "categoryLabel": "File Access Record",
                "acquiredAt": "2026-11-21T07:35:00+03:00",
                "source": "RES-SRV-02 SMB Audit",
                "description": "File reads on RES-SRV-02 between 00:00 and 01:30 UTC+03:00.",
                "integrityStatus": "Verified",
                "content": (
                    "2026-11-21T00:41:29+03:00 | READ | User: r.haddad | Client IP: 10.20.99.14 (VPN Pool) | File: \\\\RES-SRV-02\\Projects\\Grid_Simulation_Params.txt\n"
                    "No files were modified or deleted during the session."
                ),
                "sampleFile": sim_file,
                "relevance": "key",
                "relevanceNote": "Links the VPN tunnel IP 10.20.99.14 directly to reading Grid_Simulation_Params.txt.",
            },
            {
                "id": "EV-03-03",
                "name": "HR Travel Itinerary & Witness Confirmation",
                "type": "witness_statement",
                "categoryLabel": "Witness & HR Record",
                "acquiredAt": "2026-11-21T08:10:00+03:00",
                "source": "HR Travel Desk & Dr. Haddad",
                "description": "Flight itinerary and statement confirming Dr. Haddad was airborne without connectivity.",
                "integrityStatus": "Documented",
                "content": (
                    "Flight Itinerary (Booking #ANR-559): Departed 2026-11-20T22:45+03:00, Landed 2026-11-21T04:30+03:00 (Carrier notes: no inflight Wi-Fi on regional aircraft).\n"
                    "[Dr. Rami Haddad]: 'My laptop stayed powered off in my carry-on bag the entire flight. I did not connect to VPN and I never received an MFA prompt.'"
                ),
                "relevance": "key",
                "relevanceNote": "Rules out the benign alternative explanation that Dr. Haddad was simply working late.",
            },
            {
                "id": "EV-03-04",
                "name": "IT Change Ticket CHG-2026-412 (Backup Schedule)",
                "type": "document",
                "categoryLabel": "Change Record",
                "acquiredAt": "2026-11-21T07:45:00+03:00",
                "source": "IT Service Management Portal",
                "description": "Approved recurring maintenance ticket for svc_backup.",
                "integrityStatus": "Verified",
                "content": (
                    "Ticket: CHG-2026-412 | Approved: Yes\n"
                    "Account: svc_backup | Authorized Source: 10.20.4.15 | Schedule: Daily 00:15 UTC+03:00\n"
                    "Scope: Read-only backup of RES-SRV-02."
                ),
                "relevance": "supporting",
                "relevanceNote": "Explains the 00:15 svc_backup login as expected benign maintenance.",
            },
            {
                "id": "EV-03-05",
                "name": "Overtime Authorization Email (m.qasim)",
                "type": "email_header",
                "categoryLabel": "Email Record",
                "acquiredAt": "2026-11-21T07:50:00+03:00",
                "source": "Lab Mail Archive",
                "description": "Authenticated manager approval for Maha Qasim's late-night VPN session.",
                "integrityStatus": "Verified",
                "content": (
                    "From: Director S. Al-Thani <s.althani@alnoor-energy.example>\n"
                    "To: Maha Qasim <m.qasim@alnoor-energy.example>\n"
                    "SPF: pass | DKIM: pass | DMARC: pass\n"
                    "Body: Approved (#OT-882) to connect tonight around midnight to finalize the morning energy chart slides."
                ),
                "relevance": "distractor",
                "relevanceNote": "Legitimate MFA-verified employee overtime; serves as a false-positive test.",
            },
        ],
        "forensicToolsData": {
            "logs": logs,
            "metadataRecords": [
                {
                    "id": "META-03-01",
                    "sourceEvidenceId": "EV-03-02",
                    "filename": sim_file["filename"],
                    "originalMetadata": {
                        "fileType": "Plain Text Research Model (.txt)",
                        "fileSizeBytes": sim_file["sizeBytes"],
                        "createdAt": "2026-10-14T11:00:00+03:00",
                        "modifiedAt": "2026-11-19T15:20:00+03:00",
                        "sourceLocation": "\\\\RES-SRV-02\\Projects\\Grid_Simulation_Params.txt",
                        "author": "Dr. Rami Haddad (r.haddad)",
                        "lastModifiedBy": "Dr. Rami Haddad (r.haddad)",
                    },
                    "caseAnnotations": {
                        "collectionMethod": "Read-only hash snapshot of target file",
                        "analystObservation": "File was read over SMB at 00:41:29; no modification timestamp change occurred.",
                        "isFictionalAnnotation": True,
                    },
                }
            ],
            "emails": [
                {
                    "id": "EML-03-01",
                    "sourceEvidenceId": "EV-03-05",
                    "subject": "Re: Overtime VPN Approval #OT-882",
                    "headers": {
                        "From": "Director S. Al-Thani <s.althani@alnoor-energy.example>",
                        "To": "Maha Qasim <m.qasim@alnoor-energy.example>",
                        "Reply-To": "s.althani@alnoor-energy.example",
                        "Return-Path": "<s.althani@alnoor-energy.example>",
                        "Date": "Fri, 20 Nov 2026 16:40:00 +0300",
                        "Message-ID": "<ot882.20261120@alnoor-energy.example>",
                        "Received": ["from mail01.alnoor-energy.example (10.20.1.10) by mx.alnoor-energy.example; Fri, 20 Nov 2026 16:40:02 +0300"],
                        "SPF": "pass",
                        "DKIM": "pass",
                        "DMARC": "pass",
                    },
                    "body": "Approved (#OT-882) to connect tonight around midnight to finalize the morning energy chart slides.",
                }
            ],
            "sampleFiles": [
                {
                    "id": "FILE-03-01",
                    "label": "Research File: Grid_Simulation_Params.txt",
                    "filename": sim_file["filename"],
                    "path": sim_file["path"],
                    "sourceEvidenceId": "EV-03-02",
                    "expectedSha256": sim_file["sha256"],
                    "sizeBytes": sim_file["sizeBytes"],
                    "description": "Target research parameter file accessed during the 00:41 VPN session.",
                },
                {
                    "id": "FILE-03-02",
                    "label": "Auth Export: Midnight_Auth_Export.log",
                    "filename": log_export["filename"],
                    "path": log_export["path"],
                    "sourceEvidenceId": "EV-03-01",
                    "expectedSha256": log_export["sha256"],
                    "sizeBytes": log_export["sizeBytes"],
                    "description": "Consolidated authentication log export for Case 03.",
                },
            ],
            "chainOfCustody": [
                {
                    "exhibitId": "EX-03-A",
                    "evidenceId": "EV-03-01",
                    "itemDescription": "VPN-GW-01 & RES-SRV-02 Consolidated Authentication Export",
                    "hasCustodyGap": False,
                    "gapExplanation": "Custody and hashes verified.",
                    "entries": [
                        {
                            "timestamp": "2026-11-21T07:30:00+03:00",
                            "action": "Collected & Hashed",
                            "fromCustodian": "SIEM Archive",
                            "toCustodian": "Analyst N. Al-Sulaiti",
                            "location": "Al-Noor SOC",
                            "sealOrHash": log_export["sha256"][:16] + "...",
                            "notes": "Read-only export verified.",
                        }
                    ],
                }
            ],
        },
        "timelineCandidates": [
            {"id": "TL-03-01", "timestamp": "2026-11-21T00:28:12+03:00", "label": "Failed VPN login attempts for r.haddad from 203.0.113.84 begin", "sourceEvidenceId": "EV-03-01", "isKeyEvent": True, "explanation": "Password guessing / credential stuffing attempts."},
            {"id": "TL-03-02", "timestamp": "2026-11-21T00:34:06+03:00", "label": "Successful non-MFA legacy VPN login as r.haddad from 203.0.113.84", "sourceEvidenceId": "EV-03-01", "isKeyEvent": True, "explanation": "Unauthorized access via legacy PPTP profile."},
            {"id": "TL-03-03", "timestamp": "2026-11-21T00:41:29+03:00", "label": "Grid_Simulation_Params.txt read via VPN tunnel IP 10.20.99.14", "sourceEvidenceId": "EV-03-02", "isKeyEvent": True, "explanation": "Target research file accessed during suspicious session."},
            {"id": "TL-03-04", "timestamp": "2026-11-21T01:02:18+03:00", "label": "Suspicious VPN session from 203.0.113.84 logs off", "sourceEvidenceId": "EV-03-01", "isKeyEvent": True, "explanation": "End of 28-minute unauthorized session."},
            {"id": "TL-03-05", "timestamp": "2026-11-21T00:15:00+03:00", "label": "Scheduled svc_backup login per CHG-2026-412", "sourceEvidenceId": "EV-03-04", "isKeyEvent": False, "explanation": "Authorized daily backup."},
            {"id": "TL-03-06", "timestamp": "2026-11-20T23:55:10+03:00", "label": "Approved MFA overtime login by m.qasim", "sourceEvidenceId": "EV-03-05", "isKeyEvent": False, "explanation": "Benign authorized overtime."},
        ],
        "boardConfig": {
            "availableNodes": [
                {"id": "N-03-IP84", "label": "External IP 203.0.113.84", "type": "event", "evidenceId": "EV-03-01", "x": 110, "y": 100},
                {"id": "N-03-VPN", "label": "VPN-GW-01 (Legacy Non-MFA Profile)", "type": "device", "evidenceId": "EV-03-01", "x": 370, "y": 100},
                {"id": "N-03-RAMI", "label": "Account r.haddad (Owner Airborne)", "type": "suspect", "evidenceId": "EV-03-03", "x": 370, "y": 280},
                {"id": "N-03-FILE", "label": "Grid_Simulation_Params.txt", "type": "document", "evidenceId": "EV-03-02", "x": 640, "y": 100},
                {"id": "N-03-MAHA", "label": "m.qasim (Approved Overtime)", "type": "suspect", "evidenceId": "EV-03-05", "x": 640, "y": 280},
            ],
            "starterNodeIds": ["N-03-IP84", "N-03-VPN", "N-03-FILE"],
            "expectedLinks": [
                {"from": "N-03-IP84", "to": "N-03-VPN", "description": "Authenticated after failed attempts via legacy non-MFA profile"},
                {"from": "N-03-VPN", "to": "N-03-RAMI", "description": "Used r.haddad credentials while Dr. Haddad was airborne"},
                {"from": "N-03-VPN", "to": "N-03-FILE", "description": "Read Grid_Simulation_Params.txt over tunnel 10.20.99.14"},
            ],
        },
        "hints": [
            {"level": 1, "title": "Filter Out Authorized Activity", "text": "Check EV-03-04 (change ticket) and EV-03-05 (overtime email) before investigating all three accounts."},
            {"level": 2, "title": "Check Why No MFA Prompt Fired", "text": "Look closely at the VPN profile used at 00:34:06 in EV-03-01."},
            {"level": 3, "title": "Verify the Account Owner's Location", "text": "EV-03-03 shows Dr. Haddad was on a no-Wi-Fi flight during the entire login window."},
        ],
        "submissionQuestions": {
            "whatHappened": {
                "prompt": "Which summary accurately characterizes the midnight authentication activity?",
                "options": [
                    {"id": "a", "text": "All three midnight logins (m.qasim, svc_backup, r.haddad) were coordinated unauthorized intrusions."},
                    {"id": "b", "text": "m.qasim and svc_backup were legitimate authorized sessions, whereas r.haddad's account was accessed without authorization from 203.0.113.84 via a legacy non-MFA VPN profile while Dr. Haddad was on a flight."},
                    {"id": "c", "text": "Dr. Haddad secretly logged in from the airplane to download research files."},
                    {"id": "d", "text": "The SIEM alert was entirely a false positive caused by svc_backup."},
                ],
                "correctOptionId": "b",
            },
            "plausibleExplanation": {
                "prompt": "What is the most plausible explanation for how 203.0.113.84 authenticated as r.haddad?",
                "options": [
                    {"id": "a", "text": "Credential stuffing or guessed/leaked password succeeded against a legacy non-MFA VPN fallback profile, though the original credential exposure source is not yet proven."},
                    {"id": "b", "text": "Dr. Haddad must have intentionally shared his password with an external party."},
                    {"id": "c", "text": "Maha Qasim used Dr. Haddad's password from her residential IP."},
                    {"id": "d", "text": "The backup agent svc_backup corrupted the VPN logs."},
                ],
                "correctOptionId": "a",
            },
            "evidenceSufficiency": {
                "prompt": "Is the available evidence sufficient to determine who controls 203.0.113.84 or how the password was originally obtained?",
                "options": [
                    {"id": "full", "text": "Yes — the IP address alone identifies the exact individual responsible."},
                    {"id": "partial", "text": "Partially — unauthorized account access and file reading are clearly proven, but external actor attribution and how the password leaked remain undetermined."},
                    {"id": "none", "text": "No — there is insufficient evidence of any unauthorized login."},
                ],
                "correctOptionId": "partial",
            },
            "uncertainties": {
                "prompt": "Select all remaining uncertainties supported by the evidence:",
                "options": [
                    {"id": "u1", "text": "How the external actor originally obtained or guessed r.haddad's password is unknown from VPN logs alone."},
                    {"id": "u2", "text": "IP address 203.0.113.84 alone does not prove the real-world identity of the external user (could be a proxy or VPN)."},
                    {"id": "u3", "text": "Whether svc_backup had an approved change ticket."},
                ],
                "correctOptionIds": ["u1", "u2"],
            },
            "defensiveActions": {
                "prompt": "Select the highest-priority defensive recommendations:",
                "options": [
                    {"id": "d1", "text": "Disable the legacy non-MFA PPTP VPN fallback profile immediately and enforce MFA across all remote access."},
                    {"id": "d2", "text": "Force an immediate password reset for r.haddad and review account lockout thresholds."},
                    {"id": "d3", "text": "Audit whether any other accounts used the legacy VPN fallback profile."},
                    {"id": "d4", "text": "Block Maha Qasim's account despite her approved overtime ticket."},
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
            "keyEvidenceIds": ["EV-03-01", "EV-03-02", "EV-03-03", "EV-03-04"],
            "distractorEvidenceIds": ["EV-03-05"],
            "expectedTimelineOrder": ["TL-03-01", "TL-03-02", "TL-03-03", "TL-03-04"],
            "expectedBoardPairs": [
                ["N-03-IP84", "N-03-VPN"],
                ["N-03-VPN", "N-03-RAMI"],
                ["N-03-VPN", "N-03-FILE"],
            ],
        },
        "solution": {
            "headline": "Unauthorized Legacy-VPN Access Masked Amid Legitimate After-Hours Activity",
            "walkthrough": [
                "Triage separates two benign after-hours logins: m.qasim (approved overtime #OT-882 with MFA) and svc_backup (daily CHG-2026-412 from internal host 10.20.4.15).",
                "In contrast, r.haddad experienced failed logins from external IP 203.0.113.84 starting at 00:28:12 before succeeding at 00:34:06 via a legacy non-MFA PPTP profile.",
                "HR flight records (EV-03-03) verify Dr. Haddad was airborne without internet connectivity, ruling out legitimate late-night work.",
                "At 00:41:29, tunnel IP 10.20.99.14 read Grid_Simulation_Params.txt from RES-SRV-02.",
            ],
            "alternativeExplanationsConsidered": [
                "Dr. Haddad working late while traveling — ruled out by flight schedule and lack of inflight Wi-Fi.",
                "Backup job triggering false alert — explains svc_backup only, not the external IP login.",
            ],
            "evidenceLimitations": [
                "External IP address cannot identify an individual without external ISP/legal records.",
                "Root cause of password compromise (reuse, phishing, or weak password) requires further review.",
            ],
            "learningRecommendations": [
                "Always baseline normal scheduled jobs and approved work before escalating alerts.",
                "Legacy authentication fallbacks frequently bypass modern MFA controls.",
            ],
        },
    }


def build_case_04(evidence_dir: Path) -> dict[str, Any]:
    """Case 04: The Silent USB (Intermediate)."""
    case_id = "case-04"

    spec_text = (
        "OASIS ARCHITECTURAL STUDIO (FICTIONAL TENDER DOCUMENT)\n"
        "Project: Al-Waha Civic Pavilion Structural Specification v5\n"
        "Bid Reference: TENDER-2026-091\n"
        "Estimated Steel Frame Span: 64m Cantilever\n"
        "Confidentiality: Restricted to Principal Architects\n"
    )
    spec_file = write_sample_file(evidence_dir, case_id, "Civic_Pavilion_Structural_Spec.txt", spec_text)
    usb_recovered = write_sample_file(evidence_dir, case_id, "Verbatim_Recovered_Spec.txt", spec_text)
    texture_file = write_sample_file(
        evidence_dir,
        case_id,
        "Stone_Textures_Ref.txt",
        "OASIS STUDIO MATERIAL CATALOG (NON-SENSITIVE)\nLimestone_04, Sandstone_11, Travertine_02.\n",
    )

    logs = [
        {
            "id": "LOG-04-01",
            "timestamp": "2026-11-24T13:15:08+03:00",
            "user": "k.salem",
            "device": "CAD-WS-09",
            "eventType": "USB Device Mount",
            "outcome": "Success",
            "details": "SanDisk Cruzer Blade (Serial: SDC-4402B-SIM) mounted as E:.",
            "sourceEvidenceId": "EV-04-01",
        },
        {
            "id": "LOG-04-02",
            "timestamp": "2026-11-24T13:17:40+03:00",
            "user": "k.salem",
            "device": "CAD-WS-09",
            "eventType": "File Copy",
            "outcome": "Success",
            "details": "Copied Stone_Textures_Ref.txt FROM E:\\VendorPack TO C:\\Studio\\Textures (inbound read only).",
            "sourceEvidenceId": "EV-04-02",
        },
        {
            "id": "LOG-04-03",
            "timestamp": "2026-11-24T13:21:00+03:00",
            "user": "k.salem",
            "device": "CAD-WS-09",
            "eventType": "USB Device Eject",
            "outcome": "Success",
            "details": "SanDisk Cruzer Blade (Serial: SDC-4402B-SIM) ejected cleanly.",
            "sourceEvidenceId": "EV-04-01",
        },
        {
            "id": "LOG-04-04",
            "timestamp": "2026-11-24T16:35:12+03:00",
            "user": "y.darwish",
            "device": "CAD-WS-09",
            "eventType": "Interactive Logon",
            "outcome": "Success",
            "details": "Logged into shared CAD plotting workstation while k.salem was in Client Review Room B (16:00-17:15).",
            "sourceEvidenceId": "EV-04-03",
        },
        {
            "id": "LOG-04-05",
            "timestamp": "2026-11-24T16:40:25+03:00",
            "user": "y.darwish",
            "device": "CAD-WS-09",
            "eventType": "USB Device Mount",
            "outcome": "Success",
            "details": "Verbatim Store'n'Go (Serial: VBM-9917X-SIM) mounted as E:.",
            "sourceEvidenceId": "EV-04-01",
        },
        {
            "id": "LOG-04-06",
            "timestamp": "2026-11-24T16:44:02+03:00",
            "user": "y.darwish",
            "device": "CAD-WS-09",
            "eventType": "File Copy",
            "outcome": "Success",
            "details": "Copied Civic_Pavilion_Structural_Spec.txt TO E:\\Drafts\\Civic_Pavilion_Structural_Spec.txt.",
            "sourceEvidenceId": "EV-04-02",
        },
        {
            "id": "LOG-04-07",
            "timestamp": "2026-11-24T16:46:19+03:00",
            "user": "y.darwish",
            "device": "CAD-WS-09",
            "eventType": "USB Device Eject",
            "outcome": "Success",
            "details": "Verbatim Store'n'Go (Serial: VBM-9917X-SIM) ejected after 5m 54s.",
            "sourceEvidenceId": "EV-04-01",
        },
    ]

    return {
        "id": case_id,
        "number": "04",
        "title": "The Silent USB",
        "subtitle": "Correlating Dual Removable Media Devices on a Shared CAD Workstation",
        "isTutorial": False,
        "difficulty": "Intermediate",
        "estimatedMinutes": 20,
        "organization": {
            "name": "Oasis Architectural Studio",
            "domain": "oasis-arch.example",
            "sector": "Architecture & Civil Design",
            "fictionalNotice": "All studio files, USB serial numbers, and staff names are fictional.",
        },
        "timezone": "UTC+03:00",
        "timezoneOffset": "+03:00",
        "incidentDate": "2026-11-24",
        "summary": "Two different USB drives connected to the same CAD workstation on the afternoon confidential civic tender files were copied.",
        "briefing": (
            "Oasis Architectural Studio received an industry rumor that details from its confidential Al-Waha Civic Pavilion "
            "tender specification might have leaked. IT noticed USB activity on shared workstation CAD-WS-09 and flagged "
            "Senior Architect Karim Salem because he plugged in a SanDisk USB drive at 13:15. Investigate all USB device serial "
            "numbers, file transfer directions, user logon records, and studio schedules to determine which USB device copied "
            "confidential data — and what endpoint logs can and cannot prove about the rumor."
        ),
        "learningTopics": [
            "USB Serial Number Correlation",
            "Transfer Direction Analysis",
            "File Access History",
            "Scope Limits of Endpoint Evidence",
        ],
        "objectives": [
            {"id": "obj-04-1", "text": "Distinguish between the two USB devices connected to CAD-WS-09 by serial number and timestamp.", "relatedEvidenceIds": ["EV-04-01", "EV-04-02"]},
            {"id": "obj-04-2", "text": "Correlate interactive user logon records with each USB mount window.", "relatedEvidenceIds": ["EV-04-01", "EV-04-03"]},
            {"id": "obj-04-3", "text": "Verify the SHA-256 hash of the recovered Verbatim copy against the original tender specification.", "relatedEvidenceIds": ["EV-04-04"]},
            {"id": "obj-04-4", "text": "Recognize that local USB copy logs do not by themselves prove external transmission to a competitor.", "relatedEvidenceIds": ["EV-04-05"]},
        ],
        "suspects": [
            {
                "id": "SUS-04-KARIM",
                "name": "Karim Salem",
                "role": "Senior Architect",
                "account": "k.salem",
                "device": "CAD-WS-09 (Shared)",
                "department": "Design Leadership",
                "background": "Connected SanDisk Cruzer (SDC-4402B-SIM) at 13:15 to load material textures.",
                "alibiOrContext": "Was presenting in Client Review Room B from 16:00 to 17:15 UTC+03:00.",
            },
            {
                "id": "SUS-04-YOUSSEF",
                "name": "Youssef Darwish",
                "role": "Junior CAD Drafter",
                "account": "y.darwish",
                "device": "CAD-WS-09 (Shared)",
                "department": "Drafting",
                "background": "Logged into CAD-WS-09 at 16:35 to plot drawings; mounted Verbatim USB (VBM-9917X-SIM).",
                "alibiOrContext": "Claims he only copied a public drawing to work from home; had no authorization to copy tender specs.",
            },
        ],
        "evidence": [
            {
                "id": "EV-04-01",
                "name": "USB Device History Registry Export (CAD-WS-09)",
                "type": "usb_record",
                "categoryLabel": "USB Record",
                "acquiredAt": "2026-11-25T09:00:00+03:00",
                "source": "CAD-WS-09 USBSTOR & MountPoints2",
                "description": "Two distinct USB mass storage devices mounted on CAD-WS-09 on 24 Nov 2026.",
                "integrityStatus": "Verified",
                "content": (
                    "1) SanDisk Cruzer Blade | Serial: SDC-4402B-SIM | Mount: 13:15:08 | Eject: 13:21:00 | User: k.salem\n"
                    "2) Verbatim Store'n'Go | Serial: VBM-9917X-SIM | Mount: 16:40:25 | Eject: 16:46:19 | User: y.darwish"
                ),
                "relevance": "key",
                "relevanceNote": "Proves two separate USB devices with unique serial numbers were connected at different times under different users.",
            },
            {
                "id": "EV-04-02",
                "name": "Workstation File Transfer Audit (CAD-WS-09)",
                "type": "file_access_record",
                "categoryLabel": "File Access Record",
                "acquiredAt": "2026-11-25T09:10:00+03:00",
                "source": "Endpoint File Monitor",
                "description": "File copy direction and target paths for removable volume E:.",
                "integrityStatus": "Verified",
                "content": (
                    "2026-11-24T13:17:40+03:00 | INBOUND  | k.salem   | E:\\VendorPack\\Stone_Textures_Ref.txt -> C:\\Studio\\Textures\\Stone_Textures_Ref.txt\n"
                    "2026-11-24T16:44:02+03:00 | OUTBOUND | y.darwish | \\\\CAD-SRV-01\\Tenders\\Civic_Pavilion_Structural_Spec.txt -> E:\\Drafts\\Civic_Pavilion_Structural_Spec.txt"
                ),
                "relevance": "key",
                "relevanceNote": "Clears Karim's inbound texture copy and proves outbound copy of the confidential tender spec occurred at 16:44:02 under y.darwish.",
            },
            {
                "id": "EV-04-03",
                "name": "CAD-WS-09 Logon & Studio Meeting Calendar",
                "type": "authentication_log",
                "categoryLabel": "Authentication Log",
                "acquiredAt": "2026-11-25T09:15:00+03:00",
                "source": "Active Directory & Studio Calendar",
                "description": "Interactive login events for CAD-WS-09 and conference room attendance.",
                "integrityStatus": "Verified",
                "content": (
                    "2026-11-24T16:00:00+03:00 | Calendar: Karim Salem checked into Client Review Room B (confirmed by 4 attendees until 17:15).\n"
                    "2026-11-24T16:35:12+03:00 | Interactive Logon | CAD-WS-09 | User: y.darwish | Auth: Smartcard + PIN | Status: Success"
                ),
                "relevance": "key",
                "relevanceNote": "Confirms smartcard-authenticated logon by y.darwish while Karim was in a client review.",
            },
            {
                "id": "EV-04-04",
                "name": "Tender Specification & Verbatim Copy Metadata",
                "type": "file_metadata",
                "categoryLabel": "File Metadata",
                "acquiredAt": "2026-11-25T09:30:00+03:00",
                "source": "CAD-SRV-01 & Turned-In Verbatim USB",
                "description": "Original tender document and file inspected from Youssef's desk drawer Verbatim USB (VBM-9917X-SIM).",
                "integrityStatus": "Verified",
                "content": (
                    f"Original Server File: Civic_Pavilion_Structural_Spec.txt (SHA-256: {spec_file['sha256']})\n"
                    "Compare with Verbatim_Recovered_Spec.txt in the File Integrity Laboratory."
                ),
                "sampleFile": spec_file,
                "relevance": "supporting",
                "relevanceNote": "Cryptographically links the recovered Verbatim file to the restricted tender spec.",
            },
            {
                "id": "EV-04-05",
                "name": "Witness Statements & External Leak Context",
                "type": "witness_statement",
                "categoryLabel": "Witness Statement",
                "acquiredAt": "2026-11-25T10:00:00+03:00",
                "source": "Studio HR & Management Notes",
                "description": "Statements from Youssef Darwish and Managing Partner regarding the competitor rumor.",
                "integrityStatus": "Documented",
                "content": (
                    "[Youssef Darwish]: 'I copied the file onto my Verbatim USB so I could study the structural layout at home over the weekend. I did not share it with any competitor.'\n\n"
                    "[Managing Partner]: 'The competitor rumor came from an informal coffee conversation; we have no documentary evidence that any competitor actually possesses our file.'"
                ),
                "relevance": "key",
                "relevanceNote": "Highlights a vital forensic distinction: unauthorized policy-violating copy is proven, but intentional external espionage/competitor disclosure is NOT proven by these artifacts.",
            },
            {
                "id": "EV-04-06",
                "name": "Plotter Print Queue Summary",
                "type": "document",
                "categoryLabel": "Printer Log",
                "acquiredAt": "2026-11-25T09:20:00+03:00",
                "source": "PLOTTER-A1",
                "description": "Routine A1 architectural sheet printing jobs from 24 Nov 2026.",
                "integrityStatus": "Verified",
                "content": "2026-11-24T16:38:00+03:00 | User: y.darwish | Printed: Site_Elevation_Sheet_02.pdf (Approved).",
                "relevance": "distractor",
                "relevanceNote": "Benign print job showing why Youssef was legitimately at the plotting workstation, unrelated to the USB copy.",
            },
        ],
        "forensicToolsData": {
            "logs": logs,
            "metadataRecords": [
                {
                    "id": "META-04-01",
                    "sourceEvidenceId": "EV-04-04",
                    "filename": spec_file["filename"],
                    "originalMetadata": {
                        "fileType": "Plain Text Specification (.txt)",
                        "fileSizeBytes": spec_file["sizeBytes"],
                        "createdAt": "2026-11-15T09:40:00+03:00",
                        "modifiedAt": "2026-11-23T17:10:00+03:00",
                        "sourceLocation": "\\\\CAD-SRV-01\\Tenders\\Civic_Pavilion_Structural_Spec.txt",
                        "author": "Karim Salem (k.salem)",
                        "lastModifiedBy": "Karim Salem (k.salem)",
                    },
                    "caseAnnotations": {
                        "collectionMethod": "Logical copy from CAD-SRV-01",
                        "analystObservation": "Restricted to Principal Architects by policy, yet NTFS permissions allowed Drafting read access.",
                        "isFictionalAnnotation": True,
                    },
                }
            ],
            "emails": [],
            "sampleFiles": [
                {
                    "id": "FILE-04-01",
                    "label": "Original Server File: Civic_Pavilion_Structural_Spec.txt",
                    "filename": spec_file["filename"],
                    "path": spec_file["path"],
                    "sourceEvidenceId": "EV-04-04",
                    "expectedSha256": spec_file["sha256"],
                    "sizeBytes": spec_file["sizeBytes"],
                    "description": "Restricted civic pavilion structural specification on CAD-SRV-01.",
                },
                {
                    "id": "FILE-04-02",
                    "label": "Verbatim USB Copy: Verbatim_Recovered_Spec.txt",
                    "filename": usb_recovered["filename"],
                    "path": usb_recovered["path"],
                    "sourceEvidenceId": "EV-04-04",
                    "expectedSha256": usb_recovered["sha256"],
                    "sizeBytes": usb_recovered["sizeBytes"],
                    "description": "File located on Verbatim USB drive VBM-9917X-SIM.",
                },
                {
                    "id": "FILE-04-03",
                    "label": "Benign Texture File: Stone_Textures_Ref.txt",
                    "filename": texture_file["filename"],
                    "path": texture_file["path"],
                    "sourceEvidenceId": "EV-04-02",
                    "expectedSha256": texture_file["sha256"],
                    "sizeBytes": texture_file["sizeBytes"],
                    "description": "Non-sensitive vendor material list copied inbound by Karim Salem.",
                },
            ],
            "chainOfCustody": [
                {
                    "exhibitId": "EX-04-A",
                    "evidenceId": "EV-04-04",
                    "itemDescription": "Verbatim Store'n'Go USB (VBM-9917X-SIM) & CAD-WS-09 Registry Export",
                    "hasCustodyGap": False,
                    "gapExplanation": "Write-blocked imaging and signed custody chain verified.",
                    "entries": [
                        {
                            "timestamp": "2026-11-25T09:00:00+03:00",
                            "action": "Seized & Write-Blocked",
                            "fromCustodian": "Studio HR Custody",
                            "toCustodian": "Forensic Analyst H. Al-Marri",
                            "location": "Oasis Studio Lab",
                            "sealOrHash": spec_file["sha256"][:16] + "...",
                            "notes": "Hardware write-blocker used prior to logical hash calculation.",
                        }
                    ],
                }
            ],
        },
        "timelineCandidates": [
            {"id": "TL-04-01", "timestamp": "2026-11-24T13:17:40+03:00", "label": "Karim Salem copies Stone_Textures_Ref.txt INBOUND from SanDisk USB", "sourceEvidenceId": "EV-04-02", "isKeyEvent": False, "explanation": "Benign inbound texture import."},
            {"id": "TL-04-02", "timestamp": "2026-11-24T16:35:12+03:00", "label": "Youssef Darwish logs into CAD-WS-09 via Smartcard + PIN", "sourceEvidenceId": "EV-04-03", "isKeyEvent": True, "explanation": "Establishes authenticated user session on CAD-WS-09."},
            {"id": "TL-04-03", "timestamp": "2026-11-24T16:40:25+03:00", "label": "Verbatim USB (VBM-9917X-SIM) mounted as E: on CAD-WS-09", "sourceEvidenceId": "EV-04-01", "isKeyEvent": True, "explanation": "Insertion of the second removable device."},
            {"id": "TL-04-04", "timestamp": "2026-11-24T16:44:02+03:00", "label": "Civic_Pavilion_Structural_Spec.txt copied OUTBOUND to E:\\Drafts", "sourceEvidenceId": "EV-04-02", "isKeyEvent": True, "explanation": "Unauthorized outbound copy of restricted tender document."},
            {"id": "TL-04-05", "timestamp": "2026-11-24T16:46:19+03:00", "label": "Verbatim USB (VBM-9917X-SIM) ejected from CAD-WS-09", "sourceEvidenceId": "EV-04-01", "isKeyEvent": True, "explanation": "Removal of USB containing copied tender file."},
        ],
        "boardConfig": {
            "availableNodes": [
                {"id": "N-04-YOUSSEF", "label": "Youssef Darwish (y.darwish)", "type": "suspect", "evidenceId": "EV-04-03", "x": 110, "y": 100},
                {"id": "N-04-CAD09", "label": "Workstation CAD-WS-09", "type": "device", "evidenceId": "EV-04-01", "x": 370, "y": 100},
                {"id": "N-04-VBM", "label": "Verbatim USB (VBM-9917X-SIM)", "type": "evidence", "evidenceId": "EV-04-01", "x": 630, "y": 100},
                {"id": "N-04-SPEC", "label": "Civic_Pavilion_Structural_Spec.txt", "type": "document", "evidenceId": "EV-04-02", "x": 630, "y": 280},
                {"id": "N-04-KARIM", "label": "Karim Salem (SanDisk Inbound Only)", "type": "suspect", "evidenceId": "EV-04-02", "x": 110, "y": 280},
            ],
            "starterNodeIds": ["N-04-CAD09", "N-04-VBM", "N-04-SPEC"],
            "expectedLinks": [
                {"from": "N-04-YOUSSEF", "to": "N-04-CAD09", "description": "Authenticated via Smartcard + PIN at 16:35"},
                {"from": "N-04-CAD09", "to": "N-04-VBM", "description": "Mounted Verbatim USB at 16:40"},
                {"from": "N-04-VBM", "to": "N-04-SPEC", "description": "Received outbound copy of tender specification"},
            ],
        },
        "hints": [
            {"level": 1, "title": "Compare Both USB Serial Numbers", "text": "Look at EV-04-01 and EV-04-02 together: one USB was an inbound copy of textures, the other was an outbound copy of the tender spec."},
            {"level": 2, "title": "Verify Smartcard Logon", "text": "Unlike Case 01, check how y.darwish logged into CAD-WS-09 in EV-04-03."},
            {"level": 3, "title": "Separate Policy Violation from Espionage", "text": "Read EV-04-05 carefully: does an outbound USB copy automatically prove the file was handed to a competitor?"},
        ],
        "submissionQuestions": {
            "whatHappened": {
                "prompt": "What does the forensic evidence prove occurred on CAD-WS-09?",
                "options": [
                    {"id": "a", "text": "Karim Salem copied the tender specification onto his SanDisk USB drive at 13:17."},
                    {"id": "b", "text": "Youssef Darwish logged into CAD-WS-09 with Smartcard + PIN at 16:35 and copied Civic_Pavilion_Structural_Spec.txt outbound onto a Verbatim USB drive (VBM-9917X-SIM) at 16:44."},
                    {"id": "c", "text": "Both Karim and Youssef collaborated to copy the tender file."},
                    {"id": "d", "text": "No confidential files were copied to any removable drive."},
                ],
                "correctOptionId": "b",
            },
            "plausibleExplanation": {
                "prompt": "How should the investigator evaluate the competitor leak rumor alongside Youssef's explanation?",
                "options": [
                    {"id": "a", "text": "The USB copy proves Youssef sold the tender document to a competitor."},
                    {"id": "b", "text": "Unauthorized copying of a restricted file to personal removable media is verified, but endpoint logs alone cannot confirm whether Youssef intended self-study or external disclosure to a competitor."},
                    {"id": "c", "text": "Because Youssef says he wanted to study at home, no policy violation occurred."},
                    {"id": "d", "text": "Karim's SanDisk drive is equally suspect because it also connected to CAD-WS-09."},
                ],
                "correctOptionId": "b",
            },
            "evidenceSufficiency": {
                "prompt": "Is the evidence sufficient to prove external disclosure to a competitor?",
                "options": [
                    {"id": "full", "text": "Yes — copying a file to a USB drive proves external disclosure."},
                    {"id": "partial", "text": "Partially — unauthorized internal copying to USB VBM-9917X-SIM is proven, but external transmission or competitor possession is NOT established by the available evidence."},
                    {"id": "none", "text": "No — neither copying nor device connection is proven."},
                ],
                "correctOptionId": "partial",
            },
            "uncertainties": {
                "prompt": "Select all remaining uncertainties or scope limitations:",
                "options": [
                    {"id": "u1", "text": "Whether the Verbatim USB drive was connected to any external or home computer after leaving the studio is unknown without examining external devices."},
                    {"id": "u2", "text": "The competitor rumor is unverified hearsay with no documentary proof that any competitor holds the document."},
                    {"id": "u3", "text": "Which USB drive serial number received the outbound copy on CAD-WS-09."},
                ],
                "correctOptionIds": ["u1", "u2"],
            },
            "defensiveActions": {
                "prompt": "Select the most effective defensive controls:",
                "options": [
                    {"id": "d1", "text": "Apply least-privilege NTFS permissions on \\\\CAD-SRV-01\\Tenders so junior drafters cannot access restricted principal tender folders."},
                    {"id": "d2", "text": "Implement removable storage policy allowing read-only approved media or blocking unencrypted personal USB writes."},
                    {"id": "d3", "text": "Provide clear remote-access alternatives and staff training on handling confidential tender data."},
                    {"id": "d4", "text": "Blame the first employee listed in USB history without checking transfer direction."},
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
            "keyEvidenceIds": ["EV-04-01", "EV-04-02", "EV-04-03", "EV-04-04", "EV-04-05"],
            "distractorEvidenceIds": ["EV-04-06"],
            "expectedTimelineOrder": ["TL-04-02", "TL-04-03", "TL-04-04", "TL-04-05"],
            "expectedBoardPairs": [
                ["N-04-YOUSSEF", "N-04-CAD09"],
                ["N-04-CAD09", "N-04-VBM"],
                ["N-04-VBM", "N-04-SPEC"],
            ],
        },
        "solution": {
            "headline": "Unauthorized Outbound USB Copy Isolated by Serial Number — External Leak Unproven",
            "walkthrough": [
                "USB registry logs (EV-04-01) and transfer direction logs (EV-04-02) clear Karim Salem: his SanDisk drive (SDC-4402B-SIM) only copied non-sensitive textures inbound at 13:17.",
                "At 16:35, Youssef Darwish authenticated to CAD-WS-09 with Smartcard + PIN while Karim was in Client Review Room B.",
                "At 16:40, Verbatim USB VBM-9917X-SIM mounted and received an outbound copy of Civic_Pavilion_Structural_Spec.txt at 16:44:02, cryptographically matched via SHA-256.",
                "However, forensic rigor requires distinguishing a proven internal policy violation (unauthorized USB copy) from an unproven external competitor leak.",
            ],
            "alternativeExplanationsConsidered": [
                "Karim Salem copying files earlier — disproved by inbound-only transfer direction and benign file content.",
                "Employee taking work home to study without malicious intent — plausible alternative explanation for intent, though still an unauthorized data-handling violation.",
            ],
            "evidenceLimitations": [
                "Endpoint logs cannot show what happened to the USB drive outside the corporate network.",
                "No documentary evidence corroborates the informal competitor rumor.",
            ],
            "learningRecommendations": [
                "Always check USB serial numbers, mount timestamps, and file copy direction.",
                "Never conflate unauthorized copying with proven external espionage unless corroborated.",
            ],
        },
    }
