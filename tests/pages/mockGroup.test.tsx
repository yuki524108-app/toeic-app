// @vitest-environment jsdom
import { it, expect, afterEach } from "vitest";
import { render, screen, cleanup, fireEvent } from "@testing-library/react";
import { MemoryRouter } from "react-router-dom";
import MockTest from "../../src/pages/MockTest";
import type { AppData } from "../../src/types";

afterEach(cleanup);

it("模試のPart 3は、1つの会話の3問を1画面に出し、次へで次の会話に進む", () => {
  const data = { progress: {}, bookmarks: [], mockTestHistory: [] } as unknown as AppData;
  render(<MemoryRouter><MockTest data={data} onAnswer={() => {}} onRecordResult={() => {}} /></MemoryRouter>);
  fireEvent.click(screen.getByRole("button", { name: /確認テスト/ }));
  const header = () => screen.getByText(/リスニングセクション ・/).textContent!;
  for (let i = 0; i < 8; i++) fireEvent.click(screen.getByRole("button", { name: /次の|次へ/ }));
  expect(header()).toContain("9-11 / 14");
  fireEvent.click(screen.getByRole("button", { name: /次の|次へ/ }));
  expect(header()).toContain("12-14 / 14");
});
