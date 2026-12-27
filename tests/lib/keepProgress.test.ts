// @vitest-environment jsdom
import { beforeEach, describe, expect, it } from "vitest";
import { DAMAGED_KEY, loadData, saveData } from "../../src/lib/storage";

const KEY = "toeic-drill-data-v1";
beforeEach(() => localStorage.clear());

describe("更新しても進捗を残す", () => {
  it("以前の版で保存した進捗は、項目が足りなくてもそのまま読める", () => {
    const rec = { itemId: "w0001", itemType: "word", itemLevel: 600, easeFactor: 2.5, interval: 3, repetitions: 2, nextReviewDate: "2027-01-01", lastAnsweredAt: "2026-12-01T00:00:00.000Z", isCorrect: true };
    localStorage.setItem(KEY, JSON.stringify({ progress: { w0001: rec }, streak: 5, dataVersion: 2 }));
    const data = loadData();
    expect(data.progress.w0001).toEqual(rec);
    expect(data.streak).toBe(5);
  });
  it("読めないデータは、上書きされる前に退避する", () => {
    localStorage.setItem(KEY, "{broken");
    saveData(loadData());
    expect(localStorage.getItem(DAMAGED_KEY)).toBe("{broken");
  });
});
