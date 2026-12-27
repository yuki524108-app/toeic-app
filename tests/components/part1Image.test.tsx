// @vitest-environment jsdom
import { describe, it, expect, afterEach, vi } from "vitest";
import { render, cleanup } from "@testing-library/react";

vi.mock("../../src/data/part1Photos.json", () => ({ default: ["l1-01"] }));
import { Part1Image, hasPart1Photo } from "../../src/components/Part1Image";

afterEach(cleanup);

describe("Part1Image（写真があれば写真、無ければSVG）", () => {
  it("写真がある設問は <img> で表示する", () => {
    const { container } = render(<Part1Image id="l1-01" svg="<svg></svg>" />);
    const img = container.querySelector("img");
    expect(img).not.toBeNull();
    expect(img!.getAttribute("src")).toMatch(/part1\/l1-01\.webp$/);
    expect(container.querySelector("svg")).toBeNull();
  });
  it("写真が無い設問は従来のSVGを表示し、画像の通信は起きない", () => {
    const { container } = render(<Part1Image id="l1-02" svg='<svg data-x="1"></svg>' />);
    expect(container.querySelector("img")).toBeNull();
    expect(container.querySelector("svg[data-x]")).not.toBeNull();
  });
  it("id が無くてもSVGで表示できる", () => {
    expect(hasPart1Photo(undefined)).toBe(false);
    const { container } = render(<Part1Image svg="<svg></svg>" />);
    expect(container.querySelector("svg")).not.toBeNull();
  });
});
