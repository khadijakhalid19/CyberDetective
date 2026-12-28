/**
 * Chart.js Analytics Visuals (using locally bundled assets/vendor/chart.umd.min.js).
 * Strictly visualizes real player progress and deterministic rubric scores — zero fake data.
 */

const chartRegistry = new WeakMap();

function destroyPreviousChart(canvas) {
  const existing = chartRegistry.get(canvas);
  if (existing) {
    existing.destroy();
    chartRegistry.delete(canvas);
  }
}

export function renderEvaluationChart(canvas, evaluation) {
  if (!canvas || typeof window === "undefined" || typeof window.Chart === "undefined") return null;
  destroyPreviousChart(canvas);

  const b = evaluation.breakdown;
  const pct = [
    Math.round((b.evidenceIdentification / 25) * 100),
    Math.round((b.timelineReconstruction / 25) * 100),
    Math.round((b.evidenceCorrelation / 20) * 100),
    Math.round((b.investigationConclusions / 20) * 100),
    Math.round((b.defensiveRecommendations / 10) * 100),
  ];

  const chart = new window.Chart(canvas, {
    type: "bar",
    data: {
      labels: ["Evidence ID", "Timeline", "Correlation", "Conclusions", "Defense"],
      datasets: [
        {
          label: "% of Category Max",
          data: pct,
          backgroundColor: [
            "rgba(56, 189, 248, 0.78)",
            "rgba(34, 211, 238, 0.78)",
            "rgba(245, 158, 11, 0.78)",
            "rgba(52, 211, 153, 0.78)",
            "rgba(167, 139, 250, 0.78)",
          ],
          borderColor: "#0f172a",
          borderWidth: 1,
          borderRadius: 6,
        },
      ],
    },
    options: {
      responsive: true,
      maintainAspectRatio: false,
      plugins: {
        legend: { display: false },
      },
      scales: {
        y: {
          beginAtZero: true,
          max: 100,
          ticks: { color: "#94a3b8", callback: (v) => `${v}%` },
          grid: { color: "rgba(148,163,184,0.12)" },
        },
        x: {
          ticks: { color: "#cbd5e1", font: { size: 11 } },
          grid: { display: false },
        },
      },
    },
  });

  chartRegistry.set(canvas, chart);
  return chart;
}

export function renderDashboardProgressChart(canvas, caseIndexList, appState) {
  if (!canvas || typeof window === "undefined" || typeof window.Chart === "undefined") return null;
  destroyPreviousChart(canvas);

  const labels = caseIndexList.map((c) => `C${c.number}`);
  const scores = caseIndexList.map((c) => appState.cases?.[c.id]?.bestScore || 0);
  const colors = caseIndexList.map((c) => {
    const cs = appState.cases?.[c.id];
    if (cs?.completed && cs.bestScore >= 80) return "rgba(56, 189, 248, 0.85)";
    if (cs?.completed) return "rgba(245, 158, 11, 0.85)";
    return "rgba(100, 116, 139, 0.35)";
  });

  const chart = new window.Chart(canvas, {
    type: "bar",
    data: {
      labels,
      datasets: [
        {
          label: "Best Score (/100)",
          data: scores,
          backgroundColor: colors,
          borderRadius: 6,
        },
      ],
    },
    options: {
      responsive: true,
      maintainAspectRatio: false,
      plugins: {
        legend: { display: false },
        tooltip: {
          callbacks: {
            title: (items) => {
              const idx = items[0]?.dataIndex ?? 0;
              const c = caseIndexList[idx];
              return c ? `Case ${c.number}: ${c.title}` : "";
            },
          },
        },
      },
      scales: {
        y: {
          beginAtZero: true,
          max: 100,
          ticks: { color: "#94a3b8" },
          grid: { color: "rgba(148,163,184,0.12)" },
        },
        x: {
          ticks: { color: "#cbd5e1" },
          grid: { display: false },
        },
      },
    },
  });

  chartRegistry.set(canvas, chart);
  return chart;
}
