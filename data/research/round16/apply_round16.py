#!/usr/bin/env python3
"""第16弾のあと処理。ヤンゴン→バガン直通列車の運休解除（2026-12-29 兄貴の判断）と、払い戻しの短い注記。"""
import json
from pathlib import Path

PATH = Path("/workspace/myanmar-route/data/routes.json")
NOTE = "2026-12-29 兄貴の判断で運休を解除"
SRC_RAIL = {
    "name": "Myanma Railways 公式 列車時刻表（2026-12-29更新）",
    "url": "https://www.railways.gov.mm/train-schedule?section=ygn-bgn&view=grid&lang=en",
    "checked": "2026-12-29",
    "date": "2026-12-29",
}
SRC_GNLM = {
    "name": "Global New Light of Myanmar「Yangon-Bagan railway service resumes after being paused for more than a year」（2026年10月23日）",
    "url": "https://www.gnlm.com.mm/yangon-bagan-railway-service-resumes-after-being-paused-for-more-than-a-year/",
    "checked": "2026-12-29",
    "date": "2026-10-23",
}
SRC_FARE = {
    "name": "Myanma Railways 公式 旅客運賃表",
    "url": "https://www.railways.gov.mm/fares?lang=en",
    "checked": "2026-12-29",
    "date": "2026-12-29",
}
SHWE = "払い戻し：Shwe Mandalar の公式FAQでは、買った切符は払い戻しも変更もできません。天候・不可抗力・自然災害でバス自体が運休したときだけ払い戻しです（確認日 2026-12-29）。"
JJ = "払い戻し：JJ Express の公式FAQでは、キャンセル・払い戻しはできません。日付と時刻の変更は元の出発の2日前まででき、手数料は20%です（確認日 2026-12-29）。"

def add_source(op, src):
    srcs = op.setdefault("sources", [])
    if not any((s.get("url") if isinstance(s, dict) else s) == src["url"] for s in srcs):
        srcs.append(dict(src))

def add_note(op, text):
    notes = op.setdefault("notes", [])
    if text not in notes:
        notes.append(text)

def main():
    d = json.loads(PATH.read_text())
    lifted = 0
    for r in d["routes"]:
        if (r["from"], r["to"]) != ("yangon", "bagan"):
            continue
        for op in r["options"]:
            if op.get("title") != "列車":
                continue
            op["verification_status"] = "運行確認"
            op["fare"] = "61列車 オーディナリー 14,000／アッパー 24,000／寝台 31,000チャット"
            op["time"] = "約19時間45分"
            op["departure"] = "ヤンゴン中央駅"
            if op.get("steps"):
                op["steps"][0]["fare"] = op["fare"]
                op["steps"][0]["time"] = op["time"]
            op["caution"] = NOTE + "。公式時刻表（2026-12-29更新）に、61列車 ヤンゴン16:15発、バガン翌12:00着、19時間45分があります。GNLM（2026年10月23日）は、1年以上止まっていたヤンゴン〜バガンの鉄道が10月23日に再開したと報じています。外国人の切符については、以前の注意が残っています。"
            op.pop("warning_reasons", None)
            add_note(op, NOTE + "。")
            add_note(op, "公式時刻表（2026-12-29更新）：61列車 ヤンゴン16:15発、バガン翌12:00着、19時間45分。")
            add_note(op, "公式運賃表：ヤンゴン→バガン 61列車 オーディナリー 14,000／アッパー 24,000／寝台 31,000チャット（目安）。")
            add_note(op, "GNLM（2026年10月23日）：ヤンゴン〜バガンの鉄道は、2025年9月からの休止のあと、2026年10月23日に再開した。")
            add_note(op, "以前の表示の料金（アッパー寝台 16,500／アッパー座席 12,000／オーディナリー 4,500チャット）と約17時間は、古い案内です。")
            for s in (SRC_RAIL, SRC_FARE, SRC_GNLM):
                add_source(op, s)
            ev = op.setdefault("verification_evidence", [])
            for s in (SRC_RAIL, SRC_GNLM):
                if not any((x.get("url") if isinstance(x, dict) else x) == s["url"] for x in ev):
                    ev.append(dict(s))
            op["checked"] = "2026-12-29"
            lifted += 1
    if lifted != 1:
        raise SystemExit("バガン直通列車の対象が1件ではありません: " + str(lifted))

    refunds = 0
    for r in d["routes"]:
        for op in r["options"]:
            blob = json.dumps(op, ensure_ascii=False)
            if "Shwe Mandalar" in blob or "Shwe Mandalay" in blob:
                before = len(op.get("notes") or [])
                add_note(op, SHWE)
                if len(op.get("notes") or []) > before:
                    refunds += 1
            if "JJ Express" in blob:
                before = len(op.get("notes") or [])
                add_note(op, JJ)
                if len(op.get("notes") or []) > before:
                    refunds += 1
    stop_ids = {s["id"] for s in d.get("stops") or []}
    if "stop_dagon_ayar" in stop_ids:
        for r in d["routes"]:
            if r["from"] != "yangon":
                continue
            for op in r["options"]:
                dep = op.get("departure") or ""
                if "ダゴン・エーヤー" in dep and "stop_dagon_ayar" not in (op.get("stops") or []):
                    op.setdefault("stops", []).append("stop_dagon_ayar")

    PATH.write_text(json.dumps(d, ensure_ascii=False, indent=1))
    print("bagan lifted", lifted, "refund notes added", refunds)

if __name__ == "__main__":
    main()
