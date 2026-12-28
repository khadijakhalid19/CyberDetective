/**
 * Digital Forensics Academy
 * Beginner-friendly educational hub covering all 15 forensic disciplines,
 * original SVG conceptual diagrams, concrete examples, interactive mini-challenges,
 * and verified reputable references (NIST, IETF RFCs, SWGDE, ISO).
 */

import { escapeHtml } from "./security.js";

export const ACADEMY_MODULES = [
  {
    id: "df-intro",
    title: "1. What Digital Forensics Is",
    tag: "Fundamentals",
    summary: "Digital forensics is the disciplined, repeatable scientific process of identifying, preserving, analyzing, and presenting digital artifacts to answer factual questions about an incident.",
    details: "Unlike ad-hoc IT troubleshooting, digital forensics prioritizes evidence integrity, documentation, and objectivity. Investigators test hypotheses against verifiable artifacts rather than starting with a hunch and hunting for confirmation.",
    example: "In Case 01 (The Missing File), troubleshooting might stop at 'n.almansoor copied the file'; digital forensics checks session lock state and building badge logs to learn the full factual picture.",
    challenge: {
      question: "What is the primary goal of a digital forensics investigation?",
      options: [
        "Proving management's first suspect guilty as quickly as possible",
        "Preserving integrity and establishing objective, evidence-based facts including uncertainties",
        "Formatting compromised machines immediately to restore uptime",
      ],
      answerIndex: 1,
      feedback: "Forensic rigor focuses on objective truth, evidence integrity, and transparent reporting of both proven facts and remaining gaps.",
    },
  },
  {
    id: "id-preservation",
    title: "2. Evidence Identification & Preservation",
    tag: "Lifecycle",
    summary: "Before analysis begins, investigators identify volatile and non-volatile sources (RAM, logs, disk, cloud, physical badges) and protect them from modification.",
    details: "Order of volatility matters: network state and memory vanish on reboot, whereas disk files and immutable SIEM archives persist longer. Hardware write-blockers and read-only exports prevent accidental metadata alteration.",
    example: "In Case 07 (Locked Down), immediately wiping MFG-FILE-01 would destroy forensic proof of escalation; isolating the host and preserving memory/disk comes first.",
    challenge: {
      question: "Why should a hardware write-blocker or read-only export be used during collection?",
      options: [
        "To speed up internet downloads",
        "To prevent the investigator's own system from altering timestamps or bytes on the source media",
        "To encrypt the evidence so nobody can inspect it",
      ],
      answerIndex: 1,
      feedback: "Mounting media without write protection (as Dr. Omar did in Case 08) can modify access timestamps and contaminate evidence.",
    },
  },
  {
    id: "acq-exam",
    title: "3. Acquisition & Examination",
    tag: "Lifecycle",
    summary: "Acquisition creates a verifiable forensic copy (bitstream image or logical export) with an immediate cryptographic hash; examination extracts structured artifacts from that working copy.",
    details: "Forensic examiners never work directly on the sole original exhibit. Instead, they hash the original, create a verified working copy, and document every tool and filter applied during examination.",
    example: "CyberDetective's Python generator mimics read-only evidence export by writing immutable text/log snapshots and logging their exact SHA-256 hashes in hash_manifest.json.",
    challenge: {
      question: "Which copy should an examiner analyze during a forensic examination?",
      options: [
        "The original seized USB drive directly",
        "A hash-verified working copy while keeping the original sealed",
        "A manually retyped summary of the drive's contents",
      ],
      answerIndex: 1,
      feedback: "Analyzing a hash-verified working copy ensures repeatable results and protects the original exhibit.",
    },
  },
  {
    id: "analysis-reporting",
    title: "4. Analysis & Reporting",
    tag: "Lifecycle",
    summary: "Analysis correlates independent artifacts into a coherent timeline; reporting communicates facts, methods, supporting citations, and limitations clearly to technical and non-technical readers.",
    details: "Strong forensic reports distinguish clearly between direct observation ('Logon event recorded at 18:41 UTC+03:00'), reasonable inference, and open uncertainties.",
    example: "CyberDetective's downloadable Investigation Report separates examined evidence, reconstructed timeline, findings, limitations, and defensive recommendations.",
    challenge: {
      question: "What makes a forensic investigation report trustworthy?",
      options: [
        "Using dramatic language and omitting unclear logs",
        "Citing exact artifact IDs, timestamps with timezones, methods used, and openly stating limitations",
        "Leaving out any evidence that contradicts the main hypothesis",
      ],
      answerIndex: 1,
      feedback: "Transparency, exact citations, and honest documentation of limitations are hallmarks of professional forensic reporting.",
    },
  },
  {
    id: "evidence-integrity",
    title: "5. Digital Evidence Integrity",
    tag: "Core Concept",
    summary: "Integrity ensures a digital artifact has not been altered, corrupted, or tampered with between collection, analysis, and presentation.",
    details: "Digital files are fragile: opening a document in a word processor or plugging in an unprotected USB stick can change timestamps or file bytes. Cryptographic hashes and tamper-evident storage prove integrity over time.",
    example: "In Case 05 (Altered Evidence), comparing the submitted file against the committee freeze manifest and immutable WORM backup proves post-freeze alteration.",
    challenge: {
      question: "How do forensic analysts prove a digital file remained unchanged from acquisition to courtroom?",
      options: [
        "Checking whether the filename looks the same",
        "Recomputing its cryptographic hash (such as SHA-256) and confirming it matches the acquisition hash",
        "Checking only the file size in kilobytes",
      ],
      answerIndex: 1,
      feedback: "Two different files can share the exact same byte length (as in Case 05!), whereas a SHA-256 match proves bit-for-bit identity.",
    },
  },
  {
    id: "file-metadata",
    title: "6. File Metadata",
    tag: "Artifacts",
    summary: "Metadata is 'data about data' — creation/modification timestamps, file size, storage path, author, and last-modified-by properties.",
    details: "While metadata helps reconstruct document history, timestamps can be skewed by timezone differences, file copies, or deliberate tampering ('timestomping'). Never rely on metadata in isolation.",
    example: "In the Metadata Inspector, CyberDetective explicitly separates Original File Metadata from Fictional Case Annotations so trainees learn provenance boundaries.",
    challenge: {
      question: "Why must file metadata timestamps be corroborated against server logs?",
      options: [
        "Metadata timestamps can change during file copies, timezone shifts, or tampering",
        "File metadata never includes modification dates",
        "Server logs do not use timestamps",
      ],
      answerIndex: 0,
      feedback: "Corroborating file metadata with independent server/audit logs protects against clock drift, copy behavior, and spoofing.",
    },
  },
  {
    id: "crypto-hashing",
    title: "7. Cryptographic Hashing (SHA-256)",
    tag: "Cryptography",
    summary: "SHA-256 produces a fixed 256-bit (64 hexadecimal character) digital fingerprint for any input. It is one-way, deterministic, and exhibits the avalanche effect.",
    details: "Even altering a single digit (like changing '14.2' to '18.9' in Case 08) flips roughly half the bits of the SHA-256 output. You cannot reverse a SHA-256 hash back into the original file, making it ideal for integrity verification.",
    example: "Try the File Integrity Laboratory in Case 05: Archive and Backup yield identical 64-character SHA-256 hashes, while Submitted yields a completely different digest.",
    challenge: {
      question: "If you change one single character in a 10 MB document, how much does its SHA-256 hash change?",
      options: [
        "Only the last character changes",
        "The entire 64-character digest changes unpredictably (the avalanche effect)",
        "The hash stays the same if the file size does not change",
      ],
      answerIndex: 1,
      feedback: "The cryptographic avalanche effect ensures even a 1-bit change produces a dramatically different SHA-256 fingerprint.",
    },
  },
  {
    id: "chain-of-custody",
    title: "8. Chain of Custody",
    tag: "Governance",
    summary: "A chronological paper or digital trail documenting everyone who collected, held, transferred, or stored an evidence exhibit, along with dates, times, and seal/hash checks.",
    details: "An unbroken chain of custody proves who controlled the evidence at every moment. When a gap occurs (like the 4h15m unsealed desk gap on Exhibit EX-05-B), investigators must disclose it transparently and rely on corroborating verified sources.",
    example: "Inspect Exhibit EX-05-B in Case 05 and Exhibit EX-08-USB in Case 08 using the Chain-of-Custody Viewer.",
    challenge: {
      question: "What should an ethical forensic analyst do upon discovering a 4-hour undocumented custody gap on a secondary exhibit?",
      options: [
        "Hide the gap so the report looks cleaner",
        "Transparently document the custody defect and rely on properly preserved primary sources",
        "Backdate a signature to fill in the gap",
      ],
      answerIndex: 1,
      feedback: "Altering or hiding custody records violates professional ethics and law; honest disclosure preserves investigative credibility.",
    },
  },
  {
    id: "auth-logs",
    title: "9. Authentication Logs",
    tag: "Log Forensics",
    summary: "Authentication logs record logins, failures, source IPs, MFA status, session IDs, and logoffs across workstations, VPNs, and servers.",
    details: "Repeated login failures followed by a success on a non-MFA legacy profile often indicate credential stuffing or password guessing — but after-hours logins can also be legitimate overtime or scheduled backups.",
    example: "Case 03 (Midnight Login) demonstrates separating benign svc_backup and approved MFA overtime (m.qasim) from an unauthorized external non-MFA VPN session.",
    challenge: {
      question: "Does a login under user 'n.almansoor' automatically prove Nadia Al-Mansoor was seated at the keyboard?",
      options: [
        "Yes, Windows usernames always prove physical identity",
        "No — an unlocked session, stolen password, or remote compromise could explain account activity",
        "Only if the login happened after 18:00",
      ],
      answerIndex: 1,
      feedback: "Account attribution is not automatically human attribution; always correlate with physical access, MFA, and session state.",
    },
  },
  {
    id: "email-forensics",
    title: "10. Email Forensics (SPF, DKIM, DMARC)",
    tag: "Network & Mail",
    summary: "Email headers capture server routing hops (Received), envelope senders (Return-Path), reply destinations (Reply-To), and authentication checks (SPF, DKIM, DMARC).",
    details: "Because the visible From header is trivial to spoof, defenders rely on SPF (authorized sending IP), DKIM (cryptographic message signature), and DMARC (alignment + enforcement policy p=quarantine/reject). Under DMARC p=none, failed spoofed mail may still enter the inbox.",
    example: "Case 02 (The Suspicious Email) contrasts a forged CFO email (SPF/DMARC fail) against a clean internal IT notice (SPF/DKIM/DMARC pass).",
    challenge: {
      question: "Which DMARC policy merely monitors spoofed emails without blocking or quarantining them?",
      options: ["p=reject", "p=quarantine", "p=none"],
      answerIndex: 2,
      feedback: "p=none logs reports without rejecting spoofed mail — which is why the forged CFO email reached Layla's inbox in Case 02.",
    },
  },
  {
    id: "timeline-recon",
    title: "11. Timeline Reconstruction",
    tag: "Analysis",
    summary: "Placing evidence-backed events on a unified chronological timeline reveals cause-and-effect sequences, impossible physical overlaps, and dwell times.",
    details: "Always normalize and explicitly label timezones (e.g., UTC vs. UTC+03:00). Never invent missing timestamps; filter out routine noise while documenting exact source evidence IDs for every entry.",
    example: "In Case 01, placing Nadia's 18:10 badge exit next to the 18:41 USB mount immediately refutes the assumption that she copied the file herself.",
    challenge: {
      question: "Why is consistent timezone normalization critical when building a forensic timeline?",
      options: [
        "Mixing UTC and UTC+03:00 logs without labeling can shift events by 3 hours and invert cause and effect",
        "Timezones only matter for email headers",
        "All servers automatically use the same local timezone",
      ],
      answerIndex: 0,
      feedback: "Unnormalized timezones are one of the most frequent causes of incorrect forensic conclusions.",
    },
  },
  {
    id: "incident-response",
    title: "12. Defensive Incident Response",
    tag: "Defense",
    summary: "Structured incident response follows Preparation → Detection & Analysis → Containment, Eradication & Recovery → Post-Incident Activity (NIST SP 800-61).",
    details: "During simulated ransomware or intrusion events, containment isolates affected hosts without destroying volatile evidence, verifies eradication across all touched servers, and restores from verified offline/immutable backups.",
    example: "In Case 07 (Locked Down), restoring from air-gapped BKP-OFFLINE-02 after isolating MFG-FILE-01 and triaging MFG-APP-03 beats rushing a premature wipe.",
    challenge: {
      question: "When responding to a simulated ransomware outbreak, why is an offline immutable backup vital?",
      options: [
        "Online SMB-mounted backups can be deleted or encrypted using compromised admin credentials",
        "Offline backups automatically patch VPN vulnerabilities",
        "Offline backups eliminate the need to isolate infected hosts",
      ],
      answerIndex: 0,
      feedback: "As shown in Case 07, attackers routinely target online NAS backups (BKP-NAS-01), making air-gapped immutable backups critical.",
    },
  },
  {
    id: "evidence-correlation",
    title: "13. Evidence Correlation",
    tag: "Analysis",
    summary: "Correlation links independent evidence sources (e.g., email header + web proxy POST + VPN logon + ACL + firewall egress) so each artifact tests and reinforces the others.",
    details: "A single log line rarely tells the whole story. Visual link analysis (like the Evidence Relationship Board) helps analysts spot relationships, missing hops, and contradictions.",
    example: "Case 08 (Digital Footprints) correlates six distinct artifact types to uncover a spear-phishing intrusion while exonerating an accused intern.",
    challenge: {
      question: "On an Evidence Relationship Board, what does a line connecting a person to a workstation signify?",
      options: [
        "Conclusive proof of criminal guilt",
        "A documented evidential relationship (such as account logon or physical proximity) requiring context",
        "A confirmed malware infection",
      ],
      answerIndex: 1,
      feedback: "Connections document evidential links — never automatic guilt.",
    },
  },
  {
    id: "false-assumptions",
    title: "14. False Assumptions & Alternative Explanations",
    tag: "Critical Thinking",
    summary: "Confirmation bias occurs when an investigator accepts the first plausible suspect (such as a resigning employee or eyewitness accusation) and stops testing alternatives.",
    details: "Good forensic examiners actively ask: 'What benign explanation could also produce this artifact?' and 'What evidence would disprove my current hypothesis?'",
    example: "Case 06 (The Data Leak) clears departing analyst Dana Aziz; Case 08 clears intern Sami Malik despite a manager's confident eyewitness claim.",
    challenge: {
      question: "How do experienced digital forensic investigators guard against confirmation bias?",
      options: [
        "By trusting senior managers' initial theories without checking ACLs",
        "By explicitly listing and testing alternative explanations against objective technical logs",
        "By ignoring witness statements altogether",
      ],
      answerIndex: 1,
      feedback: "Actively testing competing hypotheses against objective artifacts prevents tunnel vision.",
    },
  },
  {
    id: "ethics-legal",
    title: "15. Ethical & Legal Responsibilities",
    tag: "Ethics & Law",
    summary: "Digital forensics practitioners operate strictly within legal authorization, organizational scope, privacy laws, and ethical standards of objectivity.",
    details: "Investigators must protect confidential personal data, avoid unauthorized access or offensive retaliation ('hacking back'), never fabricate or alter artifacts, and state clearly when evidence is insufficient.",
    example: "CyberDetective practices privacy-by-design: 100% synthetic data, reserved .example domains, RFC 5737 test IPs, zero tracking, and client-side-only execution.",
    challenge: {
      question: "When available logs show unauthorized account use but cannot prove who sat at the external keyboard, what is the ethical conclusion?",
      options: [
        "Name the most likely suspect as definitively guilty",
        "State precisely what the evidence proves and document the remaining attribution uncertainty",
        "Run unauthorized scans against the external IP address",
      ],
      answerIndex: 1,
      feedback: "Disciplined, ethical forensics strictly separates proven technical facts from unproven attribution and never engages in unauthorized scanning.",
    },
  },
];

const REFERENCES = [
  {
    title: "NIST SP 800-86 — Guide to Integrating Forensic Techniques into Incident Response",
    url: "https://csrc.nist.gov/pubs/sp/800/86/final",
    note: "Foundational U.S. National Institute of Standards and Technology guide covering collection, examination, analysis, and reporting.",
  },
  {
    title: "NIST SP 800-61 Rev. 3 — Incident Response Recommendations and Considerations for Cybersecurity Risk Management",
    url: "https://csrc.nist.gov/pubs/sp/800/61/r3/final",
    note: "Authoritative defensive incident response framework for containment, preservation, eradication, and recovery.",
  },
  {
    title: "NIST FIPS 180-4 — Secure Hash Standard (SHS / SHA-256)",
    url: "https://csrc.nist.gov/pubs/fips/180-4/upd1/final",
    note: "Official specification for the SHA-256 cryptographic hash algorithm demonstrated in the File Integrity Laboratory.",
  },
  {
    title: "IETF RFC 7208 (SPF), RFC 6376 (DKIM), and RFC 7489 (DMARC)",
    url: "https://datatracker.ietf.org/doc/html/rfc7489",
    note: "Internet Engineering Task Force standards defining email sender authentication and domain alignment.",
  },
  {
    title: "SWGDE — Scientific Working Group on Digital Evidence Best Practices",
    url: "https://www.swgde.org/",
    note: "Published peer-reviewed digital forensics best practices for acquisition, integrity, and chain of custody.",
  },
];

export function renderAcademy(container, { appState, onStateChange, onOpenDashboard }) {
  let activeId = ACADEMY_MODULES[0].id;
  let selectedChoices = {};

  function render() {
    const active = ACADEMY_MODULES.find((m) => m.id === activeId) || ACADEMY_MODULES[0];
    const completed = new Set(appState.stats.academyModulesCompleted || []);
    const chosen = selectedChoices[active.id];

    container.innerHTML = `
      <div class="academy-shell">
        <div class="section-head">
          <div>
            <span class="eyebrow">Beginner-Friendly Curriculum · 15 Core Modules</span>
            <h1>Digital Forensics Academy</h1>
            <p class="muted">Master foundational digital forensics principles before or alongside the eight case investigations. Complete mini-challenges to earn bonus trainee XP (up to +100 XP).</p>
          </div>
          <div class="tool-header-stats">
            <span class="stat-pill stat-pill-amber">Completed: <strong>${completed.size}/${ACADEMY_MODULES.length}</strong></span>
            <button type="button" class="btn btn-cyan" id="btn-academy-to-cases">Open Case Dashboard →</button>
          </div>
        </div>

        <!-- Original SVG Lifecycle Diagram -->
        <section class="panel-card academy-diagram-card">
          <div class="meta-label">NIST-Aligned Digital Forensics Process Lifecycle</div>
          <svg class="lifecycle-svg" viewBox="0 0 880 120" role="img" aria-label="Digital Forensics Lifecycle Diagram: Identification, Preservation, Acquisition, Examination, Analysis, Reporting">
            <defs>
              <marker id="arrDiag" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto">
                <path d="M 0 1 L 10 5 L 0 9 z" fill="#38bdf8"/>
              </marker>
            </defs>
            ${[
              ["1. Identify", "Locate volatile &", "disk artifacts", 12],
              ["2. Preserve", "Write-block &", "protect scene", 158],
              ["3. Acquire", "Copy & log", "SHA-256 hash", 304],
              ["4. Examine", "Parse logs,", "headers & meta", 450],
              ["5. Analyze", "Timeline & link", "correlation", 596],
              ["6. Report", "Cite facts &", "uncertainties", 742],
            ]
              .map(
                ([title, l1, l2, x], idx) => `
              <g transform="translate(${x}, 18)">
                <rect width="126" height="84" rx="10" fill="#0d1b2a" stroke="${idx === 2 || idx === 5 ? "#f59e0b" : "#38bdf8"}" stroke-width="1.5"/>
                <text x="63" y="29" text-anchor="middle" fill="#f8fafc" font-size="12.5" font-weight="700">${title}</text>
                <text x="63" y="50" text-anchor="middle" fill="#94a3b8" font-size="10.5">${l1}</text>
                <text x="63" y="66" text-anchor="middle" fill="#94a3b8" font-size="10.5">${l2}</text>
              </g>
              ${idx < 5 ? `<line x1="${x + 128}" y1="60" x2="${x + 154}" y2="60" stroke="#38bdf8" stroke-width="1.8" marker-end="url(#arrDiag)"/>` : ""}
            `
              )
              .join("")}
          </svg>
        </section>

        <div class="academy-layout">
          <nav class="academy-nav" aria-label="Academy modules">
            ${ACADEMY_MODULES.map(
              (m) => `
              <button type="button" class="academy-nav-btn ${m.id === active.id ? "is-active" : ""}" data-mod-id="${escapeHtml(m.id)}">
                <span>${escapeHtml(m.title)}</span>
                ${completed.has(m.id) ? `<span class="check-badge">✓</span>` : `<span class="muted small">${escapeHtml(m.tag)}</span>`}
              </button>
            `
            ).join("")}
          </nav>

          <article class="panel-card academy-content">
            <div class="detail-badges">
              <span class="ev-id-badge">${escapeHtml(active.tag)}</span>
              ${completed.has(active.id) ? `<span class="outcome-pill outcome-success">Challenge Completed</span>` : ""}
            </div>
            <h2>${escapeHtml(active.title)}</h2>
            <p class="lead-text">${escapeHtml(active.summary)}</p>
            <p>${escapeHtml(active.details)}</p>

            <div class="edu-callout">
              <strong>In CyberDetective Practice:</strong> ${escapeHtml(active.example)}
            </div>

            <div class="mini-challenge">
              <h3>Quick Knowledge Check</h3>
              <p><strong>${escapeHtml(active.challenge.question)}</strong></p>
              <div class="radio-stack">
                ${active.challenge.options
                  .map(
                    (opt, idx) => `
                  <button type="button" class="challenge-opt ${chosen === idx ? (idx === active.challenge.answerIndex ? "is-correct" : "is-wrong") : ""}" data-choice-idx="${idx}">
                    ${escapeHtml(opt)}
                  </button>
                `
                  )
                  .join("")}
              </div>
              ${
                chosen !== undefined
                  ? `
                <div class="alert-banner ${chosen === active.challenge.answerIndex ? "alert-cyan" : "alert-amber"}">
                  <strong>${chosen === active.challenge.answerIndex ? "✓ Correct!" : "Not quite — try again:"}</strong>
                  ${escapeHtml(active.challenge.feedback)}
                </div>
              `
                  : ""
              }
            </div>
          </article>
        </div>

        <section class="panel-card references-card">
          <h3>Reputable Digital Forensics References</h3>
          <ul class="ref-list">
            ${REFERENCES.map(
              (r) => `
              <li>
                <a href="${escapeHtml(r.url)}" target="_blank" rel="noopener noreferrer">${escapeHtml(r.title)} ↗</a>
                <p class="small muted">${escapeHtml(r.note)}</p>
              </li>
            `
            ).join("")}
          </ul>
        </section>
      </div>
    `;

    container.querySelector("#btn-academy-to-cases")?.addEventListener("click", onOpenDashboard);
    container.querySelectorAll("[data-mod-id]").forEach((btn) => {
      btn.addEventListener("click", () => {
        activeId = btn.dataset.modId;
        render();
      });
    });
    container.querySelectorAll("[data-choice-idx]").forEach((btn) => {
      btn.addEventListener("click", () => {
        const idx = Number(btn.dataset.choiceIdx);
        selectedChoices[active.id] = idx;
        if (idx === active.challenge.answerIndex) {
          if (!appState.stats.academyModulesCompleted.includes(active.id)) {
            appState.stats.academyModulesCompleted.push(active.id);
            onStateChange();
          }
        }
        render();
      });
    });
  }

  render();
}
