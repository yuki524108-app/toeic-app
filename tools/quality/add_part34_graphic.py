#!/usr/bin/env python3
"""Part 3・4の図表問題3セット9問を追加する（l34-g01〜g03）。冪等。"""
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
    s(1, "part3", "会話：研修の部屋選び（図表）",
      {"title": "Meeting Rooms", "headers": ["Room", "Seats", "Projector"],
       "rows": [["Maple", "8", "No"], ["Cedar", "16", "Yes"], ["Birch", "30", "No"], ["Oak", "40", "Yes"]]},
      [("W", "Have you booked a room for Thursday's training?", "木曜の研修の部屋は予約しましたか。"),
       ("M", "Not yet. I have fourteen people signed up, so I was about to reserve one.", "まだです。14人の申し込みがあるので、予約しようとしていました。"),
       ("W", "Make that twenty. The six new hires in sales are joining. And the trainer will be showing slides.", "20人にしてください。営業の新人6人も参加します。講師はスライドを使います。"),
       ("M", "Good thing you told me. I'll book it now and send everyone the new details.", "教えてもらって助かりました。すぐ予約して、全員に詳細を送ります。")],
      ["sign up：申し込む", "new hire：新入社員", "reserve：予約する"],
      [q(800, "What are the speakers discussing?", "Arrangements for a training session;A sales presentation to a client;The purchase of a new projector;Interviews for sales positions", 0,
         "何について話していますか。", "研修の手配;顧客向けの営業発表;プロジェクターの購入;営業職の面接", "冒頭で研修の部屋を話題にしています。"),
       q(900, "Look at the graphic. Which room will the man most likely book?", "Maple;Cedar;Birch;Oak", 3,
         "図を見てください。男性はどの部屋を予約すると考えられますか。", "メープル;シダー;バーチ;オーク", "20人が入れて、スライド用のプロジェクターがある部屋はOakだけです。"),
       q(800, "What will the man send to the participants?", "Updated information;Copies of the slides;A registration form;A list of new employees", 0,
         "男性は参加者に何を送りますか。", "更新した情報;スライドの写し;申込書;新入社員の一覧", "\"send everyone the new details\" の言い換えです。")]),
    s(2, "part4", "駅の放送：乗り場の変更（図表）",
      {"title": "Departures", "headers": ["Destination", "Time", "Platform"],
       "rows": [["Harbor City", "10:05", "1"], ["Northfield", "10:20", "2"], ["Lakeside", "10:35", "3"], ["Airport", "10:50", "4"]]},
      [("S", "Attention, passengers. Because of track maintenance, the train to Harbor City will not leave from its usual platform this morning. Please board it from the platform shown for the Lakeside train. The departure time has not changed. Station staff at the main stairs can help anyone with heavy luggage. We apologize for the inconvenience.",
        "お客様にお知らせします。線路の保守のため、ハーバーシティ行きは今朝、通常の乗り場から発車しません。レイクサイド行きに表示されている乗り場からご乗車ください。発車時刻は変わりません。大きなお荷物の方は、中央階段の駅員がお手伝いします。ご不便をおかけします。")],
      ["track maintenance：線路の保守", "board：乗車する", "inconvenience：不便"],
      [q(800, "What is the cause of the change?", "Work on the tracks;Severe weather;A shortage of staff;A broken train door", 0,
         "変更の原因は何ですか。", "線路の作業;悪天候;人手不足;列車のドアの故障", "\"track maintenance\" の言い換えです。"),
       q(850, "Look at the graphic. Which platform will the Harbor City train leave from?", "Platform 1;Platform 2;Platform 3;Platform 4", 2,
         "図を見てください。ハーバーシティ行きはどの乗り場から出ますか。", "1番乗り場;2番乗り場;3番乗り場;4番乗り場", "レイクサイド行きの乗り場は3番です。"),
       q(850, "According to the speaker, who can receive help from staff?", "People carrying heavy bags;People who missed a train;People traveling to the airport;People buying tickets", 0,
         "駅員の手伝いを受けられるのは誰ですか。", "重い荷物を持つ人;列車に乗り遅れた人;空港へ行く人;切符を買う人", "\"heavy luggage\" の言い換えです。")]),
    s(3, "part3", "会話：移転したオフィス（図表）",
      {"title": "Building Directory", "headers": ["Floor", "Tenant"],
       "rows": [["2", "Bright Dental"], ["3", "Rivera Legal"], ["4", "Sunway Travel"], ["5", "Kato Design"]]},
      [("M", "Excuse me, I have a two o'clock appointment at Rivera Legal. I just want to confirm the floor.", "すみません、リベラ法律事務所に2時の約束があります。階を確認させてください。"),
       ("W", "The sign hasn't been updated. They traded places with the travel agency last month.", "案内板が更新されていません。先月、旅行会社と場所を入れ替えました。"),
       ("M", "I see. And is there somewhere I can get a coffee first? I'm quite early.", "分かりました。先にコーヒーを飲める場所はありますか。かなり早く着いたので。"),
       ("W", "There's a café across the street. Just show your visitor badge when you come back in.", "通りの向かいにカフェがあります。戻るときは来客証を見せてください。")],
      ["appointment：面会の約束", "trade places：場所を入れ替える", "visitor badge：来客証"],
      [q(850, "Who most likely is the woman?", "A building receptionist;A travel agent;A lawyer;A café owner", 0,
         "女性は誰だと考えられますか。", "ビルの受付係;旅行代理店の社員;弁護士;カフェの店主", "階の案内と来客証の説明をしています。"),
       q(900, "Look at the graphic. Which floor will the man go to for his appointment?", "The 2nd floor;The 3rd floor;The 4th floor;The 5th floor", 2,
         "図を見てください。男性は約束のために何階へ行きますか。", "2階;3階;4階;5階", "旅行会社と入れ替わったので、法律事務所は4階です。"),
       q(800, "What does the man say about his arrival?", "He is ahead of schedule.;He came on the wrong day.;He was delayed by traffic.;He forgot his badge.", 0,
         "男性は到着について何と言っていますか。", "予定より早い。;日を間違えた。;渋滞で遅れた。;来客証を忘れた。", "\"I'm quite early\" の言い換えです。")]),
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
