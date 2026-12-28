# CyberDetective — Digital Forensics Investigation Game

An interactive, static-hosted educational digital forensics workstation and detective investigation game built for cybersecurity learning and internship portfolio demonstration.

> **Educational & Fictional Disclaimer:** All organizations, individuals, email domains (`.example`), IP addresses (RFC 1918 / RFC 5737), security incidents, and digital artifacts in CyberDetective are **100% fictional and synthetic**. This platform is strictly defensive and educational — it performs zero live network scanning, includes zero malware, collects zero personal data, and uses zero external tracking.

---

## Project Overview

**CyberDetective** blends authentic digital forensics methodology with immersive investigative gameplay. Rather than presenting a generic multiple-choice quiz, it places the learner inside a dark-themed forensic workstation equipped with an interactive Evidence Locker, Log Analyzer, Metadata Inspector, Email Header Inspector, live Web Crypto API SHA-256 File Integrity Laboratory, Chain-of-Custody Viewer, drag-and-drop Timeline Builder, interactive SVG Evidence Relationship Board, Investigation Notebook, and PDF-ready Report Generator.

Every case is designed to teach **critical forensic thinking**: accounts or devices appearing in logs are never treated as automatic proof of guilt, distractors sit alongside genuine clues without pre-labeling, and transparent scoring rewards evidence-based conclusions and recognition of uncertainty.

---

## Game Concept & Eight Fictional Cases

| Case | Title | Difficulty | Fictional Organization | Core Digital Forensics Concepts |
| :--- | :--- | :--- | :--- | :--- |
| **01** | **The Missing File** *(Tutorial)* | Beginner | Meridian Maritime Logistics | Authentication logs, unlocked sessions, physical badge correlation, USB mount/eject, SHA-256 verification |
| **02** | **The Suspicious Email** | Beginner | Crescent Health Clinic Network | Email header interpretation (`From`, `Reply-To`, `Return-Path`, `Message-ID`), SPF/DKIM/DMARC, portal logging gaps |
| **03** | **Midnight Login** | Beginner | Al-Noor Energy Research Lab | After-hours log triage, separating scheduled backups & approved overtime from legacy non-MFA VPN compromise |
| **04** | **The Silent USB** | Intermediate | Oasis Architectural Studio | USB serial number correlation, inbound vs. outbound transfer direction, scope limits of endpoint evidence |
| **05** | **Altered Evidence** | Intermediate | Horizon Procurement Authority | Live SHA-256 hashing & avalanche effect, metadata timestamps vs. freeze time, **4h15m incomplete chain-of-custody challenge** |
| **06** | **The Data Leak** | Intermediate | Pearl Financial Advisory | Insider risk vs. confirmation bias, clearing a departing employee, stale third-party ACLs & accidental misplacement |
| **07** | **Locked Down** | Advanced | Red Sea Manufacturing Corp | Strictly defensive simulated ransomware investigation, volatile evidence preservation, online NAS wipe vs. clean air-gapped backup |
| **08** | **Digital Footprints** *(Capstone)* | Advanced | Gulf BioTech Innovations | Multi-source correlation (email + VPN + ACL + TLS egress + SHA-256 + defective USB custody) and contradictory witness statements |

---

## Key Features

- **Immersive Workstation Experience:** Atmospheric Welcome Screen with interactive 3-step briefing, Investigator Profile customization, Tutorial Case launcher, Continue Investigation shortcut, and clear educational disclaimers.
- **Evidence Locker:** Searchable and filterable artifact management with bookmarking, per-artifact notes, side-by-side artifact comparison, reviewed tracking, and artifact-to-artifact linking — without spoiling clue relevance prior to submission.
- **Five Interactive Digital Forensics Tools:**
  1. **Log Analyzer:** Multi-column sortable and filterable table (timestamp, user, device, event type, outcome, keyword search).
  2. **Metadata Inspector:** Visually separates original file metadata from fictional case annotations.
  3. **Email Header Inspector:** Parses `From`, `Reply-To`, `Return-Path`, `Message-ID`, `Received`, `SPF`, `DKIM`, and `DMARC` with field reference guidance and header reliability warnings.
  4. **File Integrity Laboratory (Web Crypto API):** Computes genuine SHA-256 digests directly in the browser over bundled harmless sample files (plus optional user-selected local files read strictly in-memory) and performs side-by-side hash comparisons.
  5. **Chain-of-Custody Viewer:** Traces collection, sealing, and custody handovers, including intentional custody gap challenges (Case 05 `EX-05-B` and Case 08 `EX-08-USB`).
- **Interactive Timeline Builder:** Drag-and-drop and keyboard-accessible chronological ordering grounded strictly in case timestamps and consistent timezones, with draft validation feedback.
- **Interactive SVG Evidence Relationship Board:** Add/remove entity nodes, drag nodes across an SVG grid, draw labeled evidential connections, inspect supporting evidence, and reset the board.
- **Transparent 100-Point Deterministic Scoring:** Evidence Identification (25), Timeline Reconstruction (25), Evidence Correlation (20), Investigation Conclusions & Uncertainty (20), and Defensive Recommendations (10). Free-text notes are saved locally and exported to reports, with clear disclosure that they are not auto-graded.
- **Progression & Analytics (Chart.js):** LocalStorage-only investigator XP, transparent rank tiers, 6 achievement badges, case replay/reset controls, and live Chart.js progress & rubric charts (no fabricated leaderboards).
- **Downloadable & Print-Ready Investigation Reports:** Generates clean HTML/PDF-ready reports reflecting actual player selections, examined evidence, timeline, limitations, recommendations, and scores.
- **Digital Forensics Academy:** 15 beginner-friendly educational modules with a custom NIST-aligned SVG lifecycle diagram, examples, interactive knowledge checks, and verified NIST/IETF/SWGDE references.

---

## Screenshots of the Working Application

### Welcome & Investigator Briefing Screen
![CyberDetective Welcome Screen](docs/screenshots/01-welcome.png)

### Case Selection Dashboard & Live Chart.js Analytics
![CyberDetective Case Selection Dashboard](docs/screenshots/02-dashboard.png)

### Interactive Evidence Locker
![CyberDetective Evidence Locker](docs/screenshots/03-evidence-locker.png)

### Interactive SVG Evidence Relationship Board
![CyberDetective Evidence Relationship Board](docs/screenshots/04-evidence-board.png)

### Live Web Crypto API SHA-256 File Integrity Laboratory (Case 05)
![CyberDetective File Integrity Laboratory](docs/screenshots/05-integrity-lab.png)

### Transparent 100-Point Evaluation & Walkthrough
![CyberDetective Evaluation Breakdown](docs/screenshots/06-evaluation.png)

### Digital Forensics Academy (15 Modules + SVG Lifecycle Diagram)
![CyberDetective Digital Forensics Academy](docs/screenshots/07-academy.png)

---

## Technology Stack

- **Frontend:** HTML5, CSS3 (responsive grid/flexbox + `@media print`), Vanilla JavaScript ES Modules
- **Cryptography:** Browser Web Crypto API (`crypto.subtle.digest('SHA-256', ...)`)
- **Visualizations:** Locally bundled Chart.js v4.4.7 (MIT License) + custom interactive SVG
- **State Persistence:** Browser `localStorage` strictly for non-sensitive fictional game state
- **Synthetic Evidence & Validation Pipeline:** Python 3.12 (`hashlib`, `json`, `datetime`, `pathlib`, `pytest`)
- **Hosting Compatibility:** 100% static website compatible with GitHub Pages (zero backend, zero external CDNs, `.nojekyll` included)

---

## System Architecture

```text
CyberDetective/
├── index.html                        # Static SPA entry point (relative asset paths)
├── .nojekyll                         # Ensures GitHub Pages serves all static files directly
├── assets/
│   ├── css/styles.css                # Workstation dark theme, responsive breakpoints, print CSS
│   ├── images/                       # Custom SVG emblem + atmospheric workstation imagery
│   ├── vendor/                       # Locally bundled Chart.js v4.4.7 + license attribution
│   └── js/
│       ├── app.js                    # Main view router & investigation workspace controller
│       ├── modules/                  # security, storage, scoring, crypto, dataLoader, academy, analytics
│       └── tools/                    # evidenceLocker, forensicTools, timelineBuilder, evidenceBoard, notebookAndReport
├── data/
│   ├── cases/                        # index.json + case-01.json through case-08.json
│   └── evidence/                     # 22 benign synthetic text/CSV/log/EML artifacts + hash_manifest.json
├── python/
│   ├── case_builders_part1.py        # Synthetic generators for Cases 01–04
│   ├── case_builders_part2.py        # Synthetic generators for Cases 05–08
│   ├── generate_evidence.py          # Writes all 8 case JSONs, 22 sample files & SHA-256 manifest
│   ├── validate_cases.py             # Validates schemas, refs, timezones, timelines, scoring & privacy
│   └── verify_integrity.py           # Independently recomputes & verifies all 22 SHA-256 hashes
├── tests/
│   ├── test_cases_and_integrity.py   # Pytest automated validation & integrity suite
│   └── frontend.test.mjs             # Node.js ES module & Web Crypto SHA-256 test suite
└── docs/
    ├── ARCHITECTURE.md               # Detailed system architecture & data flow
    ├── FORENSICS_CONCEPTS.md         # Mapping of all 8 cases to forensic concepts & standards
    ├── INTERVIEW_GUIDE.md            # Beginner-friendly guide, 22 Q&As, and truthful CV bullets
    └── screenshots/                  # Verified screenshots from live local execution
```

See [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md) for full architecture diagrams and module boundaries.

---

## Python Evidence Generation & Validation Workflow

Python 3.12 is an integral build-and-verification stage of the project (while the published website remains 100% static for GitHub Pages):

1. **Generate synthetic evidence & case packages:**
   ```bash
   python3 python/generate_evidence.py
   ```
   Creates 22 harmless synthetic text, CSV, log, and EML sample files in `data/evidence/case-01/` through `data/evidence/case-08/`, computes their actual SHA-256 digests with `hashlib.sha256`, writes `data/evidence/hash_manifest.json`, and outputs `data/cases/index.json` plus `case-01.json` through `case-08.json`.
2. **Validate schemas, references, timelines, scoring & privacy:**
   ```bash
   python3 python/validate_cases.py
   ```
   Verifies every evidence ID reference, confirms every timeline timestamp is grounded in its source artifact with consistent per-case timezones, confirms optimal solutions score `100/100` and empty submissions score `0/100`, and blocks any non-`.example` emails or non-RFC 1918/5737 IP addresses.
3. **Verify cryptographic integrity independently:**
   ```bash
   python3 python/verify_integrity.py
   ```
   Re-hashes all 22 generated evidence files on disk and confirms exact SHA-256 parity with both `hash_manifest.json` and every `case-*.json` reference, plus intentional hash-match and hash-mismatch forensic invariants (Cases 01, 05, and 08).

---

## Local Installation & Running Locally

No build step, database, or paid service is required.

```bash
# 1. Clone the repository
git clone https://github.com/khadijakhalid19/CyberDetective.git
cd CyberDetective

# 2. (Optional) Regenerate and validate synthetic cases with Python 3.12
python3 python/generate_evidence.py
python3 python/validate_cases.py
python3 python/verify_integrity.py

# 3. Serve locally over HTTP (required for ES modules and JSON fetch)
python3 -m http.server 8088 --bind 127.0.0.1
```

Open `http://127.0.0.1:8088/` in any modern desktop or mobile browser.

---

## Testing Instructions & Actual Results

### Automated Test Suites

```bash
# Python validation, SHA-256 integrity, scoring & static compatibility suite
pytest -v tests/test_cases_and_integrity.py

# JavaScript ES module, Web Crypto API SHA-256, scoring, LocalStorage & report suite
node --test tests/frontend.test.mjs
```

### Actual Recorded Results
- **Python Generator & Validators:** `8` cases generated, `22/22` synthetic evidence files hashed and verified, `0` schema/timeline/privacy errors.
- **Pytest (`tests/test_cases_and_integrity.py`):** **7 passed, 0 failed** (`0.08s`) — covers all 8 case schemas, SHA-256 integrity, Case 05 hash & custody gap invariants, deterministic scoring boundaries across all 8 cases, rejection of malformed/unsafe data, and GitHub Pages static compatibility.
- **Node.js ES Module Tests (`tests/frontend.test.mjs`):** **7 passed, 0 failed** (`167.7ms`) — covers loading all 8 cases, 404/malformed JSON handling, live Web Crypto API SHA-256 parity against Python's `hash_manifest.json` across all 22 files, 100/100 optimal vs. 0/100 empty vs. penalized partial scoring across all 8 cases, LocalStorage persistence/achievements/reset, XSS-safe report HTML generation, and responsive/print CSS checks.
- **Live Browser End-to-End Verification (`http://127.0.0.1:8088/`):** Verified across desktop (`1440×900`) and mobile (`390×844`) viewports with **0 console errors**, **0 failed HTTP requests**, and **0 broken images**. Verified Welcome Screen, Case Dashboard (8 cases + Chart.js), Case 01 full solve (`100/100`), Case 02 Email Header Inspector (`SPF/DKIM/DMARC`), Case 05 live Web Crypto SHA-256 mismatch (`61/64` hex chars differing) and Chain-of-Custody `EX-05-B` defect card, Cases 03/04/06/07/08 loading cleanly, and Digital Forensics Academy module & SVG diagram.

---

## GitHub Pages Deployment Instructions

1. Push this repository to GitHub (e.g., `main` branch).
2. In your GitHub repository, open **Settings → Pages**.
3. Under **Build and deployment**, set **Source** to **Deploy from a branch**.
4. Select branch `main` and folder `/ (root)`, then click **Save**.
5. Because `.nojekyll`, locally bundled Chart.js, and relative asset paths are already configured, GitHub Pages will publish the site cleanly at `https://<username>.github.io/CyberDetective/`.

---

## Security, Ethics & Privacy Considerations

- **Strictly Synthetic Data:** All names, organizations, domains (`*.example`), and IPs (RFC 1918 / RFC 5737) are fictional.
- **Zero Offensive Functionality:** No live network scanning, no malware, no password cracking, and no execution of evidence files (all sample files are harmless plain-text/CSV/log files rendered safely as text).
- **XSS Prevention:** All dynamic text, notes, filenames, and report fields pass through strict HTML escaping (`assets/js/modules/security.js`).
- **Client-Side Privacy:** No external analytics, no cookies, no accounts, and no server uploads. User progress and notes live exclusively in browser `localStorage`, with one-click per-case and full progress reset controls.

---

## Educational Limitations

- Cases use curated synthetic artifacts rather than multi-gigabyte raw disk images (`E01`/`DD`) or live RAM dumps.
- Deterministic evaluation scores structured evidence selection, timeline order, board links, and conclusions; written free-text notes are preserved in reports but not auto-graded.
- Progress is stored per browser in `localStorage` and does not sync across devices.

---

## References

- [NIST SP 800-86 — Guide to Integrating Forensic Techniques into Incident Response](https://csrc.nist.gov/pubs/sp/800/86/final)
- [NIST SP 800-61 Rev. 3 — Incident Response Recommendations and Considerations for Cybersecurity Risk Management](https://csrc.nist.gov/pubs/sp/800/61/r3/final)
- [NIST FIPS 180-4 — Secure Hash Standard (SHA-256)](https://csrc.nist.gov/pubs/fips/180-4/upd1/final)
- [IETF RFC 7208 (SPF)](https://datatracker.ietf.org/doc/html/rfc7208), [RFC 6376 (DKIM)](https://datatracker.ietf.org/doc/html/rfc6376), and [RFC 7489 (DMARC)](https://datatracker.ietf.org/doc/html/rfc7489)
- [SWGDE — Scientific Working Group on Digital Evidence](https://www.swgde.org/)

---

## Future Improvements

- Optional JSON export/import of local investigator progress so learners can move progress between devices.
- Additional advanced scenarios covering simulated cloud audit trails and mobile artifact timelines.
- Expanded timeline visualization mode showing parallel tracks for physical vs. digital events.

---

## Author

**Khadija Khalid Lakdawala**  
BSc Cyber Security Student  
University of Doha for Science and Technology, Qatar

## License

Released under the [MIT License](LICENSE). Third-party asset attributions are listed in [assets/vendor/THIRD_PARTY_LICENSES.md](assets/vendor/THIRD_PARTY_LICENSES.md).
