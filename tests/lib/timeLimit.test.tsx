// @vitest-environment jsdom
import { it, expect, vi, afterEach } from "vitest";
import { render, screen, cleanup, act } from "@testing-library/react";
import { TimeLimit } from "../../src/components/TimeLimit";

afterEach(() => { cleanup(); vi.useRealTimers(); });
const tick = (n: number) => { for (let i = 0; i < n; i++) act(() => { vi.advanceTimersByTime(1000); }); };

it("時間が切れたら onExpire を1回だけ呼ぶ", () => {
  vi.useFakeTimers();
  const onExpire = vi.fn();
  render(<TimeLimit seconds={3} active onExpire={onExpire} />);
  tick(5);
  expect(onExpire).toHaveBeenCalledTimes(1);
  expect(screen.getByText(/時間切れ/)).toBeTruthy();
});

it("リスニングは、音声を聞き終わるまで数えない", () => {
  vi.useFakeTimers();
  const onExpire = vi.fn();
  const view = (playing: boolean) => <TimeLimit seconds={2} active playing={playing} onExpire={onExpire} />;
  const r = render(view(false));
  tick(5);
  r.rerender(view(true));
  tick(5);
  expect(onExpire).not.toHaveBeenCalled();
  r.rerender(view(false));
  tick(3);
  expect(onExpire).toHaveBeenCalledTimes(1);
});
