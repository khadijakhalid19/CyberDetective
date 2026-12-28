/**
 * Real SHA-256 Cryptographic Hashing via the Web Crypto API.
 * Never fabricates hashes — computes genuine SHA-256 digests over ArrayBuffers,
 * bundled harmless case evidence files, or user-selected local files read strictly in-memory.
 */

export function bufferToHex(arrayBuffer) {
  const bytes = new Uint8Array(arrayBuffer);
  return Array.from(bytes, (b) => b.toString(16).padStart(2, "0")).join("");
}

export async function computeSha256FromBuffer(arrayBuffer) {
  if (typeof crypto === "undefined" || !crypto.subtle) {
    throw new Error("Web Crypto API (crypto.subtle) is unavailable in this browser context.");
  }
  const digestBuffer = await crypto.subtle.digest("SHA-256", arrayBuffer);
  return bufferToHex(digestBuffer);
}

export async function computeSha256FromText(text) {
  const encoder = new TextEncoder();
  const data = encoder.encode(text);
  return computeSha256FromBuffer(data.buffer);
}

export async function computeSha256FromUrl(relativeUrl) {
  const response = await fetch(relativeUrl, { cache: "no-store" });
  if (!response.ok) {
    throw new Error(`Unable to fetch sample evidence file (${response.status}): ${relativeUrl}`);
  }
  const buffer = await response.arrayBuffer();
  const sha256 = await computeSha256FromBuffer(buffer);
  const textPreview = new TextDecoder("utf-8", { fatal: false }).decode(buffer);
  return {
    sha256,
    sizeBytes: buffer.byteLength,
    textPreview,
  };
}

export async function computeSha256FromLocalFile(file) {
  if (!file || typeof file.arrayBuffer !== "function") {
    throw new Error("No valid file object selected.");
  }
  const buffer = await file.arrayBuffer();
  const sha256 = await computeSha256FromBuffer(buffer);
  return {
    filename: file.name,
    sizeBytes: buffer.byteLength,
    sha256,
  };
}

export function compareHashes(hashA, hashB) {
  const cleanA = String(hashA || "").trim().toLowerCase();
  const cleanB = String(hashB || "").trim().toLowerCase();
  if (!cleanA || !cleanB) {
    return { valid: false, match: false, reason: "Both SHA-256 digests are required for comparison." };
  }
  const match = cleanA === cleanB;
  let differingHexChars = 0;
  const maxLen = Math.max(cleanA.length, cleanB.length);
  for (let i = 0; i < maxLen; i++) {
    if (cleanA[i] !== cleanB[i]) differingHexChars += 1;
  }
  return {
    valid: true,
    match,
    differingHexChars,
    totalChars: maxLen,
    reason: match
      ? "EXACT MATCH — Both files are cryptographically identical bit-for-bit."
      : `MISMATCH (${differingHexChars}/${maxLen} hex characters differ) — File contents are NOT identical.`,
  };
}
