# CyberDetective — System Architecture

## Architectural Overview

CyberDetective separates **offline evidence generation & validation (Python 3.12)** from **client-side interactive gameplay (static HTML5/CSS3/JS ES Modules)**. This architecture allows genuine Python forensic data engineering and rigorous automated validation while keeping the public deployment 100% static, privacy-preserving, and directly compatible with GitHub Pages.

```mermaid
flowchart LR
    subgraph Build["Offline Build & Validation (Python 3.12)"]
        B1["case_builders_part1.py & part2.py"] --> G["generate_evidence.py"]
        G --> E["data/evidence/case-01..08/* (22 files)"]
        G --> M["data/evidence/hash_manifest.json"]
        G --> C["data/cases/index.json & case-01..08.json"]
        C --> V["validate_cases.py"]
        E --> I["verify_integrity.py"]
        M --> I
    end

    subgraph Browser["Static Client-Side Workstation (GitHub Pages)"]
        C --> DL["dataLoader.js"]
        E --> CR["crypto.js (Web Crypto SHA-256)"]
        DL --> APP["app.js (SPA Controller)"]
        APP --> TOOLS["Forensic Tools (Locker, Logs, Meta, Email, Integrity, Custody)"]
        APP --> TB["timelineBuilder.js & evidenceBoard.js"]
        APP --> SC["scoring.js & notebookAndReport.js"]
        APP --> AC["academy.js & analytics.js (Chart.js)"]
        APP <--> LS["storage.js (Browser localStorage)"]
    end
```

## Module Responsibilities

### 1. Python Pipeline (`python/`)
- `case_builders_part1.py` & `case_builders_part2.py`: Define all eight fictional narratives, write 22 harmless synthetic artifacts (`.txt`, `.csv`, `.log`, `.eml.txt`), and compute actual SHA-256 digests on write.
- `generate_evidence.py`: Orchestrates generation of `data/cases/case-01.json` through `case-08.json`, `data/cases/index.json`, and `data/evidence/hash_manifest.json`.
- `validate_cases.py`: Enforces schema completeness, evidence ID referential integrity, timeline timestamp grounding, single-timezone consistency per case, deterministic 100-point scoring bounds, and privacy rules (only `.example` emails and RFC 1918 / RFC 5737 IPs).
- `verify_integrity.py`: Independently recomputes SHA-256 digests on disk and verifies exact match with both the master manifest and every case JSON, plus domain invariants (identical vs. altered files).

### 2. Core Frontend Modules (`assets/js/modules/`)
- `security.js`: HTML entity escaping (`escapeHtml`), display name sanitization, byte formatting, and timezone-preserving timestamp rendering.
- `storage.js`: Encapsulates `localStorage` persistence under `cyberdetective_v1_state`, XP/rank computation, deterministic unlocking of 6 achievement badges, single-case reset, and full progress wipe.
- `dataLoader.js`: Fetches `data/cases/index.json` and individual `data/cases/<id>.json` with identifier sanitization, response error handling, schema validation, and in-memory caching.
- `crypto.js`: Implements real SHA-256 hashing over `ArrayBuffer`, relative evidence URLs, and optional user-selected local files using `crypto.subtle.digest('SHA-256', ...)`.
- `scoring.js`: Deterministic 100-point rubric (`25 + 25 + 20 + 20 + 10`) mirroring `python/validate_cases.py` 1:1.
- `analytics.js`: Wraps locally bundled Chart.js v4.4.7 to plot live local case scores and per-rubric evaluation percentages.
- `academy.js`: Delivers 15 structured digital forensics modules, an inline SVG NIST lifecycle diagram, interactive knowledge checks, and verified citations.

### 3. Interactive Investigation Tools (`assets/js/tools/`)
- `evidenceLocker.js`: Search, type/status filtering, review tracking, bookmarking, side-by-side comparison drawer, artifact notes, and artifact-to-artifact linking.
- `forensicTools.js`: Implements the Log Analyzer, Metadata Inspector, Email Header Inspector, File Integrity Laboratory, and Chain-of-Custody Viewer.
- `timelineBuilder.js`: Dual-mode (drag-and-drop + accessible Up/Down buttons) chronological reconstruction with draft evaluation feedback.
- `evidenceBoard.js`: Interactive SVG link-analysis board with pointer dragging, dynamic edge recalculation, relationship labeling, evidence inspection, and reset.
- `notebookAndReport.js`: Structured auto-saving Investigation Notebook, Case Submission form, detailed Evaluation view, and downloadable/printable PDF-ready HTML report generator.

## Security & Trust Boundaries
- **No dynamic code evaluation:** No `eval()`, no `new Function()`, and no execution of evidence artifacts.
- **Output encoding:** Every interpolated text field in HTML templates and downloadable reports is passed through `escapeHtml()`.
- **Local-only persistence:** Browser `localStorage` holds only fictional game progress; zero network requests leave the application's own origin.
