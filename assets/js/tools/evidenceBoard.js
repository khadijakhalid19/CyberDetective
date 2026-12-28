/**
 * Interactive SVG Evidence Relationship Board.
 * Inspired by digital detective investigation walls:
 * - Add/remove evidence, suspect, device, document, email, and event nodes
 * - Drag nodes smoothly across the SVG canvas (persisted locally)
 * - Create labeled evidential relationship connections between any two nodes
 * - Click nodes to inspect linked evidence, click links to remove, or reset the board
 */

import { escapeHtml } from "../modules/security.js";

const NODE_COLORS = {
  suspect: { stroke: "#f59e0b", fill: "#1d1810", badge: "PERSON / ACCT" },
  device: { stroke: "#38bdf8", fill: "#0c1c2c", badge: "DEVICE / HOST" },
  document: { stroke: "#34d399", fill: "#0b2019", badge: "DOCUMENT" },
  email: { stroke: "#a78bfa", fill: "#181329", badge: "EMAIL" },
  event: { stroke: "#fb7185", fill: "#231218", badge: "EVENT / IP" },
  evidence: { stroke: "#22d3ee", fill: "#0b1f26", badge: "EXHIBIT" },
};

const RELATION_PRESETS = [
  "accessed / used",
  "copied / transferred to",
  "present near / correlated with",
  "spoofed / targeted",
  "hash mismatch / altered",
  "custody defect",
  "contradicts / clears",
];

function initBoardState(caseData, caseState) {
  if (!caseState.boardState) {
    const positions = {};
    for (const node of caseData.boardConfig.availableNodes) {
      positions[node.id] = { x: node.x, y: node.y };
    }
    caseState.boardState = {
      activeNodeIds: [...(caseData.boardConfig.starterNodeIds || [])],
      positions,
      links: [],
    };
  }
  return caseState.boardState;
}

export function renderEvidenceBoard(container, { caseData, caseState, onStateChange }) {
  let board = initBoardState(caseData, caseState);
  const allNodes = caseData.boardConfig.availableNodes || [];
  const nodeMap = new Map(allNodes.map((n) => [n.id, n]));
  const evMap = new Map(caseData.evidence.map((e) => [e.id, e]));

  let selectedNodeId = board.activeNodeIds[0] || null;
  let connectFromId = "";
  let connectToId = "";
  let connectLabel = RELATION_PRESETS[0];

  function render() {
    const activeNodes = board.activeNodeIds.map((id) => nodeMap.get(id)).filter(Boolean);
    const inactiveNodes = allNodes.filter((n) => !board.activeNodeIds.includes(n.id));
    const selectedNode = selectedNodeId ? nodeMap.get(selectedNodeId) : null;
    const linkedEv = selectedNode ? evMap.get(selectedNode.evidenceId) : null;

    container.innerHTML = `
      <div class="tool-header">
        <div>
          <span class="eyebrow">Interactive Forensic Link Analysis</span>
          <h2>Evidence Relationship Board</h2>
          <p class="muted">Drag nodes to arrange your investigation map, add relevant entities from the tray, and connect related artifacts. <strong>A link represents an evidential relationship, not proof of guilt.</strong></p>
        </div>
        <div class="tool-header-stats">
          <span class="stat-pill">Nodes: <strong>${activeNodes.length}/${allNodes.length}</strong></span>
          <span class="stat-pill stat-pill-amber">Links: <strong>${board.links.length}</strong></span>
          <button type="button" class="btn btn-ghost btn-sm" id="btn-reset-board">Reset Board</button>
        </div>
      </div>

      <div class="board-toolbar">
        <div class="board-connect-controls">
          <select id="board-from" class="select-field" aria-label="Source node">
            <option value="">From Node...</option>
            ${activeNodes.map((n) => `<option value="${escapeHtml(n.id)}" ${connectFromId === n.id ? "selected" : ""}>${escapeHtml(n.label)}</option>`).join("")}
          </select>
          <span class="muted">→</span>
          <select id="board-to" class="select-field" aria-label="Target node">
            <option value="">To Node...</option>
            ${activeNodes.map((n) => `<option value="${escapeHtml(n.id)}" ${connectToId === n.id ? "selected" : ""}>${escapeHtml(n.label)}</option>`).join("")}
          </select>
          <select id="board-label" class="select-field" aria-label="Relationship label">
            ${RELATION_PRESETS.map((lbl) => `<option value="${escapeHtml(lbl)}" ${connectLabel === lbl ? "selected" : ""}>${escapeHtml(lbl)}</option>`).join("")}
          </select>
          <button type="button" class="btn btn-cyan btn-sm" id="btn-connect-nodes">Connect Nodes</button>
        </div>
      </div>

      <div class="board-layout">
        <div class="board-canvas-wrap">
          <svg id="forensic-board-svg" class="forensic-board-svg" viewBox="0 0 820 420" role="img" aria-label="Interactive Evidence Relationship Board">
            <defs>
              <pattern id="boardGrid" width="28" height="28" patternUnits="userSpaceOnUse">
                <path d="M 28 0 L 0 0 0 28" fill="none" stroke="rgba(56,189,248,0.07)" stroke-width="1"/>
              </pattern>
              <marker id="arrowCyan" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
                <path d="M 0 1 L 10 5 L 0 9 z" fill="#38bdf8"/>
              </marker>
            </defs>
            <rect width="820" height="420" fill="url(#boardGrid)"/>

            <g id="board-edges-layer">
              ${board.links
                .map((link, idx) => {
                  const p1 = board.positions[link.from];
                  const p2 = board.positions[link.to];
                  if (!p1 || !p2) return "";
                  const x1 = p1.x + 86;
                  const y1 = p1.y + 34;
                  const x2 = p2.x + 86;
                  const y2 = p2.y + 34;
                  const mx = (x1 + x2) / 2;
                  const my = (y1 + y2) / 2 - 10;
                  return `
                    <g class="board-edge" data-link-idx="${idx}">
                      <line x1="${x1}" y1="${y1}" x2="${x2}" y2="${y2}" stroke="#38bdf8" stroke-width="2.2" stroke-dasharray="6 4" marker-end="url(#arrowCyan)" />
                      <rect x="${mx - 62}" y="${my - 11}" width="124" height="20" rx="5" fill="#09131f" stroke="rgba(56,189,248,0.45)" stroke-width="1"/>
                      <text x="${mx}" y="${my + 3}" text-anchor="middle" fill="#e2e8f0" font-size="10" font-family="ui-monospace, monospace">${escapeHtml(link.label.slice(0, 22))}</text>
                    </g>
                  `;
                })
                .join("")}
            </g>

            <g id="board-nodes-layer">
              ${activeNodes
                .map((node) => {
                  const pos = board.positions[node.id] || { x: node.x, y: node.y };
                  const style = NODE_COLORS[node.type] || NODE_COLORS.evidence;
                  const isSel = node.id === selectedNodeId;
                  const shortLabel = node.label.length > 26 ? `${node.label.slice(0, 25)}…` : node.label;
                  return `
                    <g class="board-node ${isSel ? "is-selected" : ""}" data-node-id="${escapeHtml(node.id)}" transform="translate(${pos.x}, ${pos.y})" style="cursor:grab;">
                      <rect width="172" height="68" rx="10" fill="${style.fill}" stroke="${style.stroke}" stroke-width="${isSel ? 2.8 : 1.6}" />
                      <text x="12" y="20" fill="${style.stroke}" font-size="9.5" font-weight="700" letter-spacing="0.08em">${escapeHtml(style.badge)} · ${escapeHtml(node.evidenceId)}</text>
                      <text x="12" y="42" fill="#f1f5f9" font-size="11.5" font-weight="600">${escapeHtml(shortLabel)}</text>
                      <text x="12" y="57" fill="#94a3b8" font-size="9.5">Drag to position · Click to inspect</text>
                    </g>
                  `;
                })
                .join("")}
            </g>
          </svg>
        </div>

        <aside class="board-sidebar">
          <div class="panel-card">
            <h3>Add Evidence Nodes to Board</h3>
            ${
              inactiveNodes.length === 0
                ? `<p class="muted small">All available case entities are placed on the board.</p>`
                : `<div class="node-tray">
                    ${inactiveNodes
                      .map(
                        (n) => `
                      <button type="button" class="btn btn-ghost btn-sm node-tray-btn" data-add-node="${escapeHtml(n.id)}">
                        + ${escapeHtml(n.label)}
                      </button>
                    `
                      )
                      .join("")}
                  </div>`
            }
          </div>

          <div class="panel-card">
            <h3>Active Connections (${board.links.length})</h3>
            ${
              board.links.length === 0
                ? `<p class="muted small">No connections drawn yet. Select two nodes above to link them.</p>`
                : `<ul class="board-link-list">
                    ${board.links
                      .map((l, idx) => {
                        const a = nodeMap.get(l.from)?.label || l.from;
                        const b = nodeMap.get(l.to)?.label || l.to;
                        return `
                          <li>
                            <div class="small"><strong>${escapeHtml(a)}</strong> → <strong>${escapeHtml(b)}</strong><br><span class="muted">${escapeHtml(l.label)}</span></div>
                            <button type="button" class="btn-micro btn-micro-danger" data-remove-link="${idx}">Remove</button>
                          </li>
                        `;
                      })
                      .join("")}
                  </ul>`
            }
          </div>

          <div class="panel-card">
            <h3>Inspect Selected Node</h3>
            ${
              selectedNode && linkedEv
                ? `
                  <div class="ev-id-badge">${escapeHtml(linkedEv.id)} · ${escapeHtml(linkedEv.categoryLabel)}</div>
                  <h4>${escapeHtml(selectedNode.label)}</h4>
                  <p class="small muted">${escapeHtml(linkedEv.description)}</p>
                  <pre class="forensic-pre small-pre">${escapeHtml(linkedEv.content)}</pre>
                  <button type="button" class="btn btn-ghost btn-sm" data-remove-node="${escapeHtml(selectedNode.id)}">Remove Node From Board</button>
                `
                : `<p class="muted small">Click any node on the board to inspect its supporting evidence.</p>`
            }
          </div>
        </aside>
      </div>
    `;

    // Connect controls
    container.querySelector("#board-from")?.addEventListener("change", (e) => {
      connectFromId = e.target.value;
    });
    container.querySelector("#board-to")?.addEventListener("change", (e) => {
      connectToId = e.target.value;
    });
    container.querySelector("#board-label")?.addEventListener("change", (e) => {
      connectLabel = e.target.value;
    });

    container.querySelector("#btn-connect-nodes")?.addEventListener("click", () => {
      if (!connectFromId || !connectToId || connectFromId === connectToId) return;
      const dup = board.links.some(
        (l) =>
          (l.from === connectFromId && l.to === connectToId) ||
          (l.from === connectToId && l.to === connectFromId)
      );
      if (!dup) {
        board.links.push({ from: connectFromId, to: connectToId, label: connectLabel });
        onStateChange();
        render();
      }
    });

    // Add/remove nodes & links
    container.querySelectorAll("[data-add-node]").forEach((btn) => {
      btn.addEventListener("click", () => {
        const id = btn.dataset.addNode;
        if (!board.activeNodeIds.includes(id)) {
          board.activeNodeIds.push(id);
          selectedNodeId = id;
          onStateChange();
          render();
        }
      });
    });

    container.querySelectorAll("[data-remove-node]").forEach((btn) => {
      btn.addEventListener("click", () => {
        const id = btn.dataset.removeNode;
        board.activeNodeIds = board.activeNodeIds.filter((x) => x !== id);
        board.links = board.links.filter((l) => l.from !== id && l.to !== id);
        if (selectedNodeId === id) selectedNodeId = board.activeNodeIds[0] || null;
        onStateChange();
        render();
      });
    });

    container.querySelectorAll("[data-remove-link]").forEach((btn) => {
      btn.addEventListener("click", () => {
        board.links.splice(Number(btn.dataset.removeLink), 1);
        onStateChange();
        render();
      });
    });

    container.querySelector("#btn-reset-board")?.addEventListener("click", () => {
      caseState.boardState = null;
      board = initBoardState(caseData, caseState);
      selectedNodeId = board.activeNodeIds[0] || null;
      connectFromId = "";
      connectToId = "";
      onStateChange();
      render();
    });

    // Pointer dragging on SVG nodes
    const svg = container.querySelector("#forensic-board-svg");
    if (svg) {
      let draggingId = null;
      let offsetX = 0;
      let offsetY = 0;
      let moved = false;

      const toSvgCoords = (evt) => {
        const rect = svg.getBoundingClientRect();
        return {
          x: ((evt.clientX - rect.left) / rect.width) * 820,
          y: ((evt.clientY - rect.top) / rect.height) * 420,
        };
      };

      svg.querySelectorAll(".board-node").forEach((nodeEl) => {
        nodeEl.addEventListener("pointerdown", (e) => {
          draggingId = nodeEl.dataset.nodeId;
          moved = false;
          const pt = toSvgCoords(e);
          const pos = board.positions[draggingId] || { x: 100, y: 100 };
          offsetX = pt.x - pos.x;
          offsetY = pt.y - pos.y;
          nodeEl.setPointerCapture?.(e.pointerId);
        });
      });

      svg.addEventListener("pointermove", (e) => {
        if (!draggingId) return;
        moved = true;
        const pt = toSvgCoords(e);
        const nx = Math.max(8, Math.min(640, Math.round(pt.x - offsetX)));
        const ny = Math.max(8, Math.min(344, Math.round(pt.y - offsetY)));
        board.positions[draggingId] = { x: nx, y: ny };
        const el = svg.querySelector(`.board-node[data-node-id="${draggingId}"]`);
        if (el) el.setAttribute("transform", `translate(${nx}, ${ny})`);
        // Live update connected SVG lines
        svg.querySelectorAll(".board-edge").forEach((edgeEl) => {
          const link = board.links[Number(edgeEl.dataset.linkIdx)];
          if (!link) return;
          const p1 = board.positions[link.from];
          const p2 = board.positions[link.to];
          if (!p1 || !p2) return;
          const x1 = p1.x + 86;
          const y1 = p1.y + 34;
          const x2 = p2.x + 86;
          const y2 = p2.y + 34;
          const mx = (x1 + x2) / 2;
          const my = (y1 + y2) / 2 - 10;
          const line = edgeEl.querySelector("line");
          const rect = edgeEl.querySelector("rect");
          const text = edgeEl.querySelector("text");
          line?.setAttribute("x1", x1);
          line?.setAttribute("y1", y1);
          line?.setAttribute("x2", x2);
          line?.setAttribute("y2", y2);
          rect?.setAttribute("x", mx - 62);
          rect?.setAttribute("y", my - 11);
          text?.setAttribute("x", mx);
          text?.setAttribute("y", my + 3);
        });
      });

      svg.addEventListener("pointerup", () => {
        if (!draggingId) return;
        const finishedId = draggingId;
        draggingId = null;
        selectedNodeId = finishedId;
        onStateChange();
        if (!moved) render();
      });
    }
  }

  render();
}
