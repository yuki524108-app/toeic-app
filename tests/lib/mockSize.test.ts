import { it, expect } from "vitest";
import { buildMockTest, flattenListening, flattenReading } from "../../src/lib/mockTest";

it.each([["full", 100, 100], ["half", 50, 50], ["check", 14, 15]] as const)("%s の問題数と通し番号", (size, l, r) => {
  const t = buildMockTest([], Math.random, size);
  const all = [...flattenListening(t.listeningSteps), ...flattenReading(t.readingSteps)];
  expect([t.listeningTotal, t.readingTotal]).toEqual([l, r]);
  if (size !== "full") expect(all.map((q) => q.qNumber)).toEqual(all.map((_, i) => i + 1));
});
