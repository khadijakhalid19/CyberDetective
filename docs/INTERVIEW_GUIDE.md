# CyberDetective — Beginner-Friendly Learning & Internship Interview Guide

This guide explains every part of **CyberDetective** in clear, everyday language so you can confidently walk an interviewer through the architecture, security choices, forensic methodology, and code.

---

## 1. Plain-Language Project Walkthrough

### What does digital forensics mean?
Digital forensics is the scientific process of collecting, protecting, inspecting, and explaining digital clues (such as login logs, file timestamps, email headers, USB records, and file hashes) to figure out **what actually happened** during a security incident — without guessing, without altering the evidence, and while being honest about what the evidence cannot prove.

### How does CyberDetective work?
CyberDetective is a **client-side web application** that works like a mini digital forensics lab in your browser:
1. Before the website is published, **Python scripts** generate 8 fictional cyber incidents, 22 harmless synthetic text/CSV/log/EML evidence files, and their real SHA-256 hashes into structured JSON files.
2. When a player opens `index.html`, **JavaScript ES modules** load those JSON case files and render an interactive workstation: Evidence Locker, Log Analyzer, Metadata Inspector, Email Header Inspector, live Web Crypto SHA-256 File Integrity Lab, Chain-of-Custody Viewer, Timeline Builder, SVG Evidence Relationship Board, Investigation Notebook, and Report Generator.
3. Progress is saved locally in the player's browser using `localStorage` — no backend database or user account is needed.

### Why were Python and JavaScript selected?
- **Python 3.12** excels at deterministic data generation, cryptographic hashing (`hashlib`), automated schema validation, and testing (`pytest`). Using Python as a build-and-verification pipeline guarantees that all 8 cases are internally consistent, have zero broken evidence references, and contain accurate SHA-256 hashes.
- **JavaScript ES Modules** run natively in every modern browser with zero server cost, making the public site fast, interactive, privacy-friendly, and directly hostable on **GitHub Pages**.

### How is synthetic evidence generated?
In `python/generate_evidence.py` (calling `case_builders_part1.py` and `case_builders_part2.py`), each case is defined programmatically:
- Benign text/CSV/log/EML artifacts are written to `data/evidence/case-01/` through `data/evidence/case-08/`.
- Python reads the exact bytes of every written file and computes its real SHA-256 hash using `hashlib.sha256`.
- All logs, timestamps (strictly normalized to a single timezone per case), metadata, headers, custody chains, timeline candidates, board nodes, and scoring rubrics are written to `data/cases/case-01.json` through `case-08.json`.

### How does JSON store case definitions?
Each `case-XX.json` file holds a clean, predictable structure:
- Case metadata (`id`, `title`, `difficulty`, `timezone`, fictional `organization`)
- `briefing`, `objectives`, and `suspects`
- `evidence[]` (artifacts with unique IDs, sources, timestamps, contents, and hidden post-submission `relevance` notes)
- `forensicToolsData` (`logs`, `metadataRecords`, `emails`, `sampleFiles`, `chainOfCustody`)
- `timelineCandidates`, `boardConfig`, `hints`, `submissionQuestions`, `scoring`, and `solution`

### How does file hashing work?
A cryptographic hash function like **SHA-256** takes any file's bytes and mathematically compresses them into a unique 64-character hexadecimal fingerprint. It has three key properties:
1. **Deterministic:** The exact same file always yields the exact same hash.
2. **One-way:** You cannot reconstruct the original file from its hash.
3. **Avalanche effect:** Changing even a single digit (like altering a vendor bid score from `91.5` to `83.5` in Case 05) changes nearly the entire 64-character digest.

### How is evidence integrity verified?
Integrity is verified in two places:
- **Build/CI side (Python):** `python/verify_integrity.py` recomputes SHA-256 over all 22 evidence files and checks exact parity with `data/evidence/hash_manifest.json` and every case JSON.
- **Live in the browser (JavaScript):** In the File Integrity Laboratory (`assets/js/modules/crypto.js`), the browser fetches the actual sample file bytes and computes the SHA-256 digest live using the browser's built-in **Web Crypto API** (`crypto.subtle.digest('SHA-256', buffer)`). No hashes are faked!

### How does the scoring system work?
`assets/js/modules/scoring.js` (mirrored identically in `python/validate_cases.py`) evaluates structured submissions deterministically out of **100 points**:
- **Evidence Identification (25 pts):** Rewards selecting key evidence artifacts and deducts small penalties for picking unrelated distractors.
- **Timeline Reconstruction (25 pts):** Rewards including all key incident events in exact chronological order without background noise.
- **Evidence Correlation Board (20 pts):** Checks whether expected evidential relationships between entities were mapped on the SVG board.
- **Investigation Conclusions & Uncertainty (20 pts):** Grades what happened (6), most plausible explanation (6), evidentiary sufficiency (4), and recognizing remaining uncertainties (4).
- **Defensive Recommendations (10 pts):** Rewards selecting safe, high-priority defensive actions and penalizes unsafe choices (like prematurely wiping evidence).

Free-text notes and written executive summaries are explicitly labeled as **saved for your report, not auto-graded** so there is no misleading "fake AI grading."

### How are timelines reconstructed?
Every candidate event in the Timeline Builder comes directly from an evidence artifact with an explicit timezone (e.g., `UTC+03:00` or `UTC`). Players select only relevant incident events, place them in chronological order using drag-and-drop or accessible Up/Down buttons, and check for ordering or noise errors.

### How does the Evidence Board represent relationships?
The Evidence Board (`assets/js/tools/evidenceBoard.js`) renders an interactive SVG canvas where suspects, accounts, devices, documents, emails, and events appear as draggable nodes. Drawing a labeled line between two nodes documents an **evidential relationship** (e.g., `present near`, `accessed`, `hash mismatch`) — explicitly **not** automatic proof of guilt.

### What does chain of custody mean?
Chain of custody is the continuous record showing who collected, held, sealed, and transferred an exhibit from discovery to analysis. Cases 05 (`EX-05-B`, 4h15m unsealed desk gap) and 08 (`EX-08-USB`, mounted on a personal laptop without a write-blocker) teach learners why custody defects weaken admissibility and must be transparently disclosed.

### How does the website protect privacy?
- Zero accounts, zero servers, zero cookies, zero external CDNs or tracking scripts.
- All data is 100% synthetic with reserved `.example` domains and RFC 1918/5737 test IP addresses.
- User notes stay strictly in browser `localStorage`, with clear warnings not to enter real personal data and one-click reset buttons.
- All rendered HTML is escaped through `escapeHtml()` to prevent DOM-based XSS.

### How does GitHub Pages host the application?
GitHub Pages serves static files (`HTML`, `CSS`, `JS`, `JSON`, `SVG`, `JPG`, `TXT`) directly over HTTPS. Because CyberDetective uses relative paths, locally bundled Chart.js, and `.nojekyll`, it runs directly on GitHub Pages with zero backend infrastructure.

### Project limitations
- Uses lightweight synthetic text/log artifacts rather than real multi-gigabyte forensic disk images or volatile memory dumps.
- Does not perform live packet capture, malware sandboxing, or cloud sync across devices.
- Free-text investigator summaries are not evaluated semantically.

---

## 2. Twenty-Two Realistic Internship Interview Questions & Answers

1. **Q: Can you introduce CyberDetective in 30 seconds?**  
   **A:** CyberDetective is a static-hosted educational digital forensics game I built with HTML5, CSS3, JavaScript ES modules, and a Python 3.12 evidence-generation and validation pipeline. Players investigate eight fictional incidents using real Web Crypto SHA-256 hashing, searchable log analysis, email header inspection, chain-of-custody review, timeline reconstruction, and an interactive SVG evidence board, then receive a deterministic 100-point rubric evaluation and printable report.

2. **Q: Why did you make the site static instead of building a Flask or Django backend?**  
   **A:** Hosting statically on GitHub Pages eliminates server costs, keeps user notes completely private in the browser's `localStorage`, removes attack surface from backend databases, and lets anyone run or test the project instantly. Meanwhile, Python still plays a genuine engineering role in generating synthetic evidence, computing ground-truth SHA-256 hashes, and running automated validation tests.

3. **Q: How do you prove that your SHA-256 hashes are real and not hardcoded?**  
   **A:** In `assets/js/modules/crypto.js`, the browser fetches the actual sample file bytes and passes the `ArrayBuffer` into `crypto.subtle.digest('SHA-256', buffer)`. My automated Node.js test suite (`tests/frontend.test.mjs`) independently hashes all 22 files using Web Crypto and verifies 100% equality against Python's `hashlib.sha256` manifest (`data/evidence/hash_manifest.json`).

4. **Q: What is the SHA-256 avalanche effect, and where do you demonstrate it?**  
   **A:** Changing even a single character in a file dramatically alters roughly half the bits of its 64-character hex digest. In Case 05 (*Altered Evidence*), the frozen committee archive and the submitted bid report have almost identical text except for swapped vendor scores — yet comparing them in the File Integrity Lab shows 61 out of 64 hex characters differ.

5. **Q: Why didn't you automatically blame the user whose account appears in the logs?**  
   **A:** In real digital forensics, account attribution is not automatically human attribution. In Case 01, `n.almansoor`'s account copied the file, but physical badge logs prove Nadia left the building 31 minutes earlier while her workstation remained unlocked. Teaching students to test alternative explanations prevents false accusations and confirmation bias.

6. **Q: How do you handle confirmation bias in your case design?**  
   **A:** Several cases intentionally introduce realistic traps. In Case 06, management suspects a resigning analyst, but ACLs and file logs clear her and expose a misplaced file plus a stale third-party auditor permission. In Case 08, a lab manager accuses an intern, but objective server logs clear the intern and uncover a spear-phishing account takeover.

7. **Q: Explain SPF, DKIM, and DMARC as demonstrated in Case 02.**  
   **A:** SPF checks whether the sending mail server IP is authorized for the `Return-Path` domain. DKIM checks a cryptographic signature proving headers and body weren't altered. DMARC ties SPF/DKIM alignment to the visible `From` header and sets an enforcement policy. In Case 02, SPF failed and DKIM was missing, yet the forged CFO email still reached HR because DMARC was configured to `p=none` (monitor only).

8. **Q: Why shouldn't an investigator blindly trust an email's `From` header?**  
   **A:** The `From` header is simply text supplied by the sender and is trivial to spoof. Investigators must inspect `Return-Path`, `Reply-To`, `Message-ID`, `Authentication-Results`, and bottom-up `Received` headers written by their own trusted mail gateway.

9. **Q: What happens when a case has a broken chain of custody, like Exhibit `EX-05-B`?**  
   **A:** A 4-hour unsealed custody gap means nobody can attest that the USB exhibit wasn't altered during that window, weakening or disqualifying it in formal proceedings. Ethically, an investigator must never hide the defect — they must document it transparently and rely on properly preserved primary sources (like the immutable WORM backup and server audit logs in `EX-05-A`).

10. **Q: How did you design Case 07 (*Locked Down*) safely without including real malware?**  
    **A:** Case 07 is a strictly defensive tabletop simulation using harmless plain-text log excerpts and a benign `.txt` notice file (`README_RECOVERY_SIM.txt`). It teaches NIST SP 800-61 containment, why wiping an infected host too early destroys volatile forensic evidence, how attackers wipe online SMB backups, and why verified air-gapped backups (`BKP-OFFLINE-02`) are vital.

11. **Q: How do you prevent Cross-Site Scripting (XSS) when rendering investigator notes and reports?**  
    **A:** All user-supplied values (display names, artifact notes, notebook entries, executive summaries) and dynamic JSON strings pass through `escapeHtml()` in `assets/js/modules/security.js`, escaping `&`, `<`, `>`, `"`, and `'`. I also wrote an automated unit test injecting `<script>` and `<img onerror=...>` payloads to confirm they are safely escaped in generated HTML reports.

12. **Q: Why did you keep scoring deterministic instead of pretending an AI grades free-text answers?**  
    **A:** Transparency and repeatability are core to cybersecurity engineering. Structured selections (evidence IDs, chronological timeline order, relationship pairs, conclusions, uncertainties, defensive controls) are scored deterministically out of 100 points by both JavaScript and Python tests, while free-text fields are clearly labeled as saved for reports only.

13. **Q: How do you keep Python and JavaScript scoring synchronized?**  
    **A:** Both `python/validate_cases.py` and `assets/js/modules/scoring.js` implement the exact same 25/25/20/20/10 scoring formula, and both `pytest` and `node --test` verify that all 8 cases score `100/100` on optimal inputs, `0/100` on empty inputs, and apply proper penalties on swapped timelines or distractors.

14. **Q: How do you guarantee that no timeline timestamps are fabricated?**  
    **A:** `python/validate_cases.py` programmatically checks every `timelineCandidates` entry in all 8 cases to ensure its timestamp matches a real timestamp present in its referenced evidence/log artifact and uses the exact timezone offset declared for that case.

15. **Q: Why did you enforce a single consistent timezone per case?**  
    **A:** Mixing unnormalized timezones (for example, comparing a `UTC` cloud log against a `UTC+03:00` local workstation log without converting) shifts events by 3 hours and can invert cause and effect. CyberDetective labels every timestamp explicitly with the case timezone (`UTC` or `UTC+03:00`) and validates timezone consistency automatically in Python.

16. **Q: How did you make the Evidence Relationship Board genuinely interactive without heavy external graph libraries?**  
    **A:** I built it directly on native SVG (`assets/js/tools/evidenceBoard.js`) using pointer events (`pointerdown`, `pointermove`, `pointerup`) scaled into the SVG `viewBox` coordinate space so nodes drag smoothly across desktop and touch screens, dynamically recalculating connected `<line>` endpoints and labels in real time and persisting coordinates in `localStorage`.

17. **Q: How did you make the Timeline Builder accessible?**  
    **A:** In addition to HTML5 drag-and-drop, every placed timeline item includes keyboard-accessible Up (`↑`), Down (`↓`), and Remove (`✕`) buttons so users on touch devices, keyboards, or assistive tech can reconstruct timelines effortlessly.

18. **Q: How did you ensure no real people, domains, or IP addresses leaked into your data?**  
    **A:** I strictly used fictional names, IANA-reserved `.example` domains (RFC 2606), private RFC 1918 subnets (`10.x.x.x`), and RFC 5737 documentation IP blocks (`192.0.2.x`, `198.51.100.x`, `203.0.113.x`). Furthermore, `python/validate_cases.py` regex-scans every generated case JSON to fail validation if any non-reserved email, public IPv4 address, or local file path appears.

19. **Q: Why did you bundle Chart.js locally instead of loading it from a CDN?**  
    **A:** Bundling `assets/vendor/chart.umd.min.js` locally eliminates third-party CDN tracking, avoids supply-chain/SRI drift, allows the app to work cleanly offline or inside restricted university lab networks, and preserves full MIT license attribution in `assets/vendor/THIRD_PARTY_LICENSES.md`.

20. **Q: What happens if a case JSON file is missing or corrupted?**  
    **A:** `assets/js/modules/dataLoader.js` validates HTTP status codes, enforces a safe alphanumeric case ID regex (blocking path traversal), and runs `validateLoadedCaseShape()` to verify required keys before rendering — displaying a clean error panel rather than crashing silently. This behavior is verified in `tests/frontend.test.mjs`.

21. **Q: What was the most interesting bug you caught during live browser testing?**  
    **A:** Live browser testing caught two subtle UX issues: typing in the Evidence Locker / Log Analyzer search input caused a full re-render that could drop keyboard focus, and switching from a scrolled dashboard into a case preserved the previous scroll offset. I fixed both by restoring input focus + cursor selection range after re-render and resetting scroll synchronously on navigation.

22. **Q: How would you expand CyberDetective if you had another semester?**  
    **A:** I would add encrypted/signed local progress JSON export/import, build a parallel-track visual timeline comparing physical vs. network events side-by-side, and add two more advanced cases covering simulated cloud IAM audit logs and mobile messaging metadata.

---

## 3. Truthful CV Bullet Points

Use these accurate, internship-ready CV bullet points (which transparently reflect the completed system and acknowledge AI-assisted development):

- **Designed and developed CyberDetective**, a static-hosted educational digital forensics investigation game featuring 8 original synthetic cases, an interactive Evidence Locker, searchable Log Analyzer, Metadata & Email Header Inspectors, drag-and-drop Timeline Builder, interactive SVG Evidence Relationship Board, and printable PDF-ready reporting using HTML5, CSS3, JavaScript ES Modules, and locally bundled Chart.js (built with AI-assisted development workflows).
- **Implemented live cryptographic file integrity verification and a Python 3.12 synthetic evidence pipeline**, generating 22 benign artifacts with real SHA-256 manifests (`hashlib`) verified live in-browser via the Web Crypto API (`crypto.subtle`), alongside automated schema, timezone, timeline-grounding, and privacy validators.
- **Verified application reliability and security through automated and live end-to-end testing**, achieving 14/14 passing unit and integration tests (`pytest` and Node.js `node --test`) plus zero-error cross-viewport browser verification, XSS output escaping, deterministic 100-point rubric evaluation, and GitHub Pages static readiness.
