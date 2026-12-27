#!/usr/bin/env python3
"""Geminiなどで作った「6分割の1枚画像」を、1問1枚に切り分けて incoming/<設問id>.png に保存する。

  python3 tools/photos/split_grid.py sheet.png --ids l1-49 l1-94 l1-15 l1-53 l1-151 l1-65
  オプション: --grid 3x2（列x行。既定 3x2）  --trim 0.012（各コマの内側を削る割合。枠線・余白対策）  --no-auto（境界の自動検出を切る）

--ids は読む順（左上→右、次の段へ）。切り分けたあと tools/photos/_preview_<画像名>.jpg に確認用の一覧を出す
（コマの順番とidの対応を必ず目で確認すること）。続けて build_manifest.py で800x600のWebPにする。
境界の自動検出：コマの間の細い空白（単色の帯）を見つけて、その中央で切る。見つからなければ等分。
"""
import argparse
import sys
from pathlib import Path

from PIL import Image, ImageDraw

try:
    import numpy as np
except ImportError:  # pragma: no cover
    np = None

ROOT = Path(__file__).resolve().parent


def find_bounds(gray, n, axis, auto):
    """軸方向の境界を n+1 個返す（[(start,end)...] を n 個）。gray は2次元配列。"""
    length = gray.shape[1 - axis] if False else gray.shape[1] if axis == 0 else gray.shape[0]
    edges = [(round(length * i / n), round(length * (i + 1) / n)) for i in range(n)]
    if not auto or np is None:
        return edges
    # axis=0: 列方向の境界（x）。各列の標準偏差が小さい＝単色の帯
    prof = gray.std(axis=0) if axis == 0 else gray.std(axis=1)
    mean = gray.mean(axis=0) if axis == 0 else gray.mean(axis=1)
    thr = 7.0

    def uniform(i):
        return prof[i] < thr

    res = []
    cuts = []
    win = int(length * 0.06)
    for b in range(1, n):
        c = round(length * b / n)
        lo, hi = max(0, c - win), min(length, c + win)
        run_best = None
        i = lo
        while i < hi:
            if uniform(i):
                j = i
                while j < hi and uniform(j):
                    j += 1
                if run_best is None or (j - i) > (run_best[1] - run_best[0]):
                    run_best = (i, j)
                i = j
            else:
                i += 1
        cuts.append(run_best if run_best and run_best[1] - run_best[0] >= 2 else (c, c))
    # 外側の余白（単色の帯）も削る
    def edge_run(start, step):
        i = start
        k = 0
        while 0 <= i < length and uniform(i) and k < int(length * 0.05):
            i += step
            k += 1
        return i
    left = edge_run(0, 1)
    right = edge_run(length - 1, -1) + 1
    left = max(0, min(left, int(length * 0.05)))
    right = min(length, max(right, int(length * 0.95)))
    bounds = [left] + [(a + b) // 2 for a, b in cuts] + [right]
    for i in range(n):
        s = bounds[i] + ((cuts[i - 1][1] - cuts[i - 1][0]) // 2 if i > 0 else 0)
        e = bounds[i + 1] - ((cuts[i][1] - cuts[i][0]) // 2 if i < n - 1 else 0)
        res.append((s, e))
    return res


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("image")
    ap.add_argument("--ids", nargs="+", required=True)
    ap.add_argument("--grid", default="3x2")
    ap.add_argument("--trim", type=float, default=0.012)
    ap.add_argument("--no-auto", action="store_true")
    a = ap.parse_args()
    cols, rows = (int(v) for v in a.grid.lower().split("x"))
    if len(a.ids) != cols * rows:
        sys.exit(f"--ids は {cols * rows} 個必要です（{len(a.ids)} 個指定されています）")
    im = Image.open(a.image).convert("RGB")
    gray = np.asarray(im.convert("L"), dtype=float) if np is not None else None
    xs = find_bounds(gray, cols, 0, not a.no_auto) if gray is not None else find_bounds(None, cols, 0, False)
    ys = find_bounds(gray, rows, 1, not a.no_auto) if gray is not None else find_bounds(None, rows, 1, False)
    out = ROOT / "incoming"
    out.mkdir(exist_ok=True)
    thumbs = []
    for r in range(rows):
        for c in range(cols):
            qid = a.ids[r * cols + c]
            x0, x1 = xs[c]
            y0, y1 = ys[r]
            tx, ty = round((x1 - x0) * a.trim), round((y1 - y0) * a.trim)
            panel = im.crop((x0 + tx, y0 + ty, x1 - tx, y1 - ty))
            panel.save(out / f"{qid}.png")
            thumbs.append((qid, panel))
            print(f"{qid}: {panel.size[0]}x{panel.size[1]}px  ({panel.size[0] / panel.size[1]:.2f}:1)")
    tw, th = 360, 270
    sheet = Image.new("RGB", (tw * cols, (th + 18) * rows), "white")
    d = ImageDraw.Draw(sheet)
    for i, (qid, p) in enumerate(thumbs):
        x, y = (i % cols) * tw, (i // cols) * (th + 18)
        d.text((x + 4, y + 3), qid, fill="black")
        sheet.paste(p.resize((tw, th)), (x, y + 18))
    prev = ROOT / f"_preview_{Path(a.image).stem}.jpg"
    sheet.save(prev, quality=85)
    short = min(min(p.size) for _, p in thumbs)
    if min(p.size[0] for _, p in thumbs) < 700:
        print(f"注意: コマの幅が700px未満です。800x600に引き伸ばすとぼやけます（元画像を高解像度で作り直すと改善）")
    print(f"確認用: {prev}")


if __name__ == "__main__":
    main()
