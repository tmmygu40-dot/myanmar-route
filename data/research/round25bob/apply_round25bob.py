#!/usr/bin/env python3
"""APIボブ磨き（round25bob）：会社別の外国人カードを高速バスカードの中にまとめる。
会社ごとの出典と日付は foreigner_companies に残す。状態（verification_status）は変えない。"""
import json, os
BASE = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
PATH = os.path.join(BASE, "data", "routes.json")

MERGES = [
  (("yangon", "taunggyi"), "高速バス（MMBusTicketとShwe Mandalarの掲載）", [
    ("高速バス（JJ・2026-12-31）", "JJ Express", "外国人料金あり（金額は不明・要確認）"),
    ("高速バス（Mandalar Minn・2026-12-31）", "Mandalar Minn", "外国人はForm Cが必要（要確認）"),
    ("高速バス（New Mandalar Tun・2026-12-31）", "New Mandalar Tun", "外国人不可（要確認）"),
  ]),
  (("mandalay", "bagan"), "バス・小型車（MMBusTicketとJJ Expressの掲載）", [
    ("OK Express（外国人と地元の人で料金が違う）", "OK Express", "外国人50,000／現地35,000チャット（目安・要確認）"),
  ]),
  (("mandalay", "naypyidaw"), "高速バス（予約サイトの掲載・確認中）", [
    ("高速バス（Shwe Aoe Si・外国人不可）", "Shwe Aoe Si", "外国人不可（要確認）"),
    ("高速バス（Shwe Mandalar・外国人同額）", "Shwe Mandalar", "外国人も同じ料金、という報告あり（金額は不明・要確認）"),
  ]),
]

def main():
    d = json.load(open(PATH, encoding="utf-8"))
    changed = False
    for (a, b), parent_title, items in MERGES:
        route = next((r for r in d["routes"] if r["from"] == a and r["to"] == b), None)
        if route is None:
            raise SystemExit("route missing %s %s" % (a, b))
        parent = next((o for o in route["options"] if o.get("title") == parent_title), None)
        if parent is None:
            raise SystemExit("parent missing " + parent_title)
        fc = parent.setdefault("foreigner_companies", [])
        for title, company, text in items:
            card = next((o for o in route["options"] if o.get("title") == title), None)
            if card is None:
                if any(x["company"] == company for x in fc):
                    continue
                raise SystemExit("card missing " + title)
            srcs = card.get("sources") or card.get("verification_evidence") or []
            fc.append({"company": company, "text": text, "sources": srcs, "checked": card.get("checked")})
            route["options"].remove(card)
            changed = True
        if not fc:
            parent.pop("foreigner_companies", None)
    if changed:
        json.dump(d, open(PATH, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        print("round25bob: merged company foreigner cards")
    else:
        print("round25bob: already merged")

if __name__ == "__main__":
    main()
