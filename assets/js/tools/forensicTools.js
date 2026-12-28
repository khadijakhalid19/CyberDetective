/**
 * Digital Forensic Analysis Tools:
 * 1. Log Analyzer (searchable, sortable, multi-filter table)
 * 2. Metadata Inspector (original file metadata vs. fictional case annotations)
 * 3. Email Header Inspector (From, Reply-To, Return-Path, Message-ID, SPF, DKIM, DMARC)
 * 4. File Integrity Laboratory (real Web Crypto API SHA-256 hashing & file comparison)
 * 5. Chain-of-Custody Viewer (custody history & incomplete-record challenges)
 */

import { escapeHtml, formatTimestamp, formatBytes } from "../modules/security.js";
import { computeSha256FromUrl, computeSha256FromLocalFile, compareHashes } from "../modules/crypto.js";

/* =========================================================================
   1. LOG ANALYZER
   ========================================================================= */
export function renderLogAnalyzer(container, { caseData }) {
  const rows = caseData.forensicToolsData.logs || [];
  let q = "";
  let userFilter = "all";
  let typeFilter = "all";
  let deviceFilter = "all";
  let outcomeFilter = "all";
  let sortCol = "timestamp";
  let sortAsc = true;

  const users = [...new Set(rows.map((r) => r.user))].sort();
  const types = [...new Set(rows.map((r) => r.eventType))].sort();
  const devices = [...new Set(rows.map((r) => r.device))].sort();
  const outcomes = [...new Set(rows.map((r) => r.outcome))].sort();

  function render() {
    const filtered = rows
      .filter((r) => {
        if (userFilter !== "all" && r.user !== userFilter) return false;
        if (typeFilter !== "all" && r.eventType !== typeFilter) return false;
        if (deviceFilter !== "all" && r.device !== deviceFilter) return false;
        if (outcomeFilter !== "all" && r.outcome !== outcomeFilter) return false;
        if (q) {
          const hay = `${r.timestamp} ${r.user} ${r.device} ${r.eventType} ${r.outcome} ${r.details} ${r.sourceEvidenceId}`.toLowerCase();
          if (!hay.includes(q.toLowerCase())) return false;
        }
        return true;
      })
      .sort((a, b) => {
        const av = String(a[sortCol] || "");
        const bv = String(b[sortCol] || "");
        return sortAsc ? av.localeCompare(bv) : bv.localeCompare(av);
      });

    container.innerHTML = `
      <div class="tool-header">
        <div>
          <span class="eyebrow">Structured Forensic Telemetry</span>
          <h2>Log Analyzer</h2>
          <p class="muted">Filter and sort authentication, file, USB, and network logs. All timestamps in this case use <strong>${escapeHtml(caseData.timezone)}</strong>.</p>
        </div>
        <span class="stat-pill">Showing <strong>${filtered.length}/${rows.length}</strong> events</span>
      </div>

      <div class="edu-callout">
        <strong>Forensic Tip:</strong> Logs reconstruct sequence and technical activity, not human intent. Compare user accounts against physical presence, scheduled tasks, and device records.
      </div>

      <div class="filter-bar filter-bar-wrap">
        <input type="search" id="log-q" class="input-field" placeholder="Filter by timestamp, IP, filename, or detail..." value="${escapeHtml(q)}" aria-label="Search logs" />
        <select id="log-user" class="select-field" aria-label="Filter by user">
          <option value="all">All Users</option>
          ${users.map((u) => `<option value="${escapeHtml(u)}" ${userFilter === u ? "selected" : ""}>${escapeHtml(u)}</option>`).join("")}
        </select>
        <select id="log-type" class="select-field" aria-label="Filter by event type">
          <option value="all">All Event Types</option>
          ${types.map((t) => `<option value="${escapeHtml(t)}" ${typeFilter === t ? "selected" : ""}>${escapeHtml(t)}</option>`).join("")}
        </select>
        <select id="log-device" class="select-field" aria-label="Filter by device">
          <option value="all">All Devices</option>
          ${devices.map((d) => `<option value="${escapeHtml(d)}" ${deviceFilter === d ? "selected" : ""}>${escapeHtml(d)}</option>`).join("")}
        </select>
        <select id="log-outcome" class="select-field" aria-label="Filter by outcome">
          <option value="all">All Outcomes</option>
          ${outcomes.map((o) => `<option value="${escapeHtml(o)}" ${outcomeFilter === o ? "selected" : ""}>${escapeHtml(o)}</option>`).join("")}
        </select>
        <button type="button" class="btn btn-ghost btn-sm" id="log-reset">Reset Filters</button>
      </div>

      <div class="table-wrap">
        <table class="forensic-table">
          <thead>
            <tr>
              ${[
                ["timestamp", `Timestamp (${caseData.timezone})`],
                ["user", "User Account"],
                ["device", "Device / Host"],
                ["eventType", "Event Type"],
                ["outcome", "Outcome"],
                ["sourceEvidenceId", "Source"],
                ["details", "Event Details"],
              ]
                .map(
                  ([key, label]) => `
                <th>
                  <button type="button" class="sort-btn ${sortCol === key ? "is-sorted" : ""}" data-sort="${key}">
                    ${escapeHtml(label)} ${sortCol === key ? (sortAsc ? "▲" : "▼") : ""}
                  </button>
                </th>
              `
                )
                .join("")}
            </tr>
          </thead>
          <tbody>
            ${
              filtered.length === 0
                ? `<tr><td colspan="7" class="empty-cell">No log entries match your active filters.</td></tr>`
                : filtered
                    .map(
                      (r) => `
                  <tr>
                    <td class="mono nowrap">${escapeHtml(formatTimestamp(r.timestamp, ""))}</td>
                    <td class="mono">${escapeHtml(r.user)}</td>
                    <td class="mono">${escapeHtml(r.device)}</td>
                    <td><span class="ev-cat-tag">${escapeHtml(r.eventType)}</span></td>
                    <td><span class="outcome-pill outcome-${escapeHtml(r.outcome.toLowerCase())}">${escapeHtml(r.outcome)}</span></td>
                    <td class="mono">${escapeHtml(r.sourceEvidenceId)}</td>
                    <td>${escapeHtml(r.details)}</td>
                  </tr>
                `
                    )
                    .join("")
            }
          </tbody>
        </table>
      </div>
    `;

    container.querySelector("#log-q")?.addEventListener("input", (e) => {
      const pos = e.target.selectionStart;
      q = e.target.value;
      render();
      const inp = container.querySelector("#log-q");
      if (inp) {
        inp.focus();
        inp.setSelectionRange(pos, pos);
      }
    });
    container.querySelector("#log-user")?.addEventListener("change", (e) => {
      userFilter = e.target.value;
      render();
    });
    container.querySelector("#log-type")?.addEventListener("change", (e) => {
      typeFilter = e.target.value;
      render();
    });
    container.querySelector("#log-device")?.addEventListener("change", (e) => {
      deviceFilter = e.target.value;
      render();
    });
    container.querySelector("#log-outcome")?.addEventListener("change", (e) => {
      outcomeFilter = e.target.value;
      render();
    });
    container.querySelector("#log-reset")?.addEventListener("click", () => {
      q = "";
      userFilter = "all";
      typeFilter = "all";
      deviceFilter = "all";
      outcomeFilter = "all";
      render();
    });
    container.querySelectorAll("[data-sort]").forEach((btn) => {
      btn.addEventListener("click", () => {
        const col = btn.dataset.sort;
        if (sortCol === col) sortAsc = !sortAsc;
        else {
          sortCol = col;
          sortAsc = true;
        }
        render();
      });
    });
  }

  render();
}

/* =========================================================================
   2. METADATA INSPECTOR
   ========================================================================= */
export function renderMetadataInspector(container, { caseData }) {
  const records = caseData.forensicToolsData.metadataRecords || [];

  container.innerHTML = `
    <div class="tool-header">
      <div>
        <span class="eyebrow">File System & Document Properties</span>
        <h2>Metadata Inspector</h2>
        <p class="muted">Examine file creation/modification timestamps, authors, and paths. Original file properties are strictly separated from fictional case annotations.</p>
      </div>
      <span class="stat-pill">Records: <strong>${records.length}</strong></span>
    </div>

    <div class="edu-callout">
      <strong>Forensic Principle:</strong> File metadata (such as Author or LastModifiedBy) provides valuable context, but timestamps and embedded document fields can be altered or copied. Always corroborate metadata against server logs and SHA-256 hashes.
    </div>

    <div class="metadata-grid">
      ${
        records.length === 0
          ? `<div class="empty-state">No file metadata records are attached to this case.</div>`
          : records
              .map(
                (rec) => `
            <article class="meta-card">
              <div class="meta-card-head">
                <div>
                  <span class="ev-id-badge">${escapeHtml(rec.sourceEvidenceId)}</span>
                  <h3>${escapeHtml(rec.filename)}</h3>
                </div>
                <span class="ev-cat-tag">${escapeHtml(rec.originalMetadata.fileType)}</span>
              </div>

              <div class="meta-split">
                <section class="meta-section">
                  <h4>Original File Metadata</h4>
                  <dl class="kv-list">
                    <div><dt>Filename</dt><dd class="mono">${escapeHtml(rec.filename)}</dd></div>
                    <div><dt>File Type</dt><dd>${escapeHtml(rec.originalMetadata.fileType)}</dd></div>
                    <div><dt>File Size</dt><dd class="mono">${escapeHtml(formatBytes(rec.originalMetadata.fileSizeBytes))} (${rec.originalMetadata.fileSizeBytes} bytes)</dd></div>
                    <div><dt>Creation Date</dt><dd class="mono">${escapeHtml(formatTimestamp(rec.originalMetadata.createdAt, caseData.timezone))}</dd></div>
                    <div><dt>Modification Date</dt><dd class="mono">${escapeHtml(formatTimestamp(rec.originalMetadata.modifiedAt, caseData.timezone))}</dd></div>
                    <div><dt>Source Path</dt><dd class="mono break-all">${escapeHtml(rec.originalMetadata.sourceLocation)}</dd></div>
                    <div><dt>Document Author</dt><dd>${escapeHtml(rec.originalMetadata.author || "Unavailable")}</dd></div>
                    <div><dt>Last Modified By</dt><dd>${escapeHtml(rec.originalMetadata.lastModifiedBy || "Unavailable")}</dd></div>
                  </dl>
                </section>

                <section class="meta-section meta-section-annotation">
                  <h4>Fictional Case Annotation <span class="badge-annotation">Training Context</span></h4>
                  <dl class="kv-list">
                    <div><dt>Collection Method</dt><dd>${escapeHtml(rec.caseAnnotations.collectionMethod)}</dd></div>
                    <div><dt>Forensic Context</dt><dd>${escapeHtml(rec.caseAnnotations.analystObservation)}</dd></div>
                  </dl>
                </section>
              </div>
            </article>
          `
              )
              .join("")
      }
    </div>
  `;
}

/* =========================================================================
   3. EMAIL HEADER INSPECTOR
   ========================================================================= */
const HEADER_EXPLANATIONS = [
  { field: "From", text: "Visible sender address shown in email clients. Easily forged by attackers if DMARC enforcement is weak." },
  { field: "Reply-To", text: "Address where replies are routed. Phishing campaigns often redirect Reply-To to an attacker-controlled domain." },
  { field: "Return-Path", text: "SMTP envelope sender (Mail-From) used for bounces and SPF evaluation. Often reveals the true sending domain." },
  { field: "Message-ID", text: "Unique identifier generated by the originating mail server; its domain frequently exposes external relays." },
  { field: "SPF", text: "Sender Policy Framework checks whether the sending IP is authorized in the Return-Path domain's DNS TXT record." },
  { field: "DKIM", text: "DomainKeys Identified Mail verifies a cryptographic signature over headers and body so tampering breaks validation." },
  { field: "DMARC", text: "Links SPF/DKIM alignment to the visible From domain and defines policy (p=none, quarantine, or reject)." },
];

export function renderEmailHeaderInspector(container, { caseData }) {
  const emails = caseData.forensicToolsData.emails || [];
  let activeEmailId = emails[0]?.id || null;

  function authClass(val = "") {
    const lower = val.toLowerCase();
    if (lower.startsWith("pass")) return "outcome-success";
    if (lower.startsWith("fail")) return "outcome-failure";
    return "outcome-warning";
  }

  function render() {
    const active = emails.find((e) => e.id === activeEmailId) || emails[0] || null;

    container.innerHTML = `
      <div class="tool-header">
        <div>
          <span class="eyebrow">RFC 5322 & Email Authentication Forensics</span>
          <h2>Email Header Inspector</h2>
          <p class="muted">Examine sender routing and SPF, DKIM, and DMARC verification results across fictional case emails.</p>
        </div>
        <span class="stat-pill">Emails in Case: <strong>${emails.length}</strong></span>
      </div>

      <div class="edu-callout edu-callout-amber">
        <strong>Reliability Warning:</strong> Email headers can be incomplete, relayed through intermediaries, or forged (especially <code>From</code>, <code>Date</code>, and client-added headers). Trust bottom-up <code>Received</code> hops written by your own mail gateway alongside SPF/DKIM/DMARC results.
      </div>

      ${
        emails.length === 0
          ? `<div class="empty-state">No email artifacts are part of this case. Try <strong>Case 02 (The Suspicious Email)</strong>, <strong>Case 03</strong>, or <strong>Case 08 (Digital Footprints)</strong> for hands-on email header forensics!</div>`
          : `
            <div class="pill-tabs">
              ${emails
                .map(
                  (em) => `
                <button type="button" class="pill-tab ${em.id === active.id ? "is-active" : ""}" data-email-id="${escapeHtml(em.id)}">
                  ${escapeHtml(em.sourceEvidenceId)}: ${escapeHtml(em.subject)}
                </button>
              `
                )
                .join("")}
            </div>

            <div class="email-inspector-grid">
              <section class="panel-card">
                <div class="detail-badges">
                  <span class="ev-id-badge">${escapeHtml(active.sourceEvidenceId)}</span>
                  <span class="outcome-pill ${authClass(active.headers.SPF)}">SPF: ${escapeHtml(active.headers.SPF.split(" ")[0])}</span>
                  <span class="outcome-pill ${authClass(active.headers.DKIM)}">DKIM: ${escapeHtml(active.headers.DKIM.split(" ")[0])}</span>
                  <span class="outcome-pill ${authClass(active.headers.DMARC)}">DMARC: ${escapeHtml(active.headers.DMARC.split(" ")[0])}</span>
                </div>
                <h3>${escapeHtml(active.subject)}</h3>

                <dl class="kv-list header-kv">
                  <div><dt>From</dt><dd class="mono">${escapeHtml(active.headers.From)}</dd></div>
                  <div><dt>To</dt><dd class="mono">${escapeHtml(active.headers.To)}</dd></div>
                  <div><dt>Reply-To</dt><dd class="mono">${escapeHtml(active.headers["Reply-To"])}</dd></div>
                  <div><dt>Return-Path</dt><dd class="mono">${escapeHtml(active.headers["Return-Path"])}</dd></div>
                  <div><dt>Date</dt><dd class="mono">${escapeHtml(active.headers.Date)}</dd></div>
                  <div><dt>Message-ID</dt><dd class="mono break-all">${escapeHtml(active.headers["Message-ID"])}</dd></div>
                  <div><dt>SPF Result</dt><dd class="mono">${escapeHtml(active.headers.SPF)}</dd></div>
                  <div><dt>DKIM Result</dt><dd class="mono">${escapeHtml(active.headers.DKIM)}</dd></div>
                  <div><dt>DMARC Result</dt><dd class="mono">${escapeHtml(active.headers.DMARC)}</dd></div>
                  <div><dt>Received Hops</dt><dd class="mono break-all">${(active.headers.Received || []).map((r) => escapeHtml(r)).join("<br>")}</dd></div>
                </dl>

                <h4>Message Body (Plain-Text Safe Preview — Links Disabled)</h4>
                <pre class="forensic-pre">${escapeHtml(active.body)}</pre>
              </section>

              <aside class="panel-card">
                <h3>Header Field Reference Guide</h3>
                <div class="guide-stack">
                  ${HEADER_EXPLANATIONS.map(
                    (item) => `
                    <div class="guide-row">
                      <span class="mono guide-key">${escapeHtml(item.field)}</span>
                      <p>${escapeHtml(item.text)}</p>
                    </div>
                  `
                  ).join("")}
                </div>
              </aside>
            </div>
          `
      }
    `;

    container.querySelectorAll("[data-email-id]").forEach((btn) => {
      btn.addEventListener("click", () => {
        activeEmailId = btn.dataset.emailId;
        render();
      });
    });
  }

  render();
}

/* =========================================================================
   4. FILE INTEGRITY LABORATORY (Real Web Crypto API SHA-256)
   ========================================================================= */
export function renderFileIntegrityLab(container, { caseData, appState, onStateChange }) {
  const sampleFiles = caseData.forensicToolsData.sampleFiles || [];
  let computedById = {};
  let compareIdA = sampleFiles[0]?.id || "";
  let compareIdB = sampleFiles[1]?.id || sampleFiles[0]?.id || "";
  let comparisonResult = null;
  let localFileResult = null;
  let errorMsg = "";

  async function hashSample(sampleId) {
    const sf = sampleFiles.find((f) => f.id === sampleId);
    if (!sf) return null;
    try {
      errorMsg = "";
      const res = await computeSha256FromUrl(sf.path);
      computedById[sf.id] = {
        ...res,
        matchesManifest: res.sha256 === sf.expectedSha256,
        computedAt: new Date().toLocaleTimeString(),
      };
      appState.stats.integrityHashesComputed = (appState.stats.integrityHashesComputed || 0) + 1;
      onStateChange();
      return computedById[sf.id];
    } catch (err) {
      errorMsg = err.message;
      return null;
    }
  }

  function render() {
    container.innerHTML = `
      <div class="tool-header">
        <div>
          <span class="eyebrow">Web Crypto API — Live Cryptographic Hashing</span>
          <h2>File Integrity Laboratory</h2>
          <p class="muted">Compute real SHA-256 digests directly in your browser over bundled harmless synthetic evidence files. No hashes are hardcoded or fabricated.</p>
        </div>
        <span class="stat-pill">Case Files: <strong>${sampleFiles.length}</strong></span>
      </div>

      ${errorMsg ? `<div class="alert-banner alert-red">${escapeHtml(errorMsg)}</div>` : ""}

      <div class="integrity-grid">
        <section class="panel-card">
          <h3>1. Calculate Live SHA-256 Digest</h3>
          <p class="muted">Select any harmless sample file bundled with this case to fetch its exact bytes and compute its SHA-256 fingerprint via <code>crypto.subtle.digest('SHA-256')</code>.</p>
          <div class="sample-file-list">
            ${sampleFiles
              .map((sf) => {
                const res = computedById[sf.id];
                return `
                  <div class="sample-file-card">
                    <div class="sample-file-head">
                      <div>
                        <span class="ev-id-badge">${escapeHtml(sf.sourceEvidenceId)}</span>
                        <strong>${escapeHtml(sf.label)}</strong>
                        <p class="muted small">${escapeHtml(sf.description)} (${formatBytes(sf.sizeBytes)})</p>
                      </div>
                      <button type="button" class="btn btn-cyan btn-sm" data-hash-file="${escapeHtml(sf.id)}">
                        ${res ? "Re-Calculate SHA-256" : "Calculate SHA-256"}
                      </button>
                    </div>
                    ${
                      res
                        ? `
                      <div class="hash-output">
                        <div class="hash-row">
                          <span class="meta-label">Live Computed SHA-256 (${escapeHtml(res.computedAt)} · ${res.sizeBytes} bytes)</span>
                          <code class="hash-hex">${escapeHtml(res.sha256)}</code>
                        </div>
                        <div class="hash-row">
                          <span class="meta-label">Manifest Integrity Check</span>
                          <span class="outcome-pill ${res.matchesManifest ? "outcome-success" : "outcome-failure"}">
                            ${res.matchesManifest ? "Matches Acquisition Manifest" : "Differs From Manifest"}
                          </span>
                        </div>
                        <details class="file-preview-details">
                          <summary>Inspect Safe Plain-Text File Contents</summary>
                          <pre class="forensic-pre">${escapeHtml(res.textPreview)}</pre>
                        </details>
                      </div>
                    `
                        : ""
                    }
                  </div>
                `;
              })
              .join("")}
          </div>
        </section>

        <section class="panel-card">
          <h3>2. Compare Two Files Side-by-Side</h3>
          <p class="muted">Compare SHA-256 digests of any two sample artifacts to verify whether they are byte-for-byte identical or have been altered.</p>
          <div class="compare-form">
            <label class="meta-label" for="cmp-a">Artifact A</label>
            <select id="cmp-a" class="select-field">
              ${sampleFiles.map((sf) => `<option value="${escapeHtml(sf.id)}" ${compareIdA === sf.id ? "selected" : ""}>${escapeHtml(sf.label)}</option>`).join("")}
            </select>
            <label class="meta-label" for="cmp-b">Artifact B</label>
            <select id="cmp-b" class="select-field">
              ${sampleFiles.map((sf) => `<option value="${escapeHtml(sf.id)}" ${compareIdB === sf.id ? "selected" : ""}>${escapeHtml(sf.label)}</option>`).join("")}
            </select>
            <button type="button" class="btn btn-amber" id="btn-run-compare">Hash &amp; Compare Both Files</button>
          </div>

          ${
            comparisonResult
              ? `
            <div class="compare-result ${comparisonResult.match ? "result-match" : "result-mismatch"}">
              <h4>${comparisonResult.match ? "✓ Cryptographic Match" : "✕ Hash Mismatch — Contents Differ"}</h4>
              <p>${escapeHtml(comparisonResult.reason)}</p>
              <div class="hash-compare-box">
                <div><span class="meta-label">${escapeHtml(comparisonResult.nameA)}</span><code class="hash-hex">${escapeHtml(comparisonResult.hashA)}</code></div>
                <div><span class="meta-label">${escapeHtml(comparisonResult.nameB)}</span><code class="hash-hex">${escapeHtml(comparisonResult.hashB)}</code></div>
              </div>
              <p class="small muted">Notice the SHA-256 <strong>avalanche effect</strong>: changing even a single digit or character completely transforms the 64-character hexadecimal digest.</p>
            </div>
          `
              : ""
          }

          <hr class="divider" />
          <h3>3. Optional Local File Hasher (In-Browser Only)</h3>
          <p class="muted small">Explicitly select a harmless text file from your device to compute its SHA-256 locally in memory. Files are <strong>never</strong> uploaded, stored, or executed.</p>
          <input type="file" id="local-hash-input" class="input-field" aria-label="Select local file to hash in browser" />
          ${
            localFileResult
              ? `
            <div class="hash-output">
              <div class="meta-label">${escapeHtml(localFileResult.filename)} (${formatBytes(localFileResult.sizeBytes)})</div>
              <code class="hash-hex">${escapeHtml(localFileResult.sha256)}</code>
            </div>
          `
              : ""
          }
        </section>
      </div>
    `;

    container.querySelectorAll("[data-hash-file]").forEach((btn) => {
      btn.addEventListener("click", async () => {
        btn.disabled = true;
        btn.textContent = "Computing...";
        await hashSample(btn.dataset.hashFile);
        render();
      });
    });

    container.querySelector("#cmp-a")?.addEventListener("change", (e) => {
      compareIdA = e.target.value;
    });
    container.querySelector("#cmp-b")?.addEventListener("change", (e) => {
      compareIdB = e.target.value;
    });

    container.querySelector("#btn-run-compare")?.addEventListener("click", async () => {
      const a = computedById[compareIdA] || (await hashSample(compareIdA));
      const b = computedById[compareIdB] || (await hashSample(compareIdB));
      if (!a || !b) {
        render();
        return;
      }
      const cmp = compareHashes(a.sha256, b.sha256);
      const sfA = sampleFiles.find((f) => f.id === compareIdA);
      const sfB = sampleFiles.find((f) => f.id === compareIdB);
      comparisonResult = {
        ...cmp,
        nameA: sfA?.filename || compareIdA,
        nameB: sfB?.filename || compareIdB,
        hashA: a.sha256,
        hashB: b.sha256,
      };
      appState.stats.integrityComparisonsRun = (appState.stats.integrityComparisonsRun || 0) + 1;
      onStateChange();
      render();
    });

    container.querySelector("#local-hash-input")?.addEventListener("change", async (e) => {
      const file = e.target.files?.[0];
      if (!file) return;
      try {
        localFileResult = await computeSha256FromLocalFile(file);
        appState.stats.integrityHashesComputed = (appState.stats.integrityHashesComputed || 0) + 1;
        onStateChange();
      } catch (err) {
        errorMsg = err.message;
      }
      render();
    });
  }

  render();
}

/* =========================================================================
   5. CHAIN-OF-CUSTODY VIEWER
   ========================================================================= */
export function renderChainOfCustodyViewer(container, { caseData }) {
  const exhibits = caseData.forensicToolsData.chainOfCustody || [];

  container.innerHTML = `
    <div class="tool-header">
      <div>
        <span class="eyebrow">Evidence Provenance & Admissibility</span>
        <h2>Chain-of-Custody Viewer</h2>
        <p class="muted">Inspect documented evidence collection, sealing, hashing, and custody transfers. Watch closely for undocumented time gaps or unsealed transfers.</p>
      </div>
      <span class="stat-pill">Exhibits: <strong>${exhibits.length}</strong></span>
    </div>

    <div class="edu-callout">
      <strong>Why Chain of Custody Matters:</strong> Every handoff must record <em>who</em> held the exhibit, <em>when</em>, <em>where</em>, and <em>how integrity was verified</em> (write-blocker, seal ID, SHA-256). An undocumented custody gap does not automatically prove tampering, but it can render an exhibit inadmissible or unreliable in legal and audit reviews.
    </div>

    <div class="custody-stack">
      ${exhibits
        .map(
          (ex) => `
        <article class="panel-card ${ex.hasCustodyGap ? "custody-gap-card" : ""}">
          <div class="meta-card-head">
            <div>
              <span class="ev-id-badge">${escapeHtml(ex.exhibitId)}</span>
              <span class="ev-cat-tag">Linked: ${escapeHtml(ex.evidenceId)}</span>
              <h3>${escapeHtml(ex.itemDescription)}</h3>
            </div>
            <span class="outcome-pill ${ex.hasCustodyGap ? "outcome-failure" : "outcome-success"}">
              ${ex.hasCustodyGap ? "Custody Defect / Gap Detected" : "Unbroken Custody Chain"}
            </span>
          </div>

          <ol class="custody-timeline">
            ${ex.entries
              .map(
                (entry) => `
              <li class="custody-step">
                <div class="custody-time mono">${escapeHtml(formatTimestamp(entry.timestamp, caseData.timezone))}</div>
                <div class="custody-body">
                  <strong>${escapeHtml(entry.action)}</strong>
                  <div class="custody-flow">
                    <span>From: <em>${escapeHtml(entry.fromCustodian)}</em></span>
                    <span>→</span>
                    <span>To: <em>${escapeHtml(entry.toCustodian)}</em></span>
                  </div>
                  <div class="small muted">Location: ${escapeHtml(entry.location)} · Seal/Hash: <span class="mono">${escapeHtml(entry.sealOrHash)}</span></div>
                  <p class="small">${escapeHtml(entry.notes)}</p>
                </div>
              </li>
            `
              )
              .join("")}
          </ol>

          <div class="custody-assessment ${ex.hasCustodyGap ? "alert-banner alert-red" : "edu-callout"}">
            <strong>Forensic Significance:</strong> ${escapeHtml(ex.gapExplanation)}
          </div>
        </article>
      `
        )
        .join("")}
    </div>
  `;
}
