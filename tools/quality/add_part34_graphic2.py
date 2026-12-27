#!/usr/bin/env python3
"""Part 3・4の棒グラフの問題2セット6問を追加する（l34-g04〜g05）。冪等。"""
import json
from pathlib import Path
P = Path(__file__).resolve().parents[2] / "src/data/listeningPart34.json"

def q(level, question, choices, answer, ja, cja, why):
    return {"question": question, "choices": choices.split(";"), "answer": answer, "explanation": why, "level": level,
            "questionJa": ja, "choicesJa": cja.split(";"), "explanationDetail": why}

def s(n, part, title, graphic, lines, vocab, qs):
    sid = f"l34-g{n:02}"
    who = {"M": "Man", "W": "Woman", "S": "Speaker"}
    return {"id": sid, "partType": part, "title": title, "graphic": graphic,
            "script": [{"speaker": who[a], "line": b} for a, b, _ in lines],
            "questions": [{"id": f"{sid}-q{i}", **x} for i, x in enumerate(qs, 1)],
            "scriptJa": [c for _, _, c in lines], "vocab": vocab}

SETS = [
    s(4, "part4", "会議の説明：苦情の内訳（グラフ）",
      {"title": "Customer Complaints Last Quarter", "headers": ["Category", "Cases"], "chart": "bar",
       "rows": [["Late delivery", "45"], ["Damaged items", "30"], ["Billing errors", "20"], ["Website problems", "10"]]},
      [("S", "Let's look at last quarter's complaints. You'll be glad to hear that the biggest category is already being handled, since we switched to a new delivery company on the first of the month. That means this team can turn to the next largest one. I'd like each of you to visit the warehouse this week and watch how orders are packed. We'll compare notes on Friday.",
        "前四半期の苦情を見ましょう。最も多い分類は、月初めに配送会社を変えたので、すでに対応中です。そこでこのチームは、次に多いものに取り組めます。今週、各自で倉庫へ行き、注文品の梱包の様子を見てください。金曜に気づいた点を持ち寄ります。")],
      ["complaint：苦情", "switch to：〜に切り替える", "compare notes：意見を持ち寄る"],
      [q(850, "What did the company do at the start of the month?", "It changed delivery companies.;It opened a new warehouse.;It redesigned its website.;It hired more billing staff.", 0,
         "会社は月初めに何をしましたか。", "配送会社を変えた。;新しい倉庫を開いた。;ウェブサイトを作り直した。;請求担当を増やした。", "\"switched to a new delivery company\" の言い換えです。"),
       q(900, "Look at the graphic. Which category will the team work on?", "Late delivery;Damaged items;Billing errors;Website problems", 1,
         "図を見てください。チームはどの分類に取り組みますか。", "配達の遅れ;商品の破損;請求の誤り;ウェブサイトの不具合", "最多の配達の遅れは対応中なので、次に多い商品の破損です。"),
       q(850, "What are the listeners asked to do this week?", "Observe how orders are packed;Telephone unhappy customers;Write a report about delivery fees;Test a new ordering page", 0,
         "聞き手は今週何をするよう頼まれていますか。", "梱包の様子を観察する;不満のある顧客に電話する;配送料の報告書を書く;新しい注文ページを試す", "\"watch how orders are packed\" の言い換えです。")]),
    s(5, "part3", "会話：改装の時期（グラフ）",
      {"title": "Expected Museum Visitors", "headers": ["Month", "Visitors"], "chart": "bar",
       "rows": [["March", "1200"], ["April", "1800"], ["May", "900"], ["June", "1500"]]},
      [("W", "We need to close the main gallery for a month to repaint it. I'd like to pick the time when we expect the fewest visitors.", "主展示室を塗り直すため1か月閉める必要があります。来館者が一番少ない見込みの時期にしたいです。"),
       ("M", "I called the painters this morning. They're completely booked in that month.", "今朝、塗装業者に電話しました。その月は予約でいっぱいです。"),
       ("W", "Then let's take the next quietest one.", "では、その次に少ない月にしましょう。"),
       ("M", "All right. I'll confirm with them and put a notice on our website.", "分かりました。業者に確定の連絡をして、ウェブサイトにお知らせを載せます。")],
      ["gallery：展示室", "be booked：予約で埋まっている", "notice：お知らせ"],
      [q(800, "Where do the speakers most likely work?", "At a museum;At a paint store;At a travel agency;At a furniture factory", 0,
         "話し手はどこで働いていると考えられますか。", "博物館;塗料店;旅行代理店;家具工場", "主展示室と来館者の話をしています。"),
       q(900, "Look at the graphic. When will the gallery most likely be closed?", "March;April;May;June", 0,
         "図を見てください。展示室はいつ閉まると考えられますか。", "3月;4月;5月;6月", "最少の5月は業者が空いていないので、次に少ない3月です。"),
       q(800, "What will the man put on the website?", "An announcement;A price list;A job posting;A photograph of the painters", 0,
         "男性はウェブサイトに何を載せますか。", "お知らせ;料金表;求人;塗装業者の写真", "\"put a notice\" の言い換えです。")]),
]
data = json.loads(P.read_text(encoding="utf-8"))
have = {x["id"] for x in data}
new = [x for x in SETS if x["id"] not in have]
# 図表を見ない設問（正解を先頭に書いたもの）は、正解の位置を順にずらす
k = 0
for x in new:
    for item in x["questions"]:
        if item["question"].startswith("Look at the graphic."):
            continue
        a = k % 4; k += 1
        for key in ("choices", "choicesJa"):
            item[key].insert(a, item[key].pop(0))
        item["answer"] = a
data += new
P.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
print("added", len(new), "total", len(data), sum(len(x["questions"]) for x in data))
