import { it, expect } from "vitest";
import { buildDailyPlan } from "../../src/lib/dailyPlan";
import grammar from "../../src/data/grammar.json";
import type { AppData } from "../../src/types";

it("復習がたまっていても、4割は新しい問題になる", () => {
  const progress = Object.fromEntries(
    grammar.slice(0, 100).map((q) => [q.id, {
      itemId: q.id, itemType: "grammar", itemLevel: q.level, easeFactor: 2.5, interval: 1, repetitions: 0,
      nextReviewDate: "2026-01-01", lastAnsweredAt: "2026-01-01T00:00:00.000Z", isCorrect: false,
    }])
  );
  const pools = { word: [], grammar, part6: [], reading: [], listeningPart1: [], listeningPart2: [], listeningPart34: [] } as unknown as Parameters<typeof buildDailyPlan>[1];
  const plan = buildDailyPlan({ progress, answerHistory: [], bookmarks: [], mockTestHistory: [] } as unknown as AppData, pools, { count: 10, categories: ["grammar"] });
  expect(plan.breakdown.new).toBeGreaterThanOrEqual(4);
});
