/* 日本語 / English / မြန်မာ の切り替え。日本語が基本。行き先ごとの自由な説明文は訳さない。 */
(function () {
  "use strict";
  var KEY = "mr-lang";
  var lang = "ja";
  try { var saved = localStorage.getItem(KEY); if (saved === "en" || saved === "my") lang = saved; } catch (e) {}
  window.MRLang = lang;

  // [日本語, English, မြန်မာ]
  var T = [
    ["外国人は乗れない便が多い。予約サイトで確認を", "Many buses do not allow foreigners. Check the booking site", "နိုင်ငံခြားသား မစီးရသော ခရီးစဉ်များ များပါသည်။ ကြိုတင်မှာယူသည့် ဝက်ဘ်ဆိုက်တွင် စစ်ဆေးပါ"],
    ["外国人は乗れないバス：Tun Ayar Express", "Buses that do not allow foreigners: Tun Ayar Express", "နိုင်ငံခြားသား မစီးရသော ဘတ်စ်ကား - Tun Ayar Express"],
    ["外国人は乗れないバス：Mahar Express / High Class", "Buses that do not allow foreigners: Mahar Express / High Class", "နိုင်ငံခြားသား မစီးရသော ဘတ်စ်ကား - Mahar Express / High Class"],
    ["外国人は乗れないバス：Golden Mandalay Express", "Buses that do not allow foreigners: Golden Mandalay Express", "နိုင်ငံခြားသား မစီးရသော ဘတ်စ်ကား - Golden Mandalay Express"],
    ["外国人は乗れないバス：Yoe Yoe Lay", "Buses that do not allow foreigners: Yoe Yoe Lay", "နိုင်ငံခြားသား မစီးရသော ဘတ်စ်ကား - Yoe Yoe Lay"],
    ["推薦状がないと高速バスの切符が買えないことがある", "Sometimes you cannot buy an express bus ticket without a recommendation letter", "ထောက်ခံစာ မရှိပါက အဝေးပြေးဘတ်စ်ကား လက်မှတ် ဝယ်၍ မရသည့်အခါ ရှိပါသည်"],
    ["アウンミンガラーでタクシーの客引き・ぼったくり", "Taxi touts and overcharging at Aung Mingalar", "အောင်မင်္ဂလာတွင် တက္ကစီ ဈေးခေါ်သူများနှင့် ဈေးပိုယူမှု"],
    ["アウンミンガラーは広くて迷いやすい", "Aung Mingalar is large and easy to get lost in", "အောင်မင်္ဂလာသည် ကျယ်ဝန်းပြီး လမ်းပျောက်လွယ်ပါသည်"],
    ["ティンジャン中の高速バスの値上げ", "Express bus fare increases during Thingyan", "သင်္ကြန်ကာလ အဝေးပြေးဘတ်စ်ကား ဈေးတက်မှု"],
    ["列車の切符が売り切れることがある", "Train tickets can sell out", "ရထားလက်မှတ် ကုန်သွားနိုင်ပါသည်"],
    ["マンダレー〜ミッチーナーの料金が上がっている", "Fares between Mandalay and Myitkyina have gone up", "မန္တလေး - မြစ်ကြီးနား ခရီးစရိတ် တက်နေပါသည်"],
    ["ヤンゴン市内バス（YBS）の値上げ", "Yangon city bus (YBS) fare increase", "ရန်ကုန် မြို့တွင်းဘတ်စ်ကား (YBS) ဈေးတက်မှု"],
    ["南へ向かう通過バスは途中の町で乗せないことがある", "Buses passing south may not pick up passengers at some towns along the way", "တောင်ဘက်သို့ ဖြတ်သွားသော ဘတ်စ်ကားများသည် လမ်းခုလတ်မြို့များတွင် ခရီးသည် မတင်သည့်အခါ ရှိပါသည်"],
    ["ザガイン・マグウェ・マンダレーの一部の地区は危険レベルが高い", "Some townships in Sagaing, Magway and Mandalay have a high danger level", "စစ်ကိုင်း၊ မကွေး၊ မန္တလေးရှိ အချို့မြို့နယ်များသည် အန္တရာယ်အဆင့် မြင့်ပါသည်"],
    ["高速バスでは国民登録証（NRC）の持参を求められる", "Express buses may ask you to bring your National Registration Card (NRC)", "အဝေးပြေးဘတ်စ်ကားများတွင် နိုင်ငံသားစိစစ်ရေးကတ် (NRC) ယူဆောင်လာရန် တောင်းဆိုတတ်ပါသည်"],
    ["外国人は乗れない高速バスや、国民登録証が必要な高速バスがある", "Some express buses do not allow foreigners or require a National Registration Card", "နိုင်ငံခြားသား မစီးရသော သို့မဟုတ် နိုင်ငံသားစိစစ်ရေးကတ် လိုအပ်သော အဝေးပြေးဘတ်စ်ကားများ ရှိပါသည်"],
    ["小さい町では、どのターミナル・ゲート・会社か分かりにくい", "In small towns it can be hard to know which terminal, gate or company to use", "မြို့ငယ်များတွင် မည်သည့် ဘူတာရုံ၊ ဂိတ် သို့မဟုတ် ကုမ္ပဏီကို သုံးရမည်ကို သိရန် ခက်ခဲတတ်ပါသည်"],
    ["切符の払い戻しや変更ができず、安く売り直す人がいる", "Tickets often cannot be refunded or changed, and some people resell them cheaply", "လက်မှတ် ပြန်အမ်းခြင်း သို့မဟုတ် ပြောင်းလဲခြင်း မရနိုင်သဖြင့် ဈေးလျှော့၍ ပြန်ရောင်းသူများ ရှိပါသည်"],
    ["大手バス会社は基本的に払い戻し不可", "Large bus companies generally do not give refunds", "ဘတ်စ်ကားကုမ္ပဏီကြီးများသည် အခြေခံအားဖြင့် ငွေပြန်မအမ်းပါ"],
    ["ターミナル案内：アウンミンガラー（ヤンゴン）", "Terminal guide: Aung Mingalar (Yangon)", "ဘူတာရုံ လမ်းညွှန် - အောင်မင်္ဂလာ (ရန်ကုန်)"],
    ["ターミナル案内：ダゴン・エーヤー（ラインタヤー、ヤンゴン）", "Terminal guide: Dagon Ayeyar (Hlaing Tharyar, Yangon)", "ဘူတာရုံ လမ်းညွှန် - ဒဂုံဧရာ (လှိုင်သာယာ၊ ရန်ကုန်)"],
    ["ターミナル案内：チェーセーカン（チャンミャターズィ、マンダレー）", "Terminal guide: Chan Mya Shwe Pyi (Chanmyathazi, Mandalay)", "ဘူတာရုံ လမ်းညွှန် - ချမ်းမြသာစည် (မန္တလေး)"],
    ["ターミナル案内：エーダヤー（タウンジー）", "Terminal guide: Ayeyar (Taunggyi)", "ဘူတာရုံ လမ်းညွှန် - ဧရာ (တောင်ကြီး)"],
    ["ターミナル案内：2026年の情報が見つからない所", "Terminal guide: places with no 2026 information found", "ဘူတာရုံ လမ်းညွှန် - ၂၀၂၆ ခုနှစ် အချက်အလက် မတွေ့ရသော နေရာများ"],
    ["切符の詐欺に注意", "Beware of ticket scams", "လက်မှတ် လိမ်လည်မှုကို သတိပြုပါ"],
    ["会社名を使ったチケット詐欺", "Ticket scams using a company name", "ကုမ္ပဏီအမည်ကို သုံးသော လက်မှတ် လိမ်လည်မှု"],
    ["時刻を聞く前に支払いを求められることがある", "Sometimes payment is requested before you can see the timetable", "အချိန်ဇယား မကြည့်ရမီ ငွေပေးချေရန် တောင်းဆိုသည့်အခါ ရှိပါသည်"],
    ["バゴーではバスが市の中心に入らないことがある", "In Bago, buses sometimes do not enter the town centre", "ပဲခူးတွင် ဘတ်စ်ကားများသည် မြို့လယ်သို့ မဝင်သည့်အခါ ရှိပါသည်"],
    ["電話では大丈夫でも、窓口で外国人を断ることがある", "Sometimes foreigners are told it is fine by phone but refused at the counter", "ဖုန်းတွင် ရသည်ဟု ပြောသော်လည်း လက်မှတ်ရုံတွင် နိုင်ငံခြားသားကို ငြင်းသည့်အခါ ရှိပါသည်"],
    ["荷物の積み込みで何時間も遅れることがある", "Loading luggage can delay the bus by several hours", "ကုန်ပစ္စည်း တင်သည့်အတွက် နာရီပေါင်းများစွာ နောက်ကျနိုင်ပါသည်"],
    ["出発時刻が分からないことがある", "Sometimes the departure time is not clear", "ထွက်ခွာချိန်ကို မသိရသည့်အခါ ရှိပါသည်"],
    ["電話（目安・出典）", "Phone (estimate, source)", "ဖုန်း (ခန့်မှန်း၊ အရင်းအမြစ်)"],
    ["公式サイトの連絡先：", "Official website contact: ", "တရားဝင်ဝက်ဘ်ဆိုက် ဆက်သွယ်ရန် - "],
    ["ホットライン：", "Hotline: ", "ဟော့လိုင်း - "],
    ["ミャンマー路線", "Myanmar Routes", "မြန်မာလမ်းကြောင်း"],
    ["地図で行き先を押すと、行き方・料金・時間の目安が出ます", "Tap a destination on the map to see how to get there, fares and travel times (estimates)", "မြေပုံပေါ်ရှိ သွားလိုသည့်နေရာကို နှိပ်ပါက သွားပုံ၊ ခရီးစရိတ်နှင့် ကြာချိန် (ခန့်မှန်း) ကို ပြပါမည်"],
    ["出発地", "From", "ထွက်ခွာရာ"],
    ["地名で探す", "Search place", "နေရာရှာရန်"],
    ["地名で探す（例：グエサウン、Ngwe Saung）", "Search a place (e.g. Ngwe Saung)", "နေရာရှာရန် (ဥပမာ Ngwe Saung)"],
    ["ミャンマーの地図", "Map of Myanmar", "မြန်မာနိုင်ငံ မြေပုံ"],
    ["地図の点線は町と町をつないだおおよその線です。実際の道路ではありません。", "Dashed lines on the map roughly connect towns. They are not actual roads.", "မြေပုံပေါ်ရှိ အစက်ချဉ်းများသည် မြို့များကို ဆက်ထားသော ခန့်မှန်းမျဉ်းများသာ ဖြစ်ပြီး အမှန်တကယ်လမ်းများ မဟုတ်ပါ။"],
    ["行き方あり", "Route available", "သွားပုံ အချက်အလက်ရှိ"],
    ["乗り換えで行ける", "Reachable with transfers", "ယာဉ်ပြောင်းစီး၍ သွားနိုင်"],
    ["情報未確認", "Not confirmed", "အချက်အလက် မစစ်ဆေးရသေး"],
    ["不具合・まちがいを報告", "Report a problem or mistake", "ချို့ယွင်းချက် သို့မဟုတ် အမှားကို အကြောင်းကြားရန်"],
    ["この路線の間違いを報告", "Report a mistake on this route", "ဤလမ်းကြောင်း၏ အမှားကို အကြောင်းကြားရန်"],
    ["注意書き", "Notes", "သတိပြုရန်"],
    ["ご利用にあたって", "Before you use this app", "အသုံးမပြုမီ သိထားရန်"],
    ["外務省の最新の危険情報を見る", "See the latest travel warnings (Japan MOFA)", "ဂျပန်နိုင်ငံခြားရေးဝန်ကြီးဌာန၏ နောက်ဆုံး ခရီးသွားသတိပေးချက်ကို ကြည့်ရန်"],
    ["表示の見方", "What the labels mean", "ပြသချက်များ၏ အဓိပ္ပာယ်"],
    ["運行確認", "Service confirmed", "ပြေးဆွဲကြောင်း အတည်ပြုပြီး"],
    ["古い情報", "Old information", "အချက်အလက်ဟောင်း"],
    ["不明", "Unknown", "မသိရ"],
    ["運休", "Suspended", "ပြေးဆွဲမှု ရပ်ဆိုင်း"],
    ["危険地域", "Dangerous area", "အန္တရာယ်ရှိသော ဒေသ"],
    ["運休/危険", "Suspended / dangerous", "ရပ်ဆိုင်း / အန္တရာယ်"],
    ["⚠ 運休", "⚠ Suspended", "⚠ ပြေးဆွဲမှု ရပ်ဆိုင်း"],
    ["⚠ 危険地域", "⚠ Dangerous area", "⚠ အန္တရာယ်ရှိသော ဒေသ"],
    ["直近90日以内に、日付のある独立した資料が2つ以上あり、運行していることで一致", "Two or more separate dated sources from the last 90 days agree that it is running", "လွန်ခဲ့သော ရက် ၉၀ အတွင်း ရက်စွဲပါ သီးခြားအရင်းအမြစ် ၂ ခု သို့မဟုတ် ထို့ထက်ပို၍ ပြေးဆွဲနေကြောင်း ကိုက်ညီသည်"],
    ["古い資料しかない", "Only old sources are available", "အချက်အလက်ဟောင်းများသာ ရှိသည်"],
    ["資料が1つだけ、または今の運行を確かめられない", "Only one source, or current service cannot be confirmed", "အရင်းအမြစ် တစ်ခုသာ ရှိသည်၊ သို့မဟုတ် လက်ရှိ ပြေးဆွဲမှုကို မစစ်ဆေးနိုင်ပါ"],
    ["運休している、または運行していない", "Suspended or not running", "ရပ်ဆိုင်းထားသည် သို့မဟုတ် ပြေးဆွဲခြင်း မရှိ"],
    ["危険な地域", "A dangerous area", "အန္တရာယ်ရှိသော ဒေသ"],
    ["運行しているという資料があります（最新の運行は出発前に確認してください）。", "There are sources saying it is running (check the latest service before you leave).", "ပြေးဆွဲနေကြောင်း အရင်းအမြစ်များ ရှိပါသည် (မထွက်ခွာမီ နောက်ဆုံး ပြေးဆွဲမှုကို စစ်ဆေးပါ)။"],
    ["数年前の資料です。現在の料金・時刻とは異なる可能性があります。", "This is from sources several years old. Current fares and times may be different.", "လွန်ခဲ့သော နှစ်အနည်းငယ်က အချက်အလက် ဖြစ်ပါသည်။ လက်ရှိ ခရီးစရိတ်နှင့် အချိန်များနှင့် ကွာခြားနိုင်ပါသည်။"],
    ["確認できた資料が少ないため、今も同じように運行しているかは分かりません。料金・時間は目安です。行く前に現地で確認してください。", "Few sources could be confirmed, so it is not known whether it still runs the same way. Fares and times are estimates. Check locally before you go.", "စစ်ဆေးနိုင်သော အရင်းအမြစ် နည်းပါးသဖြင့် ယခုလည်း အရင်အတိုင်း ပြေးဆွဲခြင်း ရှိမရှိ မသိရပါ။ ခရီးစရိတ်နှင့် အချိန်များသည် ခန့်မှန်းချက်သာ ဖြစ်ပါသည်။ မသွားမီ ဒေသခံများထံ စစ်ဆေးပါ။"],
    ["古い情報です。今は変わっている可能性があります。", "Old information. It may have changed.", "အချက်အလက်ဟောင်း ဖြစ်ပါသည်။ ယခု ပြောင်းလဲနေနိုင်ပါသည်။"],
    ["今も運行しているかは確認できていません。", "It is not confirmed whether it is still running.", "ယခုလည်း ပြေးဆွဲခြင်း ရှိမရှိ မစစ်ဆေးရသေးပါ။"],
    ["IWT公式には運航しているフェリーとして載っています。出発前に確認してください。", "The official IWT site lists this ferry as operating. Check before you leave.", "IWT တရားဝင်စာမျက်နှာတွင် ပြေးဆွဲနေသော ကူးတို့အဖြစ် ဖော်ပြထားပါသည်။ မထွက်ခွာမီ စစ်ဆေးပါ။"],
    ["運休している、または運行していないとの情報があります。", "There is information that it is suspended or not running.", "ရပ်ဆိုင်းထားသည် သို့မဟုတ် ပြေးဆွဲခြင်း မရှိဟု အချက်အလက် ရှိပါသည်။"],
    ["危険な地域、または危険な地域を通るとの情報があります。", "There is information that this is a dangerous area, or that the route passes through one.", "အန္တရာယ်ရှိသော ဒေသ ဖြစ်သည်၊ သို့မဟုတ် အန္တရာယ်ရှိသော ဒေသကို ဖြတ်သန်းသည်ဟု အချက်အလက် ရှိပါသည်။"],
    ["運休している、または危険な地域を通るとの情報があります。", "There is information that it is suspended, or that the route passes through a dangerous area.", "ရပ်ဆိုင်းထားသည်၊ သို့မဟုတ် အန္တရာယ်ရှိသော ဒေသကို ဖြတ်သန်းသည်ဟု အချက်အလက် ရှိပါသည်။"],
    ["危険地域の情報があります", "There is information about a dangerous area", "အန္တရာယ်ရှိသော ဒေသအကြောင်း အချက်အလက် ရှိပါသည်"],
    ["運休している行き方があります", "Some routes are suspended", "ရပ်ဆိုင်းထားသော ခရီးလမ်းများ ရှိပါသည်"],
    ["運休・危険な行き方があります", "Some routes are suspended or dangerous", "ရပ်ဆိုင်းထားသော သို့မဟုတ် အန္တရာယ်ရှိသော ခရီးလမ်းများ ရှိပါသည်"],
    ["ほかの行き方を確認し、出発前に最新の運行状況を確認してください。", "Check other ways to go, and check the latest service before you leave.", "အခြားသွားပုံများကို ကြည့်ပြီး မထွက်ခွာမီ နောက်ဆုံး ပြေးဆွဲမှုအခြေအနေကို စစ်ဆေးပါ။"],
    ["出かける前に、最新の運行状況と安全情報を必ず確認してください。", "Before you go, be sure to check the latest service and safety information.", "မသွားမီ နောက်ဆုံး ပြေးဆွဲမှုအခြေအနေနှင့် လုံခြုံရေးအချက်အလက်ကို မဖြစ်မနေ စစ်ဆေးပါ။"],
    ["運休の理由", "Reason for suspension", "ရပ်ဆိုင်းရသည့် အကြောင်းရင်း"],
    ["危険地域の理由", "Reason for danger", "အန္တရာယ်ရှိရသည့် အကြောင်းရင်း"],
    ["運休/危険の理由", "Reason for suspension / danger", "ရပ်ဆိုင်း / အန္တရာယ် ဖြစ်ရသည့် အကြောင်းရင်း"],
    ["補足：", "Note: ", "ဖြည့်စွက်ချက် - "],
    ["訂正・補足：", "Correction / note: ", "ပြင်ဆင်ချက် / ဖြည့်စွက်ချက် - "],
    ["外国人の列車の切符：", "Train tickets for foreigners: ", "နိုင်ငံခြားသားများအတွက် ရထားလက်မှတ် - "],
    ["会社ごとの外国人の扱い", "Rules for foreigners, by company", "ကုမ္ပဏီအလိုက် နိုင်ငံခြားသားများအတွက် စည်းကမ်း"],
    ["外国人料金あり（金額は不明・要確認）", "Foreigner fare applies (amount unknown, please check)", "နိုင်ငံခြားသားဈေးနှုန်း ရှိသည် (ပမာဏ မသိရ၊ စစ်ဆေးရန် လိုအပ်)"],
    ["外国人はForm Cが必要（要確認）", "Foreigners need Form C (please check)", "နိုင်ငံခြားသားများသည် Form C လိုအပ်သည် (စစ်ဆေးရန် လိုအပ်)"],
    ["外国人不可（要確認）", "Foreigners not allowed (please check)", "နိုင်ငံခြားသားများ မစီးရ (စစ်ဆေးရန် လိုအပ်)"],
    ["外国人50,000／現地35,000チャット（目安・要確認）", "Foreigners 50,000 / locals 35,000 kyat (estimate, please check)", "နိုင်ငံခြားသား ၅၀,၀၀၀ / ဒေသခံ ၃၅,၀၀၀ ကျပ် (ခန့်မှန်း၊ စစ်ဆေးရန် လိုအပ်)"],
    ["外国人も同じ料金、という報告あり（金額は不明・要確認）", "Reported that foreigners pay the same fare (amount unknown, please check)", "နိုင်ငံခြားသားများလည်း ဈေးနှုန်းတူသည်ဟု သတင်းရှိသည် (ပမာဏ မသိရ၊ စစ်ဆေးရန် လိုအပ်)"],
    ["資料の日付", "source date", "အရင်းအမြစ် ရက်စွဲ"],
    ["調べた日", "checked on", "စစ်ဆေးသည့်နေ့"],
    ["元資料の日付不明", "Source date unknown", "မူရင်းအရင်းအမြစ် ရက်စွဲ မသိရ"],
    ["元資料の年：", "Source year: ", "မူရင်းအရင်းအမြစ် ခုနှစ် - "],
    ["（日付不明の資料も含む）", " (includes sources with unknown dates)", " (ရက်စွဲမသိသော အရင်းအမြစ်များလည်း ပါဝင်)"],
    ["確認の根拠（", "Sources checked (", "စစ်ဆေးထားသော အထောက်အထား ("],
    ["根拠", "Source ", "အထောက်အထား "],
    ["私たちが調べた日：", "Date we checked: ", "ကျွန်ုပ်တို့ စစ်ဆေးသည့်နေ့ - "],
    ["📅 私たちが調べた日：", "📅 Date we checked: ", "📅 ကျွန်ုပ်တို့ စစ်ဆေးသည့်နေ့ - "],
    ["。資料自体は数年前のことがあります（料金・時間は目安です）", ". The sources themselves may be several years old (fares and times are estimates)", "။ အရင်းအမြစ်ကိုယ်တိုင်မှာ လွန်ခဲ့သော နှစ်အနည်းငယ်က ဖြစ်နိုင်ပါသည် (ခရီးစရိတ်နှင့် အချိန်သည် ခန့်မှန်းချက်)"],
    ["「私たちが調べた日」は、このアプリのために調べた日です。資料自体が書かれた日とは違います。", "\"Date we checked\" is the day we looked it up for this app. It is not the day the source itself was written.", "\"ကျွန်ုပ်တို့ စစ်ဆေးသည့်နေ့\" ဆိုသည်မှာ ဤအက်ပ်အတွက် ရှာဖွေစစ်ဆေးခဲ့သည့်နေ့ ဖြစ်ပါသည်။ အရင်းအမြစ်ကိုယ်တိုင် ရေးသားခဲ့သည့်နေ့နှင့် မတူပါ။"],
    ["同じ記事の転載は1つと数えます。資料が1つだけの場合は「不明」です。運休か危険地域か区別できない情報は「運休/危険」と表示します。危険な地域で運休もしている場合は、両方を表示します。", "Copies of the same article count as one. If there is only one source, the label is \"Unknown\". Information that does not show whether it is suspended or a dangerous area is shown as \"Suspended / dangerous\". If an area is dangerous and service is also suspended, both are shown.", "တူညီသော သတင်း၏ ကူးယူဖော်ပြချက်များကို တစ်ခုတည်းအဖြစ် ရေတွက်ပါသည်။ အရင်းအမြစ် တစ်ခုသာရှိပါက \"မသိရ\" ဟု ပြပါသည်။ ရပ်ဆိုင်းခြင်း သို့မဟုတ် အန္တရာယ်ရှိသော ဒေသ ဖြစ်ခြင်းကို ခွဲခြားမရသော အချက်အလက်ကို \"ရပ်ဆိုင်း / အန္တရာယ်\" ဟု ပြပါသည်။ အန္တရာယ်ရှိသော ဒေသဖြစ်ပြီး ရပ်ဆိုင်းလည်း ထားပါက နှစ်ခုလုံး ပြပါသည်။"],
    ["目安", "estimate", "ခန့်မှန်း"],
    ["（目安）", " (estimate)", " (ခန့်မှန်း)"],
    ["料金", "Fare", "ခရီးစရိတ်"],
    ["所要時間", "Travel time", "ကြာချိန်"],
    ["乗り場", "Boarding place", "စီးရမည့်နေရာ"],
    ["料金：", "Fare: ", "ခရီးစရိတ် - "],
    ["時間：", "Time: ", "အချိန် - "],
    ["乗り場：", "Boarding place: ", "စီးရမည့်နေရာ - "],
    ["行き方の一覧（くわしくは下にあります）", "List of ways to go (details below)", "သွားပုံ စာရင်း (အသေးစိတ်ကို အောက်တွင် ကြည့်ပါ)"],
    ["行き方", "Way to go", "သွားပုံ"],
    ["料金（目安）", "Fare (estimate)", "ခရီးစရိတ် (ခန့်မှန်း)"],
    ["時間（目安）", "Time (estimate)", "အချိန် (ခန့်မှန်း)"],
    ["道のり（順番に）", "Route (in order)", "လမ်းကြောင်း (အစဉ်လိုက်)"],
    ["乗り場の地図", "Map of boarding places", "စီးရမည့်နေရာ မြေပုံ"],
    ["地図の位置は情報未確認", "Map position not confirmed", "မြေပုံပေါ် တည်နေရာ မစစ်ဆေးရသေး"],
    ["位置はおおよそ", "Approximate position", "ခန့်မှန်း တည်နေရာ"],
    ["Googleマップで見る", "Open in Google Maps", "Google Maps တွင် ကြည့်ရန်"],
    ["Googleマップで道順を見る", "Directions in Google Maps", "Google Maps တွင် လမ်းညွှန် ကြည့်ရန်"],
    ["チケットの買い方", "How to buy tickets", "လက်မှတ်ဝယ်ပုံ"],
    ["買う場所", "Where to buy", "ဝယ်ရမည့်နေရာ"],
    ["買い方", "How to buy", "ဝယ်ပုံ"],
    ["事前購入", "Buying in advance", "ကြိုတင်ဝယ်ယူခြင်း"],
    ["出典：", "Source: ", "အရင်းအမြစ် - "],
    ["ほかの行き方", "Other ways to go", "အခြားသွားပုံများ"],
    ["このアプリには、ほかの行き方のデータがまだありません。実際に別の行き方がないという意味ではありません。", "This app does not have data for other ways to go yet. That does not mean there are no other ways.", "ဤအက်ပ်တွင် အခြားသွားပုံများ၏ အချက်အလက် မရှိသေးပါ။ အခြားသွားပုံ မရှိဟု မဆိုလိုပါ။"],
    ["データに載っている別の行き方です。安全や運行を保証するものではありません。出発前に最新情報を確認してください。", "These are other ways listed in the data. Safety and service are not guaranteed. Check the latest information before you leave.", "အချက်အလက်ထဲတွင် ပါရှိသော အခြားသွားပုံများ ဖြစ်ပါသည်။ လုံခြုံမှုနှင့် ပြေးဆွဲမှုကို အာမခံခြင်း မဟုတ်ပါ။ မထွက်ခွာမီ နောက်ဆုံးအချက်အလက်ကို စစ်ဆေးပါ။"],
    ["同じ出発地からのほかの行き方", "Other ways from the same starting point", "တူညီသော ထွက်ခွာရာမှ အခြားသွားပုံများ"],
    ["行き先についての注意：", "Note about the destination: ", "သွားမည့်နေရာအကြောင်း သတိပြုရန် - "],
    ["※ 乗り換えの待ち時間は含みません。区間ごとの目安です。", "* Waiting time for transfers is not included. Estimates are for each section.", "* ယာဉ်ပြောင်းစီးရန် စောင့်ချိန် မပါဝင်ပါ။ အပိုင်းတစ်ခုချင်းစီ၏ ခန့်မှန်းချက် ဖြစ်ပါသည်။"],
    ["※ 反対向きの情報をもとに表示しています。乗り場は反対向きと違う場合があります。", "* Shown from information for the opposite direction. Boarding places may differ from the opposite direction.", "* ဆန့်ကျင်ဘက် ဦးတည်ရာ၏ အချက်အလက်ကို အခြေခံ၍ ပြထားပါသည်။ စီးရမည့်နေရာသည် ဆန့်ကျင်ဘက်နှင့် ကွာခြားနိုင်ပါသည်။"],
    ["反対向きの情報をもとに表示しています。", "Shown from information for the opposite direction.", "ဆန့်ကျင်ဘက် ဦးတည်ရာ၏ အချက်အလက်ကို အခြေခံ၍ ပြထားပါသည်။"],
    ["この行き方をコピー", "Copy this route", "ဤသွားပုံကို ကူးယူရန်"],
    ["運転手に見せる", "Show to driver", "ယာဉ်မောင်းကို ပြရန်"],
    ["運転手に見せる（行き先）", "Show to driver (destination)", "ယာဉ်မောင်းကို ပြရန် (သွားမည့်နေရာ)"],
    ["運転手に見せるカード", "Card to show the driver", "ယာဉ်မောင်းကို ပြရန် ကတ်"],
    ["行き先", "Destination", "သွားမည့်နေရာ"],
    ["行き先（ミャンマー文字の情報なし）", "Destination (no Burmese spelling available)", "သွားမည့်နေရာ (မြန်မာစာဖြင့် အချက်အလက် မရှိ)"],
    ["この乗り場のミャンマー文字は情報未確認です。", "The Burmese spelling of this boarding place is not confirmed.", "ဤစီးရမည့်နေရာ၏ မြန်မာစာလုံးပေါင်းကို မစစ်ဆေးရသေးပါ။"],
    ["よくある困りごと・ヒント（", "Common problems and tips (", "အဖြစ်များသော ပြဿနာများနှင့် အကြံပြုချက်များ ("],
    ["よくある困りごと（全体・", "Common problems (all, ", "အဖြစ်များသော ပြဿနာများ (အားလုံး၊ "],
    ["切符の詐欺・ターミナル案内あり", "Includes ticket scams and terminal guides", "လက်မှတ်လိမ်လည်မှုနှင့် ဘူတာရုံလမ်းညွှန် ပါဝင်သည်"],
    ["関係する行き方：", "Related routes: ", "သက်ဆိုင်သော ခရီးလမ်း - "],
    ["よく行く行き先", "Popular destinations", "အသွားများသော နေရာများ"],
    ["地図の丸い印を押すか、上の検索で地名を入れてください。", "Tap a round marker on the map, or type a place name in the search box above.", "မြေပုံပေါ်ရှိ အဝိုင်းအမှတ်ကို နှိပ်ပါ၊ သို့မဟုတ် အပေါ်ရှိ ရှာဖွေကွက်တွင် နေရာအမည် ရိုက်ထည့်ပါ။"],
    ["から、どこへ行きますか？", ": where do you want to go?", " မှ မည်သည့်နေရာသို့ သွားမည်နည်း။"],
    ["から", "to", "မှ"],
    ["への行き方", "", "သို့ သွားပုံ"],
    ["ここは出発地です。行き先を地図で押してください。", "This is your starting point. Tap a destination on the map.", "ဤနေရာသည် ထွက်ခွာရာ ဖြစ်ပါသည်။ သွားလိုသည့်နေရာကို မြေပုံပေါ်တွင် နှိပ်ပါ။"],
    ["わかっている情報が見つかりしだい追加します。", "We will add information when we find reliable details.", "သိရှိရသော အချက်အလက် တွေ့ရှိပါက ထည့်သွင်းပါမည်။"],
    ["乗り換え：", "Transfer: ", "ယာဉ်ပြောင်းစီးရန် - "],
    ["一覧にもどる", "Back to list", "စာရင်းသို့ ပြန်ရန်"],
    ["（出発地）", " (starting point)", " (ထွက်ခွာရာ)"],
    ["📍 今いる場所から近い乗り場", "📍 Boarding places near me", "📍 ကျွန်ုပ်အနီးရှိ စီးရမည့်နေရာများ"],
    ["現在地を調べています…", "Finding your location…", "လက်ရှိတည်နေရာကို ရှာနေပါသည်…"],
    ["閉じる", "Close", "ပိတ်ရန်"],
    ["利用者から報告されたまちがいは、優先して調べます。", "Mistakes reported by users are checked first.", "အသုံးပြုသူများ အကြောင်းကြားသော အမှားများကို ဦးစားပေး စစ်ဆေးပါမည်။"],
    ["アプリの不具合や、料金・行き方のまちがいがあれば教えてください。登録やログインは不要です。", "Please tell us about app problems or mistakes in fares or routes. No sign-up or login is needed.", "အက်ပ် ချို့ယွင်းချက် သို့မဟုတ် ခရီးစရိတ်၊ သွားပုံ အမှားများ ရှိပါက အကြောင်းကြားပါ။ မှတ်ပုံတင်ခြင်း သို့မဟုတ် လော့ဂ်အင် ဝင်ရန် မလိုပါ။"],
    ["GitHubで報告する（GitHubのアカウントが必要）", "Report on GitHub (GitHub account needed)", "GitHub တွင် အကြောင်းကြားရန် (GitHub အကောင့် လိုအပ်)"],
    ["地図：© OpenStreetMap contributors　／　私たちが調べた日：", "Map: © OpenStreetMap contributors / Date we checked: ", "မြေပုံ - © OpenStreetMap contributors / ကျွန်ုပ်တို့ စစ်ဆေးသည့်နေ့ - "],
    ["登録やログインはいりません。内容を書いて「メールを作る」を押し、メールの画面で送ってください。", "No sign-up or login is needed. Write your message, tap \"Create email\", and send it from your email screen.", "မှတ်ပုံတင်ခြင်း သို့မဟုတ် လော့ဂ်အင် ဝင်ရန် မလိုပါ။ အကြောင်းအရာကို ရေးပြီး \"အီးမေးလ် ပြုလုပ်ရန်\" ကို နှိပ်ကာ အီးမေးလ်စာမျက်နှာမှ ပို့ပါ။"],
    ["種類", "Type", "အမျိုးအစား"],
    ["情報がまちがっている", "Information is wrong", "အချက်အလက် မှားနေသည်"],
    ["アプリがうまく動かない", "The app does not work well", "အက်ပ် ကောင်းစွာ အလုပ်မလုပ်ပါ"],
    ["ご意見・新しい情報", "Opinion or new information", "အကြံပြုချက် သို့မဟုတ် အချက်အလက်အသစ်"],
    ["内容", "Message", "အကြောင်းအရာ"],
    ["例：料金が変わっていた、画面が開かない など", "e.g. The fare has changed, the screen does not open", "ဥပမာ - ခရီးစရိတ် ပြောင်းသွားသည်၊ မျက်နှာပြင် မပွင့်ပါ"],
    ["一緒に送る情報を見る", "See the information sent with this report", "အတူပို့မည့် အချက်အလက်ကို ကြည့်ရန်"],
    ["見ていたページ、場所、経路、端末の情報が自動で入ります。現在地の位置情報は入りません。", "The page, place, route and device information are added automatically. Your current location is not included.", "ကြည့်နေသော စာမျက်နှာ၊ နေရာ၊ လမ်းကြောင်းနှင့် စက်အချက်အလက်ကို အလိုအလျောက် ထည့်ပါသည်။ လက်ရှိတည်နေရာ မပါဝင်ပါ။"],
    ["メールを作る", "Create email", "အီးမေးလ် ပြုလုပ်ရန်"],
    ["内容をコピー", "Copy message", "အကြောင်းအရာ ကူးယူရန်"],
    ["メールが開かないときは、内容をコピーして", "If email does not open, copy the message and send it to", "အီးမေးလ် မပွင့်ပါက အကြောင်းအရာကို ကူးယူ၍"],
    ["へ送ってください。", ".", " သို့ ပို့ပါ။"],
    ["別の方法：GitHubで報告する（GitHubのアカウントが必要・内容は誰でも見られます）", "Another way: report on GitHub (GitHub account needed; anyone can see the content)", "အခြားနည်း - GitHub တွင် အကြောင်းကြားရန် (GitHub အကောင့် လိုအပ်၊ အကြောင်းအရာကို မည်သူမဆို မြင်နိုင်)"],
    ["コピーしました。", "Copied.", "ကူးယူပြီးပါပြီ။"],
    ["コピーできませんでした。表示されている宛先へメールしてください。", "Could not copy. Please email the address shown.", "ကူးယူ၍ မရပါ။ ပြထားသော လိပ်စာသို့ အီးမေးလ် ပို့ပါ။"],
    ["再読み込み", "Reload", "ပြန်ဖွင့်ရန်"],
    ["画面で問題が起きました。", "Something went wrong on this screen.", "မျက်နှာပြင်တွင် ပြဿနာ ဖြစ်ပွားခဲ့ပါသည်။"],
    ["データを読み込めませんでした。通信を確かめて、ページを開き直してください。", "Could not load the data. Check your connection and open the page again.", "အချက်အလက်ကို ဖွင့်၍ မရပါ။ အင်တာနက်ချိတ်ဆက်မှုကို စစ်ဆေးပြီး စာမျက်နှာကို ပြန်ဖွင့်ပါ။"],
    ["見つかりませんでした。", "Not found.", "မတွေ့ပါ။"],
    ["ひらがな・カタカナ・英語でも探せます（例：ぐえさうん、Ngwe Saung）。下の一覧から選ぶこともできます。", "You can also search in Japanese kana or English (e.g. Ngwe Saung). You can also choose from the list below.", "ဂျပန်စာ သို့မဟုတ် အင်္ဂလိပ်စာဖြင့်လည်း ရှာနိုင်ပါသည် (ဥပမာ Ngwe Saung)။ အောက်ရှိ စာရင်းမှလည်း ရွေးနိုင်ပါသည်။"],
    ["町（都市）", "City", "မြို့ (မြို့ကြီး)"],
    ["町", "Town", "မြို့"],
    ["村", "Village", "ရွာ"],
    ["ビーチ", "Beach", "ကမ်းခြေ"],
    ["観光地", "Sight", "လည်ပတ်စရာနေရာ"],
    ["料金・所要時間はすべて「目安」です。出典の多くは数年前の情報で、今は変わっている可能性があります。出発前に現地のバス会社・駅・ホテルで必ず確認してください。", "All fares and travel times are estimates. Many sources are several years old and may have changed. Before you leave, be sure to check with the local bus company, station or hotel.", "ခရီးစရိတ်နှင့် ကြာချိန်အားလုံးသည် \"ခန့်မှန်းချက်\" ဖြစ်ပါသည်။ အရင်းအမြစ်အများစုသည် လွန်ခဲ့သော နှစ်အနည်းငယ်က အချက်အလက်ဖြစ်ပြီး ယခု ပြောင်းလဲနေနိုင်ပါသည်။ မထွက်ခွာမီ ဒေသခံ ဘတ်စ်ကားကုမ္ပဏီ၊ ဘူတာ သို့မဟုတ် ဟိုတယ်တွင် မဖြစ်မနေ စစ်ဆေးပါ။"],
    ["この場所への行き方・料金・時間は、まだ信頼できる出典で確かめられていません。", "The route, fare and time to this place have not yet been confirmed with a reliable source.", "ဤနေရာသို့ သွားပုံ၊ ခရီးစရိတ်နှင့် အချိန်ကို ယုံကြည်ရသော အရင်းအမြစ်ဖြင့် မစစ်ဆေးရသေးပါ။"],
    ["（旅客航路は運休）", " (passenger boat service suspended)", " (ခရီးသည် ကူးတို့ ပြေးဆွဲမှု ရပ်ဆိုင်း)"],
    ["プライバシーポリシー", "Privacy Policy", "ကိုယ်ရေးအချက်အလက် မူဝါဒ"],
    ["翻訳は確認中です。行き先ごとの詳しい説明は日本語のままです。", "The translation is being checked. Detailed notes for each route are still in Japanese.", "ဘာသာပြန်ကို စစ်ဆေးနေဆဲ ဖြစ်ပါသည်။ လမ်းကြောင်းတစ်ခုချင်းစီ၏ အသေးစိတ် ရှင်းလင်းချက်များသည် ဂျပန်ဘာသာအတိုင်း ဖြစ်ပါသည်။"]
  ];
  var EN = {}, MY = {};
  T.forEach(function (r) { EN[r[0]] = r[1]; MY[r[0]] = r[2]; });
  window.MR_I18N = T;

  var PATTERNS = [
    [/^(\d{4})年$/, function (m, L) { return L === "en" ? m[1] : m[1]; }],
    [/^区間(\d+)：/, function (m, L) { return (L === "en" ? "Section " : "အပိုင်း ") + m[1] + (L === "en" ? ": " : " - "); }],
    [/^行き方が載っている行き先（(\d+)か所）$/, function (m, L) { return L === "en" ? "Destinations with routes (" + m[1] + ")" : "သွားပုံ ဖော်ပြထားသော နေရာများ (" + m[1] + ")"; }],
    [/^出発地（(.+)）：位置はおおよそです。$/, function (m, L) { return L === "en" ? "Starting point (" + m[1] + "): position is approximate." : "ထွက်ခွာရာ (" + m[1] + ") - တည်နေရာသည် ခန့်မှန်းချက် ဖြစ်ပါသည်။"; }],
    [/^⚠ /, null]
  ];

  function tr(s, L) {
    var D = L === "en" ? EN : MY;
    if (Object.prototype.hasOwnProperty.call(D, s)) return D[s];
    return null;
  }
  function translateText(raw, L) {
    var lead = raw.match(/^\s*/)[0], tail = raw.match(/\s*$/)[0];
    var s = raw.trim();
    if (!s) return null;
    var emo = "";
    var em = s.match(/^🗣\s*/);
    if (em) { emo = em[0]; s = s.slice(em[0].length); }
    var pre = "";
    if (s.charAt(0) === "：" && tr(s.slice(1), L) !== null) { pre = L === "en" ? ": " : " - "; s = s.slice(1); }
    var r = tr(s, L);
    if (r !== null) return lead + emo + pre + r + tail;
    // 「⚠ 」付き
    if (s.indexOf("⚠ ") === 0) { r = tr(s.slice(2), L); if (r !== null) return lead + "⚠ " + r + tail; }
    var m;
    if ((m = s.match(/^区間(\d+)：(.*)$/))) return lead + (L === "en" ? "Section " : "အပိုင်း ") + m[1] + (L === "en" ? ": " : " - ") + m[2] + tail;
    if ((m = s.match(/^行き方が載っている行き先（(\d+)か所）$/))) return lead + (L === "en" ? "Destinations with routes (" + m[1] + ")" : "သွားပုံ ဖော်ပြထားသော နေရာများ (" + m[1] + ")") + tail;
    if ((m = s.match(/^出発地（(.+)）：位置はおおよそです。$/))) return lead + (L === "en" ? "Starting point (" + m[1] + "): position is approximate." : "ထွက်ခွာရာ (" + m[1] + ") - တည်နေရာသည် ခန့်မှန်းချက် ဖြစ်ပါသည်။") + tail;
    if ((m = s.match(/^元資料の年：(.+)$/))) {
      var y = m[1].replace(/年/g, L === "en" ? "" : "").replace(/（日付不明の資料も含む）/, L === "en" ? " (includes sources with unknown dates)" : " (ရက်စွဲမသိသော အရင်းအမြစ်များလည်း ပါဝင်)");
      return lead + (L === "en" ? "Source year: " : "မူရင်းအရင်းအမြစ် ခုနှစ် - ") + y + tail;
    }
    if ((m = s.match(/^よくある困りごと（全体・(\d+)件）$/))) return lead + (L === "en" ? "Common problems (all, " + m[1] + ")" : "အဖြစ်များသော ပြဿနာများ (အားလုံး၊ " + m[1] + " ခု)") + tail;
    if ((m = s.match(/^よくある困りごと・ヒント（(\d+)件）$/))) return lead + (L === "en" ? "Common problems and tips (" + m[1] + ")" : "အဖြစ်များသော ပြဿနာများနှင့် အကြံပြုချက်များ (" + m[1] + " ခု)") + tail;
    if ((m = s.match(/^確認の根拠（(\d+)件）$/))) return lead + (L === "en" ? "Sources checked (" + m[1] + ")" : "စစ်ဆေးထားသော အထောက်အထား (" + m[1] + " ခု)") + tail;
    if ((m = s.match(/^外務省の危険情報（2026年12月24日）：(.*)$/))) return lead + (L === "en" ? "Japan MOFA travel warning (24 Dec 2026): Level 1 \"Exercise caution\" for Yangon Region and Nay Pyi Taw; Level 2 \"Avoid non-essential travel\" for many other areas; Level 3 \"Avoid all travel\" for parts of Rakhine State, Myawaddy district, 55 districts under martial law and others. Check the latest information before you go." : "ဂျပန်နိုင်ငံခြားရေးဝန်ကြီးဌာန၏ ခရီးသွားသတိပေးချက် (၂၀၂၆ ခုနှစ် ဒီဇင်ဘာ ၂၄ ရက်) - ရန်ကုန်တိုင်းနှင့် နေပြည်တော်သည် အဆင့် ၁၊ အခြားဒေသအများစုသည် အဆင့် ၂၊ ရခိုင်ပြည်နယ်၏ အချို့၊ မြဝတီခရိုင်၊ စစ်အုပ်ချုပ်ရေး ထုတ်ပြန်ထားသော ခရိုင် ၅၅ ခု စသည်တို့သည် အဆင့် ၃ ဖြစ်ပါသည်။ မသွားမီ နောက်ဆုံးအချက်အလက်ကို စစ်ဆေးပါ။") + tail;
    if ((m = s.match(/^(.+)から、どこへ行きますか？$/))) return lead + m[1] + (L === "en" ? ": where do you want to go?" : " မှ မည်သည့်နေရာသို့ သွားမည်နည်း။") + tail;
    var pm = s.match(/^(関係する行き方：|公式サイトの連絡先：|乗り場：|ホットライン：)/);
    if (pm) { var pt = tr(pm[1], L); if (pt !== null) return lead + pt + s.slice(pm[1].length) + tail; }
    if ((m = s.match(/^根拠(\d+)：(.*)$/))) return lead + (L === "en" ? "Source " : "အထောက်အထား ") + m[1] + (L === "en" ? ": " : " - ") + m[2] + tail;
    if ((m = s.match(/^(資料の日付|調べた日) (.+)$/))) return lead + tr(m[1], L) + " " + m[2] + tail;
    var SUF = "。資料自体は数年前のことがあります（料金・時間は目安です）";
    if ((m = s.match(/^📅 私たちが調べた日：(.*)$/))) { var rest = m[1]; var sx = ""; if (rest.slice(-SUF.length) === SUF) { rest = rest.slice(0, -SUF.length); sx = tr(SUF, L); } return lead + tr("📅 私たちが調べた日：", L) + rest + sx + tail; }
    if ((m = s.match(/^（資料の日付 ([^、）]+)(?:、調べた日 ([^）]+))?）$/))) return lead + "(" + tr("資料の日付", L) + " " + m[1] + (m[2] ? ", " + tr("調べた日", L) + " " + m[2] : "") + ")" + tail;
    if ((m = s.match(/^私たちが調べた日：(.*)$/))) return lead + tr("私たちが調べた日：", L) + m[1] + tail;
    if ((m = s.match(/^(出典：)(.*)$/))) return lead + tr("出典：", L) + m[2] + tail;
    return null;
  }

  var SKIP = { SCRIPT: 1, STYLE: 1, TEXTAREA: 1 };
  function isNote(el) {
    // 行き先ごとの自由な説明文・出典名は訳さない
    return el.closest && el.closest(".notes, .vreasons, .sources, .evidence, .tip-list, .tip-item p, .caution, .vcorr, .driver-sub, .driver-big, .my-label, .my, .en, #reportDiagnostics, .lang-switch, .lang-note");
  }
  function walk(root, L) {
    var w = document.createTreeWalker(root, NodeFilter.SHOW_TEXT, null);
    var n, list = [];
    while ((n = w.nextNode())) list.push(n);
    list.forEach(function (node) {
      var p = node.parentNode;
      if (!p || SKIP[p.nodeName]) return;
      if (node.__mrJa === undefined) node.__mrJa = node.nodeValue;
      var orig = node.__mrJa;
      if (L === "ja") { if (node.nodeValue !== orig) node.nodeValue = orig; return; }
      if (isNote(p)) { if (node.nodeValue !== orig) node.nodeValue = orig; return; }
      // 「よくある困りごと」見出しの中の件数
      var t = translateText(orig, L);
      if (t === null && /^\d+件）?$/.test(orig.trim()) && p.closest && p.closest("summary")) {
        t = orig.replace("件", L === "en" ? "" : " ခု");
      }
      if (t === null && /^（\d+件）$/.test(orig.trim())) t = orig;
      node.nodeValue = t === null ? orig : t;
    });
    var els = root.querySelectorAll ? root.querySelectorAll("[placeholder],[aria-label]") : [];
    Array.prototype.forEach.call(els, function (el) {
      ["placeholder", "aria-label"].forEach(function (a) {
        if (!el.hasAttribute(a)) return;
        var k = "__mr_" + a;
        if (el[k] === undefined) el[k] = el.getAttribute(a);
        var o = el[k];
        if (L === "ja") { el.setAttribute(a, o); return; }
        var t = translateText(o, L);
        el.setAttribute(a, t === null ? o : t);
      });
    });
  }
  function fixCounts(L) {
    if (L === "ja") return;
    document.querySelectorAll("summary").forEach(function (s) {
      // summary は複数テキストに分かれる
    });
  }

  var applying = false;
  function apply() {
    if (applying) return;
    applying = true;
    try {
      walk(document.body, lang);
      document.documentElement.lang = lang === "my" ? "my" : lang;
      document.body.classList.toggle("lang-my", lang === "my");
      var note = document.getElementById("langNote");
      if (note) {
        note.hidden = lang === "ja";
        note.textContent = lang === "en" ? EN["翻訳は確認中です。行き先ごとの詳しい説明は日本語のままです。"] : lang === "my" ? MY["翻訳は確認中です。行き先ごとの詳しい説明は日本語のままです。"] : "";
      }
      document.querySelectorAll(".lang-switch button").forEach(function (b) {
        b.setAttribute("aria-pressed", b.getAttribute("data-lang") === lang ? "true" : "false");
      });
    } finally { applying = false; }
  }

  function setLang(L) {
    if (L !== "ja" && L !== "en" && L !== "my") L = "ja";
    lang = L; window.MRLang = L;
    try { localStorage.setItem(KEY, L); } catch (e) {}
    if (window.MR && window.MR.refreshLang) window.MR.refreshLang();
    apply();
  }

  function build() {
    var box = document.createElement("div");
    box.className = "lang-switch";
    box.setAttribute("role", "group");
    box.setAttribute("aria-label", "Language");
    [["ja", "日本語"], ["en", "English"], ["my", "မြန်မာ"]].forEach(function (x) {
      var b = document.createElement("button");
      b.type = "button"; b.setAttribute("data-lang", x[0]); b.textContent = x[1];
      if (x[0] === "my") b.lang = "my";
      b.addEventListener("click", function () { setLang(x[0]); });
      box.appendChild(b);
    });
    var brand = document.querySelector("header.top .brand");
    (brand || document.body).appendChild(box);
    var note = document.createElement("p");
    note.id = "langNote"; note.className = "lang-note small"; note.hidden = true;
    box.parentNode.insertBefore(note, box.nextSibling);
    var timer = null;
    new MutationObserver(function () {
      if (applying || lang === "ja") return;
      clearTimeout(timer); timer = setTimeout(apply, 0);
    }).observe(document.body, { childList: true, subtree: true, characterData: true });
    apply();
  }
  window.MRSetLang = setLang;
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", build); else build();
})();
