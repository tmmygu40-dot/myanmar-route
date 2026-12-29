#!/usr/bin/env python3
import json
from pathlib import Path

FB = "https://facebook.com/groups/829391174360310/permalink/2181434602491021/"
MMBUS = "https://www.mmbusticket.com/main/tripResultsFragment?sourceId=Yangon&destId=Hinthada&date=2026-12-30&numSeats=1&isForeigner=false&vehicleType=express"

src_mm = {
    "name": "MMBusTicket「Yangon→Hinthada」（2026-12-30発の予約掲載）",
    "url": MMBUS,
    "checked": "2026-12-29",
    "date": "2026-12-29",
}
src_fb_q = {
    "name": "Facebookグループの質問（2026-12-29、回答なし）（ハットリくん確認・FB投稿）",
    "url": FB,
    "checked": "2026-12-29",
    "date": "2026-12-29",
}
src_hattori = {
    "name": "ハットリくん確認・FB投稿（URL未受領。確認中）",
    "url": FB,
    "checked": "2026-12-29",
    "date": "2026-12-29",
}
src_shwe = {
    "name": "Shwe Mandalar Express 公式FAQ",
    "url": "https://shwemandalarexpress.com.mm/faqs",
    "checked": "2026-12-29",
    "date": "2026-12-29",
}
src_jj = {
    "name": "JJ Express 公式FAQ",
    "url": "https://www.jjexpress.net/faq",
    "checked": "2026-12-29",
    "date": "2026-12-29",
}
src_famous = {
    "name": "Famous Traveller 公式 利用規約",
    "url": "https://famoustravellerinternational.com/page/terms-conditions",
    "checked": "2026-12-29",
    "date": "2026-12-29",
}

hinthada_opt = {
    "title": "高速バス（MMBusTicketの掲載・Ayar Thitsar）",
    "steps": [{
        "from": "ヤンゴン",
        "to": "ヒンタダ",
        "mode": "バス",
        "fare": "30,000チャット",
        "time": "約10時間（16:00発は約15時間30分）",
        "depart": "ダゴン・エーヤー・ハイウェイ・バスステーション",
    }],
    "fare": "30,000チャット",
    "time": "約10時間（16:00発は約15時間30分）",
    "departure": "ダゴン・エーヤー・ハイウェイ・バスステーション（掲載の経路は Yangon-Dagonayar(Yangon)-Danubyu-Zalun-Hinthada）",
    "notes": [
        "2026-12-30発のMMBusTicket掲載は5便。会社は Ayar Thitsar。06:00、07:30、09:00、12:00発は約10時間、30,000チャット。16:00発は約15時間30分、30,000チャット。",
        "経路表示は Yangon-Dagonayar(Yangon)-Danubyu-Zalun-Hinthada。ダヌビュー、ザルンを通ります。",
        "便には国民登録証（NRC）と区の推薦状、警察の推薦状が必要、外国人不可、の表示があります。",
        "ハットリくん確認・FB投稿（URL未受領、確認中）：乗り場はダゴン・エーヤー（ラインタヤー側）。会社として Golden Mandalay Express と Miba Myittar の名前があります。MMBusTicketの掲載会社 Ayar Thitsar とは名前が違います。",
        "ハットリくん確認・FB投稿：乗客の投稿（2026-10-31）では、10:00発、料金は60,000〜65,000チャット、遅れが大きい、とあります。2026-12-30発のMMBusTicket掲載の30,000チャットとは違います。どちらも目安で、買う前に確認してください。",
        "料金・時間は目安です。確認日 2026-12-29。",
    ],
    "caution": "小さい町では、どのターミナル・ゲート・会社か分かりにくいことがあります。切符の会社名と乗り場を、乗る前に確かめてください。",
    "sources": [src_mm, src_hattori],
    "status": "目安",
    "checked": "2026-12-29",
    "verification_status": "不明",
    "agent_phones": [{
        "operator": "Miba Myittar の切符窓口（部屋 Ga Nge/25）",
        "type": "agent",
        "label": "販売所の番号（FB投稿・目安）",
        "phone": "09-448888629",
        "tel": "+959448888629",
        "source": src_hattori,
        "post_date": "2026-12-29",
        "checked": "2026-12-29",
        "note": "ハットリくん確認・FB投稿の販売所の番号です。バス会社の公式ページで確認した番号ではありません。URLは未受領で、確認中です。",
    }],
    "flag": "new",
}

data = {
    "meta": {
        "title": "ミャンマー路線 追加調査データ 第16弾A（バガン列車の注記以外の困りごととヒンタダ）",
        "checked": "2026-12-29",
        "note": "料金・時間は目安。運休の解除は別処理で、ヤンゴン→バガン直通列車だけ。",
        "preserve_direction": True,
    },
    "places": [],
    "stops": [],
    "routes": [{
        "from": "yangon",
        "to": "hinthada",
        "both": False,
        "flag": "new",
        "options": [hinthada_opt],
    }],
    "corrections_to_existing": [],
    "verification_log": [],
    "common_problems": [
        {
            "id": "small_town_terminal_round16",
            "title_ja": "小さい町では、どのターミナル・ゲート・会社か分かりにくい",
            "text_ja": "小さい町へ行くとき、どのバスターミナル、どのゲート、どの会社に乗ればよいか分からない、という困りごとがあります。2026-12-29、Facebookグループで「ヤンゴンからヒンタダへはどう行くか」という質問があり、回答は付いていませんでした。MMBusTicketの2026-12-30発、ヤンゴン→ヒンタダの掲載では、乗り場の経路にダゴン・エーヤー（Dagonayar）とあり、会社は Ayar Thitsar、料金は30,000チャットです（目安）。ハットリくん確認・FB投稿（確認中）でも、乗り場はダゴン・エーヤー（ラインタヤー側）とされています。切符に書いてある会社名と乗り場を、乗る前に確かめてください。",
            "source": src_fb_q,
            "date": "2026-12-29",
            "checked": "2026-12-29",
            "applies_to": "小さい町へのバス",
        },
        {
            "id": "ticket_refund_resale_round16",
            "title_ja": "切符の払い戻しや変更ができず、安く売り直す人がいる",
            "text_ja": "バスの切符は払い戻しや変更ができないことがあり、行けなくなった人が安く売り直す投稿があります。ハットリくん確認・FB投稿（2026-12-29、URL未受領、確認中）では、ヤンゴン→チャウッセー、タウンジー往復、ネピドー→ヤンゴン、マンダレー→ヤンゴンの4件です。公式ページでは、Shwe Mandalar は払い戻しも変更もできず、天候などでバス自体が運休したときだけ払い戻しです。JJ Express は払い戻しできず、日付と時刻の変更は元の出発の2日前まで、手数料20%です（ハットリくんの伝えでは10%でしたが、公式FAQは20%です）。Famous Traveller は、ミャンマーのカード（MPU）で払った場合は払い戻しも変更もできません。",
            "source": src_shwe,
            "date": "2026-12-29",
            "checked": "2026-12-29",
            "applies_to": "高速バスの切符",
        },
        {
            "id": "major_bus_no_refund_round16",
            "title_ja": "大手バス会社は基本的に払い戻し不可",
            "text_ja": "大手の予約サイトの公式ページでは、買った切符は基本的に払い戻しできません。Shwe Mandalar は払い戻しも変更も不可で、バス自体が運休したときだけ払い戻しです。JJ Express は払い戻し不可で、変更は2日前まで手数料20%です。Famous Traveller は、MPUなどミャンマー側の支払いは払い戻し・変更不可です。ドル払いの場合だけ、条件付きで払い戻しや変更ができると書いてあります。Elite、Mandalar Minn、Myat Mandalar Tun は、公式の払い戻し規則は見つかりませんでした。買う前に、行けなくなったときの扱いを確認してください。",
            "source": src_jj,
            "date": "2026-12-29",
            "checked": "2026-12-29",
            "applies_to": "高速バスの切符",
        },
    ],
    "option_updates": [],
    "route_phone_updates": [],
}
out = Path("/workspace/myanmar-route-research16/routes_round16a.json")
out.write_text(json.dumps(data, ensure_ascii=False, indent=1))
print("wrote", out)
