#!/usr/bin/env python3
"""tools/photos/incoming/ の画像（png/jpg/webp）を 800x600 のWebPに変換して public/part1/<id>.webp に置き、
src/data/part1Photos.json（写真がある設問の一覧）を作り直す。何度実行しても安全（冪等）。

  python3 tools/photos/build_manifest.py [--quality 72] [--dry-run]

ファイル名は設問id（例: l1-49.png）。idがデータに無いファイルは警告して飛ばす。
4:3でない画像は、中央を切り出してから縮小する。
"""
import json
import sys
from pathlib import Path

from PIL import Image, ImageOps

ROOT = Path(__file__).resolve().parent
APP = ROOT.parent.parent
INCOMING = ROOT / "incoming"
OUT = APP / "public" / "part1"
MANIFEST = APP / "src" / "data" / "part1Photos.json"
DATA = APP / "src" / "data" / "listeningPart1.json"
DRY = "--dry-run" in sys.argv
Q = int(sys.argv[sys.argv.index("--quality") + 1]) if "--quality" in sys.argv else 72

ids = {q["id"] for q in json.loads(DATA.read_text(encoding="utf-8"))}
OUT.mkdir(parents=True, exist_ok=True)
INCOMING.mkdir(parents=True, exist_ok=True)

converted = skipped = 0
for src in sorted(INCOMING.iterdir()):
    if src.suffix.lower() not in {".png", ".jpg", ".jpeg", ".webp"}:
        continue
    if src.stem not in ids:
        print(f"警告: {src.name} は設問idに無いので飛ばしました")
        skipped += 1
        continue
    im = ImageOps.fit(Image.open(src).convert("RGB"), (800, 600), method=Image.LANCZOS)
    if not DRY:
        im.save(OUT / f"{src.stem}.webp", "WEBP", quality=Q, method=6)
    converted += 1

have = sorted((p.stem for p in OUT.glob("*.webp") if p.stem in ids), key=lambda s: int(s.split("-")[1]))
if not DRY:
    MANIFEST.write_text(json.dumps(have), encoding="utf-8")
size = sum((OUT / f"{i}.webp").stat().st_size for i in have) / 1024
print(f'{"(dry-run) " if DRY else ""}変換 {converted}枚／飛ばし {skipped}枚／写真あり {len(have)}/{len(ids)}問／合計 {size:.0f}KB')
