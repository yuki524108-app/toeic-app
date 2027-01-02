import { useEffect, useState } from "react";
import { Announce } from "./Announce";

/** 1問あたりの制限時間（秒）。本番のペースが目安 */
export const TIME_LIMITS = {
  word: 10, spell: 20, grammar: 20, part1: 5, part2: 5, part34: 10, part6: 30, reading: 60,
};

/**
 * 残り時間を表示し、0になったら onExpire を1回呼ぶ。問題ごとに key を変えて使う。
 * playing を渡すと（リスニング）、音声を一度聞き終わるまで数えず、聞き直し中も止める。
 */
export function TimeLimit({ seconds, active, onExpire, playing }: {
  seconds: number;
  active: boolean;
  onExpire: () => void;
  playing?: boolean;
}) {
  const [left, setLeft] = useState(seconds);
  const [heard, setHeard] = useState(false);
  if (playing && !heard) setHeard(true);
  const waiting = playing !== undefined && (playing || !heard);

  useEffect(() => {
    if (!active || waiting || left <= 0) return;
    const timer = setTimeout(() => setLeft((s) => s - 1), 1000);
    return () => clearTimeout(timer);
  }, [active, waiting, left]);

  useEffect(() => {
    if (left === 0 && active) onExpire();
    // 0になった瞬間だけ呼ぶ
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [left]);

  if (left === 0) {
    return (
      <p className="my-2 text-right text-sm text-(--color-incorrect)">
        時間切れ（不正解）
        <Announce message="時間切れです。" />
      </p>
    );
  }
  if (!active) return null;
  return (
    <p className={`my-2 text-right text-sm tabular-nums ${left <= 5 ? "text-(--color-incorrect)" : "text-(--color-muted)"}`}>
      {waiting ? `音声の後に ${seconds}秒` : `残り ${left}秒`}
    </p>
  );
}
