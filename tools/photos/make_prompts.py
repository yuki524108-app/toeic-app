#!/usr/bin/env python3
"""Part 1 の写真を画像生成AIで作るためのプロンプトを、295問ぶん書き出す。

  python3 tools/photos/make_prompts.py            → tools/photos/prompts.csv / prompts.md / prompts.json
  python3 tools/photos/make_prompts.py --ids l1-49 l1-53   一部だけ

正解の英文（写っていなければならない内容）と、誤答の英文（写っていてはいけない内容）から作る。
画像生成AIは「〜を写さない」という指示が苦手なので、プロンプトは「写すもの」を具体的に書き、
誤答は別欄（avoid）に出す。生成後は必ず「答えを伏せた解き直し」で、写真から正解が一意に選べるか確認する。
"""
import csv
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DATA = ROOT.parent.parent / "src" / "data" / "listeningPart1.json"

STYLE = (
    "Photorealistic documentary-style photograph in the style of a TOEIC Part 1 test photo. "
    "Natural lighting, neutral everyday setting, a single clear subject, people shown full-body or from the side/back, "
    "faces small and not the focus, ordinary business-casual clothes. "
    "No text, no signs, no logos, no watermark. 4:3 landscape, sharp focus, realistic proportions."
)

# 手で磨いた見本（試作用）。キーに無い設問は、正解の英文からの自動生成。
HAND = {
    "l1-49": "Two businessmen in an office shaking hands firmly in front of a large window, both standing and facing each other, hands clasped in the center of the frame.",
    "l1-94": "A man in a green shirt standing beside a wooden desk, plugging a black cable into the side port of an open laptop on the desk, office with a window in the background.",
    "l1-15": "A delivery worker in a yellow safety vest and hard hat carrying a cardboard box toward the open back of a white box truck that already holds several stacked boxes, loading dock.",
    "l1-53": "A man in a blue jacket riding a red city bicycle along a city street, side view, pedaling, buildings in the background.",
    "l1-151": "A man in a yellow raincoat standing on a wet city sidewalk holding an open red umbrella over his head, rain falling, puddles on the ground.",
    "l1-65": "A construction worker in an orange shirt and yellow hard hat standing on a step ladder, reaching up with a paint roller toward a wall in a room.",
}


def prompt_for(q):
    correct = q["choices"][q["answer"]]
    avoid = [c for i, c in enumerate(q["choices"]) if i != q["answer"]]
    body = HAND.get(q["id"]) or f'The photograph must clearly show this exact situation: "{correct}"'
    return {
        "id": q["id"],
        "file": f'{q["id"]}.webp',
        "must_show": correct,
        "prompt": f"{body} {STYLE}",
        "avoid": avoid,
    }


def sheet_prompt(rows):
    """6問ぶんを1枚（3列x2行）にまとめて生成させるプロンプト。順番は split_grid.py の --ids と同じ。"""
    pos = ["top-left", "top-center", "top-right", "bottom-left", "bottom-center", "bottom-right"]
    lines = [
        "Create ONE image that is a 3-column by 2-row grid of six separate, independent photographs of equal size (each 4:3 landscape), "
        "separated by thin plain white gutters and a plain white outer margin. No captions, no numbers, no text anywhere. "
        "Each panel is a different scene; do not let people or objects cross between panels. " + STYLE, ""]
    for i, r in enumerate(rows):
        body = HAND.get(r["id"]) or f'The photograph must clearly show this exact situation: "{r["must_show"]}"'
        lines.append(f"Panel {i + 1} ({pos[i]}): {body}")
    return "\n".join(lines)


def main_sheets():
    data = json.loads(DATA.read_text(encoding="utf-8"))
    if "--ids" in sys.argv:
        want = sys.argv[sys.argv.index("--ids") + 1:]
        byid = {q["id"]: q for q in data}
        data = [byid[i] for i in want]
    rows = [prompt_for(q) for q in data]
    md = ["# Part 1 写真プロンプト（6分割シート用）", "", "1ブロックを1回貼る → 出てきた1枚を `split_grid.py` で切り分ける。",
          "コマの順は 左上→右→次の段。`--ids` にはブロック見出しの並びをそのまま使う。", ""]
    for n in range(0, len(rows), 6):
        grp = rows[n:n + 6]
        if len(grp) < 6:
            md.append(f"（{len(grp)}問しか無い最終ブロックは、3x2のうち後ろの空きコマを使わない指示を足してください）\n")
        ids = " ".join(r["id"] for r in grp)
        md += [f"## シート{n // 6 + 1}：{ids}", "", "```", sheet_prompt(grp), "```", "",
               f"切り分け: `python3 tools/photos/split_grid.py sheet{n // 6 + 1}.png --ids {ids}`", ""]
    (ROOT / "prompts_sheets.md").write_text("\n".join(md), encoding="utf-8")
    print(f"{(len(rows) + 5) // 6}シート分を書き出しました")


def main():
    if "--sheets" in sys.argv:
        return main_sheets()
    data = json.loads(DATA.read_text(encoding="utf-8"))
    if "--ids" in sys.argv:
        want = set(sys.argv[sys.argv.index("--ids") + 1:])
        data = [q for q in data if q["id"] in want]
    rows = [prompt_for(q) for q in data]
    (ROOT / "prompts.json").write_text(json.dumps(rows, ensure_ascii=False, indent=2), encoding="utf-8")
    with open(ROOT / "prompts.csv", "w", encoding="utf-8-sig", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["id", "file", "must_show", "prompt", "avoid(写っていてはいけない内容)"])
        for r in rows:
            w.writerow([r["id"], r["file"], r["must_show"], r["prompt"], " / ".join(r["avoid"])])
    md = ["# Part 1 写真プロンプト", "", "1枚ずつ（または一括で）画像生成AIに貼り、`tools/photos/incoming/<id>.png`（jpgでも可）として保存。", ""]
    for r in rows:
        md += [f'## {r["id"]}', f'- **写っているべき内容**: {r["must_show"]}', f'- **プロンプト**: {r["prompt"]}',
               f'- **写っていてはいけない内容（誤答）**: {" / ".join(r["avoid"])}', ""]
    (ROOT / "prompts.md").write_text("\n".join(md), encoding="utf-8")
    print(f"{len(rows)}問分のプロンプトを書き出しました")


if __name__ == "__main__":
    main()
