// @vitest-environment jsdom
import { it, expect } from "vitest";
import { loadData, recordAnswer } from "../../src/lib/storage";
import { updateProgress } from "../../src/lib/spacedRepetition";

const answer = (d: ReturnType<typeof loadData>, correct: boolean) =>
  recordAnswer(d, updateProgress("g0001", "grammar", 600, correct, d.progress.g0001));

it("今日間違えた問題の解き直しは、成績と復習の予定を変えない", () => {
  const missed = answer(loadData(), false);
  expect(answer(missed, true)).toBe(missed);
});

it("翌日以降の正解は記録する", () => {
  const d = answer(loadData(), false);
  d.progress.g0001.lastAnsweredAt = new Date(Date.now() - 86_400_000).toISOString();
  expect(answer(d, true).progress.g0001.isCorrect).toBe(true);
});
