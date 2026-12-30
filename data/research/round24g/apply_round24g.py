"""ハットリくん調査G（2026-12-30）。運休・危険は解除しない。運行確認への格上げはしない。"""
import copy, json
from pathlib import Path

PATH = Path(__file__).resolve().parents[2] / "routes.json"
C = "2026-12-30"

def S(name, url=None, date=None):
    s = {"name": name, "url": url, "checked": C}
    if date:
        s["date"] = date
    return s

def main():
    d = json.loads(PATH.read_text())
    places = {p["id"]: p["ja"] for p in d["places"]}

    def find(a, b):
        hits = [r for r in d["routes"] if {r["from"], r["to"]} == {a, b}]
        if len(hits) > 1:
            exact = [r for r in hits if (r["from"], r["to"]) == (a, b)]
            if len(exact) == 1:
                hits = exact
        if len(hits) != 1:
            raise SystemExit(f"路線の特定に失敗: {a} {b} ({len(hits)})")
        return hits[0]

    def tip(r, text, s=None):
        tips = r.setdefault("tips", [])
        if any(x.get("text_ja") == text for x in tips):
            return
        t = {"text_ja": text, "checked": C}
        if s:
            t["source"] = copy.deepcopy(s)
            if s.get("date"):
                t["date"] = s["date"]
        tips.append(t)

    def note_option(r, pred, text, s=None):
        hit = False
        for o in r["options"]:
            if pred(o):
                notes = o.setdefault("notes", [])
                if text not in notes:
                    notes.append(text)
                if s:
                    for field in ("sources", "verification_evidence"):
                        arr = o.setdefault(field, [])
                        if not any(x.get("url") == s.get("url") and x.get("name") == s.get("name") for x in arr):
                            arr.append(copy.deepcopy(s))
                hit = True
        return hit

    def agent(o, operator, label, phone, source, post_date, note):
        arr = o.setdefault("agent_phones", [])
        if any(x.get("phone") == phone and x.get("operator") == operator for x in arr):
            return
        digits = "".join(ch for ch in phone if ch.isdigit())
        arr.append({
            "operator": operator, "type": "agent", "label": label, "phone": phone,
            "tel": "+95" + digits[1:] if digits.startswith("0") else digits,
            "source": copy.deepcopy(source), "post_date": post_date, "checked": C, "note": note,
        })

    def add_route(a, b, title, mode, notes, sources, tips=(), both=True, fare=None, time=None, dep=None):
        if any({r["from"], r["to"]} == {a, b} for r in d["routes"]):
            return find(a, b)
        fr, to = places[a], places[b]
        nn = list(notes) + ["料金・時間は目安です。行く前に現地で確認してください。確認日：2026-12-30。"]
        o = {"title": title, "steps": [{"from": fr, "to": to, "mode": mode, "fare": fare, "time": time, "depart": dep}],
             "fare": fare, "time": time, "departure": dep, "notes": nn, "caution": None,
             "sources": copy.deepcopy(list(sources)), "verification_evidence": copy.deepcopy(list(sources)),
             "status": "目安", "checked": C, "verification_status": "不明", "flag": "new",
             "ticket": {"where_to_buy": None, "how": None, "advance_needed": None, "notes": [], "source": []},
             "stops": [], "boarding_stops": []}
        r = {"from": a, "to": b, "both": both, "flag": "new", "tips": [], "options": [o]}
        for text, s in tips:
            tip(r, text, s)
        d["routes"].append(r)
        return r

    EB_NOTE = "予約サイトEasybookのページは、こちらからは開けませんでした（表示拒否）。ハットリくんの記録として載せています。"

    # ヤンゴン発。既存の行き方に、ハットリくんの記録を注記として足す。状態は変えない。
    items = [
      ("yangon","mandalay", lambda o: "高速バス" in o.get("title","") and o.get("verification_status")=="運行確認",
       "ハットリくん調べ（Easybook、2026-12-29発）：JJ 07:00、Mandalar Minn 08:30、Lumbini 18:00、Khaing 19:30。所要約9時間55分、40,000チャットから。"+EB_NOTE,
       S("Easybook ヤンゴン→マンダレー（2026-12-29発、ハットリくん調べ）","https://www.easybook.com/bus/booking/yangon-to-mandalay","2026-12-29")),
      ("yangon","naypyidaw", lambda o: "高速バス" in o.get("title","") and o.get("verification_status")=="運行確認",
       "ハットリくん調べ（Easybook、2026-12-31発）：JJ 11:00、Mandalar Minn 11:00／13:00／21:00。所要約6時間。"+EB_NOTE,
       S("Easybook ヤンゴン→ネピドー（2026-12-31発、ハットリくん調べ）","https://www.easybook.com/en-my/bus/booking/yangon-to-naypyidaw","2026-12-31")),
      ("yangon","bagan", lambda o: "高速バス" in o.get("title","") and o.get("verification_status")=="運行確認",
       "ハットリくん調べ（checkmybus、2026-12-25）：Shwe Mandalar 07:00 VIP、18:30 VIP 63,000〜68,000チャット、19:00 普通席 46,000〜51,000チャット、所要約10時間30分。こちらでページを開いたときは、この会社・時刻・料金の組み合わせは確認できませんでした。表示例はJJ 18:30、約10時間37分でした。",
       S("checkmybus ヤンゴン→ニャウンウー（2026-12-25、ハットリくん調べ）","https://www.checkmybus.com/yangon/nyaung-u","2026-12-25")),
      ("yangon","taunggyi", lambda o: "高速バス" in o.get("title","") and o.get("verification_status")=="運行確認",
       "ハットリくん調べ（Easybook、2026-12-31発）：7便、所要約13時間。外国人の扱いは便によって違います。JJは外国人料金の表示あり、Mandalar MinnはForm Cが必要、New Mandalar Tunは外国人は乗れない、とのことです。"+EB_NOTE,
       S("Easybook ヤンゴン→タウンジー（2026-12-31発、ハットリくん調べ）","https://www.easybook.com/en-ph/bus/booking/yangon-to-taunggyi","2026-12-31")),
      ("yangon","kalaw", lambda o: "高速バス" in o.get("title","") and o.get("verification_status")=="運行確認",
       "ハットリくん調べ（Easybook、2026-12-08／12-30）：50,000チャットから、所要約11時間。"+EB_NOTE,
       S("Easybook ヤンゴン→カロー（ハットリくん調べ）","https://www.easybook.com/bus/booking/yangon-to-kalawhighwaybusstation")),
      ("yangon","mawlamyine", lambda o: o.get("title","").startswith("高速バス（MMBusTicketとMandalar Minn"),
       "ハットリくん調べ（Facebook、2026-12-18）：New Way VIP 16:00、35,000チャット。公開プレビューでは New Way Express のヤンゴン→モーラミャイン VIP 35,000チャットの表示が見えました。",
       S("Facebook投稿 New Way（2026-12-18、ハットリくん調べ）","https://www.facebook.com/groups/767243777464994/permalink/2407288120127210/","2026-12-18")),
      ("yangon","kyaiktiyo", lambda o: o.get("title","").startswith("高速バス（ヤンゴン→チャイトー"),
       "ハットリくん調べ（myanmarbybus）：出発はおよそ07:00／09:00／11:00／13:00、4〜5時間、15,000〜25,000チャット。ページの更新日は2026年9月23日で、時間と料金は目安の推計と書かれています。こちらで見た表示はバス約1時間52分〜2時間25分、約8〜14ユーロで、ハットリくんの4〜5時間・15,000〜25,000チャットとは一致しませんでした。",
       S("myanmarbybus ヤンゴン→チャイティーヨー（ページ更新 2026年9月23日）","https://myanmarbybus.com/en/travel/yangon/kyaiktiyo/","2026-09-23")),
      ("yangon","magway", lambda o: "高速バス" in o.get("title","") and o.get("verification_status")=="運行確認",
       "ハットリくん調べ（Easybook、2026-11-22）：Shwe Mandalar VIP 07:30／19:00、所要9時間27分。"+EB_NOTE,
       S("Easybook ヤンゴン→マグウェ（2026-11-22、ハットリくん調べ）","https://www.easybook.com/bus/booking/yangon-to-magway","2026-11-22")),
      ("yangon","monywa", lambda o: "高速バス" in o.get("title","") and o.get("verification_status")=="運行確認",
       "ハットリくん調べ（Easybook、2026-12-02）：13:00／14:00、所要12時間17分、55,000チャットから。"+EB_NOTE,
       S("Easybook ヤンゴン→モンユワ（2026-12-02、ハットリくん調べ）","https://www.easybook.com/en-th/bus/booking/yangon-to-monywabusstation","2026-12-02")),
      ("yangon","pakokku", lambda o: "高速バス" in o.get("title","") and o.get("verification_status")=="運行確認",
       "ハットリくん調べ：Elite、2026-10-31、18:30、45,000チャット。URLはありません。",
       S("ハットリくん調べ（Elite、2026-10-31、URLなし）", None, "2026-10-31")),
      ("yangon","lashio", lambda o: "高速バス" in o.get("title",""),
       "ハットリくん調べ（Facebook、2026-12-07、12月9日発）：VIP 160,000〜180,000チャット、普通 100,000〜130,000チャット、出発はおよそ16:00〜17:05。公開ページからは本文を確認できませんでした。",
       S("Facebook投稿（2026-12-07、ハットリくん調べ）","https://www.facebook.com/permalink.php?story_fbid=pfbid0o184ULsy6d4UYXpTzVWkUqF4CHUWo6hyd2Wt1g5c5wNStM6AJJi4oSvihisMmju6l&id=100069076044445","2026-12-07")),
      ("yangon","dawei", lambda o: "高速バス" in o.get("title",""),
       "ハットリくん調べ（Easybook、2026-11-08）：Shwe Mandalar 11:00のみ、所要15時間23分、130,000チャットから。"+EB_NOTE+" 90日以内ですが、独立した2つ目の日付つき出典がないため、運行確認にはしていません。",
       S("Easybook ヤンゴン→ダウェイ（2026-11-08、ハットリくん調べ）","https://www.easybook.com/en-th/bus/booking/aungmingalarhighwayterminal-to-dhawae","2026-11-08")),
      ("yangon","myeik", lambda o: "高速バス" in o.get("title",""),
       "ハットリくん調べ（Facebook、2026-12-11）：Moe Kaung Kin 08:00、所要約20時間。公開ページからは本文を確認できませんでした。",
       S("Facebook投稿（2026-12-11、ハットリくん調べ）","https://www.facebook.com/permalink.php?story_fbid=pfbid02hXyeWkRnsnmfgnBr4pZxwG8uK7BEXZYgED4ZEzu53FvK3y25A2ZWH2Ng9EkNw2bel&id=100064878786998","2026-12-11")),
      ("yangon","meiktila", lambda o: "高速バス" in o.get("title",""),
       "ハットリくん調べ（Facebook、2026-10-17）：Mandalar Minn 19:30、普通席 40,000チャット。",
       S("Facebook投稿（2026-10-17、ハットリくん調べ）","https://www.facebook.com/groups/845355679736692/permalink/2178706359734944/","2026-10-17")),
      ("mandalay","bagan", lambda o: "バス" in o.get("title","") and o.get("verification_status")=="運行確認",
       "ハットリくん調べ（Easybook、2026-12-21）：3社、35,000チャットから、所要約5時間。OK Expressは外国人50,000チャット、地元の人35,000チャット、とのことです。"+EB_NOTE,
       S("Easybook マンダレー→バガン（2026-12-21、ハットリくん調べ）","https://www.easybook.com/bus/booking/mandalay-to-bagan","2026-12-21")),
      ("mandalay","taunggyi", lambda o: "高速バス" in o.get("title",""),
       "ハットリくん調べ（Easybook、JJ、2026-12-09）：17:00 VIP、40,000チャットから、所要約7時間37分。"+EB_NOTE,
       S("Easybook マンダレー→タウンジー（2026-12-09、ハットリくん調べ）","https://www.easybook.com/en-kh/bus/booking/mandalay-to-taunggyi","2026-12-09")),
    ]
    for a,b,pred,text,s in items:
        r = find(a,b)
        if not note_option(r, pred, text, s):
            tip(r, text, s)

    # マンダレー→ヤンゴンは、ヤンゴン→マンダレーと同じ路線に入っている。
    r = find("yangon","mandalay")
    tip(r, "ハットリくん調べ（checkmybus、2026-12-27、マンダレー→ヤンゴン）：JJ 08:00／09:00／19:30／20:00、Mandalar Minn 07:00／08:30、所要9時間54分。",
        S("checkmybus マンダレー→ヤンゴン（2026-12-27、ハットリくん調べ）","https://www.checkmybus.com/mandalay/yangon","2026-12-27"))

    # 新しい路線
    hs = S("Facebook投稿（2026-11-26、ハットリくん調べ）","https://www.facebook.com/groups/409797231998973/permalink/1182259884752700/","2026-11-26")
    r = add_route("yangon","hsipaw","バス（Shwe Kyaukme・直行、確認中）","バス",
        ["ハットリくん調べ（Facebook、2026-11-26）：Shwe Kyaukmeの直行便、120,000チャット。",
         "公開プレビューは、ヤンゴンからの料金を尋ねる質問で、Shwe Kyaukmeの120,000チャットはこちらでは確認できませんでした。",
         "出典は1つで、本文も確認できていないため、不明のままです。"],
        [hs], fare="120,000チャット（ハットリくん調べ・目安）")
    bus = next(o for o in r["options"] if o["title"].startswith("バス（Shwe Kyaukme"))
    agent(bus, "Shwe Kyaukme の切符販売所", "切符販売所", "09250816725", hs, "2026-11-26",
          "Facebook投稿に書かれた番号、とハットリくんが報告した番号です。公開プレビューでは番号を確認できていません。バス会社の公式ページで確認した番号ではありません。")

    np = S("Easybook マンダレー→ネピドー（2026-11-30、ハットリくん調べ）","https://www.easybook.com/en-ph/bus/booking/chanmyashwepyikywesekan-to-naypyidaw","2026-11-30")
    r = add_route("mandalay","naypyidaw","高速バス（予約サイトの掲載・確認中）","高速バス",
        ["ハットリくん調べ（Easybook、2026-11-30）：10:30／13:00／17:30／20:00、所要4時間36分、32,000チャットから。",
         EB_NOTE,
         "外国人の扱いは会社によって違います。Shwe Aoe Siは外国人は乗れない、Shwe Mandalarは外国人も同じ料金、という報告があります（Facebook、2026-11-20、ハットリくん調べ）。",
         "出典は予約サイト1つで、こちらではページを開けなかったため、不明のままです。"],
        [np], fare="32,000チャットから（目安）", time="約4時間36分（目安）")

    for dest in ("dawei","myeik"):
        add_route("mandalay", dest, "ヤンゴンで乗り換え（直行なし）","乗り換え",
            [f"ハットリくん調べ：マンダレーから{places[dest]}への直行便は見つからず、ヤンゴンで乗り換える、とのことです。",
             "乗り換えの時刻と合計料金は、今回は確認できていません。"],
            [S("ハットリくん調べ（2026-12-30、直行なし）", None, "2026-12-30")])

    bt = S("Facebookの動画投稿（2026-11-29、ハットリくん調べ）","https://www.facebook.com/groups/733098428260129/permalink/1657867555783207/","2026-11-29")
    r = find("taunggyi","bagan")
    tip(r, "ハットリくん調べ（Facebookの動画、2026-11-29）：JJ、タウンジー発7:30、38,800チャット。公開プレビューでは時刻と料金を確認できませんでした。出典が1つのため、状態は変えていません。", bt)

    kt = S("Facebook投稿（2026-10-25、ハットリくん調べ）","https://www.facebook.com/groups/373891235343864/permalink/1129978913068422/","2026-10-25")
    r = add_route("kalaw","taunggyi","地元のシャトル（確認中）","シャトル",
        ["ハットリくん調べ（Facebook、2026-10-25）：地元のシャトルが朝6時、7時、8時、9時、10時。",
         "公開プレビューはシャトルの時刻を尋ねる質問で、この時刻はこちらでは確認できませんでした。",
         "出典は1つで、本文も確認できていないため、不明のままです。"],
        [kt])
    sh = r["options"][0]
    agent(sh, "カロー〜タウンジーのシャトルの販売所", "販売所", "09266977771", kt, "2026-10-25",
          "Facebook投稿に書かれた番号、とハットリくんが報告した番号です。公開プレビューでは番号を確認できていません。公式ページで確認した番号ではありません。")

    mh = S("Facebook投稿（2026-11-22、ハットリくん調べ）","https://www.facebook.com/groups/2603353146585112/permalink/4527460554174352/","2026-11-22")
    r = find("mawlamyine","hpa_an")
    tip(r, "ハットリくん調べ（Facebook、2026-11-22）：Myat Yadanar Min、8,000チャット。公開プレビューは路線バスがあるかを尋ねる質問で、会社名と料金はこちらでは確認できませんでした。状態は変えていません。", mh)

    # ダウェイ〜ミェイク
    dw = S("Dawei Watch（2026年11月18日）","https://www.daweiwatch.com/18/11/2026/140845/","2026-11-18")
    reel = S("Facebookの動画（切符販売所AK、2026-10-11、ハットリくん調べ）","https://www.facebook.com/reel/2056783051638039/","2026-10-11")
    sky = S("Sky Max Travel のFacebook投稿（2026-11-18、ハットリくん調べ）","https://www.facebook.com/skymaxtravelagency/posts/pfbid02zr9iufXc1G2urvEfDs8KB9YLS8u1mJiQ5LDR632F4WV7WbP2s8g5nhu8LUgEr8G1l","2026-11-18")
    r = find("dawei","myeik")
    tip(r, "運休あり・要確認：Dawei Watch（2026年11月18日）は、ミェイク〜ダウェイの道路が11月13日に閉鎖され、11月16日に再開したと報じています。ダウェイ〜ミェイク〜コータウンの高速船は、11月9日以降止まっている、とあります。", dw)
    tip(r, "10月の投稿では、高速船は毎日運航、ミェイク→ダウェイは250,000チャット、とありました。その後11月9日以降に止まっている報道があるため、船は運休あり・要確認です。", reel)
    tip(r, "ハットリくん調べ（Sky Max Travel、2026-11-18）：飛行機は週3便、450,000チャット。公開プレビューでは、11月28日のミェイク〜ダウェイ便の追加と、ミェイク発12:05は見えましたが、週3便と450,000チャットは確認できませんでした。", sky)
    for o in r["options"]:
        if "船" in o.get("title",""):
            note_option(r, lambda x, o=o: x is o, "運休あり・要確認。2026年11月9日以降、高速船が止まっているという報道があります（Dawei Watch、2026年11月18日）。", dw)
            if not o.get("caution"):
                o["caution"] = "運休あり・要確認。2026年11月9日以降、高速船が止まっているという報道があります。"

    # 橋
    bridge = S("Shan Herald（2026年7月8日）","https://english.shannews.org/archives/29911","2026-07-08")
    btext = "注意：シーポー〜ラシオの橋は、2025年11月14日から車は通れず、歩いて渡るか小さな船で渡る、と報じられています（Shan Herald、2026年7月8日時点）。2026年12月の状態は、今回は確認できていません。"
    for a,b in (("hsipaw","lashio"),("mandalay","lashio"),("yangon","lashio"),("yangon","hsipaw")):
        if any({x["from"], x["to"]} == {a,b} for x in d["routes"]):
            tip(find(a,b), btext, bridge)

    # ラシオの推薦状。exploretheglobe では推薦状の記述を確認できなかった。
    tip(find("yangon","lashio"),
        "未確認：ハットリくんは、ラシオ行きの切符を買うのに国民登録証（NRC）の推薦状が必要、と報告しています。近い出典として挙げられた旅行案内（2026年12月26日）には、推薦状の記述は見当たりませんでした。許可や入れるかどうかは、行く前に確認してください。",
        S("exploretheglobe ラシオ旅行案内（2026年12月26日）","https://exploretheglobe.co.uk/2026/12/26/lashio-travel-guide/","2026-12-26"))

    # バガン便。出発地は公開プレビューでは読めなかった。
    mna = S("Myanmar National Airlines のFacebook投稿（2026-12-03、ハットリくん調べ）","https://www.facebook.com/MyanmarNationalAirlines/posts/pfbid027BKp5HVqcLsdE4d5hHaj6R8XZuj9FxykxiGDuHtsdNsntCup2v9ugkSA5QEdzQS4l","2026-12-03")
    mtext = "Myanmar National Airlines は、2026年12月5日からニャウンウー（バガン）への便を始める、と投稿しています（2026-12-03）。公開プレビューでは出発地が読めず、マンダレー発かどうかは確認できていません。飛行機の行き方は不明のままです。"
    tip(find("yangon","bagan"), mtext, mna)
    tip(find("mandalay","bagan"), mtext, mna)

    # ミェイクの販売所番号（名簿サイト）
    dirsrc = S("transport10 の名簿（Moe Kaung Kin、日付なし）","https://www.transport10.com/MM/Unknown/1111145918938909/Moe-Kaung-Kin")
    r = find("yangon","myeik")
    bus = next(o for o in r["options"] if "高速バス" in o.get("title",""))
    for label, phone in (("ダウェイ","09765649325"),("ミェイク","09765649329"),("ヤンゴン","09765649312"),("ヤンゴン","09765649313")):
        agent(bus, "Moe Kaung Kin（名簿サイト）", label, phone, dirsrc, "不明",
              "名簿サイトに載っていた番号です。バス会社の公式ページで確認した番号ではありません。目安です。")
    tip(r, "ハットリくん調べ（Facebook、2026-12-17）：マンダレー→ミェイクの投稿もあります。公開ページからは本文を確認できませんでした。",
        S("Facebook投稿 マンダレー→ミェイク（2026-12-17、ハットリくん調べ）","https://www.facebook.com/permalink.php?story_fbid=pfbid0QET3SJYcQ6cTyEczSBsS5QkbRZm9Hk2uBsNQ5dsSWbty25u3asvHL5gLSj2MrWGpl&id=100064878786998","2026-12-17"))

    # 弱い・不明
    weak = "ハットリくん調べ（2026-12-30）：この区間の新しい情報は弱い、または不明、とされています。行く前に現地で確認してください。"
    for a,b in (("yangon","pathein"),("yangon","pyay"),("yangon","taungoo"),("mandalay","hpa_an"),("mandalay","pakokku"),("mandalay","pathein"),("mandalay","pyay")):
        if any({x["from"], x["to"]} == {a,b} for x in d["routes"]):
            tip(find(a,b), weak)

    PATH.write_text(json.dumps(d, ensure_ascii=False, indent=1))
    print("round24g applied", len(d["places"]), len(d["routes"]), sum(len(r["options"]) for r in d["routes"]))

if __name__ == "__main__":
    main()
