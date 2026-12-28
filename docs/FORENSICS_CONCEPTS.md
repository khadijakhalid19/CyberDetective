# Digital Forensics Concepts Demonstrated in CyberDetective

This reference maps each fictional case in **CyberDetective** to the real-world digital forensics principles, analytical pitfalls, and industry standards it teaches.

| Case | Primary Forensic Artifacts | Core Analytical Lesson | Key Evidence Limitation Taught |
| :--- | :--- | :--- | :--- |
| **01: The Missing File** | Windows session log, file copy audit, USBSTOR serial record, physical badge logs, SHA-256 pair, witness notes | Account activity (`n.almansoor`) does not automatically prove the account owner sat at the keyboard — physical badge logs + unlocked session change the interpretation. | Offline corridor CCTV and unattributed USB ownership prevent 100% conclusive individual attribution. |
| **02: The Suspicious Email** | Raw RFC 5322 headers, baseline legitimate email, web proxy POST, legacy portal logon | Visible `From` headers are easily forged when DMARC is `p=none`; corroborate `Return-Path`, `Received`, `SPF`, `DKIM`, `DMARC`, and CFO Sent Items. | Legacy portal lacked view/export audit logging, so whether payroll data was downloaded during the 4-minute session remains unknown. |
| **03: Midnight Login** | VPN RADIUS logs, SMB file reads, IT change ticket, approved overtime email, HR flight itinerary | After-hours activity is not automatically malicious — filter out scheduled backups (`svc_backup`) and MFA-verified overtime (`m.qasim`) before escalating. | An external IPv4 address (`203.0.113.84`) alone does not identify a real-world person or reveal how the password leaked. |
| **04: The Silent USB** | Dual USBSTOR serial numbers, inbound vs. outbound file copy logs, Smartcard logon, meeting calendar | Distinguish multiple USB devices on a shared host by serial number, timestamp, user authentication, and transfer direction. | Proving an unauthorized local USB copy does not by itself prove external disclosure to a competitor. |
| **05: Altered Evidence** | Three text files hashed live via Web Crypto SHA-256, document metadata, WORM backup, broken custody log (`EX-05-B`) | SHA-256 avalanche effect proves tampering even when file length barely changes; broken chain of custody must be disclosed openly. | Secondary USB exhibit `EX-05-B` has a 4h15m unsealed gap; findings must rely on properly preserved primary sources (`EX-05-A`). |
| **06: The Data Leak** | CRM export log, cloud-sync upload log, ACL permission matrix, external HTTPS download, HR resignation notice | Guard against confirmation bias: test management's hunch against objective ACLs and file hashes before blaming a departing employee. | Cloud logs prove stale account `ext_auditor_04` downloaded the file, not whether the former auditor personally operated it or was compromised. |
| **07: Locked Down** | Vendor VPN log, internal SMB/RDP scan flows, service account escalation, simulated `.locked_sim` alert, NAS vs. offline backup | Follow NIST SP 800-61 defensive IR: isolate affected hosts, preserve volatile/disk forensic artifacts before wiping, and restore from verified air-gapped backups. | Secondary scanned host `MFG-APP-03` still requires persistence triage, and pre-encryption data egress must be checked. |
| **08: Digital Footprints** | Spear-phishing headers, proxy POST, legacy web-VPN, stale 2025 ACL, 4.2 MB TLS egress, SHA-256 staging tamper, contradictory witnesses, contaminated USB (`EX-08-USB`) | Synthesize six artifact domains to override mistaken eyewitness claims and exclude contaminated exhibits mounted without write-blockers. | TLS-encrypted egress hides exact uploaded file payloads; motive behind staging alteration (sabotage vs. distraction) cannot be proven from logs alone. |

## Standards Alignment
- **NIST SP 800-86:** Collection → Examination → Analysis → Reporting lifecycle.
- **NIST SP 800-61 Rev. 3:** Containment, evidence preservation, eradication, and verified recovery.
- **NIST FIPS 180-4:** SHA-256 cryptographic hashing.
- **IETF RFC 7208 / 6376 / 7489:** SPF, DKIM, and DMARC email authentication.
- **SWGDE Best Practices:** Write-blocking, hash verification, and continuous chain of custody.
