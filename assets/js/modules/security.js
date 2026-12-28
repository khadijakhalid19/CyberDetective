/**
 * Security & safe DOM formatting utilities.
 * Prevents unsafe HTML/DOM injection when rendering user notes or synthetic evidence.
 */

const HTML_ESCAPE_MAP = {
  "&": "&amp;",
  "<": "&lt;",
  ">": "&gt;",
  '"': "&quot;",
  "'": "&#39;",
};

export function escapeHtml(value) {
  if (value === null || value === undefined) return "";
  return String(value).replace(/[&<>"']/g, (ch) => HTML_ESCAPE_MAP[ch]);
}

export function formatTimestamp(isoString, timezoneLabel = "") {
  if (!isoString) return "Unknown timestamp";
  const match = /^(\d{4}-\d{2}-\d{2})T(\d{2}:\d{2}:\d{2})/.exec(isoString);
  if (!match) return escapeHtml(isoString);
  const [, datePart, timePart] = match;
  return timezoneLabel ? `${datePart} ${timePart} ${timezoneLabel}` : `${datePart} ${timePart}`;
}

export function formatBytes(bytes) {
  if (typeof bytes !== "number" || Number.isNaN(bytes)) return "—";
  if (bytes < 1024) return `${bytes} B`;
  if (bytes < 1024 * 1024) return `${(bytes / 1024).toFixed(1)} KB`;
  return `${(bytes / (1024 * 1024)).toFixed(2)} MB`;
}

export function sanitizeDisplayName(raw) {
  const cleaned = String(raw || "")
    .replace(/[<>{}]/g, "")
    .trim()
    .slice(0, 48);
  return cleaned || "Trainee Investigator";
}
