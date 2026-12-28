/**
 * Interactive Evidence Locker Component.
 * Supports searching, filtering, opening artifacts, bookmarking, personal investigator notes,
 * marking as reviewed, side-by-side comparison, and artifact-to-artifact linking.
 * Strictly never exposes internal 'relevance' labels before submission.
 */

import { escapeHtml, formatTimestamp } from "../modules/security.js";

export function renderEvidenceLocker(container, { caseData, caseState, onStateChange, onNavigateTool }) {
  let searchTerm = "";
  let typeFilter = "all";
  let statusFilter = "all";
  let selectedId = caseData.evidence[0]?.id || null;
  let compareIds = [];

  const uniqueTypes = [...new Set(caseData.evidence.map((e) => e.categoryLabel))];

  function render() {
    const filtered = caseData.evidence.filter((ev) => {
      const matchesType = typeFilter === "all" || ev.categoryLabel === typeFilter;
      const isReviewed = caseState.reviewedEvidenceIds.includes(ev.id);
      const isBookmarked = caseState.bookmarkedEvidenceIds.includes(ev.id);
      const matchesStatus =
        statusFilter === "all" ||
        (statusFilter === "reviewed" && isReviewed) ||
        (statusFilter === "unreviewed" && !isReviewed) ||
        (statusFilter === "bookmarked" && isBookmarked);
      const hay = `${ev.id} ${ev.name} ${ev.categoryLabel} ${ev.source} ${ev.description} ${ev.content}`.toLowerCase();
      const matchesSearch = !searchTerm || hay.includes(searchTerm.toLowerCase());
      return matchesType && matchesStatus && matchesSearch;
    });

    if (selectedId && !filtered.some((e) => e.id === selectedId) && filtered.length > 0) {
      selectedId = filtered[0].id;
    }
    const activeEv = caseData.evidence.find((e) => e.id === selectedId) || filtered[0] || null;

    container.innerHTML = `
      <div class="tool-header">
        <div>
          <span class="eyebrow">Evidence Management System</span>
          <h2>Evidence Locker</h2>
          <p class="muted">Inspect artifacts objectively. Clues are not pre-labeled as suspicious — corroborate timestamps, sources, and integrity records yourself.</p>
        </div>
        <div class="tool-header-stats">
          <span class="stat-pill">Reviewed: <strong>${caseState.reviewedEvidenceIds.length}/${caseData.evidence.length}</strong></span>
          <span class="stat-pill stat-pill-amber">Bookmarked: <strong>${caseState.bookmarkedEvidenceIds.length}</strong></span>
        </div>
      </div>

      <div class="filter-bar">
        <input type="search" id="ev-search" class="input-field" placeholder="Search evidence ID, filename, user, IP, or content..." value="${escapeHtml(searchTerm)}" aria-label="Search evidence" />
        <select id="ev-type-filter" class="select-field" aria-label="Filter by evidence type">
          <option value="all">All Types (${caseData.evidence.length})</option>
          ${uniqueTypes
            .map(
              (t) => `<option value="${escapeHtml(t)}" ${typeFilter === t ? "selected" : ""}>${escapeHtml(t)}</option>`
            )
            .join("")}
        </select>
        <select id="ev-status-filter" class="select-field" aria-label="Filter by review status">
          <option value="all" ${statusFilter === "all" ? "selected" : ""}>All Statuses</option>
          <option value="unreviewed" ${statusFilter === "unreviewed" ? "selected" : ""}>Unreviewed</option>
          <option value="reviewed" ${statusFilter === "reviewed" ? "selected" : ""}>Reviewed</option>
          <option value="bookmarked" ${statusFilter === "bookmarked" ? "selected" : ""}>Bookmarked Clues</option>
        </select>
        ${
          compareIds.length === 2
            ? `<button class="btn btn-amber" id="ev-open-compare">Compare Selected (2)</button>`
            : `<span class="compare-hint muted">Compare: ${compareIds.length}/2 selected</span>`
        }
      </div>

      ${compareIds.length === 2 ? renderCompareDrawer(caseData, compareIds) : ""}

      <div class="locker-grid">
        <div class="locker-list" role="list" aria-label="Evidence artifacts">
          ${
            filtered.length === 0
              ? `<div class="empty-state">No evidence items match your current filter.</div>`
              : filtered
                  .map((ev) => {
                    const reviewed = caseState.reviewedEvidenceIds.includes(ev.id);
                    const bookmarked = caseState.bookmarkedEvidenceIds.includes(ev.id);
                    const inCompare = compareIds.includes(ev.id);
                    const isSelected = activeEv && activeEv.id === ev.id;
                    return `
                      <article class="evidence-card ${isSelected ? "is-selected" : ""}" data-ev-id="${escapeHtml(ev.id)}" role="listitem" tabindex="0">
                        <div class="evidence-card-top">
                          <span class="ev-id-badge">${escapeHtml(ev.id)}</span>
                          <span class="ev-cat-tag">${escapeHtml(ev.categoryLabel)}</span>
                        </div>
                        <h3 class="evidence-card-title">${escapeHtml(ev.name)}</h3>
                        <p class="evidence-card-source">${escapeHtml(ev.source)}</p>
                        <div class="evidence-card-footer">
                          <span class="status-dot ${reviewed ? "dot-ok" : "dot-pending"}">${reviewed ? "Reviewed" : "Pending"}</span>
                          <div class="card-mini-actions">
                            ${bookmarked ? `<span class="mini-tag mini-amber">★ Bookmarked</span>` : ""}
                            <button type="button" class="btn-micro ${inCompare ? "is-active" : ""}" data-compare-id="${escapeHtml(ev.id)}" title="Select for side-by-side comparison">
                              ${inCompare ? "Comparing" : "+ Compare"}
                            </button>
                          </div>
                        </div>
                      </article>
                    `;
                  })
                  .join("")
          }
        </div>

        <div class="locker-detail">
          ${activeEv ? renderEvidenceDetail(activeEv, caseData, caseState) : `<div class="empty-state">Select an evidence artifact to inspect its details.</div>`}
        </div>
      </div>
    `;

    // Bind filters
    container.querySelector("#ev-search")?.addEventListener("input", (e) => {
      const pos = e.target.selectionStart;
      searchTerm = e.target.value;
      render();
      const inp = container.querySelector("#ev-search");
      if (inp) {
        inp.focus();
        inp.setSelectionRange(pos, pos);
      }
    });
    container.querySelector("#ev-type-filter")?.addEventListener("change", (e) => {
      typeFilter = e.target.value;
      render();
    });
    container.querySelector("#ev-status-filter")?.addEventListener("change", (e) => {
      statusFilter = e.target.value;
      render();
    });
    container.querySelector("#ev-clear-compare")?.addEventListener("click", () => {
      compareIds = [];
      render();
    });

    // Card clicks
    container.querySelectorAll(".evidence-card").forEach((card) => {
      card.addEventListener("click", (e) => {
        if (e.target.closest("[data-compare-id]")) return;
        selectedId = card.dataset.evId;
        render();
      });
      card.addEventListener("keydown", (e) => {
        if (e.key === "Enter" || e.key === " ") {
          e.preventDefault();
          selectedId = card.dataset.evId;
          render();
        }
      });
    });

    // Compare toggles
    container.querySelectorAll("[data-compare-id]").forEach((btn) => {
      btn.addEventListener("click", (e) => {
        e.stopPropagation();
        const id = btn.dataset.compareId;
        if (compareIds.includes(id)) {
          compareIds = compareIds.filter((x) => x !== id);
        } else {
          if (compareIds.length >= 2) compareIds.shift();
          compareIds.push(id);
        }
        render();
      });
    });

    // Detail actions
    if (activeEv) {
      container.querySelector("#btn-toggle-reviewed")?.addEventListener("click", () => {
        const idx = caseState.reviewedEvidenceIds.indexOf(activeEv.id);
        if (idx >= 0) caseState.reviewedEvidenceIds.splice(idx, 1);
        else caseState.reviewedEvidenceIds.push(activeEv.id);
        onStateChange();
        render();
      });

      container.querySelector("#btn-toggle-bookmark")?.addEventListener("click", () => {
        const idx = caseState.bookmarkedEvidenceIds.indexOf(activeEv.id);
        if (idx >= 0) caseState.bookmarkedEvidenceIds.splice(idx, 1);
        else caseState.bookmarkedEvidenceIds.push(activeEv.id);
        onStateChange();
        render();
      });

      container.querySelector("#ev-investigator-note")?.addEventListener("input", (e) => {
        caseState.evidenceNotes[activeEv.id] = e.target.value;
        onStateChange();
      });

      container.querySelector("#btn-add-ev-link")?.addEventListener("click", () => {
        const targetSelect = container.querySelector("#ev-link-target");
        const reasonInput = container.querySelector("#ev-link-reason");
        const targetId = targetSelect?.value;
        const reason = (reasonInput?.value || "").trim() || "Related artifact";
        if (!targetId || targetId === activeEv.id) return;
        const exists = caseState.evidenceLinks.some(
          (l) => (l.from === activeEv.id && l.to === targetId) || (l.from === targetId && l.to === activeEv.id)
        );
        if (!exists) {
          caseState.evidenceLinks.push({ from: activeEv.id, to: targetId, note: reason });
          onStateChange();
          render();
        }
      });

      container.querySelectorAll("[data-remove-ev-link]").forEach((btn) => {
        btn.addEventListener("click", () => {
          const idx = Number(btn.dataset.removeEvLink);
          caseState.evidenceLinks.splice(idx, 1);
          onStateChange();
          render();
        });
      });

      container.querySelectorAll("[data-jump-tool]").forEach((btn) => {
        btn.addEventListener("click", () => {
          onNavigateTool(btn.dataset.jumpTool);
        });
      });
    }
  }

  render();
}

function renderCompareDrawer(caseData, compareIds) {
  const [a, b] = compareIds.map((id) => caseData.evidence.find((e) => e.id === id));
  if (!a || !b) return "";
  return `
    <section class="compare-panel" aria-label="Side-by-side evidence comparison">
      <div class="compare-panel-head">
        <h3>Side-by-Side Artifact Comparison</h3>
        <button type="button" class="btn btn-ghost btn-sm" id="ev-clear-compare">Close Comparison</button>
      </div>
      <div class="compare-columns">
        ${[a, b]
          .map(
            (ev) => `
          <div class="compare-col">
            <div class="ev-id-badge">${escapeHtml(ev.id)} · ${escapeHtml(ev.categoryLabel)}</div>
            <h4>${escapeHtml(ev.name)}</h4>
            <div class="meta-kv"><span>Acquired:</span> ${escapeHtml(formatTimestamp(ev.acquiredAt, caseData.timezone))}</div>
            <div class="meta-kv"><span>Source:</span> ${escapeHtml(ev.source)}</div>
            <div class="meta-kv"><span>Integrity:</span> ${escapeHtml(ev.integrityStatus)}</div>
            <pre class="forensic-pre">${escapeHtml(ev.content)}</pre>
          </div>
        `
          )
          .join("")}
      </div>
    </section>
  `;
}

function renderEvidenceDetail(ev, caseData, caseState) {
  const reviewed = caseState.reviewedEvidenceIds.includes(ev.id);
  const bookmarked = caseState.bookmarkedEvidenceIds.includes(ev.id);
  const noteText = caseState.evidenceNotes[ev.id] || "";
  const linkedItems = caseState.evidenceLinks
    .map((l, idx) => ({ ...l, idx }))
    .filter((l) => l.from === ev.id || l.to === ev.id);

  const suggestedTool =
    ev.type === "email_header"
      ? { id: "emails", label: "Inspect in Email Header Inspector" }
      : ev.type === "chain_of_custody"
        ? { id: "custody", label: "Open in Chain-of-Custody Viewer" }
        : ev.type === "file_metadata" || ev.sampleFile
          ? { id: "integrity", label: "Verify Hash in File Integrity Lab" }
          : { id: "logs", label: "Analyze in Log Analyzer" };

  return `
    <div class="detail-head">
      <div>
        <div class="detail-badges">
          <span class="ev-id-badge">${escapeHtml(ev.id)}</span>
          <span class="ev-cat-tag">${escapeHtml(ev.categoryLabel)}</span>
          <span class="integrity-pill">${escapeHtml(ev.integrityStatus)}</span>
        </div>
        <h3>${escapeHtml(ev.name)}</h3>
      </div>
      <div class="detail-actions">
        <button type="button" class="btn ${reviewed ? "btn-cyan" : "btn-ghost"}" id="btn-toggle-reviewed">
          ${reviewed ? "✓ Marked Reviewed" : "Mark as Reviewed"}
        </button>
        <button type="button" class="btn ${bookmarked ? "btn-amber" : "btn-ghost"}" id="btn-toggle-bookmark">
          ${bookmarked ? "★ Bookmarked Clue" : "☆ Bookmark Clue"}
        </button>
      </div>
    </div>

    <div class="detail-meta-grid">
      <div><span class="meta-label">Acquisition Timestamp</span><strong>${escapeHtml(formatTimestamp(ev.acquiredAt, caseData.timezone))}</strong></div>
      <div><span class="meta-label">Evidence Source</span><strong>${escapeHtml(ev.source)}</strong></div>
      <div><span class="meta-label">Integrity Status</span><strong>${escapeHtml(ev.integrityStatus)}</strong></div>
      <div><span class="meta-label">Case Timezone</span><strong>${escapeHtml(caseData.timezone)}</strong></div>
    </div>

    <p class="detail-desc">${escapeHtml(ev.description)}</p>

    <div class="artifact-viewer">
      <div class="artifact-viewer-bar">
        <span>Artifact Contents (Read-Only Synthetic Display)</span>
        <button type="button" class="btn-link" data-jump-tool="${suggestedTool.id}">${suggestedTool.label} →</button>
      </div>
      <pre class="forensic-pre">${escapeHtml(ev.content)}</pre>
    </div>

    <div class="detail-subgrid">
      <div class="sub-panel">
        <label class="meta-label" for="ev-investigator-note">Investigator Notes for ${escapeHtml(ev.id)} (Saved Locally)</label>
        <textarea id="ev-investigator-note" class="textarea-field" rows="3" placeholder="Record observations, timestamps, or questions about this artifact...">${escapeHtml(noteText)}</textarea>
      </div>

      <div class="sub-panel">
        <span class="meta-label">Link to Related Evidence Artifact</span>
        <div class="link-row">
          <select id="ev-link-target" class="select-field">
            <option value="">Select another artifact...</option>
            ${caseData.evidence
              .filter((other) => other.id !== ev.id)
              .map((other) => `<option value="${escapeHtml(other.id)}">${escapeHtml(other.id)} — ${escapeHtml(other.name)}</option>`)
              .join("")}
          </select>
          <input id="ev-link-reason" class="input-field" type="text" placeholder="Relationship note (e.g., same timestamp)" />
          <button type="button" class="btn btn-ghost btn-sm" id="btn-add-ev-link">Link</button>
        </div>
        <ul class="linked-ev-list">
          ${
            linkedItems.length === 0
              ? `<li class="muted">No artifact links recorded yet.</li>`
              : linkedItems
                  .map((l) => {
                    const otherId = l.from === ev.id ? l.to : l.from;
                    const other = caseData.evidence.find((e) => e.id === otherId);
                    return `
                      <li>
                        <span><strong>${escapeHtml(otherId)}</strong> (${escapeHtml(other?.name || "")}) — <em>${escapeHtml(l.note)}</em></span>
                        <button type="button" class="btn-micro" data-remove-ev-link="${l.idx}">Remove</button>
                      </li>
                    `;
                  })
                  .join("")
          }
        </ul>
      </div>
    </div>
  `;
}
