/**
 * Automated Node.js ES Module Test Suite for CyberDetective Frontend.
 * Uses Node 22 built-in test runner (`node --test`) and standard Web Crypto API.
 */

import test from "node:test";
import assert from "node:assert/strict";
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";

import { escapeHtml, formatTimestamp, sanitizeDisplayName } from "../assets/js/modules/security.js";
import { computeSha256FromBuffer, computeSha256FromText, compareHashes } from "../assets/js/modules/crypto.js";
import { evaluateCaseSubmission } from "../assets/js/modules/scoring.js";
import { loadCaseById, loadCaseIndex, validateLoadedCaseShape, clearCaseCache } from "../assets/js/modules/dataLoader.js";
import {
  createDefaultState,
  ensureCaseState,
  loadState,
  saveState,
  resetAllProgress,
  resetCaseProgress,
  computeTotalXp,
  getInvestigatorRank,
  recomputeAchievements,
  STORAGE_KEY,
} from "../assets/js/modules/storage.js";
import { buildInvestigationReportData, buildPrintableReportHtml } from "../assets/js/tools/notebookAndReport.js";

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const ROOT = path.resolve(__dirname, "..");

function makeMemoryStorage() {
  const map = new Map();
  return {
    getItem: (k) => (map.has(k) ? map.get(k) : null),
    setItem: (k, v) => map.set(k, String(v)),
    removeItem: (k) => map.delete(k),
  };
}

function makeDiskFetch() {
  return async (relPath) => {
    const abs = path.join(ROOT, relPath);
    if (!fs.existsSync(abs)) {
      return { ok: false, status: 404, json: async () => ({}) };
    }
    const text = fs.readFileSync(abs, "utf-8");
    return {
      ok: true,
      status: 200,
      json: async () => JSON.parse(text),
    };
  };
}

test("Case loading & schema validation across all 8 cases", async () => {
  clearCaseCache();
  const mockFetch = makeDiskFetch();
  const idx = await loadCaseIndex(mockFetch);
  assert.equal(idx.caseCount, 8);
  assert.equal(idx.cases.length, 8);

  for (const entry of idx.cases) {
    const c = await loadCaseById(entry.id, mockFetch);
    assert.equal(c.id, entry.id);
    assert.ok(c.evidence.length >= 5, `${entry.id} should have >= 5 artifacts`);
  }
});

test("Handles missing and malformed case JSON safely", async () => {
  clearCaseCache();
  const mockFetch = makeDiskFetch();
  await assert.rejects(() => loadCaseById("case-99", mockFetch), /HTTP 404/);
  await assert.rejects(() => loadCaseById("../etc/passwd", mockFetch), /Invalid case identifier/);

  const badCheck = validateLoadedCaseShape({ id: "broken", title: "Missing fields" });
  assert.equal(badCheck.valid, false);
  assert.match(badCheck.error, /missing required field/i);
});

test("Web Crypto API SHA-256 matches Python hash_manifest.json for every generated file", async () => {
  const manifest = JSON.parse(fs.readFileSync(path.join(ROOT, "data/evidence/hash_manifest.json"), "utf-8"));
  assert.ok(manifest.files.length >= 15);

  for (const item of manifest.files) {
    const buf = fs.readFileSync(path.join(ROOT, item.path));
    const arrayBuffer = buf.buffer.slice(buf.byteOffset, buf.byteOffset + buf.byteLength);
    const liveHash = await computeSha256FromBuffer(arrayBuffer);
    assert.equal(liveHash, item.sha256, `SHA-256 mismatch on ${item.path}`);
  }

  // Verify hash comparison logic (avalanche effect)
  const h1 = await computeSha256FromText("Vendor Alpha: 91.5");
  const h2 = await computeSha256FromText("Vendor Alpha: 83.5");
  assert.equal(compareHashes(h1, h1).match, true);
  assert.equal(compareHashes(h1, h2).match, false);
  assert.ok(compareHashes(h1, h2).differingHexChars > 30);
});

test("Deterministic scoring engine evaluates all 8 cases accurately across score boundaries", async () => {
  clearCaseCache();
  const mockFetch = makeDiskFetch();

  for (let i = 1; i <= 8; i++) {
    const caseData = await loadCaseById(`case-0${i}`, mockFetch);
    const q = caseData.submissionQuestions;

    const perfect = {
      selectedEvidenceIds: caseData.scoring.keyEvidenceIds,
      timelineOrder: caseData.scoring.expectedTimelineOrder,
      boardPairs: caseData.scoring.expectedBoardPairs,
      whatHappened: q.whatHappened.correctOptionId,
      plausibleExplanation: q.plausibleExplanation.correctOptionId,
      evidenceSufficiency: q.evidenceSufficiency.correctOptionId,
      uncertainties: q.uncertainties.correctOptionIds,
      defensiveActions: q.defensiveActions.correctOptionIds,
    };
    const resPerfect = evaluateCaseSubmission(caseData, perfect);
    assert.equal(resPerfect.total, 100, `Expected 100 on case-0${i}`);
    assert.equal(resPerfect.passed, true);
    assert.equal(resPerfect.missedEvidence.length, 0);

    // Empty submission -> 0
    const resEmpty = evaluateCaseSubmission(caseData, {});
    assert.equal(resEmpty.total, 0, `Expected 0 on empty submission for case-0${i}`);
    assert.equal(resEmpty.passed, false);

    // Wrong timeline ordering penalized
    const resSwapped = evaluateCaseSubmission(caseData, {
      ...perfect,
      timelineOrder: [...caseData.scoring.expectedTimelineOrder].reverse(),
    });
    assert.ok(resSwapped.breakdown.timelineReconstruction < 25);

    // Distractor selection penalized when distractors exist
    if ((caseData.scoring.distractorEvidenceIds || []).length > 0) {
      const resDistract = evaluateCaseSubmission(caseData, {
        ...perfect,
        selectedEvidenceIds: [...caseData.scoring.keyEvidenceIds, ...caseData.scoring.distractorEvidenceIds],
      });
      assert.ok(resDistract.breakdown.evidenceIdentification < 25);
      assert.ok(resDistract.distractorsSelected.length > 0);
    }
  }
});

test("LocalStorage persistence, achievement unlocking, XP/rank, and progress reset", () => {
  const mem = makeMemoryStorage();
  let state = createDefaultState();

  // Simulate solving 8 cases, reviewing/bookmarking evidence, running Integrity Lab
  state.stats.integrityHashesComputed = 2;
  state.stats.integrityComparisonsRun = 1;

  for (let i = 1; i <= 8; i++) {
    const cs = ensureCaseState(state, `case-0${i}`);
    cs.reviewedEvidenceIds = [`EV-0${i}-01`, `EV-0${i}-02`];
    cs.bookmarkedEvidenceIds = [`EV-0${i}-01`];
    cs.completed = true;
    cs.bestScore = 95;
    cs.lastEvaluation = { breakdown: { timelineReconstruction: 25 } };
  }

  const badges = recomputeAchievements(state);
  assert.ok(badges.includes("first-case-closed"));
  assert.ok(badges.includes("evidence-explorer"));
  assert.ok(badges.includes("timeline-specialist"));
  assert.ok(badges.includes("integrity-inspector"));
  assert.ok(badges.includes("forensics-investigator"));
  assert.ok(badges.includes("master-detective"));

  const xp = computeTotalXp(state);
  assert.equal(xp, 760);
  assert.equal(getInvestigatorRank(xp).title, "Master CyberDetective");

  saveState(state, mem);
  const reloaded = loadState(mem);
  assert.equal(Object.keys(reloaded.cases).length, 8);
  assert.equal(reloaded.achievements.length, 6);

  // Single case reset
  const afterSingleReset = resetCaseProgress(reloaded, "case-01", mem);
  assert.equal(afterSingleReset.cases["case-01"], undefined);
  assert.equal(Object.keys(afterSingleReset.cases).length, 7);

  // Full reset
  const afterFullReset = resetAllProgress(mem);
  assert.equal(mem.getItem(STORAGE_KEY), null);
  assert.equal(Object.keys(afterFullReset.cases).length, 0);
});

test("XSS safety escaping and printable investigation report generation", async () => {
  clearCaseCache();
  const mockFetch = makeDiskFetch();
  const caseData = await loadCaseById("case-05", mockFetch);
  const state = createDefaultState();
  state.profile.displayName = sanitizeDisplayName('<script>alert("x")</script> Khadija');
  assert.equal(state.profile.displayName.includes("<script>"), false);

  const cs = ensureCaseState(state, "case-05");
  cs.reviewedEvidenceIds = ["EV-05-01", "EV-05-02"];
  cs.timelineOrder = caseData.scoring.expectedTimelineOrder;
  cs.submissionDraft = {
    selectedEvidenceIds: caseData.scoring.keyEvidenceIds,
    whatHappened: caseData.submissionQuestions.whatHappened.correctOptionId,
    plausibleExplanation: caseData.submissionQuestions.plausibleExplanation.correctOptionId,
    evidenceSufficiency: caseData.submissionQuestions.evidenceSufficiency.correctOptionId,
    uncertainties: caseData.submissionQuestions.uncertainties.correctOptionIds,
    defensiveActions: caseData.submissionQuestions.defensiveActions.correctOptionIds,
    freeTextSummary: 'Verified SHA-256 <img src=x onerror=alert(1)>',
  };
  cs.lastEvaluation = evaluateCaseSubmission(caseData, {
    ...cs.submissionDraft,
    timelineOrder: cs.timelineOrder,
    boardPairs: caseData.scoring.expectedBoardPairs,
  });

  const reportData = buildInvestigationReportData(caseData, cs, state.profile);
  const html = buildPrintableReportHtml(reportData);

  assert.match(html, /Case 05: Altered Evidence/);
  assert.match(html, /100 \/ 100/);
  assert.equal(html.includes("<img src=x"), false, "Raw HTML must be escaped in report");
  assert.ok(html.includes("&lt;img src=x"));
  assert.equal(escapeHtml("<>&\"'"), "&lt;&gt;&amp;&quot;&#39;");
  assert.equal(formatTimestamp("2026-11-28T13:00:12+00:00", "UTC"), "2026-11-28 13:00:12 UTC");
});

test("Responsive CSS breakpoints and print styles exist", () => {
  const css = fs.readFileSync(path.join(ROOT, "assets/css/styles.css"), "utf-8");
  assert.match(css, /@media \(max-width: 1120px\)/);
  assert.match(css, /@media \(max-width: 720px\)/);
  assert.match(css, /@media print/);
});
