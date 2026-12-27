# svgkit（Part 1 イラストの描画キット・試作）
- `kit.py`：関節つきの人物（2関節IK）・影・背景・箱などの部品。グラデーションを使わず（画像どうしで id が衝突しない）、重ね塗りで陰影を付ける
- `scenes.py`：試作6シーン（l1-49 握手／l1-94 ケーブル／l1-15 荷積み／l1-53 自転車／l1-151 傘／l1-65 はしご）
- 使い方：`cd tools && python3 -c "import sys; sys.path.insert(0,'svgkit'); import scenes; print(scenes.handshake())" > out.svg`
- 1枚あたり約4〜7KB（現行は約2KB）。295枚すべてを置き換えると約1.5MB（圧縮前）
