#!/usr/bin/env python3
"""公開した問題のidの台帳（tests/data/released-ids.json）に、新しいidを追記する。
進捗はidにひもづくので、台帳のidは消さない。問題を増やしたら実行する。"""
import json
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
LEDGER = ROOT / "tests/data/released-ids.json"
KEYS = {"words": None, "grammar": None, "listeningPart1": None, "listeningPart2": None,
        "listeningPart34": "questions", "part6": "blanks", "readings": "questions"}
ids = json.loads(LEDGER.read_text(encoding="utf-8")) if LEDGER.exists() else {}
for name, child in KEYS.items():
    data = json.loads((ROOT / f"src/data/{name}.json").read_text(encoding="utf-8"))
    now = [c["id"] for x in data for c in (x[child] if child else [x])]
    old = ids.get(name, [])
    ids[name] = old + sorted(set(now) - set(old))
LEDGER.write_text(json.dumps(ids), encoding="utf-8")
print({k: len(v) for k, v in ids.items()})
