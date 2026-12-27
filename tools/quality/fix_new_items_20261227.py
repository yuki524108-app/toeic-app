#!/usr/bin/env python3
"""2026-12-27 に追加した問題の手直し。冪等。

- l2336〜l2365・l34-h01〜h05：正解の位置が A→B→C(→D) の繰り返しだったのを並べ替える
- Part 2：正解が唯一の最長になる問題（30問中21問）を減らすため、誤答を長くする
- l34-h04：話者の性別は読み上げで決まらないので、設問と選択肢の she をやめる
"""
import json
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from rebalance_choices import (load, save, position_map, remap_part2,
                               remap_detail, remap_choices_ja)

LONGER = {
    "The lobby is on the ground floor.": "The lobby is on the ground floor, next to reception.",
    "I read that book on the train.": "I read that book on the train this morning.",
    "The vending machine takes cards.": "The vending machine takes credit cards.",
    "The window needs to be cleaned.": "The window needs to be cleaned before noon.",
    "Because the lunch was excellent.": "Because the lunch at the hotel was excellent.",
    "The security guard is very tall.": "The security guard at the front desk is very tall.",
    "No, the conference wasn't free of charge.": "No, the conference last year wasn't free of charge.",
    "The project is due on Monday.": "The project report is due on Monday morning.",
    "The order of speakers has changed.": "The order of the afternoon speakers has been changed.",
    "We're meeting in the lobby.": "We're meeting in the lobby right after lunch.",
    "The bank transfer takes two days.": "The bank transfer usually takes two business days.",
    "The printer's name is on the label.": "The printer's model name is on the back label.",
}


def targets(counts, seed):
    """指定の件数で、同じ位置が3回続かず、順送りが4回続かない並びを作る（乱数種固定）"""
    rng = random.Random(seed)
    pool = [p for p, n in enumerate(counts) for _ in range(n)]
    k = len(counts)
    while True:
        rng.shuffle(pool)
        same = any(len(set(pool[i:i + 3])) == 1 for i in range(len(pool) - 2))
        cyc = any(all((pool[j + 1] - pool[j]) % k == 1 for j in range(i, i + 3))
                  for i in range(len(pool) - 3))
        if not same and not cyc:
            return list(pool)


def move(q, t, part2):
    old = q["answer"]
    if old == t:
        return
    k = len(q["choices"])
    m = position_map(old, t, k)
    new = [None] * k
    for i, c in enumerate(q["choices"]):
        new[m[i]] = c
    if part2:
        q["explanation"] = remap_part2(q["explanation"], m)
    if q.get("choicesJa"):
        q["choicesJa"] = remap_choices_ja(q["choicesJa"], m, k)
    if q.get("explanationDetail"):
        q["explanationDetail"] = remap_detail(q["explanationDetail"], m)
    q["choices"], q["answer"] = new, t


p2 = load("listeningPart2")
new2 = [q for q in p2 if "l2336" <= q["id"] <= "l2365"]
assert len(new2) == 30
for q, t in zip(new2, targets([10, 10, 10], "new-part2")):
    q["choices"] = [LONGER.get(c, c) for c in q["choices"]]
    move(q, t, True)
save("listeningPart2", p2)

p34 = load("listeningPart34")
sets = [s for s in p34 if s["id"].startswith("l34-h")]
qs = [q for s in sets for q in s["questions"]]
assert len(qs) == 15
for q, t in zip(qs, targets([4, 4, 4, 3], "new-part34")):
    move(q, t, False)
for q in qs:
    if q["id"] == "l34-h04-q1":
        q["question"] = q["question"].replace("when she says", "when saying")
        q["choices"] = [c.replace("She ", "The speaker ", 1) if c.startswith("She ") else c
                        for c in q["choices"]]
save("listeningPart34", p34)
