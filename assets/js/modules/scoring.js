/**
 * Deterministic Case Evaluation & Transparent 100-Point Scoring Engine.
 *
 * Rubric (Max 100 points):
 *   - Evidence Identification:     25 pts
 *   - Timeline Reconstruction:     25 pts
 *   - Evidence Correlation Board:  20 pts
 *   - Investigation Conclusions:   20 pts
 *   - Defensive Recommendations:   10 pts
 *
 * Mirrors python/validate_cases.py so frontend and automated validation agree 1:1.
 * Free-text investigator notes and summary fields are saved locally and included in
 * generated reports, but are explicitly NOT automatically scored.
 */

export function evaluateCaseSubmission(caseData, submission = {}) {
  if (!caseData || !caseData.scoring || !caseData.submissionQuestions) {
    throw new Error("Invalid or incomplete case definition provided to scoring engine.");
  }

  const scoring = caseData.scoring;
  const rubric = scoring.rubric;
  const q = caseData.submissionQuestions;
  const evById = new Map((caseData.evidence || []).map((e) => [e.id, e]));

  // 1. Evidence Identification (25 pts)
  const keyIds = new Set(scoring.keyEvidenceIds || []);
  const distractorIds = new Set(scoring.distractorEvidenceIds || []);
  const selectedEv = new Set(submission.selectedEvidenceIds || []);

  const matchedKeyIds = [...keyIds].filter((id) => selectedEv.has(id));
  const missedKeyIds = [...keyIds].filter((id) => !selectedEv.has(id));
  const selectedDistractors = [...distractorIds].filter((id) => selectedEv.has(id));

  const evRatio = matchedKeyIds.length / Math.max(1, keyIds.size);
  const evPenalty = selectedDistractors.length * 3;
  const evidenceScore = Math.max(
    0,
    Math.min(rubric.evidenceIdentification, Math.round(evRatio * rubric.evidenceIdentification - evPenalty))
  );

  // 2. Timeline Reconstruction (25 pts)
  const expectedTimeline = scoring.expectedTimelineOrder || [];
  const submittedTimeline = Array.isArray(submission.timelineOrder) ? submission.timelineOrder : [];
  let timelineScore = 0;
  let timelineFeedback = [];

  if (
    submittedTimeline.length === expectedTimeline.length &&
    submittedTimeline.every((id, idx) => id === expectedTimeline[idx])
  ) {
    timelineScore = rubric.timelineReconstruction;
    timelineFeedback.push("Exact chronological reconstruction of all key incident events.");
  } else {
    const expectedSet = new Set(expectedTimeline);
    const includedCorrect = submittedTimeline.filter((id) => expectedSet.has(id));
    const extraUnsupported = submittedTimeline.filter((id) => !expectedSet.has(id));
    const posMap = new Map(expectedTimeline.map((id, idx) => [id, idx]));

    let inOrderPairs = 0;
    const totalPairs = Math.max(1, expectedTimeline.length - 1);
    for (let i = 0; i < includedCorrect.length - 1; i++) {
      if (posMap.get(includedCorrect[i]) < posMap.get(includedCorrect[i + 1])) {
        inOrderPairs += 1;
      }
    }

    const coveragePts = (includedCorrect.length / Math.max(1, expectedTimeline.length)) * 15;
    const orderPts = (inOrderPairs / totalPairs) * 10;
    timelineScore = Math.max(
      0,
      Math.min(rubric.timelineReconstruction, Math.round(coveragePts + orderPts - extraUnsupported.length * 3))
    );

    const missingTl = expectedTimeline.length - includedCorrect.length;
    if (missingTl > 0) {
      timelineFeedback.push(`Missing ${missingTl} key event(s) from the reconstructed incident timeline.`);
    }
    if (extraUnsupported.length > 0) {
      timelineFeedback.push(
        `Included ${extraUnsupported.length} benign or non-incident event(s) that were outside the core incident sequence.`
      );
    }
    if (includedCorrect.length > 1 && inOrderPairs < includedCorrect.length - 1) {
      timelineFeedback.push("One or more timeline entries were placed out of chronological timestamp order.");
    }
    if (submittedTimeline.length === 0) {
      timelineFeedback = ["No events were placed on the timeline."];
    }
  }

  // 3. Evidence Correlation Board (20 pts)
  const normalizePair = (pair) => [...pair].sort().join("::");
  const expectedPairs = new Set((scoring.expectedBoardPairs || []).map(normalizePair));
  const submittedPairs = new Set(
    (submission.boardPairs || [])
      .filter((pair) => Array.isArray(pair) && pair.length === 2 && pair[0] !== pair[1])
      .map(normalizePair)
  );
  const matchedPairsCount = [...expectedPairs].filter((p) => submittedPairs.has(p)).length;
  const extraPairsCount = [...submittedPairs].filter((p) => !expectedPairs.has(p)).length;
  const correlationScore = Math.max(
    0,
    Math.min(
      rubric.evidenceCorrelation,
      Math.round(
        (matchedPairsCount / Math.max(1, expectedPairs.size)) * rubric.evidenceCorrelation -
          Math.max(0, extraPairsCount - 1) * 2
      )
    )
  );

  // 4. Investigation Conclusions (20 pts: 6 + 6 + 4 + 4)
  let conclusionsScore = 0;
  const correctFindings = [];
  const incorrectAssumptions = [];

  if (submission.whatHappened === q.whatHappened.correctOptionId) {
    conclusionsScore += 6;
    correctFindings.push("Accurately identified what occurred based on the correlated artifacts.");
  } else if (submission.whatHappened) {
    incorrectAssumptions.push("Primary incident summary ('What happened') did not match the verified evidence.");
  } else {
    incorrectAssumptions.push("No selection submitted for 'What happened'.");
  }

  if (submission.plausibleExplanation === q.plausibleExplanation.correctOptionId) {
    conclusionsScore += 6;
    correctFindings.push("Selected the most plausible, evidence-grounded explanation while considering alternatives.");
  } else if (submission.plausibleExplanation) {
    incorrectAssumptions.push("Chosen explanation relied on an unsupported assumption or overlooked alternative explanations.");
  } else {
    incorrectAssumptions.push("No selection submitted for 'Most plausible explanation'.");
  }

  if (submission.evidenceSufficiency === q.evidenceSufficiency.correctOptionId) {
    conclusionsScore += 4;
    correctFindings.push("Properly assessed evidentiary sufficiency without overstating proof.");
  } else if (submission.evidenceSufficiency) {
    incorrectAssumptions.push("Evidence sufficiency judgment either overstated certainty or understated proven facts.");
  } else {
    incorrectAssumptions.push("No selection submitted for evidence sufficiency.");
  }

  const expectedUnc = new Set(q.uncertainties.correctOptionIds || []);
  const selectedUnc = new Set(submission.uncertainties || []);
  const uncGood = [...expectedUnc].filter((id) => selectedUnc.has(id)).length;
  const uncBad = [...selectedUnc].filter((id) => !expectedUnc.has(id)).length;
  const uncPts = Math.max(
    0,
    Math.min(4, Math.round((uncGood / Math.max(1, expectedUnc.size)) * 4 - uncBad * 1.5))
  );
  conclusionsScore += uncPts;
  if (uncGood === expectedUnc.size && uncBad === 0) {
    correctFindings.push("Recognized all documented evidentiary uncertainties and scope limitations.");
  } else {
    incorrectAssumptions.push("Missed one or more key evidentiary limitations or flagged an already-settled fact as uncertain.");
  }

  // 5. Defensive Recommendations (10 pts)
  const expectedDef = new Set(q.defensiveActions.correctOptionIds || []);
  const selectedDef = new Set(submission.defensiveActions || []);
  const defGood = [...expectedDef].filter((id) => selectedDef.has(id)).length;
  const defBad = [...selectedDef].filter((id) => !expectedDef.has(id)).length;
  const defensiveScore = Math.max(
    0,
    Math.min(
      rubric.defensiveRecommendations,
      Math.round((defGood / Math.max(1, expectedDef.size)) * 10 - defBad * 3)
    )
  );
  if (defGood === expectedDef.size && defBad === 0) {
    correctFindings.push("Selected all highest-priority defensive controls and incident preservation steps.");
  } else if (defBad > 0) {
    incorrectAssumptions.push("Included a counterproductive or unsafe remediation step in defensive recommendations.");
  }

  if (matchedKeyIds.length === keyIds.size && selectedDistractors.length === 0) {
    correctFindings.push("Identified all key supporting evidence artifacts and filtered out benign distractors.");
  }
  if (matchedPairsCount === expectedPairs.size) {
    correctFindings.push("Mapped all expected evidential relationships on the Evidence Relationship Board.");
  }

  const total = evidenceScore + timelineScore + correlationScore + conclusionsScore + defensiveScore;
  const grade =
    total >= 90
      ? "Exemplary Forensic Standard"
      : total >= 75
        ? "Proficient Investigation"
        : total >= 60
          ? "Satisfactory (Review Gaps)"
          : "Requires Re-Examination";

  return {
    total,
    maxScore: scoring.maxScore || 100,
    passed: total >= 60,
    grade,
    breakdown: {
      evidenceIdentification: evidenceScore,
      timelineReconstruction: timelineScore,
      evidenceCorrelation: correlationScore,
      investigationConclusions: conclusionsScore,
      defensiveRecommendations: defensiveScore,
    },
    rubric,
    correctFindings,
    missedEvidence: missedKeyIds.map((id) => ({
      id,
      name: evById.get(id)?.name || id,
      note: evById.get(id)?.relevanceNote || "",
    })),
    distractorsSelected: selectedDistractors.map((id) => ({
      id,
      name: evById.get(id)?.name || id,
      note: evById.get(id)?.relevanceNote || "",
    })),
    incorrectAssumptions,
    timelineFeedback,
    boardSummary: {
      matched: matchedPairsCount,
      expected: expectedPairs.size,
      extra: extraPairsCount,
    },
    nonScoredFieldsNote:
      "Transparent Scoring Notice: Free-text investigation notebook entries and your optional written executive summary are saved locally and included in your downloadable report, but are NOT automatically graded.",
    solution: caseData.solution,
    evaluatedAt: new Date().toISOString(),
  };
}
