#!/usr/bin/env python3
"""目標950点向けの Part 3・4（意図・推測）5セット15問を追加する。冪等。"""
import json
from pathlib import Path
P = Path(__file__).resolve().parents[2] / "src/data/listeningPart34.json"
# Q行: 難易度|質問|正解|誤答×3|質問の訳|正解の訳|誤答の訳×3|解説
SETS = r"""
# part3|会話：展示会の準備と納品の遅れ
M|Did the brochures for the trade show arrive?|展示会のパンフレットは届きましたか。
W|Only half of them. The printer says the rest will ship Thursday.|半分だけです。印刷会社は残りを木曜に発送するそうです。
M|Thursday? We're driving to the venue on Wednesday.|木曜？ 水曜には車で会場に向かうのに。
W|Well, Kenji isn't going until Friday morning.|でも、健二さんが出るのは金曜の朝ですよ。
M|Good point. I'll ask him if he has room in his car.|確かに。車に積む余裕があるか聞いてみます。
850|What does the woman mean when she says, "Kenji isn't going until Friday morning"?|A colleague can bring the remaining items.|A colleague will miss the entire event.|The schedule contains a mistake.|The departure should be postponed.|「健二さんが出るのは金曜の朝」とはどういう意味ですか。|同僚が残りを持って来られる。|同僚がイベントを全部欠席する。|予定表に間違いがある。|出発を延期すべきだ。|残りは木曜発送なので、金曜に出る同僚なら運べる、という提案です。
800|What problem is being discussed?|Part of an order has not been delivered.|A venue has been double-booked.|A brochure contains a printing error.|A car needs to be repaired.|何が問題になっていますか。|注文の一部が届いていない。|会場が二重予約されている。|パンフレットに印刷ミスがある。|車の修理が必要である。|"Only half of them" から分かります。
850|What will the man probably do next?|Check whether a coworker has space in a vehicle|Cancel an order with a printing company|Drive to the venue a day early|Design a new version of a brochure|男性は次に何をすると考えられますか。|同僚の車に空きがあるか確認する|印刷会社の注文を取り消す|1日早く会場へ行く|パンフレットを作り直す|最後の発言 "ask him if he has room in his car" の言い換えです。
# part3|会話：採用面接の日程調整
W|I've set up the second interview with Ms. Okafor for three o'clock on Monday.|オカフォーさんの2次面接を月曜の3時に設定しました。
M|Monday at three? Isn't that when the auditors are coming?|月曜の3時？ 監査担当者が来る時間では？
W|They moved their visit to next month. It was in this morning's memo.|訪問は来月に変わりました。今朝の回覧にありました。
M|I haven't even opened my inbox. I've been on calls since eight.|受信箱をまだ開けていません。8時からずっと電話で。
W|In that case, you should also know the interview is in Room 5 now, not your office.|それなら、面接場所があなたの部屋ではなく5号室になったことも知っておいてください。
850|Why does the man say, "Isn't that when the auditors are coming?"|To point out a possible conflict|To ask for help preparing documents|To suggest hiring an auditor|To complain about a delayed memo|男性はなぜ監査担当者のことを口にしたのですか。|予定が重なる可能性を指摘するため|書類の準備を手伝ってもらうため|監査担当者の採用を提案するため|回覧の遅れに不満を言うため|面接と監査が重なると思っています。
900|What does the man imply when he says, "I haven't even opened my inbox"?|He was unaware of a schedule change.|His computer is not working properly.|He wants the woman to send a message again.|He does not plan to attend an interview.|「受信箱をまだ開けていない」は何を示していますか。|予定の変更を知らなかった。|パソコンが正常に動かない。|女性にもう一度送ってほしい。|面接に出るつもりがない。|回覧を読んでいないので、監査の延期を知りませんでした。
800|What does the woman say has changed about the interview?|Its location|Its starting time|The candidate|The interviewer|女性は面接の何が変わったと言っていますか。|場所|開始時刻|応募者|面接官|"in Room 5 now, not your office" とあります。
# part3|会話：ソフトウェア更新の相談
M|The vendor wants us to install the accounting update this week.|業者は今週中に会計ソフトを更新してほしいそうです。
W|This week? We close the books on Friday.|今週？ 金曜は帳簿の締めですよ。
M|They say it only takes an hour.|1時間で終わると言っています。
W|That's what they said last spring, and we lost two days.|去年の春もそう言って、2日つぶれました。
M|All right. I'll tell them the following Monday, and I'll ask for a technician to be on site.|分かりました。翌週の月曜にすると伝えて、技術者の立ち会いも頼みます。
900|What does the woman mean when she says, "That's what they said last spring"?|She doubts the vendor's time estimate.|She agrees that the update is urgent.|She has forgotten an earlier meeting.|She wants to repeat a successful process.|「去年の春もそう言った」とはどういう意味ですか。|業者の所要時間の見積もりを疑っている。|更新が急ぎだと同意している。|以前の会議を忘れた。|うまくいった手順を繰り返したい。|前回は「1時間」のはずが2日かかりました。
850|What department do the speakers most likely work in?|Accounting|Marketing|Shipping|Human resources|話し手はどの部署で働いていると考えられますか。|経理|マーケティング|発送|人事|会計ソフトの更新と "close the books" から推測できます。
800|What will the man request?|On-site technical support|A discount on the software|A shorter contract|Additional training materials|男性は何を依頼しますか。|現地での技術支援|ソフトの値引き|契約期間の短縮|追加の研修資料|"a technician to be on site" の言い換えです。
# part4|社内アナウンス：エレベーター工事
S|Before you head out, a quick word about next week. The east elevator will be out of service from Monday through Wednesday. I know what you're thinking: the west one is slow enough already. So the loading dock elevator, which is normally for deliveries only, will be open to staff during those three days. Please bring your ID badge, because the door to that area stays locked. And if you have a large shipment arriving, try to move it to Thursday.|帰る前に来週の件を少し。東側エレベーターは月曜から水曜まで使えません。皆さん思ったでしょう、西側はただでさえ遅いと。そこで、通常は配送専用の搬入口エレベーターを、この3日間は社員も使えます。その区画の扉は施錠されたままなので社員証を持参してください。大きな荷物が届く予定の方は、木曜に変更してください。
900|What does the speaker mean when she says, "the west one is slow enough already"?|She understands a concern listeners may have.|She wants the west elevator replaced first.|She is recommending that staff take the stairs.|She is reporting a new mechanical failure.|「西側はただでさえ遅い」とはどういう意味ですか。|聞き手が抱きそうな不安を理解している。|西側を先に交換してほしい。|階段を使うよう勧めている。|新しい故障を報告している。|不安を先回りして述べ、直後に代わりの手段を示しています。
800|What should listeners bring to use an alternative elevator?|An identification badge|A delivery receipt|A signed request form|A temporary key|代わりのエレベーターを使うには何が必要ですか。|社員証|配送の受領書|署名した申請書|仮の鍵|"Please bring your ID badge" とあります。
850|What are some listeners asked to do?|Reschedule large deliveries|Work from home for three days|Unlock a door each morning|Report slow elevators|一部の聞き手は何を頼まれていますか。|大きな配送の日程を変える|3日間在宅勤務する|毎朝扉の鍵を開ける|遅いエレベーターを報告する|"move it to Thursday" の言い換えです。
# part4|留守番電話：内装工事の見積もり
S|Hi, it's Dana from Northfield Interiors. I've finished the estimate for your reception area. The figure is higher than what we discussed, but before you react, look at page two. You mentioned that the current flooring is only three years old, so I've listed it separately. If you keep it, we're back within your budget. I'm at another site tomorrow, but I check messages at lunch. Let me know which way you'd like to go by Friday so I can reserve the painters.|ノースフィールド・インテリアのデイナです。受付エリアの見積もりができました。お話しした額より高いのですが、驚く前に2ページ目をご覧ください。今の床はまだ3年とのことでしたので、床は分けて記載しました。そのまま使えばご予算内に戻ります。明日は別の現場ですが、昼に伝言を確認します。塗装業者を押さえたいので、金曜までにどうするかお知らせください。
900|Why does the speaker say, "before you react, look at page two"?|To indicate that the cost can be reduced|To point out an error in an earlier estimate|To ask the listener to sign a document|To show that the schedule has changed|話し手はなぜ「2ページ目を見て」と言うのですか。|費用を下げられることを示すため|前の見積もりの誤りを指摘するため|書類への署名を頼むため|日程の変更を示すため|床を残せば予算内になります。
850|What can be inferred about the current flooring?|It may not need to be replaced.|It was installed by the speaker's company.|It was damaged by painters.|It is more expensive than the new option.|今の床について何が推測できますか。|交換しなくてもよいかもしれない。|話し手の会社が施工した。|塗装業者が傷つけた。|新しい案より高価である。|"If you keep it" から、残す選択ができます。
800|What does the speaker want to do by reserving painters?|Secure workers for the project|Lower the price of the flooring|Visit another site tomorrow|Extend the deadline past Friday|塗装業者を押さえるのは何のためですか。|工事の人手を確保するため|床の値段を下げるため|明日別の現場へ行くため|期限を金曜より延ばすため|金曜までの返事を求める理由です。
"""
VOCAB = [["venue：会場", "ship：発送する", "trade show：展示会"], ["auditor：監査担当者", "memo：回覧、社内連絡", "inbox：受信箱"], ["close the books：帳簿を締める", "vendor：業者", "on site：現地で"], ["out of service：使用停止中", "loading dock：搬入口", "shipment：荷物、積荷"], ["estimate：見積もり", "flooring：床材", "list separately：別に記載する"]]
data = json.loads(P.read_text(encoding="utf-8"))
have = {s["id"] for s in data}
added, pos = 0, 0
for n, block in enumerate(SETS.strip().split("\n# ") , 1):
    lines = block.lstrip("# ").split("\n")
    part, title = lines[0].split("|")
    script, ja, qs = [], [], []
    for line in lines[1:]:
        f = line.split("|")
        if f[0] in ("M", "W", "S"):
            script.append({"speaker": {"M": "Man", "W": "Woman", "S": "Speaker"}[f[0]], "line": f[1]})
            ja.append(f[2])
            continue
        lv, q, *ch = f[:6]
        qja, *cja = f[6:11]
        a = pos % 4; pos += 1
        for lst in (ch, cja):
            lst.insert(a, lst.pop(0))
        qs.append({"id": f"l34-h{n:02}-q{len(qs)+1}", "question": q, "choices": ch, "answer": a, "explanation": f[11],
                   "level": int(lv), "questionJa": qja, "choicesJa": cja, "explanationDetail": f[11]})
    sid = f"l34-h{n:02}"
    if sid not in have:
        data.append({"id": sid, "partType": part, "title": title, "script": script, "questions": qs, "scriptJa": ja, "vocab": VOCAB[n - 1]})
        added += 1
P.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
print("added", added, "total", len(data), sum(len(s["questions"]) for s in data))
