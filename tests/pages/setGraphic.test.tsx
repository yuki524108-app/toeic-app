// @vitest-environment jsdom
import { afterEach, describe, expect, it } from "vitest";
import { cleanup, render, screen } from "@testing-library/react";
import { SetGraphic } from "../../src/components/SetGraphic";
import { ListeningPart34View } from "../../src/components/mock/ListeningViews";
import sets from "../../src/data/listeningPart34.json";
import type { ListeningPart34Set } from "../../src/types";

afterEach(() => cleanup());
const withGraphic = (sets as unknown as ListeningPart34Set[]).filter((s) => s.graphic);

describe("図表問題", () => {
  it("図表つきのセットは、見出しと列数がそろい、図表を見る設問が1つある", () => {
    expect(withGraphic.length).toBeGreaterThanOrEqual(3);
    for (const s of withGraphic) {
      for (const row of s.graphic!.rows) expect(row.length).toBe(s.graphic!.headers.length);
      expect(s.questions.filter((q) => q.question.startsWith("Look at the graphic.")).length).toBe(1);
    }
  });
  it("模試の画面に表が出る。図表がなければ何も出さない", () => {
    const set = withGraphic[0];
    render(<ListeningPart34View set={set} question={set.questions[0]} selectedAnswer={undefined} onSelect={() => {}} />);
    expect(screen.getByRole("table", { name: set.graphic!.title })).toBeTruthy();
    cleanup();
    const { container } = render(<SetGraphic graphic={undefined} />);
    expect(container.innerHTML).toBe("");
  });
});
