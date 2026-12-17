"""Kurul (panel) sonuçlarını atlasa işler.

Girdi: analysis/panel.json  →  {"reviews":[{"id","verdict","score","why","must_have","risk"}],"notes":"..."}
Çıktı: analysis/panel-raporu.md, docs/panel.html, README'ye kurul bölümü, sıralama.
Nihai puan = 0.6 × kendi puanı + 0.4 × kurul puanı.
"""
from __future__ import annotations

import html
import json
import statistics
import sys
from pathlib import Path

import build

PANEL = build.ROOT / "analysis" / "panel.json"


def final(i: dict, p: dict | None) -> float:
    if not p:
        return build.score(i)
    return round(0.6 * build.score(i) + 0.4 * p.get("norm", p["score"]), 1)


def load() -> dict:
    if not PANEL.exists():
        print("panel.json yok", file=sys.stderr)
        return {}
    data = json.loads(PANEL.read_text(encoding="utf-8"))
    raw = data.get("reviews", [])
    # Hakem başına normalizasyon: her hakemin ölçeği farklı (ürün hakemi sistematik sert).
    # z-puanı → 70 ± 10 aralığına taşınır; böylece bir hakemin sertliği tüm dilimi batırmaz.
    by: dict[str, list[float]] = {}
    for r in raw:
        by.setdefault(r.get("reviewer", "?"), []).append(r["score"])
    stats = {k: (sum(v) / len(v), statistics.pstdev(v) or 1.0) for k, v in by.items()}
    out = {}
    for r in raw:
        mean, sd = stats[r.get("reviewer", "?")]
        z = (r["score"] - mean) / sd
        row = dict(r)
        row["norm"] = round(max(0.0, min(100.0, 70 + 10 * z)), 1)
        out[row["id"]] = row
    return out


def main() -> int:
    ideas = build.load()
    panel = load()
    if not panel:
        return 1
    data = json.loads(PANEL.read_text(encoding="utf-8"))
    ranked = sorted(ideas, key=lambda i: final(i, panel.get(i["id"])), reverse=True)

    rows = []
    for n, i in enumerate(ranked, 1):
        p = panel.get(i["id"], {})
        own, fin = build.score(i), final(i, p)
        delta = fin - own
        verdict = p.get("verdict", "—")
        flag = " ⚠" if (delta <= -5 or verdict == "kill") else ""
        rows.append(
            f"| {n} | [{i['ad']}](ideas/{i['id']}.md) | {i['alan']} | {own} | {p.get('score','—')} → {p.get('norm','—')} | "
            f"**{fin}** | {verdict}{flag} |"
        )

    kills = [i for i in ranked if panel.get(i["id"], {}).get("verdict") == "kill"]
    ups = [i for i in ranked if final(i, panel.get(i["id"])) - build.score(i) >= 5]
    downs = [i for i in ranked if final(i, panel.get(i["id"])) - build.score(i) <= -5]

    report = f"""# Kurul raporu — 4 rol, 30 fikir

Kurul: saha/devreye alma · ürün-pazar · uyum-denetim · red team.
Nihai puan = 0,6 × kendi puanım + 0,4 × kurul puanı. Amaç fikirleri öldürmek değil,
**hangi fikrin tek kişiyle 2 haftada ayağa kalkacağını** ayıklamak.

## Sıralama

| # | Fikir | Alan | Kendi | Kurul | Nihai | Karar |
|---|---|---|---|---|---|---|
{chr(10).join(rows)}

## Kurulun yükselttikleri (+5 ve üzeri)

{chr(10).join(f"- **{i['ad']}** ({build.score(i)} → {final(i, panel.get(i['id']))}): {panel[i['id']].get('why','')}" for i in ups) or "- yok"}

## Kurulun düşürdükleri (−5 ve altı)

{chr(10).join(f"- **{i['ad']}** ({build.score(i)} → {final(i, panel.get(i['id']))}): {panel[i['id']].get('why','')}" for i in downs) or "- yok"}

## Elenenler (kill)

{chr(10).join(f"- **{i['ad']}** — {panel[i['id']].get('risk','')}" for i in kills) or "- yok"}

## Kurul notları

{html.escape(str(data.get('notes',''))).replace(chr(10), chr(10))}

## Karar

Top 3: {", ".join(f"**{i['ad']}**" for i in ranked[:3])}.
Bu üçü için repo açılır; geri kalanlar `İzle`/`Ele` olarak dosyalarında kalır.
"""
    (build.ROOT / "analysis" / "panel-raporu.md").write_text(report, encoding="utf-8")

    cards = "".join(
        f'<tr><td>{n}</td><td><a href="{i["id"]}.html">{html.escape(i["ad"])}</a><br>'
        f'<span class="pill">{html.escape(i["alan"])}</span></td>'
        f'<td>{build.score(i)}</td><td>{panel.get(i["id"],{}).get("score","—")}</td>'
        f'<td><b>{final(i, panel.get(i["id"]))}</b></td>'
        f'<td>{panel.get(i["id"],{}).get("verdict","—")}</td>'
        f'<td>{html.escape(panel.get(i["id"],{}).get("why",""))}</td></tr>'
        for n, i in enumerate(ranked, 1)
    )
    page_body = (
        f'<p class="sub"><a href="index.html">← tüm fikirler</a> · kurul değerlendirmesi</p>'
        f'<h1>Kurul raporu</h1><p class="sub">4 rol · 30 fikir · nihai = 0,6 kendi + 0,4 kurul</p>'
        f'<table><thead><tr><th>#</th><th>Fikir</th><th>Kendi</th><th>Kurul</th><th>Nihai</th>'
        f'<th>Karar</th><th>Gerekçe</th></tr></thead><tbody>{cards}</tbody></table>'
        f'<p class="sub"><a href="https://github.com/huseyin-karaoglu/gen-idea-atlas/blob/main/analysis/panel-raporu.md">Markdown rapor</a></p>'
    )
    (build.SITE / "panel.html").write_text(build.page("Kurul raporu", page_body), encoding="utf-8")

    readme = (build.ROOT / "README.md").read_text(encoding="utf-8")
    marker = "## Kurul"
    if marker not in readme:
        readme += f"""

## Kurul

4 rol (saha · ürün · uyum · red team) 30 fikri ayrı ayrı puanladı; nihai = 0,6 kendi + 0,4 kurul.
Rapor: [analysis/panel-raporu.md](analysis/panel-raporu.md) · [site](https://huseyin-karaoglu.github.io/gen-idea-atlas/panel.html)

{chr(10).join(f"- {i['ad']}: {final(i, panel.get(i['id']))} ({panel.get(i['id'],{}).get('verdict','—')})" for i in ranked[:5])}
"""
        (build.ROOT / "README.md").write_text(readme, encoding="utf-8")

    top = ranked[0]
    print(f"OK: panel işlendi · top {top['id']} ({final(top, panel.get(top['id']))}) · kill {len(kills)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
