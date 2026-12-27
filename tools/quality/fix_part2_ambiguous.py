#!/usr/bin/env python3
"""Part 2：他の選択肢も応答として成り立ってしまう8問の誤答差し替え（2026-10-26）。

「エレベーターは故障中」「担当者は休暇中」など、間接的に答えとして成立する誤答を、明らかに応答にならない誤答（語だけ引っかかる）へ。
正解の位置は変えない。何度実行しても結果は同じ（冪等）。  python3 tools/quality/fix_part2_ambiguous.py [--dry-run]
"""
import json
import sys
from pathlib import Path

PATH = Path(__file__).resolve().parent.parent.parent / "src" / "data" / "listeningPart2.json"
DRY = "--dry-run" in sys.argv

# id: (選択肢の位置, 旧, 新)
FIXES = {
    "l2011": [(0, "The elevator is out of service.", "The elevator was installed last year.")],
    "l2135": [(1, "The elevator is out of service.", "The elevator was installed last year.")],
    "l2013": [(2, "The deadline is Friday.", "The timesheet template was updated last month.")],
    "l2088": [(1, "I read about the launch online.", "The product comes in three colors.")],
    "l2102": [(2, "The account manager is on leave.", "I'd like to open a new account next week.")],
    "l2108": [(0, "I'll be in a meeting all morning.", "I reached the office before nine today.")],
    "l2118": [(1, "Sarah is out of the office today.", "Sarah joined the sales team last year."),
              (2, "She gave her opinion last week.", "Her desk is on the third floor.")],
    "l2222": [(2, "I led it last week too.", "The weekly report is almost finished.")],
}
OLD_POINT = ("ただしAのように暗に「エレベーターは使えない」と答える形も正解になり得ますが、ここではCがより直接的で自然です。")
NEW_POINT = ("Aは「エレベーター」という語が出るだけで、どちらを選ぶかには答えていません。")

raw = PATH.read_text(encoding="utf-8")
data = json.loads(raw)
assert json.dumps(data, ensure_ascii=False, indent=2) == raw, "書式が想定と違います"
byid = {q["id"]: q for q in data}
changed = 0
for qid, fixes in FIXES.items():
    q = byid[qid]
    for pos, old, new in fixes:
        assert q["answer"] != pos, (qid, "正解は差し替えない")
        if q["choices"][pos] == old:
            q["choices"][pos] = new
            changed += 1
        else:
            assert q["choices"][pos] == new, (qid, q["choices"][pos])
    if OLD_POINT in q["explanation"]:
        q["explanation"] = q["explanation"].replace(OLD_POINT, NEW_POINT)
        changed += 1
if not DRY:
    PATH.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
print(("(dry-run) " if DRY else "") + f"changed {changed}")
