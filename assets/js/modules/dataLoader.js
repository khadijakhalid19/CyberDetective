/**
 * Case Index & Case JSON Loader with defensive schema checks.
 * Uses relative paths for full GitHub Pages compatibility.
 */

const caseCache = new Map();

export function validateLoadedCaseShape(data) {
  if (!data || typeof data !== "object") {
    return { valid: false, error: "Case payload is not a valid JSON object." };
  }
  const required = [
    "id",
    "title",
    "briefing",
    "evidence",
    "forensicToolsData",
    "timelineCandidates",
    "boardConfig",
    "submissionQuestions",
    "scoring",
    "solution",
  ];
  for (const key of required) {
    if (!(key in data)) {
      return { valid: false, error: `Malformed case data: missing required field '${key}'.` };
    }
  }
  if (!Array.isArray(data.evidence) || data.evidence.length === 0) {
    return { valid: false, error: "Malformed case data: evidence inventory is empty." };
  }
  return { valid: true, error: null };
}

export async function loadCaseIndex(fetchImpl = fetch) {
  const response = await fetchImpl("data/cases/index.json");
  if (!response.ok) {
    throw new Error(`Failed to load case index (HTTP ${response.status}).`);
  }
  const payload = await response.json();
  if (!payload || !Array.isArray(payload.cases)) {
    throw new Error("Malformed case index JSON: expected a 'cases' array.");
  }
  return payload;
}

export async function loadCaseById(caseId, fetchImpl = fetch) {
  if (!/^[a-z0-9-]+$/i.test(caseId)) {
    throw new Error(`Invalid case identifier: ${caseId}`);
  }
  if (caseCache.has(caseId)) {
    return caseCache.get(caseId);
  }
  const response = await fetchImpl(`data/cases/${caseId}.json`);
  if (!response.ok) {
    throw new Error(`Case '${caseId}' could not be loaded (HTTP ${response.status}).`);
  }
  const data = await response.json();
  const check = validateLoadedCaseShape(data);
  if (!check.valid) {
    throw new Error(check.error);
  }
  caseCache.set(caseId, data);
  return data;
}

export function clearCaseCache() {
  caseCache.clear();
}
