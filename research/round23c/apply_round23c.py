"""ハットリくんのFacebook検索で2025年以降の投稿がなかった22路線に注記。状態は変えない。"""
import json
from pathlib import Path

PATH = Path(__file__).resolve().parents[2] / "routes.json"
NOTE = "Facebookでも2025年以降の投稿なし（ハットリくん調べ・2026-12-30）。行く前に現地で確認を"
PAIRS = [
 ("pyay","pathein"),("bago","hpa_an"),("bago","nyaung_shwe"),("magway","bagan"),
 ("magway","mount_popa"),("kyaukpadaung","mount_popa"),("yangon","tamu"),("kalaw","hsipaw"),
 ("taungoo","kalaw"),("bagan","magway"),("pathein","myaungmya"),("myaungmya","wakema"),
 ("myanaung","hinthada"),("myingyan","thazi"),("mandalay","singu"),("magway","taungdwingyi"),
 ("ye_u","monywa"),("ye_u","shwebo"),("monywa","mingin"),("yangon","kawhmu"),
 ("yangon","kungyangon"),("pathein","kyaunggon"),
]

if __name__ == "__main__":
    d = json.loads(PATH.read_text())
    for a, b in PAIRS:
        hits = [r for r in d["routes"] if (r["from"], r["to"]) == (a, b)]
        if len(hits) != 1:
            raise SystemExit("路線の特定に失敗: " + str((a, b, len(hits))))
        tips = hits[0].setdefault("tips", [])
        if not any(t.get("text_ja") == NOTE for t in tips):
            tips.append({
                "text_ja": NOTE,
                "source": {"name": "ハットリくん調べ（Facebook検索、2026-12-30受け取り）", "url": None, "checked": "2026-12-30"},
                "checked": "2026-12-30",
            })
    PATH.write_text(json.dumps(d, ensure_ascii=False, indent=1))
    print("round23c notes", len(PAIRS))
