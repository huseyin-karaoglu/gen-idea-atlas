"""gen-idea-atlas derleyicisi: ideas.json → README + dosyalar + statik site.

Kapı: 30'dan az fikir, tekrarlı id, 0-5 dışı puan veya eksik alan varsa derleme durur.
"""
from __future__ import annotations

import html
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
IDEAS = ROOT / "ideas.json"
SITE = ROOT
WEIGHTS = {"talep": 0.30, "fark": 0.25, "efor": 0.15, "uyum": 0.20, "kanit": 0.10}
MIN_IDEAS = 30
REQ = ("id", "ad", "alan", "problem", "kullanici", "mevcut", "bosluk", "mvp", "kanit", "efor", "skor", "risk")


def load() -> list[dict]:
    data = json.loads(IDEAS.read_text(encoding="utf-8"))
    return data["ideas"]


def score(i: dict) -> float:
    return round(100 * sum(i["skor"][k] * w for k, w in WEIGHTS.items()) / 5, 1)


def validate(ideas: list[dict]) -> list[str]:
    err = []
    ids = [i["id"] for i in ideas]
    dup = {x for x in ids if ids.count(x) > 1}
    if dup:
        err.append(f"tekrarlı id: {', '.join(sorted(dup))}")
    if len(ideas) < MIN_IDEAS:
        err.append(f"fikir sayısı {len(ideas)} < {MIN_IDEAS}")
    for i in ideas:
        miss = [k for k in REQ if k not in i or i[k] in ("", None)]
        if miss:
            err.append(f"{i.get('id','?')}: eksik alan {', '.join(miss)}")
        for k in WEIGHTS:
            if not (0 <= i.get("skor", {}).get(k, -1) <= 5):
                err.append(f"{i.get('id','?')}: skor.{k} 0-5 dışında")
    return err


def table(ideas: list[dict]) -> str:
    rows = ["| # | Fikir | Alan | Puan | Efor (gün) | Karar |", "|---|---|---|---|---|---|"]
    for n, i in enumerate(ideas, 1):
        rows.append(f"| {n} | [{i['ad']}](ideas/{i['id']}.md) | {i['alan']} | **{score(i)}** | {i['efor']} | {karar(i)} |")
    return "\n".join(rows)


def karar(i: dict) -> str:
    s = score(i)
    return "Yap" if s >= 78 else ("Pilot" if s >= 70 else ("İzle" if s >= 62 else "Ele"))


def dossier(i: dict) -> str:
    mevcut = "\n".join(f"- [{n}]({u})" if u else f"- {n}" for n, u in i["mevcut"]) or "- (doğrulanmış rakip bulunamadı)"
    kanit = "\n".join(f"- {k}" for k in i["kanit"]) or "- Henüz doğrulanmış talep kanıtı yok (zayıf sinyal)"
    return f"""# {i['ad']}

**Alan:** {i['alan']} · **Puan:** {score(i)}/100 · **Karar:** {karar(i)} · **Efor:** ~{i['efor']} gün

## Problem
{i['problem']}

## Kim kullanır
{i['kullanici']}

## Mevcut çözümler
{mevcut}

## Boşluk
{i['bosluk']}

## MVP (ilk sürüm)
{i['mvp']}

## Talep / kanıt
{kanit}

## Risk
{i['risk']}

## Puanlama
| Ölçüt | Puan (0-5) | Ağırlık |
|---|---|---|
| Talep | {i['skor']['talep']} | %30 |
| Farklılaşma | {i['skor']['fark']} | %25 |
| Düşük efor | {i['skor']['efor']} | %15 |
| Kişisel uyum | {i['skor']['uyum']} | %20 |
| Kanıt gücü | {i['skor']['kanit']} | %10 |
"""


CSS = """
:root{color-scheme:light dark}
body{margin:0 auto;max-width:920px;padding:30px 20px 70px;font:15.5px/1.6 ui-sans-serif,-apple-system,"Segoe UI",Roboto,sans-serif;background:#fff;color:#16202c}
a{color:#2563c9;text-decoration:none}a:hover{text-decoration:underline}
h1{font-size:28px;letter-spacing:-.6px;margin:0 0 4px}
.sub{color:#5b6979;margin:0 0 22px}
.stats{display:grid;grid-template-columns:repeat(auto-fit,minmax(130px,1fr));gap:9px;margin:0 0 24px}
.stats div{border:1px solid #e2e7ee;border-radius:10px;padding:11px}
.stats b{display:block;font-size:22px}.stats span{font-size:11px;color:#5b6979}
table{width:100%;border-collapse:collapse;font-size:13.5px}
th,td{text-align:left;padding:7px 8px;border-bottom:1px solid #edf1f6;vertical-align:top}
th{font-size:10.5px;text-transform:uppercase;letter-spacing:.5px;color:#5b6979}
.pill{display:inline-block;font-size:10.5px;border:1px solid #d7dee9;border-radius:20px;padding:1px 7px;color:#43536a}
.bar{height:4px;background:#edf1f6;border-radius:3px;width:70px;display:inline-block;vertical-align:middle;margin-right:6px}
.bar i{display:block;height:100%;background:#2563c9;border-radius:3px}
@media (prefers-color-scheme:dark){body{background:#0e1319;color:#e6eef8}.sub{color:#93a3b8}
.stats div,th,td{border-color:#1e2836}.bar{background:#1e2836}.bar i{background:#5aa9ff}a{color:#7bbcff}.pill{border-color:#243044;color:#a8b8cd}}
"""


def page(title: str, body: str) -> str:
    return f"""<!DOCTYPE html><html lang="tr"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(title)}</title><style>{CSS}</style></head><body>{body}</body></html>"""


def build() -> int:
    ideas = load()
    err = validate(ideas)
    if err:
        print("DERLEME DURDU:", file=sys.stderr)
        for e in err:
            print(" -", e, file=sys.stderr)
        return 1
    ideas.sort(key=score, reverse=True)
    SITE.mkdir(exist_ok=True)
    (ROOT / "ideas").mkdir(exist_ok=True)

    for i in ideas:
        (ROOT / "ideas" / f"{i['id']}.md").write_text(dossier(i), encoding="utf-8")

    rows = []
    for n, i in enumerate(ideas, 1):
        rows.append(
            f'<tr><td>{n}</td><td><a href="{i["id"]}.html">{html.escape(i["ad"])}</a><br>'
            f'<span class="pill">{html.escape(i["alan"])}</span></td>'
            f'<td><span class="bar"><i style="width:{score(i)}%"></i></span><b>{score(i)}</b></td>'
            f'<td>{i["efor"]} gün</td><td>{karar(i)}</td></tr>')
        body = (f'<p class="sub"><a href="index.html">← tüm fikirler</a> · {html.escape(i["alan"])}</p>'
                f'<h1>{html.escape(i["ad"])}</h1>'
                f'<p class="sub">Puan {score(i)}/100 · Karar: <b>{karar(i)}</b> · ~{i["efor"]} gün</p>'
                f'<h2>Problem</h2><p>{html.escape(i["problem"])}</p>'
                f'<h2>Kim kullanır</h2><p>{html.escape(i["kullanici"])}</p>'
                f'<h2>Mevcut çözümler</h2><ul>' +
                "".join(f'<li><a href="{u}">{html.escape(n)}</a></li>' if u else f"<li>{html.escape(n)}</li>"
                        for n, u in i["mevcut"]) + '</ul>'
                f'<h2>Boşluk</h2><p>{html.escape(i["bosluk"])}</p>'
                f'<h2>MVP</h2><p>{html.escape(i["mvp"])}</p>'
                f'<h2>Talep / kanıt</h2><ul>' +
                "".join(f"<li>{html.escape(k)}</li>" for k in i["kanit"]) + '</ul>'
                f'<h2>Risk</h2><p>{html.escape(i["risk"])}</p>'
                f'<h2>Puanlama</h2><p>Talep {i["skor"]["talep"]} · Fark {i["skor"]["fark"]} · '
                f'Efor {i["skor"]["efor"]} · Uyum {i["skor"]["uyum"]} · Kanıt {i["skor"]["kanit"]}</p>')
        (SITE / f"{i['id']}.html").write_text(page(i["ad"], body), encoding="utf-8")

    # Eski üretim artıklarını temizle (rename sonrası kopyalar kalmasın)
    valid = {i["id"] for i in ideas}
    for p in (ROOT / "ideas").glob("*.md"):
        if p.stem not in valid:
            p.unlink()
    for p in SITE.glob("*.html"):
        if p.stem not in valid | {"index", "panel", "404"}:
            p.unlink()

    top = ideas[0]
    index = (f'<h1>Fikir Atlası</h1><p class="sub">30 fikir, ayrı ayrı araştırıldı; rakip, boşluk, MVP ve kanıtla '
             f'puanlandı. Yöntem: talep %30 · farklılaşma %25 · düşük efor %15 · kişisel uyum %20 · kanıt %10. '
             f'Karar sütunu <b>puan eşiğidir</b>; kurul oylaması için <a href="panel.html">panel</a>.</p>'
             f'<br><b>Kurul:</b> 4 rol 30 fikri puanladı → <a href="panel.html">kurul raporu</a> · '
             f'<a href="https://github.com/huseyin-karaoglu/gen-idea-atlas/blob/main/analysis/karar.md">karar kaydı</a></p>'
             f'<div class="stats"><div><b>{len(ideas)}</b><span>fikir</span></div>'
             f'<div><b>{len({i["alan"] for i in ideas})}</b><span>alan</span></div>'
             f'<div><b>{sum(1 for i in ideas if karar(i)=="Yap")}</b><span>yap</span></div>'
             f'<div><b>{sum(1 for i in ideas if karar(i)=="Pilot")}</b><span>pilot</span></div>'
             f'<div><b>{sum(1 for i in ideas if karar(i)=="İzle")}</b><span>izle</span></div>'
             f'<div><b>{sum(1 for i in ideas if karar(i)=="Ele")}</b><span>ele</span></div></div>'
             f'<p class="sub">En yüksek: <b>{html.escape(top["ad"])}</b> ({score(top)}/100)</p>'
             f'<table><thead><tr><th>#</th><th>Fikir</th><th>Puan</th><th>Efor</th><th>Karar</th></tr></thead>'
             f'<tbody>{"".join(rows)}</tbody></table>')
    (SITE / "index.html").write_text(page("Fikir Atlası — 30 fikir", index), encoding="utf-8")

    # sitemap + 404 (alt sitelerde de kendi 404'ü olsun)
    urls = [f"https://huseyin-karaoglu.github.io/gen-idea-atlas/",
            f"https://huseyin-karaoglu.github.io/gen-idea-atlas/panel.html"] + \
           [f"https://huseyin-karaoglu.github.io/gen-idea-atlas/{i['id']}.html" for i in ideas]
    sitemap = ('<?xml version="1.0" encoding="UTF-8"?>\n'
               '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
               "".join(f"  <url><loc>{u}</loc></url>\n" for u in urls) + "</urlset>\n")
    (SITE / "sitemap.xml").write_text(sitemap, encoding="utf-8")
    notfound = page("Sayfa bulunamadı", '<h1>Sayfa bulunamadı</h1>'
                    '<p class="sub">Aradığınız sayfa yok. <a href="index.html">Fikir atlasına dönün</a>.</p>')
    (SITE / "404.html").write_text(notfound, encoding="utf-8")

    # Kurul bölümü build'in parçası olsun (panel_merge README'yi ezmesin)
    panel = {}
    pp = ROOT / "analysis" / "panel.json"
    if pp.exists():
        panel = {r["id"]: r for r in json.loads(pp.read_text(encoding="utf-8")).get("reviews", [])}
    norm = {}
    np_ = ROOT / "analysis" / "panel-norm.json"
    if np_.exists():
        norm = json.loads(np_.read_text(encoding="utf-8"))
    kurul = ""
    if panel:
        sıra = sorted(ideas, key=lambda i: 0.6 * score(i) + 0.4 * norm.get(i["id"], score(i)), reverse=True)
        lines = [f"- {i['ad']}: {panel[i['id']]['verdict']} (ham {panel[i['id']]['score']})"
                 for i in sıra if i["id"] in panel]
        kurul = ("## Kurul\n\n4 rol (saha · ürün · uyum · red team) 30 fikri puanladı; nihai = 0,6 kendi + "
                 "0,4 kurul (hakem başına z-normalize). Rapo: [analysis/panel-raporu.md](analysis/panel-raporu.md) · "
                 "[panel.html](https://huseyin-karaoglu.github.io/gen-idea-atlas/panel.html)\n\n" + "\n".join(lines) + "\n\n")

    readme = f"""# Fikir Atlası — 30 proje fikri

Her fikir ayrı bir dosyada: problem, kullanıcı, **mevcut çözümler (linkli)**, boşluk, MVP, talep kanıtı ve risk.
Puanlama: talep %30 · farklılaşma %25 · düşük efor %15 · kişisel uyum %20 · kanıt gücü %10.

**Site:** https://huseyin-karaoglu.github.io/gen-idea-atlas/ · **Tartışma:** [analysis/tartisma.md](analysis/tartisma.md)
**Adlandırma:** [`<alan>-<konu>-<tip>`](standards/repo-naming.md) standardına uyar.

{kurul}## Sıralama

{table(ideas)}

## Yöntem

1. 30 fikir, 7 alan (AI/LLM, devreye alma, veri merkezi, enerji, güvenlik/uyum, kariyer, operasyon).
2. Her fikir için gerçek rakip taraması yapıldı; link yoksa "doğrulanmadı" olarak kaldı.
3. "Boşluk" iddiası ancak rakip listesiyle birlikte anlamlı: aynı işi yapan varsa fark yazıldı.
4. Efor = tek kişiyle MVP gün sayısı (kaba).
5. Karar eşikleri: ≥78 Yap · 70-77 Pilot · 62-69 İzle · <62 Ele.

## Üst sıradakiler

{chr(10).join(f"- **{i['ad']}** ({score(i)}) — {i['bosluk']}" for i in ideas[:5])}

## Not

Bu bir niyet listesi değil, eleme dosyası. "Ele" kararı da bir sonuçtur: aynı işi yapan güçlü araç varsa
oraya emek vermek kayıptır. Her dosyanın sonunda risk maddesi var; risk gerçekleşirse puan düşer.
"""
    (ROOT / "README.md").write_text(readme, encoding="utf-8")
    print(f"OK: {len(ideas)} fikir · {len({i['alan'] for i in ideas})} alan · en yüksek {top['id']} ({score(top)})")
    return 0


if __name__ == "__main__":
    raise SystemExit(build())
