/**
 * Investigation Notebook, Case Submission & Deterministic Evaluation,
 * and Printable / Downloadable Investigation Report Generator.
 */

import { escapeHtml, formatTimestamp } from "../modules/security.js";
import { evaluateCaseSubmission } from "../modules/scoring.js";
import { renderEvaluationChart } from "../modules/analytics.js";

/* =========================================================================
   INVESTIGATION NOTEBOOK
   ========================================================================= */
export function renderInvestigationNotebook(container, { caseData, caseState, onStateChange }) {
  const fields = [
    { key: "observations", label: "General Observations", placeholder: "Record factual observations from logs, files, headers, and witness statements..." },
    { key: "hypotheses", label: "Working Hypotheses", placeholder: "What sequence of events best explains the evidence so far?" },
    { key: "evidenceRefs", label: "Key Evidence References", placeholder: "Click an evidence chip below to insert artifact IDs quickly, or list supporting citations..." },
    { key: "alternatives", label: "Alternative Explanations", placeholder: "Could an unlocked screen, scheduled backup, stale permission, or mistaken witness explain an anomaly?" },
    { key: "questions", label: "Unanswered Questions & Evidence Gaps", placeholder: "What logs are missing (e.g., CCTV, export audit, custody gaps) that limit certainty?" },
  ];

  container.innerHTML = `
    <div class="tool-header">
      <div>
        <span class="eyebrow">Investigator Case Journal</span>
        <h2>Investigation Notebook</h2>
        <p class="muted">Notes save automatically to your browser's LocalStorage as you switch between tools and are included in your final case report.</p>
      </div>
      <span class="stat-pill">Auto-Saved Locally</span>
    </div>

    <div class="alert-banner alert-amber">
      <strong>Privacy Notice (Training Scenarios Only):</strong> Do <strong>not</strong> enter real personal data, credentials, private emails, or real-world investigation details. CyberDetective is strictly for fictional educational cases and stores notes locally in your browser.
    </div>

    <div class="panel-card">
      <div class="meta-label">Quick-Insert Evidence Reference Chips</div>
      <div class="chip-row">
        ${caseData.evidence
          .map(
            (ev) => `<button type="button" class="btn-chip" data-insert-ev="${escapeHtml(ev.id)}">+ ${escapeHtml(ev.id)}: ${escapeHtml(ev.name.slice(0, 34))}</button>`
          )
          .join("")}
      </div>
    </div>

    <div class="notebook-grid">
      ${fields
        .map(
          (f) => `
        <div class="panel-card">
          <label class="meta-label" for="nb-${f.key}">${escapeHtml(f.label)}</label>
          <textarea id="nb-${f.key}" class="textarea-field" rows="4" data-nb-key="${f.key}" placeholder="${escapeHtml(f.placeholder)}">${escapeHtml(caseState.notebook[f.key] || "")}</textarea>
        </div>
      `
        )
        .join("")}
    </div>
  `;

  container.querySelectorAll("[data-nb-key]").forEach((ta) => {
    ta.addEventListener("input", (e) => {
      caseState.notebook[ta.dataset.nbKey] = e.target.value;
      onStateChange();
    });
  });

  container.querySelectorAll("[data-insert-ev]").forEach((btn) => {
    btn.addEventListener("click", () => {
      const id = btn.dataset.insertEv;
      const ta = container.querySelector("#nb-evidenceRefs");
      if (!ta) return;
      const current = ta.value.trim();
      ta.value = current ? `${current}\n- ${id}: ` : `- ${id}: `;
      caseState.notebook.evidenceRefs = ta.value;
      ta.focus();
      onStateChange();
    });
  });
}

/* =========================================================================
   REPORT GENERATOR (Pure HTML builder — testable & printable)
   ========================================================================= */
export function buildInvestigationReportData(caseData, caseState, profile) {
  const evalResult = caseState.lastEvaluation;
  const draft = caseState.submissionDraft || {};
  const q = caseData.submissionQuestions;
  const evById = new Map(caseData.evidence.map((e) => [e.id, e]));
  const tlById = new Map(caseData.timelineCandidates.map((t) => [t.id, t]));

  const findOptText = (question, optId) =>
    question.options.find((o) => o.id === optId)?.text || "Not selected";

  const examinedEvidence = caseData.evidence.filter(
    (e) =>
      caseState.reviewedEvidenceIds.includes(e.id) ||
      (draft.selectedEvidenceIds || []).includes(e.id)
  );

  const reconstructedTimeline = (caseState.timelineOrder || [])
    .map((id) => tlById.get(id))
    .filter(Boolean);

  return {
    generatedAt: new Date().toISOString(),
    caseId: caseData.id.toUpperCase(),
    caseNumber: caseData.number,
    caseTitle: caseData.title,
    organization: caseData.organization.name,
    timezone: caseData.timezone,
    investigatorName: profile.displayName || "Trainee Investigator",
    badgeNumber: profile.badgeNumber || "CD-2026-01",
    incidentSummary: findOptText(q.whatHappened, draft.whatHappened),
    plausibleExplanation: findOptText(q.plausibleExplanation, draft.plausibleExplanation),
    evidenceSufficiency: findOptText(q.evidenceSufficiency, draft.evidenceSufficiency),
    freeTextSummary: (draft.freeTextSummary || "").trim(),
    examinedEvidence: examinedEvidence.map((e) => ({
      id: e.id,
      name: e.name,
      category: e.categoryLabel,
      source: e.source,
      citedAsKey: (draft.selectedEvidenceIds || []).includes(e.id),
    })),
    reconstructedTimeline: reconstructedTimeline.map((t) => ({
      timestamp: formatTimestamp(t.timestamp, caseData.timezone),
      label: t.label,
      sourceEvidenceId: t.sourceEvidenceId,
    })),
    limitations: (draft.uncertainties || []).map((id) => findOptText(q.uncertainties, id)),
    defensiveActions: (draft.defensiveActions || []).map((id) => findOptText(q.defensiveActions, id)),
    notebook: caseState.notebook || {},
    evaluation: evalResult || null,
  };
}

export function buildPrintableReportHtml(report) {
  const score = report.evaluation ? `${report.evaluation.total} / ${report.evaluation.maxScore} (${report.evaluation.grade})` : "Pending Submission";
  const breakdownRows = report.evaluation
    ? `
      <tr><td>Evidence Identification</td><td>${report.evaluation.breakdown.evidenceIdentification} / 25</td></tr>
      <tr><td>Timeline Reconstruction</td><td>${report.evaluation.breakdown.timelineReconstruction} / 25</td></tr>
      <tr><td>Evidence Correlation Board</td><td>${report.evaluation.breakdown.evidenceCorrelation} / 20</td></tr>
      <tr><td>Investigation Conclusions</td><td>${report.evaluation.breakdown.investigationConclusions} / 20</td></tr>
      <tr><td>Defensive Recommendations</td><td>${report.evaluation.breakdown.defensiveRecommendations} / 10</td></tr>
    `
    : "";

  return `<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8" />
<title>CyberDetective Report — ${escapeHtml(report.caseId)}: ${escapeHtml(report.caseTitle)}</title>
<style>
  body { font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; color: #0f172a; max-width: 860px; margin: 24px auto; padding: 0 24px; line-height: 1.55; }
  header { border-bottom: 3px solid #0f172a; padding-bottom: 14px; margin-bottom: 20px; display: flex; justify-content: space-between; align-items: flex-end; gap: 16px; }
  h1 { margin: 0 0 4px; font-size: 22px; }
  h2 { font-size: 15px; text-transform: uppercase; letter-spacing: 0.06em; color: #0369a1; border-bottom: 1px solid #cbd5e1; padding-bottom: 4px; margin-top: 22px; }
  .banner { background: #f8fafc; border-left: 4px solid #f59e0b; padding: 10px 14px; font-size: 13px; margin-bottom: 18px; }
  .meta-grid { display: grid; grid-template-columns: repeat(2, 1fr); gap: 8px 20px; font-size: 13px; background: #f1f5f9; padding: 12px 16px; border-radius: 6px; }
  table { width: 100%; border-collapse: collapse; margin-top: 8px; font-size: 13px; }
  th, td { border: 1px solid #cbd5e1; padding: 7px 10px; text-align: left; }
  th { background: #e2e8f0; }
  ul, ol { margin: 6px 0 0; padding-left: 20px; }
  .mono { font-family: ui-monospace, SFMono-Regular, Menlo, monospace; font-size: 12px; }
  @media print { body { margin: 0; } }
</style>
</head>
<body>
  <header>
    <div>
      <div style="font-size:11px;letter-spacing:0.12em;text-transform:uppercase;color:#475569;">CyberDetective · Educational Digital Forensics Report</div>
      <h1>Case ${escapeHtml(report.caseNumber)}: ${escapeHtml(report.caseTitle)}</h1>
      <div style="font-size:13px;color:#334155;">Fictional Organization: ${escapeHtml(report.organization)}</div>
    </div>
    <div style="text-align:right;font-size:12px;">
      <strong>Final Score:</strong> ${escapeHtml(score)}<br/>
      Generated: ${escapeHtml(report.generatedAt.slice(0, 19).replace("T", " "))} UTC
    </div>
  </header>

  <div class="banner">
    <strong>Educational Disclaimer:</strong> All individuals, organizations, evidence artifacts, and scenarios in this report are completely fictional and generated strictly for cybersecurity training.
  </div>

  <div class="meta-grid">
    <div><strong>Case ID:</strong> ${escapeHtml(report.caseId)}</div>
    <div><strong>Investigator:</strong> ${escapeHtml(report.investigatorName)} (${escapeHtml(report.badgeNumber)})</div>
    <div><strong>Case Timezone:</strong> ${escapeHtml(report.timezone)}</div>
    <div><strong>Artifacts Examined:</strong> ${report.examinedEvidence.length}</div>
  </div>

  <h2>1. Incident Summary &amp; Findings</h2>
  <p><strong>What Happened:</strong> ${escapeHtml(report.incidentSummary)}</p>
  <p><strong>Most Plausible Explanation:</strong> ${escapeHtml(report.plausibleExplanation)}</p>
  <p><strong>Evidentiary Sufficiency:</strong> ${escapeHtml(report.evidenceSufficiency)}</p>
  ${report.freeTextSummary ? `<p><strong>Investigator Written Summary (Non-Scored):</strong> ${escapeHtml(report.freeTextSummary)}</p>` : ""}

  <h2>2. Supporting Evidence Examined</h2>
  <table>
    <thead><tr><th>ID</th><th>Artifact Name</th><th>Type</th><th>Role in Submission</th></tr></thead>
    <tbody>
      ${
        report.examinedEvidence.length === 0
          ? `<tr><td colspan="4">No evidence artifacts recorded.</td></tr>`
          : report.examinedEvidence
              .map(
                (e) =>
                  `<tr><td class="mono">${escapeHtml(e.id)}</td><td>${escapeHtml(e.name)}</td><td>${escapeHtml(e.category)}</td><td>${e.citedAsKey ? "Cited as Supporting Evidence" : "Reviewed"}</td></tr>`
              )
              .join("")
      }
    </tbody>
  </table>

  <h2>3. Reconstructed Timeline (${escapeHtml(report.timezone)})</h2>
  <ol>
    ${
      report.reconstructedTimeline.length === 0
        ? `<li>No timeline events submitted.</li>`
        : report.reconstructedTimeline
            .map((t) => `<li><span class="mono">${escapeHtml(t.timestamp)}</span> — ${escapeHtml(t.label)} <em>[${escapeHtml(t.sourceEvidenceId)}]</em></li>`)
            .join("")
    }
  </ol>

  <h2>4. Remaining Uncertainties &amp; Limitations</h2>
  <ul>
    ${report.limitations.length === 0 ? `<li>None selected.</li>` : report.limitations.map((l) => `<li>${escapeHtml(l)}</li>`).join("")}
  </ul>

  <h2>5. Recommended Defensive Actions</h2>
  <ul>
    ${report.defensiveActions.length === 0 ? `<li>None selected.</li>` : report.defensiveActions.map((d) => `<li>${escapeHtml(d)}</li>`).join("")}
  </ul>

  ${
    report.evaluation
      ? `
    <h2>6. Investigation Evaluation Score (${report.evaluation.total}/100)</h2>
    <table>
      <thead><tr><th>Rubric Category</th><th>Points Earned</th></tr></thead>
      <tbody>${breakdownRows}</tbody>
    </table>
  `
      : ""
  }
</body>
</html>`;
}

/* =========================================================================
   CASE SUBMISSION, SCORING & REPORT VIEW
   ========================================================================= */
export function renderCaseSubmission(container, { caseData, caseState, appState, onStateChange, onEvaluationSaved }) {
  const draft = caseState.submissionDraft;
  const q = caseData.submissionQuestions;
  let showReportPreview = false;

  function render() {
    const evResult = caseState.lastEvaluation;
    const boardLinks = caseState.boardState?.links || [];
    const timelineCount = (caseState.timelineOrder || []).length;

    container.innerHTML = `
      <div class="tool-header">
        <div>
          <span class="eyebrow">Deterministic 100-Point Forensic Rubric</span>
          <h2>Case Submission &amp; Investigation Report</h2>
          <p class="muted">Submit your evidence-based findings. Structured answers, evidence selection, timeline reconstruction, and board relationships are scored deterministically out of 100 points.</p>
        </div>
        <div class="tool-header-stats">
          <span class="stat-pill">Timeline: <strong>${timelineCount}</strong> events</span>
          <span class="stat-pill">Board Links: <strong>${boardLinks.length}</strong></span>
          ${caseState.completed ? `<span class="stat-pill stat-pill-amber">Best Score: <strong>${caseState.bestScore}/100</strong></span>` : ""}
        </div>
      </div>

      <div class="edu-callout">
        <strong>Transparent Rubric (100 pts):</strong> Evidence Identification (<strong>25</strong>) · Timeline Reconstruction (<strong>25</strong>) · Evidence Correlation Board (<strong>20</strong>) · Investigation Conclusions &amp; Uncertainty (<strong>20</strong>) · Defensive Recommendations (<strong>10</strong>). Free-text notes are saved locally and exported to your report, but are <strong>not</strong> automatically scored.
      </div>

      <form id="case-submission-form" class="submission-stack">
        <!-- 1. Supporting Evidence Selection -->
        <section class="panel-card">
          <div class="meta-card-head">
            <div>
              <h3>1. Relevant Supporting Evidence (25 pts)</h3>
              <p class="muted small">Select the key artifacts that directly support your incident findings. Avoid selecting unrelated benign distractors.</p>
            </div>
            <button type="button" class="btn btn-ghost btn-sm" id="btn-sync-bookmarks">Import Bookmarked Clues (${caseState.bookmarkedEvidenceIds.length})</button>
          </div>
          <div class="checkbox-grid">
            ${caseData.evidence
              .map((ev) => {
                const checked = (draft.selectedEvidenceIds || []).includes(ev.id);
                return `
                  <label class="choice-card ${checked ? "is-checked" : ""}">
                    <input type="checkbox" name="selectedEvidenceIds" value="${escapeHtml(ev.id)}" ${checked ? "checked" : ""} />
                    <span><strong>${escapeHtml(ev.id)}</strong> — ${escapeHtml(ev.name)} <em class="muted">(${escapeHtml(ev.categoryLabel)})</em></span>
                  </label>
                `;
              })
              .join("")}
          </div>
        </section>

        <!-- 2. What Happened -->
        <section class="panel-card">
          <h3>2. What Happened? (6 pts)</h3>
          <p class="muted small">${escapeHtml(q.whatHappened.prompt)}</p>
          <div class="radio-stack">
            ${q.whatHappened.options
              .map(
                (opt) => `
              <label class="choice-card ${draft.whatHappened === opt.id ? "is-checked" : ""}">
                <input type="radio" name="whatHappened" value="${escapeHtml(opt.id)}" ${draft.whatHappened === opt.id ? "checked" : ""} />
                <span>${escapeHtml(opt.text)}</span>
              </label>
            `
              )
              .join("")}
          </div>
        </section>

        <!-- 3. Most Plausible Explanation -->
        <section class="panel-card">
          <h3>3. Most Plausible Explanation (6 pts)</h3>
          <p class="muted small">${escapeHtml(q.plausibleExplanation.prompt)}</p>
          <div class="radio-stack">
            ${q.plausibleExplanation.options
              .map(
                (opt) => `
              <label class="choice-card ${draft.plausibleExplanation === opt.id ? "is-checked" : ""}">
                <input type="radio" name="plausibleExplanation" value="${escapeHtml(opt.id)}" ${draft.plausibleExplanation === opt.id ? "checked" : ""} />
                <span>${escapeHtml(opt.text)}</span>
              </label>
            `
              )
              .join("")}
          </div>
        </section>

        <!-- 4. Evidence Sufficiency -->
        <section class="panel-card">
          <h3>4. Evidentiary Sufficiency Assessment (4 pts)</h3>
          <p class="muted small">${escapeHtml(q.evidenceSufficiency.prompt)}</p>
          <div class="radio-stack">
            ${q.evidenceSufficiency.options
              .map(
                (opt) => `
              <label class="choice-card ${draft.evidenceSufficiency === opt.id ? "is-checked" : ""}">
                <input type="radio" name="evidenceSufficiency" value="${escapeHtml(opt.id)}" ${draft.evidenceSufficiency === opt.id ? "checked" : ""} />
                <span>${escapeHtml(opt.text)}</span>
              </label>
            `
              )
              .join("")}
          </div>
        </section>

        <!-- 5. Remaining Uncertainties -->
        <section class="panel-card">
          <h3>5. Remaining Uncertainties &amp; Evidence Limitations (4 pts)</h3>
          <p class="muted small">${escapeHtml(q.uncertainties.prompt)}</p>
          <div class="radio-stack">
            ${q.uncertainties.options
              .map((opt) => {
                const checked = (draft.uncertainties || []).includes(opt.id);
                return `
                  <label class="choice-card ${checked ? "is-checked" : ""}">
                    <input type="checkbox" name="uncertainties" value="${escapeHtml(opt.id)}" ${checked ? "checked" : ""} />
                    <span>${escapeHtml(opt.text)}</span>
                  </label>
                `;
              })
              .join("")}
          </div>
        </section>

        <!-- 6. Defensive Recommendations -->
        <section class="panel-card">
          <h3>6. Recommended Defensive Actions (10 pts)</h3>
          <p class="muted small">${escapeHtml(q.defensiveActions.prompt)}</p>
          <div class="radio-stack">
            ${q.defensiveActions.options
              .map((opt) => {
                const checked = (draft.defensiveActions || []).includes(opt.id);
                return `
                  <label class="choice-card ${checked ? "is-checked" : ""}">
                    <input type="checkbox" name="defensiveActions" value="${escapeHtml(opt.id)}" ${checked ? "checked" : ""} />
                    <span>${escapeHtml(opt.text)}</span>
                  </label>
                `;
              })
              .join("")}
          </div>
        </section>

        <!-- 7. Free-Text Executive Summary (Explicitly Non-Scored) -->
        <section class="panel-card">
          <h3>7. Optional Written Executive Summary <span class="badge-annotation">Saved for Report · Not Automatically Scored</span></h3>
          <p class="muted small">Summarize your reasoning in your own words. This field is saved locally and printed in your downloadable report, but is intentionally not auto-graded.</p>
          <textarea id="sub-free-summary" class="textarea-field" rows="3" placeholder="Write a concise executive summary for your portfolio report (fictional case details only)...">${escapeHtml(draft.freeTextSummary || "")}</textarea>
        </section>

        <div class="submission-actions">
          <button type="submit" class="btn btn-cyan btn-lg">Submit Investigation for Evaluation</button>
          <button type="button" class="btn btn-amber" id="btn-download-report">Download Report (HTML / PDF-Ready)</button>
          <button type="button" class="btn btn-ghost" id="btn-print-report">Print / Save as PDF</button>
        </div>
      </form>

      ${evResult ? renderEvaluationPanel(evResult) : ""}
      ${showReportPreview ? renderReportPreviewModal(buildInvestigationReportData(caseData, caseState, appState.profile)) : ""}
    `;

    // Sync checkboxes & radios into draft immediately
    const form = container.querySelector("#case-submission-form");
    form?.addEventListener("change", (e) => {
      const target = e.target;
      if (target.name === "selectedEvidenceIds") {
        draft.selectedEvidenceIds = Array.from(form.querySelectorAll('input[name="selectedEvidenceIds"]:checked')).map((el) => el.value);
      } else if (target.name === "uncertainties") {
        draft.uncertainties = Array.from(form.querySelectorAll('input[name="uncertainties"]:checked')).map((el) => el.value);
      } else if (target.name === "defensiveActions") {
        draft.defensiveActions = Array.from(form.querySelectorAll('input[name="defensiveActions"]:checked')).map((el) => el.value);
      } else if (["whatHappened", "plausibleExplanation", "evidenceSufficiency"].includes(target.name)) {
        draft[target.name] = target.value;
      }
      target.closest(".choice-card")?.classList.toggle("is-checked", target.checked);
      if (target.type === "radio") {
        form.querySelectorAll(`input[name="${target.name}"]`).forEach((r) => {
          r.closest(".choice-card")?.classList.toggle("is-checked", r.checked);
        });
      }
      onStateChange();
    });

    container.querySelector("#sub-free-summary")?.addEventListener("input", (e) => {
      draft.freeTextSummary = e.target.value;
      onStateChange();
    });

    container.querySelector("#btn-sync-bookmarks")?.addEventListener("click", () => {
      const merged = new Set([...(draft.selectedEvidenceIds || []), ...(caseState.bookmarkedEvidenceIds || [])]);
      draft.selectedEvidenceIds = [...merged];
      onStateChange();
      render();
    });

    form?.addEventListener("submit", (e) => {
      e.preventDefault();
      const boardPairs = (caseState.boardState?.links || []).map((l) => [l.from, l.to]);
      const result = evaluateCaseSubmission(caseData, {
        selectedEvidenceIds: draft.selectedEvidenceIds || [],
        timelineOrder: caseState.timelineOrder || [],
        boardPairs,
        whatHappened: draft.whatHappened,
        plausibleExplanation: draft.plausibleExplanation,
        evidenceSufficiency: draft.evidenceSufficiency,
        uncertainties: draft.uncertainties || [],
        defensiveActions: draft.defensiveActions || [],
      });
      caseState.attempts = (caseState.attempts || 0) + 1;
      caseState.lastScore = result.total;
      caseState.bestScore = Math.max(caseState.bestScore || 0, result.total);
      caseState.lastEvaluation = result;
      caseState.completed = true;
      caseState.completedAt = new Date().toISOString();
      onEvaluationSaved(result);
      render();
      container.querySelector("#evaluation-results")?.scrollIntoView({ behavior: "smooth" });
    });

    container.querySelector("#btn-download-report")?.addEventListener("click", () => {
      const report = buildInvestigationReportData(caseData, caseState, appState.profile);
      const html = buildPrintableReportHtml(report);
      const blob = new Blob([html], { type: "text/html;charset=utf-8" });
      const url = URL.createObjectURL(blob);
      const a = document.createElement("a");
      a.href = url;
      a.download = `CyberDetective_${caseData.id}_Report.html`;
      document.body.appendChild(a);
      a.click();
      a.remove();
      setTimeout(() => URL.revokeObjectURL(url), 1000);
    });

    container.querySelector("#btn-print-report")?.addEventListener("click", () => {
      showReportPreview = true;
      render();
      container.querySelector("#printable-report-sheet")?.scrollIntoView({ behavior: "auto", block: "start" });
    });

    container.querySelector("#btn-trigger-window-print")?.addEventListener("click", () => {
      window.print();
    });

    container.querySelector("#btn-close-report-preview")?.addEventListener("click", () => {
      showReportPreview = false;
      render();
    });

    // Render Chart.js rubric breakdown if evaluated
    if (evResult) {
      const canvas = container.querySelector("#eval-rubric-chart");
      if (canvas) renderEvaluationChart(canvas, evResult);
    }
  }

  render();
}

function renderEvaluationPanel(res) {
  return `
    <section id="evaluation-results" class="panel-card eval-panel">
      <div class="eval-hero">
        <div>
          <span class="eyebrow">Forensic Evaluation Complete</span>
          <h2>${res.total} <span class="eval-max">/ ${res.maxScore}</span></h2>
          <p class="eval-grade">${escapeHtml(res.grade)}</p>
        </div>
        <div class="eval-chart-box">
          <canvas id="eval-rubric-chart" width="320" height="190" aria-label="Score breakdown chart"></canvas>
        </div>
      </div>

      <p class="muted small">${escapeHtml(res.nonScoredFieldsNote)}</p>

      <div class="eval-breakdown-grid">
        <div class="score-tile"><span>Evidence Identification</span><strong>${res.breakdown.evidenceIdentification} / 25</strong></div>
        <div class="score-tile"><span>Timeline Reconstruction</span><strong>${res.breakdown.timelineReconstruction} / 25</strong></div>
        <div class="score-tile"><span>Evidence Correlation</span><strong>${res.breakdown.evidenceCorrelation} / 20</strong></div>
        <div class="score-tile"><span>Conclusions &amp; Uncertainty</span><strong>${res.breakdown.investigationConclusions} / 20</strong></div>
        <div class="score-tile"><span>Defensive Actions</span><strong>${res.breakdown.defensiveRecommendations} / 10</strong></div>
      </div>

      <div class="eval-columns">
        <div>
          <h4>✓ Correct Findings</h4>
          <ul class="eval-list">
            ${res.correctFindings.length === 0 ? `<li class="muted">Review the walkthrough below to strengthen your findings.</li>` : res.correctFindings.map((f) => `<li>${escapeHtml(f)}</li>`).join("")}
          </ul>

          <h4>Timeline &amp; Board Assessment</h4>
          <ul class="eval-list">
            ${res.timelineFeedback.map((f) => `<li>${escapeHtml(f)}</li>`).join("")}
            <li>Evidence Board Relationships Matched: <strong>${res.boardSummary.matched} / ${res.boardSummary.expected}</strong>${res.boardSummary.extra > 0 ? ` (${res.boardSummary.extra} extra/unverified link(s))` : ""}.</li>
          </ul>
        </div>

        <div>
          <h4>Missed Key Evidence &amp; Incorrect Assumptions</h4>
          <ul class="eval-list">
            ${res.missedEvidence.map((m) => `<li><strong>Missed ${escapeHtml(m.id)}</strong> (${escapeHtml(m.name)}): ${escapeHtml(m.note)}</li>`).join("")}
            ${res.distractorsSelected.map((d) => `<li><strong>Benign Distractor Selected (${escapeHtml(d.id)})</strong>: ${escapeHtml(d.note)}</li>`).join("")}
            ${res.incorrectAssumptions.map((a) => `<li>${escapeHtml(a)}</li>`).join("")}
            ${res.missedEvidence.length === 0 && res.distractorsSelected.length === 0 && res.incorrectAssumptions.length === 0 ? `<li class="muted">No missed evidence or incorrect assumptions detected!</li>` : ""}
          </ul>
        </div>
      </div>

      <div class="walkthrough-box">
        <h3>Detailed Forensic Solution Walkthrough</h3>
        <p class="walkthrough-headline">${escapeHtml(res.solution.headline)}</p>
        <ol>
          ${res.solution.walkthrough.map((step) => `<li>${escapeHtml(step)}</li>`).join("")}
        </ol>
        <div class="eval-columns">
          <div>
            <h4>Alternative Explanations Evaluated</h4>
            <ul>${res.solution.alternativeExplanationsConsidered.map((x) => `<li>${escapeHtml(x)}</li>`).join("")}</ul>
          </div>
          <div>
            <h4>Case-Specific Learning Recommendations</h4>
            <ul>${res.solution.learningRecommendations.map((x) => `<li>${escapeHtml(x)}</li>`).join("")}</ul>
          </div>
        </div>
      </div>
    </section>
  `;
}

function renderReportPreviewModal(report) {
  return `
    <section class="panel-card printable-report-sheet" id="printable-report-sheet">
      <div class="meta-card-head no-print">
        <h3>Print / PDF Report Preview</h3>
        <div class="detail-actions">
          <button type="button" class="btn btn-cyan btn-sm" id="btn-trigger-window-print">Print Now / Save as PDF</button>
          <button type="button" class="btn btn-ghost btn-sm" id="btn-close-report-preview">Close Print Preview</button>
        </div>
      </div>
      <div class="print-body">
        <h2>CyberDetective Investigation Report — Case ${escapeHtml(report.caseNumber)}: ${escapeHtml(report.caseTitle)}</h2>
        <p><strong>Investigator:</strong> ${escapeHtml(report.investigatorName)} (${escapeHtml(report.badgeNumber)}) · <strong>Organization:</strong> ${escapeHtml(report.organization)} (Fictional) · <strong>Timezone:</strong> ${escapeHtml(report.timezone)}</p>
        <p><strong>Incident Summary:</strong> ${escapeHtml(report.incidentSummary)}</p>
        <p><strong>Plausible Explanation:</strong> ${escapeHtml(report.plausibleExplanation)}</p>
        <p><strong>Evidentiary Sufficiency:</strong> ${escapeHtml(report.evidenceSufficiency)}</p>
        ${report.freeTextSummary ? `<p><strong>Executive Summary (Non-Scored):</strong> ${escapeHtml(report.freeTextSummary)}</p>` : ""}
        <h4>Reconstructed Timeline</h4>
        <ol>${report.reconstructedTimeline.map((t) => `<li><strong>${escapeHtml(t.timestamp)}</strong> — ${escapeHtml(t.label)} [${escapeHtml(t.sourceEvidenceId)}]</li>`).join("") || "<li>None</li>"}</ol>
        <h4>Remaining Uncertainties</h4>
        <ul>${report.limitations.map((l) => `<li>${escapeHtml(l)}</li>`).join("") || "<li>None</li>"}</ul>
        <h4>Recommended Defensive Actions</h4>
        <ul>${report.defensiveActions.map((d) => `<li>${escapeHtml(d)}</li>`).join("") || "<li>None</li>"}</ul>
        ${report.evaluation ? `<p><strong>Final Score:</strong> ${report.evaluation.total}/100 (${escapeHtml(report.evaluation.grade)})</p>` : ""}
      </div>
    </section>
  `;
}
