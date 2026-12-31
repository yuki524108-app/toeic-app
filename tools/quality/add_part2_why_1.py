#!/usr/bin/env python3
"""Part 2（l2336〜l2365）に、誤答ごとの理由を足す。冪等。

各行は、誤答2つの理由（画面の並び順で上から）。
"""
import json
from pathlib import Path

P = Path(__file__).resolve().parents[2] / "src/data/listeningPart2.json"
WHY = """
場所の説明で、完成の時期に答えていない。質問の lobby を繰り返すひっかけ。|finished の繰り返しだが、昼食の話。
所要時間の説明で、Who（担当者）に答えていない。|lead は「鉛」。「案内する」の lead との同音異義語。
read は book（本）の話で、「予約する」の book とのひっかけ。|waiter は wait と音が似ているだけで、店員の感想。
Why に Yes では答えられない。customers は customs と似た音。|ship は shipment と似た音で、船の大きさの話。
cover は「表紙」。「代わりに入る」の意味ではない。|shifted は「動かした」。勤務の shift とは別。
No の後が引っ越し業者の予定で、ソフトの話ではない。|pretty は「きれいな」。「かなり」の pretty とのひっかけ。
air fare は「航空運賃」で、エアコンとは無関係。|fixed は「（食事を）作った」。修理の fix とは別。
go with を「一緒に行く」に取り違えた応答。業者選びに答えていない。|vending は vendor と似た音で、自販機の話。
How を移動手段や時間の質問に取り違えている。|interview の view だけを拾ったひっかけ。
window を繰り返すが、席の希望ではなく掃除の話。|aisle を繰り返すが、売り場の通路番号の話。
suppose は「思う」。supposed to（〜のはず）とは別で、値段の話。|meeting の met を使った過去の出会いの話。
Why don't we は提案なので、Because で理由は答えない。lunch は launch と似た音。|spring は「ばね」。季節の春ではない。
alarm は目覚まし時計の話で、警報の解除ではない。|security を繰り返すだけで、警備員の身長の話。
conference は「会議という催し」、free は「無料」の意味。|free of は「〜がない」で、部屋の空きではない。
project は projector と似た音で、締め切りの話。|got を繰り返すが、値引きの話で接続の不具合に触れていない。
copy（複製）の枚数で、修理代ではない。|人数の答えで、How much（金額）に合わない。
left は「置いた」。leave（出発する）とは別。|show を繰り返すが、感想であり出発日ではない。
proof は approve と似た音。校正刷りの場所で、人を答えていない。|advertisement に似た語の繰り返しで、掲載場所の話。
small を繰り返すが、荷物の大きさの話。|size up は「見極める」で、服のサイズではない。
referred は prefer と似た音。紹介の話で、好みを答えていない。|Two を繰り返すが、退職の話。
receipts と似た received を使った、歓迎の話。|travel を繰り返すだけで、提出したかに答えていない。
kitchen の位置の説明で、検査官の発言ではない。|her の到着時刻の予想で、指摘内容に答えていない。
order は「順番」。「注文する」の order とは別。|name を繰り返すが、名札を注文するかに答えていない。
meet を「会う」に取り違え、場所を答えている。|dead は deadline の一部の音を使ったひっかけ。
parking の park を繰り返すが、自分の駐車場所の話。|empty の繰り返しで、瓶の話。
overlooks は「見渡せる」。look over（目を通す）とは別。|proposed は proposal の派生語で、日程の話。
transfer は「送金」。異動の意味ではない。|accept と似た except を使ったひっかけで、返事になっていない。
products に関連する design の好みで、置き場所ではない。|生産地の説明で、Where to put に答えていない。
hand は「渡す」。handouts の一部を使ったひっかけ。|print の繰り返しで、色刷りにするかに答えていない。
auditorium は audit と似た音で、座席数の話。|thought を「思いついた」に取り違えた、題名の話。
""".strip().split("\n")

data = json.loads(P.read_text(encoding="utf-8"))
targets = [q for q in data if "l2336" <= q["id"] <= "l2365"]
assert len(targets) == len(WHY) == 30
generic = "\nほかの2つは、質問の単語や似た音を使ったひっかけで、返事になっていません。"
for q, row in zip(targets, WHY):
    if "[ほかの選択肢]" in q["explanation"]:
        continue
    wrong = [i for i in range(3) if i != q["answer"]]
    lines = [f"({'ABC'[i]}) {why}" for i, why in zip(wrong, row.split("|"))]
    q["explanation"] = q["explanation"].replace(generic, "") + "\n\n[ほかの選択肢]\n" + "\n".join(lines)
P.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
