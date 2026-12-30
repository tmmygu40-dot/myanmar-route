import json
p="/workspace/myanmar-route/i18n.js"; s=open(p,encoding="utf-8").read()
rows = [
["外国人は乗れない便が多い。予約サイトで確認を","Many buses do not allow foreigners. Check the booking site","နိုင်ငံခြားသား မစီးရသော ခရီးစဉ်များ များပါသည်။ ကြိုတင်မှာယူသည့် ဝက်ဘ်ဆိုက်တွင် စစ်ဆေးပါ"],
["外国人は乗れないバス：Tun Ayar Express","Buses that do not allow foreigners: Tun Ayar Express","နိုင်ငံခြားသား မစီးရသော ဘတ်စ်ကား - Tun Ayar Express"],
["外国人は乗れないバス：Mahar Express / High Class","Buses that do not allow foreigners: Mahar Express / High Class","နိုင်ငံခြားသား မစီးရသော ဘတ်စ်ကား - Mahar Express / High Class"],
["外国人は乗れないバス：Golden Mandalay Express","Buses that do not allow foreigners: Golden Mandalay Express","နိုင်ငံခြားသား မစီးရသော ဘတ်စ်ကား - Golden Mandalay Express"],
["外国人は乗れないバス：Yoe Yoe Lay","Buses that do not allow foreigners: Yoe Yoe Lay","နိုင်ငံခြားသား မစီးရသော ဘတ်စ်ကား - Yoe Yoe Lay"],
["推薦状がないと高速バスの切符が買えないことがある","Sometimes you cannot buy an express bus ticket without a recommendation letter","ထောက်ခံစာ မရှိပါက အဝေးပြေးဘတ်စ်ကား လက်မှတ် ဝယ်၍ မရသည့်အခါ ရှိပါသည်"],
["アウンミンガラーでタクシーの客引き・ぼったくり","Taxi touts and overcharging at Aung Mingalar","အောင်မင်္ဂလာတွင် တက္ကစီ ဈေးခေါ်သူများနှင့် ဈေးပိုယူမှု"],
["アウンミンガラーは広くて迷いやすい","Aung Mingalar is large and easy to get lost in","အောင်မင်္ဂလာသည် ကျယ်ဝန်းပြီး လမ်းပျောက်လွယ်ပါသည်"],
["ティンジャン中の高速バスの値上げ","Express bus fare increases during Thingyan","သင်္ကြန်ကာလ အဝေးပြေးဘတ်စ်ကား ဈေးတက်မှု"],
["列車の切符が売り切れることがある","Train tickets can sell out","ရထားလက်မှတ် ကုန်သွားနိုင်ပါသည်"],
["マンダレー〜ミッチーナーの料金が上がっている","Fares between Mandalay and Myitkyina have gone up","မန္တလေး - မြစ်ကြီးနား ခရီးစရိတ် တက်နေပါသည်"],
["ヤンゴン市内バス（YBS）の値上げ","Yangon city bus (YBS) fare increase","ရန်ကုန် မြို့တွင်းဘတ်စ်ကား (YBS) ဈေးတက်မှု"],
["南へ向かう通過バスは途中の町で乗せないことがある","Buses passing south may not pick up passengers in towns along the way","တောင်ဘက်သို့ ဖြတ်သွားသော ဘတ်စ်ကားများသည် လမ်းခုလတ်မြို့များတွင် ခရီးသည် မတင်သည့်အခါ ရှိပါသည်"],
["ザガイン・マグウェ・マンダレーの一部の地区は危険レベルが高い","Some townships in Sagaing, Magway and Mandalay have a high danger level","စစ်ကိုင်း၊ မကွေး၊ မန္တလေးရှိ အချို့မြို့နယ်များသည် အန္တရာယ်အဆင့် မြင့်ပါသည်"],
["高速バスでは国民登録証（NRC）の持参を求められる","Express buses may ask you to bring your National Registration Card (NRC)","အဝေးပြေးဘတ်စ်ကားများတွင် နိုင်ငံသားစိစစ်ရေးကတ် (NRC) ယူဆောင်လာရန် တောင်းဆိုတတ်ပါသည်"],
["外国人は乗れない高速バスや、国民登録証が必要な高速バスがある","Some express buses do not allow foreigners or require a National Registration Card","နိုင်ငံခြားသား မစီးရသော သို့မဟုတ် နိုင်ငံသားစိစစ်ရေးကတ် လိုအပ်သော အဝေးပြေးဘတ်စ်ကားများ ရှိပါသည်"],
["小さい町では、どのターミナル・ゲート・会社か分かりにくい","In small towns it can be hard to know which terminal, gate or company to use","မြို့ငယ်များတွင် မည်သည့် ဘူတာရုံ၊ ဂိတ် သို့မဟုတ် ကုမ္ပဏီကို သုံးရမည်ကို သိရန် ခက်ခဲတတ်ပါသည်"],
["切符の払い戻しや変更ができず、安く売り直す人がいる","Tickets often cannot be refunded or changed, and some people resell them cheaply","လက်မှတ် ပြန်အမ်းခြင်း သို့မဟုတ် ပြောင်းလဲခြင်း မရနိုင်သဖြင့် ဈေးလျှော့၍ ပြန်ရောင်းသူများ ရှိပါသည်"],
["大手バス会社は基本的に払い戻し不可","Large bus companies generally do not give refunds","ဘတ်စ်ကားကုမ္ပဏီကြီးများသည် အခြေခံအားဖြင့် ငွေပြန်မအမ်းပါ"],
["ターミナル案内：アウンミンガラー（ヤンゴン）","Terminal guide: Aung Mingalar (Yangon)","ဘူတာရုံ လမ်းညွှန် - အောင်မင်္ဂလာ (ရန်ကုန်)"],
["ターミナル案内：ダゴン・エーヤー（ラインタヤー、ヤンゴン）","Terminal guide: Dagon Ayeyar (Hlaing Tharyar, Yangon)","ဘူတာရုံ လမ်းညွှန် - ဒဂုံဧရာ (လှိုင်သာယာ၊ ရန်ကုန်)"],
["ターミナル案内：チェーセーカン（チャンミャターズィ、マンダレー）","Terminal guide: Chan Mya Shwe Pyi (Chanmyathazi, Mandalay)","ဘူတာရုံ လမ်းညွှန် - ချမ်းမြသာစည် (မန္တလေး)"],
["ターミナル案内：エーダヤー（タウンジー）","Terminal guide: Ayeyar (Taunggyi)","ဘူတာရုံ လမ်းညွှန် - ဧရာ (တောင်ကြီး)"],
["ターミナル案内：2026年の情報が見つからない所","Terminal guide: places with no 2026 information found","ဘူတာရုံ လမ်းညွှန် - ၂၀၂၆ ခုနှစ် အချက်အလက် မတွေ့ရသော နေရာများ"],
["切符の詐欺に注意","Beware of ticket scams","လက်မှတ် လိမ်လည်မှုကို သတိပြုပါ"],
["会社名を使ったチケット詐欺","Ticket scams using a company name","ကုမ္ပဏီအမည်ကို သုံးသော လက်မှတ် လိမ်လည်မှု"],
["時刻を聞く前に支払いを求められることがある","Sometimes payment is requested before you can see the timetable","အချိန်ဇယား မကြည့်ရမီ ငွေပေးချေရန် တောင်းဆိုသည့်အခါ ရှိပါသည်"],
["バゴーではバスが市の中心に入らないことがある","In Bago, buses sometimes do not enter the town centre","ပဲခူးတွင် ဘတ်စ်ကားများသည် မြို့လယ်သို့ မဝင်သည့်အခါ ရှိပါသည်"],
["電話では大丈夫でも、窓口で外国人を断ることがある","Sometimes foreigners are told it is fine by phone but refused at the counter","ဖုန်းတွင် ရသည်ဟု ပြောသော်လည်း လက်မှတ်ရုံတွင် နိုင်ငံခြားသားကို ငြင်းသည့်အခါ ရှိပါသည်"],
["荷物の積み込みで何時間も遅れることがある","Loading luggage can delay the bus by several hours","ကုန်ပစ္စည်း တင်သည့်အတွက် နာရီပေါင်းများစွာ နောက်ကျနိုင်ပါသည်"],
["出発時刻が分からないことがある","Sometimes the departure time is not clear","ထွက်ခွာချိန်ကို မသိရသည့်အခါ ရှိပါသည်"],
["電話（目安・出典）","Phone (estimate, source)","ဖုန်း (ခန့်မှန်း၊ အရင်းအမြစ်)"],
["公式サイトの連絡先：","Official website contact: ","တရားဝင်ဝက်ဘ်ဆိုက် ဆက်သွယ်ရန် - "],
["ホットライン：","Hotline: ","ဟော့လိုင်း - "],
]
ins = ",\n".join("    "+json.dumps(r,ensure_ascii=False) for r in rows)
a = '    ["ミャンマー路線",'
assert s.count(a)==1
s = s.replace(a, ins+",\n"+a)
a = '    if ((m = s.match(/^根拠(\\d+)：(.*)$/)))'
assert s.count(a)==1, s.count(a)
s = s.replace(a, '''    if ((m = s.match(/^(.+)から、どこへ行きますか？$/))) return lead + m[1] + (L === "en" ? ": where do you want to go?" : " မှ မည်သည့်နေရာသို့ သွားမည်နည်း။") + tail;
    var pm = s.match(/^(関係する行き方：|公式サイトの連絡先：|乗り場：|ホットライン：)/);
    if (pm) { var pt = tr(pm[1], L); if (pt !== null) return lead + pt + s.slice(pm[1].length) + tail; }
''' + a)
open(p,"w",encoding="utf-8").write(s)
print("ok", len(rows))
