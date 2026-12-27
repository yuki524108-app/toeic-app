# Part 1 写真（画像生成AI）の差し替え手順

アプリは「写真があればそれ、無ければ従来のSVG」を設問ごとに自動で切り替える（`src/components/Part1Image.tsx`）。
途中まで差し替えた状態でも壊れないので、少しずつ進められる。

1. プロンプトを作る：`python3 tools/photos/make_prompts.py`（`prompts.csv` / `prompts.md` / `prompts.json`）
   - 手で磨いた見本は `make_prompts.py` の `HAND`（6問）。気に入った書き方に合わせて他の設問も `HAND` に足していく
2. 画像生成AIで作り、`tools/photos/incoming/<設問id>.png`（jpg/webpも可）として保存
3. `python3 tools/photos/build_manifest.py`：800x600のWebPに変換 → `public/part1/` → 一覧 `src/data/part1Photos.json` を更新
4. **検査（必須）**：生成した写真が正解の英文と合っているか、誤答の英文が写っていないかを確認する
   - 写真と4つの英文だけ（答えなし）を別の解答者に解かせ、登録された正解と照合する。食い違いは必ず目で確認
   - 特にずれやすい点：人数、手に持つ物、向き（乗る／降りる）、場所（屋内／屋外）、数（3台、2人など）
5. `npx tsc -b` / `npx vitest run` / `npx vite build`

## 容量とオフライン
- 写真は `part1/*.webp` をPWAの事前保存に入れてある（初回に全部ダウンロードし、以後オフラインで見られる）
- 目安：1枚40〜80KB → 295枚で約12〜24MB。重い場合は `build_manifest.py --quality 60` か、`vite.config.ts` の `part1/*.webp` を外して `runtimeCaching`（見た分だけ保存）に変える

## 6分割シート（Geminiなど）で作る場合
1. `python3 tools/photos/make_prompts.py --sheets` → `prompts_sheets.md`（6問ずつのプロンプト。全50シート）。一部だけなら `--sheets --ids l1-49 l1-94 ...`
2. 1ブロックを貼って1枚生成 → `sheetN.png` として保存
3. `python3 tools/photos/split_grid.py sheetN.png --ids <ブロック見出しのid6個>` で切り分け（枠・余白は自動検出）。`_preview_sheetN.jpg` で順番とidの対応を必ず確認
4. `python3 tools/photos/build_manifest.py`
- 6コマを1枚にすると1コマあたりの解像度が下がる（例：2048px幅の1枚→1コマ約650px）。800x600に引き伸ばすとぼやけるので、できるだけ大きく出力する。ぼやけるなら3問ずつ（`--grid 3x1`）にする

## 進捗（2026-12-26）
- l1-01〜l1-102（シート1〜17）を取り込み済み。次はシート18（l1-103〜）から。
- 作り直し候補：l1-67（車内に人のような影があり、誤答「A man is sitting inside a car」に寄る）。
- 今回の1枚は1408x704で、1コマ約430x300pxを800x600に拡大している。以後はより大きく出力するか `--grid 3x1` にする。
- 照合は正解を知った状態の目視（答えを伏せた解き直しは未実施）。
- `tests/build/pwa.test.ts` の容量上限を、本体6MB／写真25MBに分けた。
