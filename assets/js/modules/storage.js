/**
 * LocalStorage persistence, Investigator progression, XP, Ranks, and Achievements.
 * Stores strictly non-sensitive fictional game state on the local browser only.
 */

import { sanitizeDisplayName } from "./security.js";

export const STORAGE_KEY = "cyberdetective_v1_state";

export const RANKS = [
  { minXp: 0, title: "Trainee Forensic Analyst", badge: "T1" },
  { minXp: 150, title: "Junior Digital Examiner", badge: "J2" },
  { minXp: 350, title: "Digital Forensics Specialist", badge: "S3" },
  { minXp: 550, title: "Senior Forensic Investigator", badge: "F4" },
  { minXp: 700, title: "Master CyberDetective", badge: "M5" },
];

export const ACHIEVEMENT_DEFS = [
  {
    id: "first-case-closed",
    title: "First Case Closed",
    description: "Complete your first fictional investigation with a score of 60/100 or higher.",
    icon: "shield",
  },
  {
    id: "evidence-explorer",
    title: "Evidence Explorer",
    description: "Review at least 10 evidence artifacts and bookmark 3 clues across cases.",
    icon: "folder",
  },
  {
    id: "timeline-specialist",
    title: "Timeline Specialist",
    description: "Achieve a perfect 25/25 timeline reconstruction score on any investigation.",
    icon: "clock",
  },
  {
    id: "integrity-inspector",
    title: "Integrity Inspector",
    description: "Run live SHA-256 hash calculations and compare two files in the Integrity Lab.",
    icon: "fingerprint",
  },
  {
    id: "forensics-investigator",
    title: "Forensics Investigator",
    description: "Complete at least 4 cases including an Intermediate or Advanced investigation.",
    icon: "search",
  },
  {
    id: "master-detective",
    title: "Master Detective",
    description: "Complete all 8 fictional cases with an average best score of 80/100 or higher.",
    icon: "award",
  },
];

export function createDefaultCaseState(caseId = "") {
  return {
    caseId,
    startedAt: null,
    activeTool: "briefing",
    reviewedEvidenceIds: [],
    bookmarkedEvidenceIds: [],
    evidenceNotes: {},
    evidenceLinks: [],
    notebook: {
      observations: "",
      hypotheses: "",
      evidenceRefs: "",
      alternatives: "",
      questions: "",
    },
    timelineOrder: [],
    boardState: null,
    revealedHints: [],
    submissionDraft: {
      selectedEvidenceIds: [],
      whatHappened: "",
      plausibleExplanation: "",
      evidenceSufficiency: "",
      uncertainties: [],
      defensiveActions: [],
      freeTextSummary: "",
    },
    completed: false,
    bestScore: 0,
    lastScore: null,
    lastEvaluation: null,
    completedAt: null,
    attempts: 0,
  };
}

export function createDefaultState() {
  return {
    schemaVersion: 1,
    profile: {
      displayName: "Trainee Investigator",
      badgeNumber: "CD-2026-01",
      introCompleted: false,
      createdAt: new Date().toISOString(),
    },
    stats: {
      integrityHashesComputed: 0,
      integrityComparisonsRun: 0,
      academyModulesCompleted: [],
    },
    achievements: [],
    cases: {},
  };
}

function getStorage(customStorage) {
  if (customStorage) return customStorage;
  if (typeof window !== "undefined" && window.localStorage) {
    return window.localStorage;
  }
  return null;
}

export function loadState(customStorage = null) {
  const store = getStorage(customStorage);
  if (!store) return createDefaultState();
  try {
    const raw = store.getItem(STORAGE_KEY);
    if (!raw) return createDefaultState();
    const parsed = JSON.parse(raw);
    if (!parsed || typeof parsed !== "object") return createDefaultState();
    const defaults = createDefaultState();
    return {
      ...defaults,
      ...parsed,
      profile: { ...defaults.profile, ...(parsed.profile || {}) },
      stats: { ...defaults.stats, ...(parsed.stats || {}) },
      achievements: Array.isArray(parsed.achievements) ? parsed.achievements : [],
      cases: parsed.cases && typeof parsed.cases === "object" ? parsed.cases : {},
    };
  } catch {
    return createDefaultState();
  }
}

export function saveState(state, customStorage = null) {
  const store = getStorage(customStorage);
  if (!store) return false;
  try {
    store.setItem(STORAGE_KEY, JSON.stringify(state));
    return true;
  } catch {
    return false;
  }
}

export function resetAllProgress(customStorage = null) {
  const store = getStorage(customStorage);
  if (store) {
    store.removeItem(STORAGE_KEY);
  }
  return createDefaultState();
}

export function resetCaseProgress(state, caseId, customStorage = null) {
  const next = structuredClone(state);
  delete next.cases[caseId];
  recomputeAchievements(next);
  saveState(next, customStorage);
  return next;
}

export function ensureCaseState(state, caseId) {
  if (!state.cases[caseId]) {
    state.cases[caseId] = createDefaultCaseState(caseId);
    state.cases[caseId].startedAt = new Date().toISOString();
  }
  const c = state.cases[caseId];
  const base = createDefaultCaseState(caseId);
  c.notebook = { ...base.notebook, ...(c.notebook || {}) };
  c.submissionDraft = { ...base.submissionDraft, ...(c.submissionDraft || {}) };
  if (!Array.isArray(c.reviewedEvidenceIds)) c.reviewedEvidenceIds = [];
  if (!Array.isArray(c.bookmarkedEvidenceIds)) c.bookmarkedEvidenceIds = [];
  if (!Array.isArray(c.evidenceLinks)) c.evidenceLinks = [];
  if (!Array.isArray(c.timelineOrder)) c.timelineOrder = [];
  if (!Array.isArray(c.revealedHints)) c.revealedHints = [];
  return c;
}

export function hasSavedProgress(state) {
  if (!state) return false;
  const caseKeys = Object.keys(state.cases || {});
  return Boolean(state.profile?.introCompleted || caseKeys.length > 0);
}

export function computeTotalXp(state) {
  let xp = 0;
  for (const caseState of Object.values(state.cases || {})) {
    xp += Number(caseState.bestScore || 0);
  }
  const academyBonus = Math.min(100, (state.stats?.academyModulesCompleted?.length || 0) * 10);
  return xp + academyBonus;
}

export function getInvestigatorRank(xp) {
  let current = RANKS[0];
  for (const rank of RANKS) {
    if (xp >= rank.minXp) current = rank;
  }
  const nextIdx = RANKS.indexOf(current) + 1;
  const nextRank = nextIdx < RANKS.length ? RANKS[nextIdx] : null;
  return { ...current, xp, nextRank };
}

export function recomputeAchievements(state, caseIndexList = []) {
  const unlocked = new Set(state.achievements || []);
  const allCaseStates = Object.values(state.cases || {});
  const completedCases = allCaseStates.filter((c) => c.completed && (c.bestScore || 0) >= 60);

  if (completedCases.length >= 1) {
    unlocked.add("first-case-closed");
  }

  let totalReviewed = 0;
  let totalBookmarked = 0;
  let perfectTimeline = false;
  for (const c of allCaseStates) {
    totalReviewed += (c.reviewedEvidenceIds || []).length;
    totalBookmarked += (c.bookmarkedEvidenceIds || []).length;
    if (c.lastEvaluation?.breakdown?.timelineReconstruction === 25) {
      perfectTimeline = true;
    }
  }
  if (totalReviewed >= 10 && totalBookmarked >= 3) {
    unlocked.add("evidence-explorer");
  }
  if (perfectTimeline) {
    unlocked.add("timeline-specialist");
  }
  if ((state.stats?.integrityHashesComputed || 0) >= 1 && (state.stats?.integrityComparisonsRun || 0) >= 1) {
    unlocked.add("integrity-inspector");
  }

  const difficultyById = new Map(caseIndexList.map((item) => [item.id, item.difficulty]));
  const hasIntermOrAdv = completedCases.some((c) => {
    const diff = difficultyById.get(c.caseId);
    return diff === "Intermediate" || diff === "Advanced" || ["case-04", "case-05", "case-06", "case-07", "case-08"].includes(c.caseId);
  });
  if (completedCases.length >= 4 && hasIntermOrAdv) {
    unlocked.add("forensics-investigator");
  }

  if (completedCases.length >= 8) {
    const avg = completedCases.reduce((sum, c) => sum + (c.bestScore || 0), 0) / completedCases.length;
    if (avg >= 80) {
      unlocked.add("master-detective");
    }
  }

  state.achievements = Array.from(unlocked);
  return state.achievements;
}

export function updateProfileName(state, rawName, customStorage = null) {
  state.profile.displayName = sanitizeDisplayName(rawName);
  saveState(state, customStorage);
  return state.profile.displayName;
}
