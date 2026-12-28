/**
 * Interactive Timeline Builder.
 * Supports HTML5 drag-and-drop AND accessible keyboard controls (Add, Move Up, Move Down, Remove).
 * Strictly uses timestamps grounded in the case evidence with explicit timezone labeling.
 */

import { escapeHtml, formatTimestamp } from "../modules/security.js";

export function renderTimelineBuilder(container, { caseData, caseState, onStateChange }) {
  const candidates = caseData.timelineCandidates || [];
  const byId = new Map(candidates.map((c) => [c.id, c]));
  let draftFeedback = null;
  let draggedId = null;

  function evaluateTimelineDraft() {
    const order = caseState.timelineOrder || [];
    const expected = caseData.scoring.expectedTimelineOrder || [];
    if (order.length === 0) {
      return {
        status: "warning",
        headline: "Timeline is empty",
        messages: ["Add key incident events from the Evidence Event Pool on the left and arrange them chronologically."],
      };
    }

    const messages = [];
    // Check chronological order of timestamps
    let outOfOrder = false;
    for (let i = 0; i < order.length - 1; i++) {
      const a = byId.get(order[i]);
      const b = byId.get(order[i + 1]);
      if (a && b && new Date(a.timestamp).getTime() > new Date(b.timestamp).getTime()) {
        outOfOrder = true;
        messages.push(
          `Chronology error: "${a.label}" (${formatTimestamp(a.timestamp, caseData.timezone)}) occurs AFTER "${b.label}" (${formatTimestamp(b.timestamp, caseData.timezone)}).`
        );
      }
    }

    // Check unsupported / non-key events
    const nonKey = order.filter((id) => byId.get(id) && !byId.get(id).isKeyEvent);
    if (nonKey.length > 0) {
      messages.push(
        `${nonKey.length} selected event(s) represent routine or unrelated background activity rather than the core incident sequence.`
      );
    }

    const missingCount = expected.filter((id) => !order.includes(id)).length;
    if (missingCount > 0) {
      messages.push(`${missingCount} key incident event(s) from the evidence are still missing from your timeline.`);
    }

    const exact =
      !outOfOrder &&
      nonKey.length === 0 &&
      missingCount === 0 &&
      order.length === expected.length &&
      order.every((id, idx) => id === expected[idx]);

    return {
      status: exact ? "success" : "warning",
      headline: exact
        ? "Timeline Verified — Exact Chronological Incident Sequence!"
        : "Timeline Needs Refinement",
      messages: exact
        ? ["All key evidence-backed events are present in exact chronological order with no extraneous noise."]
        : messages,
    };
  }

  function render() {
    const placedIds = caseState.timelineOrder || [];
    const available = candidates.filter((c) => !placedIds.includes(c.id));

    container.innerHTML = `
      <div class="tool-header">
        <div>
          <span class="eyebrow">Chronological Incident Reconstruction · ${escapeHtml(caseData.timezone)}</span>
          <h2>Interactive Timeline Builder</h2>
          <p class="muted">Select only the key incident events backed by evidence, add them to your timeline, and arrange them in chronological order (earliest to latest). Use drag-and-drop or the Up/Down buttons.</p>
        </div>
        <div class="tool-header-stats">
          <span class="stat-pill">Placed: <strong>${placedIds.length}</strong> events</span>
          <button type="button" class="btn btn-cyan btn-sm" id="btn-check-timeline">Check Timeline Draft</button>
        </div>
      </div>

      ${
        draftFeedback
          ? `
        <div class="alert-banner ${draftFeedback.status === "success" ? "alert-cyan" : "alert-amber"}">
          <strong>${escapeHtml(draftFeedback.headline)}</strong>
          <ul>${draftFeedback.messages.map((m) => `<li>${escapeHtml(m)}</li>`).join("")}</ul>
        </div>
      `
          : ""
      }

      <div class="timeline-workspace">
        <section class="panel-card">
          <h3>Evidence Event Pool</h3>
          <p class="muted small">Every event below comes directly from a case artifact (never fabricated). Filter out unrelated routine activity.</p>
          <div class="event-pool">
            ${
              available.length === 0
                ? `<div class="empty-state">All candidate events are currently on your timeline.</div>`
                : available
                    .map(
                      (ev) => `
                  <article class="tl-pool-card">
                    <div class="tl-card-top">
                      <span class="mono tl-time">${escapeHtml(formatTimestamp(ev.timestamp, caseData.timezone))}</span>
                      <span class="ev-id-badge">${escapeHtml(ev.sourceEvidenceId)}</span>
                    </div>
                    <p>${escapeHtml(ev.label)}</p>
                    <button type="button" class="btn btn-ghost btn-sm" data-add-tl="${escapeHtml(ev.id)}">+ Add to Timeline</button>
                  </article>
                `
                    )
                    .join("")
            }
          </div>
        </section>

        <section class="panel-card">
          <div class="meta-card-head">
            <div>
              <h3>Reconstructed Investigation Timeline</h3>
              <p class="muted small">Earliest event at top → latest event at bottom. Automatically synced with Case Submission.</p>
            </div>
            ${
              placedIds.length > 0
                ? `<button type="button" class="btn btn-ghost btn-sm" id="btn-clear-timeline">Clear</button>`
                : ""
            }
          </div>

          <ol class="tl-dropzone" id="tl-dropzone" aria-label="Reconstructed timeline entries">
            ${
              placedIds.length === 0
                ? `<li class="empty-state">Click "+ Add to Timeline" on events from the left pool to start reconstructing the incident.</li>`
                : placedIds
                    .map((id, idx) => {
                      const ev = byId.get(id);
                      if (!ev) return "";
                      return `
                        <li class="tl-entry" draggable="true" data-tl-id="${escapeHtml(id)}" data-tl-index="${idx}">
                          <div class="tl-step-num">${idx + 1}</div>
                          <div class="tl-entry-body">
                            <div class="tl-card-top">
                              <span class="mono tl-time">${escapeHtml(formatTimestamp(ev.timestamp, caseData.timezone))}</span>
                              <span class="ev-id-badge">Source: ${escapeHtml(ev.sourceEvidenceId)}</span>
                            </div>
                            <p>${escapeHtml(ev.label)}</p>
                          </div>
                          <div class="tl-controls" role="group" aria-label="Reorder timeline entry">
                            <button type="button" class="btn-micro" data-move-up="${idx}" ${idx === 0 ? "disabled" : ""} title="Move earlier">↑</button>
                            <button type="button" class="btn-micro" data-move-down="${idx}" ${idx === placedIds.length - 1 ? "disabled" : ""} title="Move later">↓</button>
                            <button type="button" class="btn-micro btn-micro-danger" data-remove-tl="${idx}" title="Remove from timeline">✕</button>
                          </div>
                        </li>
                      `;
                    })
                    .join("")
            }
          </ol>
        </section>
      </div>
    `;

    // Add event buttons
    container.querySelectorAll("[data-add-tl]").forEach((btn) => {
      btn.addEventListener("click", () => {
        const id = btn.dataset.addTl;
        if (!caseState.timelineOrder.includes(id)) {
          caseState.timelineOrder.push(id);
          draftFeedback = null;
          onStateChange();
          render();
        }
      });
    });

    // Move up / down / remove (accessible controls)
    container.querySelectorAll("[data-move-up]").forEach((btn) => {
      btn.addEventListener("click", () => {
        const idx = Number(btn.dataset.moveUp);
        if (idx > 0) {
          const arr = caseState.timelineOrder;
          [arr[idx - 1], arr[idx]] = [arr[idx], arr[idx - 1]];
          draftFeedback = null;
          onStateChange();
          render();
        }
      });
    });

    container.querySelectorAll("[data-move-down]").forEach((btn) => {
      btn.addEventListener("click", () => {
        const idx = Number(btn.dataset.moveDown);
        const arr = caseState.timelineOrder;
        if (idx < arr.length - 1) {
          [arr[idx + 1], arr[idx]] = [arr[idx], arr[idx + 1]];
          draftFeedback = null;
          onStateChange();
          render();
        }
      });
    });

    container.querySelectorAll("[data-remove-tl]").forEach((btn) => {
      btn.addEventListener("click", () => {
        const idx = Number(btn.dataset.removeTl);
        caseState.timelineOrder.splice(idx, 1);
        draftFeedback = null;
        onStateChange();
        render();
      });
    });

    // Drag and drop reordering
    container.querySelectorAll(".tl-entry").forEach((item) => {
      item.addEventListener("dragstart", () => {
        draggedId = item.dataset.tlId;
        item.classList.add("is-dragging");
      });
      item.addEventListener("dragend", () => {
        draggedId = null;
        item.classList.remove("is-dragging");
      });
      item.addEventListener("dragover", (e) => {
        e.preventDefault();
        item.classList.add("drag-over");
      });
      item.addEventListener("dragleave", () => {
        item.classList.remove("drag-over");
      });
      item.addEventListener("drop", (e) => {
        e.preventDefault();
        item.classList.remove("drag-over");
        const targetId = item.dataset.tlId;
        if (!draggedId || draggedId === targetId) return;
        const arr = caseState.timelineOrder;
        const fromIdx = arr.indexOf(draggedId);
        const toIdx = arr.indexOf(targetId);
        if (fromIdx >= 0 && toIdx >= 0) {
          const [moved] = arr.splice(fromIdx, 1);
          arr.splice(toIdx, 0, moved);
          draftFeedback = null;
          onStateChange();
          render();
        }
      });
    });

    container.querySelector("#btn-clear-timeline")?.addEventListener("click", () => {
      caseState.timelineOrder = [];
      draftFeedback = null;
      onStateChange();
      render();
    });

    container.querySelector("#btn-check-timeline")?.addEventListener("click", () => {
      draftFeedback = evaluateTimelineDraft();
      render();
    });
  }

  render();
}
