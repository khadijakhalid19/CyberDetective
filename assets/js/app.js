/**
 * CyberDetective — Main Application Controller (ES Module).
 * Coordinates the immersive Welcome experience, Case Selection Dashboard,
 * Dedicated Investigation Workspace, Investigator Progression, and Digital Forensics Academy.
 */

import { escapeHtml, formatTimestamp } from "./modules/security.js";
import {
  ACHIEVEMENT_DEFS,
  computeTotalXp,
  ensureCaseState,
  getInvestigatorRank,
  hasSavedProgress,
  loadState,
  recomputeAchievements,
  resetAllProgress,
  resetCaseProgress,
  saveState,
  updateProfileName,
} from "./modules/storage.js";
import { loadCaseById, loadCaseIndex } from "./modules/dataLoader.js";
import { renderEvidenceLocker } from "./tools/evidenceLocker.js";
import {
  renderChainOfCustodyViewer,
  renderEmailHeaderInspector,
  renderFileIntegrityLab,
  renderLogAnalyzer,
  renderMetadataInspector,
} from "./tools/forensicTools.js";
import { renderTimelineBuilder } from "./tools/timelineBuilder.js";
import { renderEvidenceBoard } from "./tools/evidenceBoard.js";
import { renderCaseSubmission, renderInvestigationNotebook } from "./tools/notebookAndReport.js";
import { renderAcademy } from "./modules/academy.js";
import { renderDashboardProgressChart } from "./modules/analytics.js";

const WORKSPACE_TOOLS = [
  { id: "briefing", label: "Briefing & Objectives", icon: "📋" },
  { id: "locker", label: "Evidence Locker", icon: "🗂️" },
  { id: "suspects", label: "Suspect Profiles", icon: "👤" },
  { id: "logs", label: "Log Analyzer", icon: "📊" },
  { id: "metadata", label: "Metadata Inspector", icon: "🏷️" },
  { id: "emails", label: "Email Header Inspector", icon: "✉️" },
  { id: "integrity", label: "File Integrity Lab (SHA-256)", icon: "🔐" },
  { id: "custody", label: "Chain-of-Custody Viewer", icon: "⛓️" },
  { id: "timeline", label: "Timeline Builder", icon: "⏱️" },
  { id: "board", label: "Evidence Board", icon: "🕸️" },
  { id: "notebook", label: "Investigation Notebook", icon: "📓" },
  { id: "hints", label: "Hints & Guidance", icon: "💡" },
  { id: "submit", label: "Submit & Report", icon: "📑" },
];

class CyberDetectiveApp {
  constructor() {
    this.appState = loadState();
    this.caseIndex = [];
    this.activeView = "welcome"; // welcome | dashboard | workspace | academy
    this.activeCase = null;
    this.activeTool = "briefing";
    this.dashboardDifficulty = "All";
    this.introStep = 0;

    this.rootEl = document.getElementById("app-root");
    this.navEl = document.getElementById("top-nav");
  }

  async init() {
    try {
      const indexData = await loadCaseIndex();
      this.caseIndex = indexData.cases || [];
      recomputeAchievements(this.appState, this.caseIndex);
      saveState(this.appState);
      this.render();
    } catch (err) {
      this.renderFatalError(err.message);
    }
  }

  persist() {
    recomputeAchievements(this.appState, this.caseIndex);
    saveState(this.appState);
    this.renderTopNav();
  }

  async openCase(caseId, initialTool = null) {
    try {
      const caseData = await loadCaseById(caseId);
      const caseState = ensureCaseState(this.appState, caseId);
      this.appState.profile.introCompleted = true;
      this.activeCase = caseData;
      this.activeTool = initialTool || caseState.activeTool || "briefing";
      caseState.activeTool = this.activeTool;
      this.activeView = "workspace";
      this.persist();
      this.render();
      window.scrollTo(0, 0);
    } catch (err) {
      this.renderFatalError(`Could not open ${caseId}: ${err.message}`);
    }
  }

  navigate(view) {
    this.activeView = view;
    if (view !== "workspace") {
      this.activeCase = null;
    }
    this.render();
    window.scrollTo(0, 0);
  }

  renderTopNav() {
    if (!this.navEl) return;
    const xp = computeTotalXp(this.appState);
    const rank = getInvestigatorRank(xp);
    const completedCount = Object.values(this.appState.cases).filter((c) => c.completed).length;

    this.navEl.innerHTML = `
      <div class="nav-inner">
        <button type="button" class="brand-btn" id="nav-brand" aria-label="CyberDetective Home">
          <img src="assets/images/cyberdetective-emblem.svg" alt="CyberDetective Emblem" class="brand-logo" />
          <div class="brand-text">
            <strong>CyberDetective</strong>
            <span>Digital Forensics Workstation</span>
          </div>
        </button>

        <nav class="nav-links" aria-label="Main navigation">
          <button type="button" class="nav-link ${this.activeView === "welcome" ? "is-active" : ""}" data-nav="welcome">Briefing Room</button>
          <button type="button" class="nav-link ${this.activeView === "dashboard" ? "is-active" : ""}" data-nav="dashboard">Case Files (${completedCount}/8)</button>
          <button type="button" class="nav-link ${this.activeView === "academy" ? "is-active" : ""}" data-nav="academy">Forensics Academy</button>
          ${
            this.activeCase
              ? `<button type="button" class="nav-link is-active" data-nav="workspace">Active: Case ${escapeHtml(this.activeCase.number)}</button>`
              : ""
          }
        </nav>

        <div class="nav-profile">
          <span class="rank-pill" title="${escapeHtml(rank.title)}">${escapeHtml(rank.badge)} · ${xp} XP</span>
          <span class="investigator-name">${escapeHtml(this.appState.profile.displayName)}</span>
        </div>
      </div>
    `;

    this.navEl.querySelector("#nav-brand")?.addEventListener("click", () => this.navigate("welcome"));
    this.navEl.querySelectorAll("[data-nav]").forEach((btn) => {
      btn.addEventListener("click", () => {
        const target = btn.dataset.nav;
        if (target === "workspace" && this.activeCase) {
          this.activeView = "workspace";
          this.render();
        } else {
          this.navigate(target);
        }
      });
    });
  }

  render() {
    this.renderTopNav();
    if (this.activeView === "welcome") this.renderWelcomeView();
    else if (this.activeView === "dashboard") this.renderDashboardView();
    else if (this.activeView === "academy") {
      renderAcademy(this.rootEl, {
        appState: this.appState,
        onStateChange: () => this.persist(),
        onOpenDashboard: () => this.navigate("dashboard"),
      });
    } else if (this.activeView === "workspace" && this.activeCase) {
      this.renderWorkspaceView();
    } else {
      this.renderDashboardView();
    }
  }

  /* =======================================================================
     WELCOME / OPENING SCREEN
     ======================================================================= */
  renderWelcomeView() {
    const saved = hasSavedProgress(this.appState);
    const xp = computeTotalXp(this.appState);
    const rank = getInvestigatorRank(xp);
    const introSlides = [
      {
        title: "01 · Inspect & Corroborate Evidence",
        text: "Examine authentication logs, file metadata, spoofed email headers, USB records, witness statements, and chain-of-custody logs inside the Evidence Locker. Nothing is pre-labeled as 'guilty'.",
      },
      {
        title: "02 · Verify Integrity & Reconstruct Timelines",
        text: "Compute live SHA-256 cryptographic hashes via the Web Crypto API, arrange evidence-backed events chronologically, and map evidential relationships on the interactive board.",
      },
      {
        title: "03 · Report Evidence-Based Findings",
        text: "Account for alternative explanations and missing logs. Earn transparent scores across 5 forensic pillars and export a PDF-ready investigation report for each completed case.",
      },
    ];
    const slide = introSlides[this.introStep] || introSlides[0];

    this.rootEl.innerHTML = `
      <section class="hero-section">
        <div class="hero-backdrop" style="background-image:url('assets/images/hero-workstation.jpg');"></div>
        <div class="hero-overlay"></div>
        <div class="hero-content">
          <div class="hero-left">
            <div class="eyebrow">Interactive Digital Forensics Training Workstation</div>
            <h1 class="hero-title">CyberDetective</h1>
            <p class="hero-subtitle">
              Step into the role of a trainee digital forensic investigator. Investigate eight realistic, synthetic cyber incidents using authentic log analysis, email header verification, live SHA-256 file hashing, timeline reconstruction, and visual link analysis.
            </p>

            <div class="hero-actions">
              <button type="button" class="btn btn-cyan btn-lg" id="btn-start-investigation">
                Start Investigation
              </button>
              ${
                saved
                  ? `<button type="button" class="btn btn-amber btn-lg" id="btn-continue-investigation">Continue Investigation</button>`
                  : ""
              }
              <button type="button" class="btn btn-ghost btn-lg" id="btn-tutorial-case">
                Launch Tutorial (Case 01)
              </button>
              <button type="button" class="btn btn-ghost btn-lg" id="btn-open-academy">
                Digital Forensics Academy
              </button>
            </div>

            <div class="disclaimer-box">
              <strong>Educational &amp; Fictional Disclaimer:</strong> All organizations, people, domains (<code>.example</code>), IP addresses (RFC 1918 / RFC 5737), incidents, and digital evidence in CyberDetective are 100% fictional and synthetic. Strictly defensive and educational — zero live scanning, zero malware, and zero remote tracking.
            </div>
          </div>

          <aside class="hero-right">
            <div class="panel-card profile-card">
              <div class="profile-head">
                <img src="assets/images/cyberdetective-emblem.svg" alt="" class="profile-emblem" />
                <div>
                  <span class="eyebrow">Investigator Profile</span>
                  <h3>${escapeHtml(this.appState.profile.displayName)}</h3>
                  <span class="small muted">${escapeHtml(rank.title)} · Badge ${escapeHtml(this.appState.profile.badgeNumber)}</span>
                </div>
              </div>
              <div class="profile-edit-row">
                <label class="meta-label" for="welcome-name-input">Investigator Display Name (appears on your reports)</label>
                <div class="inline-form">
                  <input id="welcome-name-input" type="text" class="input-field" maxlength="48" value="${escapeHtml(this.appState.profile.displayName)}" placeholder="Enter display name..." />
                  <button type="button" class="btn btn-ghost btn-sm" id="btn-save-name">Save</button>
                </div>
              </div>
              <div class="profile-mini-stats">
                <div><span>Total XP</span><strong>${xp}</strong></div>
                <div><span>Cases Closed</span><strong>${Object.values(this.appState.cases).filter((c) => c.completed).length} / 8</strong></div>
                <div><span>Badges</span><strong>${this.appState.achievements.length} / ${ACHIEVEMENT_DEFS.length}</strong></div>
              </div>
            </div>

            <div class="panel-card intro-carousel">
              <div class="meta-card-head">
                <span class="eyebrow">Interactive Briefing (${this.introStep + 1}/3)</span>
                <div class="carousel-dots">
                  ${introSlides
                    .map(
                      (_, idx) =>
                        `<button type="button" class="dot-btn ${idx === this.introStep ? "is-active" : ""}" data-intro-step="${idx}" aria-label="Briefing step ${idx + 1}"></button>`
                    )
                    .join("")}
                </div>
              </div>
              <h3>${escapeHtml(slide.title)}</h3>
              <p class="muted">${escapeHtml(slide.text)}</p>
              <div class="carousel-actions">
                <button type="button" class="btn btn-ghost btn-sm" id="btn-intro-prev">← Previous</button>
                <button type="button" class="btn btn-cyan btn-sm" id="btn-intro-next">Next Step →</button>
              </div>
            </div>
          </aside>
        </div>
      </section>

      <section class="instructions-strip">
        <div class="instruction-tile">
          <span class="step-tag">STEP 01</span>
          <h3>Choose a Case File</h3>
          <p>Start with Tutorial Case 01 (The Missing File) or progress from Beginner through Advanced capstone cases.</p>
        </div>
        <div class="instruction-tile">
          <span class="step-tag">STEP 02</span>
          <h3>Use Real Forensic Tools</h3>
          <p>Switch freely between the Evidence Locker, Log Analyzer, Metadata &amp; Email Inspectors, SHA-256 Lab, and Custody Viewer.</p>
        </div>
        <div class="instruction-tile">
          <span class="step-tag">STEP 03</span>
          <h3>Correlate &amp; Reconstruct</h3>
          <p>Build a chronological timeline, connect entities on the SVG Evidence Board, and note alternative explanations.</p>
        </div>
        <div class="instruction-tile">
          <span class="step-tag">STEP 04</span>
          <h3>Submit &amp; Export Report</h3>
          <p>Receive a transparent 100-point rubric breakdown, detailed forensic walkthrough, and PDF-ready investigation report.</p>
        </div>
      </section>
    `;

    this.rootEl.querySelector("#btn-start-investigation")?.addEventListener("click", () => {
      this.appState.profile.introCompleted = true;
      this.persist();
      this.navigate("dashboard");
    });
    this.rootEl.querySelector("#btn-continue-investigation")?.addEventListener("click", () => {
      const inProgress = Object.values(this.appState.cases).find((c) => !c.completed);
      if (inProgress) this.openCase(inProgress.caseId);
      else this.navigate("dashboard");
    });
    this.rootEl.querySelector("#btn-tutorial-case")?.addEventListener("click", () => this.openCase("case-01", "briefing"));
    this.rootEl.querySelector("#btn-open-academy")?.addEventListener("click", () => this.navigate("academy"));

    this.rootEl.querySelector("#btn-save-name")?.addEventListener("click", () => {
      const val = this.rootEl.querySelector("#welcome-name-input")?.value;
      updateProfileName(this.appState, val);
      this.render();
    });

    this.rootEl.querySelectorAll("[data-intro-step]").forEach((btn) => {
      btn.addEventListener("click", () => {
        this.introStep = Number(btn.dataset.introStep);
        this.renderWelcomeView();
      });
    });
    this.rootEl.querySelector("#btn-intro-prev")?.addEventListener("click", () => {
      this.introStep = (this.introStep + 2) % 3;
      this.renderWelcomeView();
    });
    this.rootEl.querySelector("#btn-intro-next")?.addEventListener("click", () => {
      this.introStep = (this.introStep + 1) % 3;
      this.renderWelcomeView();
    });
  }

  /* =======================================================================
     CASE SELECTION DASHBOARD
     ======================================================================= */
  renderDashboardView() {
    const xp = computeTotalXp(this.appState);
    const rank = getInvestigatorRank(xp);
    const completedCases = Object.values(this.appState.cases).filter((c) => c.completed);
    const avgScore = completedCases.length
      ? Math.round(completedCases.reduce((s, c) => s + (c.bestScore || 0), 0) / completedCases.length)
      : 0;

    const filteredCases = this.caseIndex.filter(
      (c) => this.dashboardDifficulty === "All" || c.difficulty === this.dashboardDifficulty
    );

    this.rootEl.innerHTML = `
      <div class="dashboard-shell">
        <section class="dashboard-banner" style="background-image:url('assets/images/evidence-desk-banner.jpg');">
          <div class="banner-overlay"></div>
          <div class="banner-content">
            <div>
              <span class="eyebrow">Active Investigation Roster · 8 Fictional Cases</span>
              <h1>Case Selection Dashboard</h1>
              <p class="muted">Select a dossier to launch its dedicated forensic workstation. All progress is stored locally in your browser with zero external tracking.</p>
            </div>
            <div class="banner-actions">
              <button type="button" class="btn btn-ghost btn-sm" id="btn-dash-academy">Forensics Academy</button>
              <button type="button" class="btn btn-danger-ghost btn-sm" id="btn-reset-all">Reset All Local Progress</button>
            </div>
          </div>
        </section>

        <!-- Investigator Metrics + Chart.js Analytics -->
        <section class="dashboard-metrics-grid">
          <div class="panel-card">
            <span class="eyebrow">Investigator Standing</span>
            <h3>${escapeHtml(this.appState.profile.displayName)}</h3>
            <p class="rank-title">${escapeHtml(rank.title)}</p>
            <div class="metric-row">
              <div><span class="meta-label">Experience</span><strong>${xp} XP</strong></div>
              <div><span class="meta-label">Cases Closed</span><strong>${completedCases.length} / 8</strong></div>
              <div><span class="meta-label">Avg Best Score</span><strong>${avgScore}/100</strong></div>
            </div>
            ${
              rank.nextRank
                ? `<p class="small muted">Next rank: <strong>${escapeHtml(rank.nextRank.title)}</strong> at ${rank.nextRank.minXp} XP.</p>`
                : `<p class="small muted">Highest Investigator Rank achieved!</p>`
            }
          </div>

          <div class="panel-card">
            <div class="meta-card-head">
              <span class="eyebrow">Case Performance Analytics (Chart.js)</span>
              <span class="small muted">Live Local Progress</span>
            </div>
            <div class="dash-chart-box">
              <canvas id="dashboard-progress-chart" height="145" aria-label="Case scores bar chart"></canvas>
            </div>
          </div>
        </section>

        <!-- Achievement Badges -->
        <section class="panel-card">
          <div class="meta-card-head">
            <div>
              <span class="eyebrow">Investigator Honors</span>
              <h3>Achievement Badges (${this.appState.achievements.length}/${ACHIEVEMENT_DEFS.length})</h3>
            </div>
            <span class="small muted">Earned through verified forensic milestones — no fake leaderboards.</span>
          </div>
          <div class="badges-grid">
            ${ACHIEVEMENT_DEFS.map((b) => {
              const unlocked = this.appState.achievements.includes(b.id);
              return `
                <div class="badge-tile ${unlocked ? "is-unlocked" : "is-locked"}">
                  <div class="badge-icon">${unlocked ? "★" : "☆"}</div>
                  <div>
                    <strong>${escapeHtml(b.title)}</strong>
                    <p class="small muted">${escapeHtml(b.description)}</p>
                  </div>
                </div>
              `;
            }).join("")}
          </div>
        </section>

        <!-- Filter & 8 Case Folders -->
        <div class="section-head">
          <h2>Investigation Case Folders</h2>
          <div class="pill-tabs" role="tablist" aria-label="Filter cases by difficulty">
            ${["All", "Beginner", "Intermediate", "Advanced"]
              .map(
                (diff) => `
              <button type="button" class="pill-tab ${this.dashboardDifficulty === diff ? "is-active" : ""}" data-diff="${diff}">${diff}</button>
            `
              )
              .join("")}
          </div>
        </div>

        <div class="cases-grid">
          ${filteredCases
            .map((c) => {
              const cs = this.appState.cases[c.id];
              const status = cs?.completed ? "Closed" : cs ? "In Progress" : "Open";
              const statusClass = cs?.completed ? "status-closed" : cs ? "status-progress" : "status-open";
              const diffClass = `diff-${c.difficulty.toLowerCase()}`;
              return `
                <article class="case-folder-card">
                  <div class="case-folder-tab">
                    <span class="mono">CASE ${escapeHtml(c.number)}</span>
                    ${c.isTutorial ? `<span class="tutorial-tag">TUTORIAL</span>` : ""}
                    <span class="case-status-pill ${statusClass}">${status}${cs?.completed ? ` · ${cs.bestScore}/100` : ""}</span>
                  </div>
                  <div class="case-folder-body">
                    <div class="case-meta-top">
                      <span class="diff-pill ${diffClass}">${escapeHtml(c.difficulty)}</span>
                      <span class="small muted">~${c.estimatedMinutes} min · ${c.evidenceCount} artifacts</span>
                    </div>
                    <h3>${escapeHtml(c.title)}</h3>
                    <div class="case-org">${escapeHtml(c.organization)} <span class="muted">(${escapeHtml(c.timezone)})</span></div>
                    <p class="muted small">${escapeHtml(c.summary)}</p>
                    <div class="topic-chips">
                      ${c.learningTopics.slice(0, 4).map((t) => `<span class="topic-chip">${escapeHtml(t)}</span>`).join("")}
                    </div>
                  </div>
                  <div class="case-folder-footer">
                    <button type="button" class="btn btn-cyan btn-sm" data-open-case="${escapeHtml(c.id)}">
                      ${cs?.completed ? "Review / Replay Case" : cs ? "Resume Investigation" : "Open Case File"}
                    </button>
                    ${
                      cs
                        ? `<button type="button" class="btn btn-ghost btn-sm" data-reset-case="${escapeHtml(c.id)}">Reset Case</button>`
                        : ""
                    }
                  </div>
                </article>
              `;
            })
            .join("")}
        </div>
      </div>
    `;

    // Chart.js live progress chart
    const chartCanvas = this.rootEl.querySelector("#dashboard-progress-chart");
    if (chartCanvas) renderDashboardProgressChart(chartCanvas, this.caseIndex, this.appState);

    this.rootEl.querySelector("#btn-dash-academy")?.addEventListener("click", () => this.navigate("academy"));
    this.rootEl.querySelector("#btn-reset-all")?.addEventListener("click", () => {
      if (window.confirm("Delete all saved local CyberDetective progress, notes, and badges?")) {
        this.appState = resetAllProgress();
        this.render();
      }
    });

    this.rootEl.querySelectorAll("[data-diff]").forEach((btn) => {
      btn.addEventListener("click", () => {
        this.dashboardDifficulty = btn.dataset.diff;
        this.renderDashboardView();
      });
    });

    this.rootEl.querySelectorAll("[data-open-case]").forEach((btn) => {
      btn.addEventListener("click", () => this.openCase(btn.dataset.openCase));
    });

    this.rootEl.querySelectorAll("[data-reset-case]").forEach((btn) => {
      btn.addEventListener("click", () => {
        const cid = btn.dataset.resetCase;
        if (window.confirm(`Reset all saved notes, timeline, board links, and score for ${cid.toUpperCase()}?`)) {
          this.appState = resetCaseProgress(this.appState, cid);
          this.persist();
          this.render();
        }
      });
    });
  }

  /* =======================================================================
     DEDICATED INVESTIGATION WORKSPACE
     ======================================================================= */
  renderWorkspaceView() {
    const caseData = this.activeCase;
    const caseState = ensureCaseState(this.appState, caseData.id);
    caseState.activeTool = this.activeTool;

    // Progress indicator calculation across key workspace activities
    const reviewedPct = caseState.reviewedEvidenceIds.length / Math.max(1, caseData.evidence.length);
    const hasTimeline = (caseState.timelineOrder || []).length > 0 ? 1 : 0;
    const hasBoard = (caseState.boardState?.links || []).length > 0 ? 1 : 0;
    const hasSubmitted = caseState.completed ? 1 : 0;
    const progressPct = Math.round(((reviewedPct * 0.4) + (hasTimeline * 0.2) + (hasBoard * 0.2) + (hasSubmitted * 0.2)) * 100);

    this.rootEl.innerHTML = `
      <div class="workspace-shell">
        <aside class="workspace-sidebar" aria-label="Investigation tools">
          <div class="ws-case-badge">
            <button type="button" class="btn-link" id="ws-back-dashboard">← All Cases</button>
            <div class="mono small muted">CASE ${escapeHtml(caseData.number)} · ${escapeHtml(caseData.difficulty)}</div>
            <h2>${escapeHtml(caseData.title)}</h2>
            <div class="small muted">${escapeHtml(caseData.organization.name)}</div>
            <div class="progress-track" title="Investigation progress: ${progressPct}%">
              <div class="progress-fill" style="width:${progressPct}%"></div>
            </div>
            <div class="small muted">Progress: <strong>${progressPct}%</strong> · TZ: <strong>${escapeHtml(caseData.timezone)}</strong></div>
          </div>

          <nav class="ws-tool-nav">
            ${WORKSPACE_TOOLS.map(
              (t) => `
              <button type="button" class="ws-tool-btn ${this.activeTool === t.id ? "is-active" : ""}" data-tool="${t.id}">
                <span class="tool-ico" aria-hidden="true">${t.icon}</span>
                <span>${escapeHtml(t.label)}</span>
              </button>
            `
            ).join("")}
          </nav>
        </aside>

        <main class="workspace-main" id="workspace-tool-stage"></main>
      </div>
    `;

    this.rootEl.querySelector("#ws-back-dashboard")?.addEventListener("click", () => this.navigate("dashboard"));
    this.rootEl.querySelectorAll("[data-tool]").forEach((btn) => {
      btn.addEventListener("click", () => {
        this.activeTool = btn.dataset.tool;
        caseState.activeTool = this.activeTool;
        this.persist();
        this.renderWorkspaceView();
      });
    });

    const stage = this.rootEl.querySelector("#workspace-tool-stage");
    const onStateChange = () => {
      this.persist();
      // Update progress bar without destroying active tool focus
      const rPct = caseState.reviewedEvidenceIds.length / Math.max(1, caseData.evidence.length);
      const tOk = (caseState.timelineOrder || []).length > 0 ? 1 : 0;
      const bOk = (caseState.boardState?.links || []).length > 0 ? 1 : 0;
      const sOk = caseState.completed ? 1 : 0;
      const pct = Math.round(((rPct * 0.4) + (tOk * 0.2) + (bOk * 0.2) + (sOk * 0.2)) * 100);
      const bar = this.rootEl.querySelector(".progress-fill");
      if (bar) bar.style.width = `${pct}%`;
    };

    const navigateTool = (toolId) => {
      this.activeTool = toolId;
      caseState.activeTool = toolId;
      this.persist();
      this.renderWorkspaceView();
    };

    switch (this.activeTool) {
      case "briefing":
        this.renderBriefingTool(stage, caseData, caseState, navigateTool);
        break;
      case "locker":
        renderEvidenceLocker(stage, { caseData, caseState, onStateChange, onNavigateTool: navigateTool });
        break;
      case "suspects":
        this.renderSuspectsTool(stage, caseData);
        break;
      case "logs":
        renderLogAnalyzer(stage, { caseData });
        break;
      case "metadata":
        renderMetadataInspector(stage, { caseData });
        break;
      case "emails":
        renderEmailHeaderInspector(stage, { caseData });
        break;
      case "integrity":
        renderFileIntegrityLab(stage, { caseData, appState: this.appState, onStateChange });
        break;
      case "custody":
        renderChainOfCustodyViewer(stage, { caseData });
        break;
      case "timeline":
        renderTimelineBuilder(stage, { caseData, caseState, onStateChange });
        break;
      case "board":
        renderEvidenceBoard(stage, { caseData, caseState, onStateChange });
        break;
      case "notebook":
        renderInvestigationNotebook(stage, { caseData, caseState, onStateChange });
        break;
      case "hints":
        this.renderHintsTool(stage, caseData, caseState, onStateChange);
        break;
      case "submit":
        renderCaseSubmission(stage, {
          caseData,
          caseState,
          appState: this.appState,
          onStateChange,
          onEvaluationSaved: () => {
            this.persist();
          },
        });
        break;
      default:
        this.renderBriefingTool(stage, caseData, caseState, navigateTool);
    }
  }

  renderBriefingTool(container, caseData, caseState, navigateTool) {
    container.innerHTML = `
      <div class="tool-header">
        <div>
          <span class="eyebrow">Case ${escapeHtml(caseData.number)} Dossier · ${escapeHtml(caseData.organization.name)}</span>
          <h2>${escapeHtml(caseData.title)}</h2>
          <p class="muted">${escapeHtml(caseData.subtitle)}</p>
        </div>
        <div class="tool-header-stats">
          <span class="diff-pill diff-${caseData.difficulty.toLowerCase()}">${escapeHtml(caseData.difficulty)}</span>
          <span class="stat-pill">Est. ${caseData.estimatedMinutes} min</span>
        </div>
      </div>

      <div class="panel-card">
        <h3>Investigation Briefing</h3>
        <p class="lead-text">${escapeHtml(caseData.briefing)}</p>
        <div class="detail-meta-grid">
          <div><span class="meta-label">Fictional Organization</span><strong>${escapeHtml(caseData.organization.name)}</strong></div>
          <div><span class="meta-label">Reserved Domain</span><strong class="mono">${escapeHtml(caseData.organization.domain)}</strong></div>
          <div><span class="meta-label">Incident Date</span><strong class="mono">${escapeHtml(caseData.incidentDate)}</strong></div>
          <div><span class="meta-label">Case Timezone</span><strong class="mono">${escapeHtml(caseData.timezone)}</strong></div>
        </div>
        <p class="small muted">${escapeHtml(caseData.organization.fictionalNotice)}</p>
      </div>

      <div class="panel-card">
        <h3>Investigation Objectives</h3>
        <ol class="objectives-list">
          ${caseData.objectives
            .map((obj) => {
              const allReviewed = (obj.relatedEvidenceIds || []).every((id) => caseState.reviewedEvidenceIds.includes(id));
              return `
                <li class="objective-item ${allReviewed ? "is-done" : ""}">
                  <span class="obj-check">${allReviewed ? "✓" : "○"}</span>
                  <div>
                    <p>${escapeHtml(obj.text)}</p>
                    <span class="small muted">Suggested starting artifacts: ${(obj.relatedEvidenceIds || []).map((id) => `<span class="ev-id-badge">${escapeHtml(id)}</span>`).join(" ")}</span>
                  </div>
                </li>
              `;
            })
            .join("")}
        </ol>
      </div>

      <div class="panel-card">
        <h3>Recommended Investigation Workflow</h3>
        <div class="quick-launch-grid">
          <button type="button" class="btn btn-cyan" data-go-tool="locker">1. Open Evidence Locker (${caseData.evidence.length})</button>
          <button type="button" class="btn btn-ghost" data-go-tool="logs">2. Run Log Analyzer</button>
          <button type="button" class="btn btn-ghost" data-go-tool="integrity">3. File Integrity Lab (SHA-256)</button>
          <button type="button" class="btn btn-ghost" data-go-tool="timeline">4. Reconstruct Timeline</button>
          <button type="button" class="btn btn-ghost" data-go-tool="board">5. Map Evidence Board</button>
          <button type="button" class="btn btn-amber" data-go-tool="submit">6. Submit Findings &amp; Report</button>
        </div>
      </div>
    `;

    container.querySelectorAll("[data-go-tool]").forEach((btn) => {
      btn.addEventListener("click", () => navigateTool(btn.dataset.goTool));
    });
  }

  renderSuspectsTool(container, caseData) {
    container.innerHTML = `
      <div class="tool-header">
        <div>
          <span class="eyebrow">Persons of Interest &amp; Accounts</span>
          <h2>Suspect &amp; Stakeholder Profiles</h2>
          <p class="muted">Remember: an account or device appearing in a log is NEVER automatic proof of guilt. Always verify physical presence, credentials, permissions, and alternative explanations.</p>
        </div>
        <span class="stat-pill">Profiles: <strong>${caseData.suspects.length}</strong></span>
      </div>

      <div class="suspects-grid">
        ${caseData.suspects
          .map(
            (s) => `
          <article class="panel-card suspect-card">
            <div class="suspect-head">
              <div class="suspect-avatar" aria-hidden="true">${escapeHtml(s.name.slice(0, 2).toUpperCase())}</div>
              <div>
                <span class="ev-id-badge">${escapeHtml(s.id)}</span>
                <h3>${escapeHtml(s.name)}</h3>
                <div class="small muted">${escapeHtml(s.role)} · ${escapeHtml(s.department)}</div>
              </div>
            </div>
            <dl class="kv-list">
              <div><dt>Account / Identifier</dt><dd class="mono">${escapeHtml(s.account)}</dd></div>
              <div><dt>Associated Device</dt><dd class="mono">${escapeHtml(s.device)}</dd></div>
              <div><dt>Background</dt><dd>${escapeHtml(s.background)}</dd></div>
              <div><dt>Statement / Context</dt><dd>${escapeHtml(s.alibiOrContext)}</dd></div>
            </dl>
          </article>
        `
          )
          .join("")}
      </div>
    `;
  }

  renderHintsTool(container, caseData, caseState, onStateChange) {
    container.innerHTML = `
      <div class="tool-header">
        <div>
          <span class="eyebrow">Optional Trainee Guidance</span>
          <h2>Investigation Hints</h2>
          <p class="muted">Hints are strictly optional and carry no score penalty — use them whenever you want a structured nudge toward the next forensic discipline.</p>
        </div>
        <span class="stat-pill">Revealed: <strong>${caseState.revealedHints.length}/${caseData.hints.length}</strong></span>
      </div>

      <div class="hints-stack">
        ${caseData.hints
          .map((h) => {
            const open = caseState.revealedHints.includes(h.level);
            return `
              <article class="panel-card">
                <div class="meta-card-head">
                  <div>
                    <span class="ev-id-badge">HINT LEVEL ${h.level}</span>
                    <h3>${escapeHtml(h.title)}</h3>
                  </div>
                  ${
                    open
                      ? `<span class="outcome-pill outcome-info">Revealed</span>`
                      : `<button type="button" class="btn btn-amber btn-sm" data-reveal-hint="${h.level}">Reveal Hint ${h.level}</button>`
                  }
                </div>
                ${open ? `<p class="hint-text">${escapeHtml(h.text)}</p>` : `<p class="muted small">Hidden — click Reveal Hint ${h.level} if you need guidance.</p>`}
              </article>
            `;
          })
          .join("")}
      </div>
    `;

    container.querySelectorAll("[data-reveal-hint]").forEach((btn) => {
      btn.addEventListener("click", () => {
        const lvl = Number(btn.dataset.revealHint);
        if (!caseState.revealedHints.includes(lvl)) {
          caseState.revealedHints.push(lvl);
          onStateChange();
          this.renderHintsTool(container, caseData, caseState, onStateChange);
        }
      });
    });
  }

  renderFatalError(message) {
    if (!this.rootEl) return;
    this.rootEl.innerHTML = `
      <div class="panel-card error-card">
        <h2>Unable to Load Investigation Data</h2>
        <p>${escapeHtml(message)}</p>
        <p class="muted small">If opening locally, serve this folder over HTTP (e.g., <code>python3 -m http.server 8000</code>) rather than <code>file://</code> so ES modules and JSON fetches work cleanly.</p>
      </div>
    `;
  }
}

document.addEventListener("DOMContentLoaded", () => {
  const app = new CyberDetectiveApp();
  window.__cyberDetectiveApp = app;
  app.init();
});
