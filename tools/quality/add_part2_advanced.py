#!/usr/bin/env python3
"""目標950点向けの Part 2（間接的な応答）30問を追加する（l2336〜l2365）。冪等。"""
import json
from pathlib import Path
P = Path(__file__).resolve().parents[2] / "src/data/listeningPart2.json"
# 難易度|質問|正解|誤答1|誤答2|質問の訳|正解の訳|ポイント
ROWS = """
800|When will the renovation of the lobby be finished?|The contractor has stopped giving us dates.|The lobby is on the ground floor.|I finished my lunch early.|ロビーの改装はいつ終わりますか。|業者はもう日程を言わなくなりました。|時期は分からない、を事情で伝えています。
850|Who's going to lead the client tour on Friday?|Didn't you get Monica's e-mail?|The tour takes about an hour.|Lead pipes were replaced last year.|金曜の顧客見学は誰が案内しますか。|モニカのメールは届いていませんか。|「メールに書いてある」という意味の聞き返しです。
800|Should we book the caterer now or wait?|Their calendar fills up fast in December.|I read that book on the train.|The waiter was very polite.|仕出し業者は今予約しますか、待ちますか。|あそこは12月の予定がすぐ埋まります。|「今予約すべき」を理由で示しています。
900|Why hasn't the shipment cleared customs yet?|I've been out of the office all week.|Yes, our customers are very pleased.|The ship is larger than I expected.|積荷はなぜまだ通関していないのですか。|今週はずっと社外にいたので。|理由を知らない事情を述べ、答えられないことを伝えます。
850|Could you cover my shift on Saturday?|What time does it start?|The cover of the report is blue.|I shifted the desk yesterday.|土曜のシフトを代わってもらえますか。|何時からですか。|引き受けるか決める前に条件を確認しています。
800|The new scheduling software is pretty confusing, isn't it?|There's a training session at two.|No, I haven't scheduled the movers.|She's wearing a pretty scarf.|新しい予定管理ソフトは分かりにくいですね。|2時に研修がありますよ。|同意の代わりに解決策を示しています。
850|Has the maintenance crew fixed the air conditioner yet?|You might want to keep your fan for now.|The air fare has gone up.|I fixed myself a sandwich.|保守の人はもうエアコンを直しましたか。|扇風機はまだ片付けないほうがいいですよ。|扇風機が必要、つまりまだ直っていないという意味です。
900|Have you decided which vendor to go with?|We're still waiting on one more quote.|I'll go with you to the station.|The vending machine takes cards.|どの業者にするか決めましたか。|あと1社の見積もりを待っています。|まだ決めていないことを理由で伝えます。
850|How did the interview with the candidate go?|We're inviting her back next week.|About twenty minutes by bus.|The view from the room is great.|候補者の面接はどうでしたか。|来週もう一度来てもらいます。|次の選考に呼ぶことから、好評だと分かります。
800|Would you like the window seat or the aisle?|Whichever has more room for my laptop.|The window needs to be cleaned.|I'll see you in aisle four.|窓側と通路側のどちらがいいですか。|パソコンを広げられるほうをお願いします。|条件を伝えて、席の選択を相手に任せています。
850|Aren't you supposed to be at the budget meeting?|It was pushed back to four.|No, I don't suppose it's expensive.|We met at a conference in Osaka.|予算会議に出ているはずでは。|4時に延期されました。|今ここにいる理由を述べています。
900|Why don't we move the product launch to spring?|Marketing has already printed the materials.|Because the lunch was excellent.|The spring in this pen is broken.|商品の発売を春に移しませんか。|販促部がもう資料を刷ってしまいました。|提案に反対する理由を示しています。
800|Do you know how to reset the security alarm?|There are instructions taped inside the panel.|I set my alarm for six.|The security guard is very tall.|警報の解除のしかたを知っていますか。|パネルの内側に手順が貼ってあります。|自分で説明する代わりに情報の場所を示します。
850|Is the conference room free this afternoon?|The online calendar is more up to date than I am.|No, the conference wasn't free of charge.|I'm free of any allergies.|午後、会議室は空いていますか。|私より予定表のほうが正確ですよ。|「予定表を見て」という間接的な応答です。
900|I can't get the projector to connect to my laptop.|Room B's has been working fine all week.|The project is due on Monday.|Yes, I got it at a discount.|プロジェクターがパソコンにつながりません。|B室の機器は今週ずっと正常ですよ。|部屋を移るという解決策を暗に示しています。
800|How much will it cost to repair the copier?|It's still under warranty.|I made thirty copies.|A pair of technicians.|コピー機の修理はいくらかかりますか。|まだ保証期間内です。|費用はかからない、という意味です。
850|When are you leaving for the trade show?|My flight got canceled, actually.|I left it on your desk.|The show was very entertaining.|展示会にはいつ出発しますか。|実は飛行機が欠航になりました。|予定が崩れたことを伝えています。
900|Who approved this advertisement?|Is something wrong with it?|The proof is in the second drawer.|It was advertised online.|この広告は誰が承認したのですか。|何か問題がありましたか。|質問の意図を察して聞き返しています。
800|Can I get this jacket in a smaller size?|What you see on the rack is all we have.|The package is fairly small.|I'll size up the situation.|この上着の小さいサイズはありますか。|ラックに出ているものがすべてです。|出ていないサイズは無い、という意味です。
850|Which of these two designs do you prefer?|Has the client seen either one?|I referred him to the designer.|Two of them resigned.|2つのデザインのどちらがいいですか。|顧客はどちらかを見ましたか。|選ぶ前に必要な情報を確認しています。
900|You've submitted your travel receipts, haven't you?|Is today the thirtieth already?|I received a warm welcome.|The travel agency is downtown.|出張の領収書は出しましたよね。|今日はもう30日ですか。|締め切り日を忘れていて、まだ出していないことを示します。
800|What did the inspector say about the kitchen?|We passed with one minor note.|The kitchen is next to the lobby.|I expect her around ten.|検査官は厨房について何と言いましたか。|軽い指摘1件で合格しました。|検査結果そのものを答えています。
850|Shouldn't we order more name tags for the seminar?|Registration closed at forty, and we have fifty.|The order of speakers has changed.|I didn't catch his name.|セミナーの名札を追加注文すべきでは。|申し込みは40人で締め切り、名札は50枚あります。|数を示して「不要」と伝えています。
900|How are we going to meet the Friday deadline?|Two people from accounting offered to help.|We're meeting in the lobby.|The line was dead all morning.|金曜の締め切りにどう間に合わせますか。|経理の2人が手伝いを申し出てくれました。|人手を確保したことが方法の答えです。
800|Why is the parking lot so empty today?|Isn't it a company holiday at head office?|I parked behind the bank.|The bottle is completely empty.|今日は駐車場がなぜこんなに空いているのですか。|本社は会社の休日ではなかったですか。|推測を疑問の形で述べています。
850|Would you mind looking over my proposal?|I'm tied up until three.|The view overlooks the river.|He proposed a different date.|企画書に目を通してもらえますか。|3時まで手が離せません。|今は無理だが後なら可能、と伝えます。
900|Did Ms. Rivera accept the transfer to the Denver office?|Her nameplate is still on the door, for now.|The bank transfer takes two days.|Except for the Denver team.|リベラさんはデンバーへの異動を受けましたか。|今のところ、ドアの名札はそのままです。|"for now" で、いずれ異動するらしいことをほのめかしています。
800|Where should I put these sample products?|Ask whoever's setting up the display.|I'd like a simple design.|They were produced in Vietnam.|この商品見本はどこに置きますか。|展示の準備をしている人に聞いてください。|担当者を示す応答です。
850|Do you want me to print the handouts in color?|The charts won't make sense otherwise.|Please hand it to the woman in red.|The printer's name is on the label.|配布資料はカラーで印刷しますか。|そうしないとグラフが分かりません。|"otherwise" は「カラーでなければ」の意味です。
900|I thought the audit was scheduled for next month.|So did the rest of us.|The auditorium seats two hundred.|No, I haven't thought of a title.|監査は来月の予定だと思っていました。|みんなそう思っていました。|"So did ..." は「〜もそう思っていた」という同意です。
"""
data = json.loads(P.read_text(encoding="utf-8"))
have = {q["question"] for q in data}
added = 0
for n, row in enumerate(ROWS.strip().split("\n")):
    lv, q, c, w1, w2, qja, cja, point = row.split("|")
    if q in have:
        continue
    pos = n % 3
    ch = [w1, w2]; ch.insert(pos, c)
    ex = f"[質問] {q}\n全訳: {qja}\n\n[正解] ({'ABC'[pos]}) {c}\n全訳: {cja}\n\n[ポイント] {point}\nほかの2つは、質問の単語や似た音を使ったひっかけで、返事になっていません。"
    data.append({"id": f"l2{336 + n}", "question": q, "choices": ch, "answer": pos, "explanation": ex, "level": int(lv)})
    added += 1
P.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
print("added", added, "total", len(data))
