# Fikir Atlası — 30 proje fikri

Her fikir ayrı bir dosyada: problem, kullanıcı, **mevcut çözümler (linkli)**, boşluk, MVP, talep kanıtı ve risk.
Puanlama: talep %30 · farklılaşma %25 · düşük efor %15 · kişisel uyum %20 · kanıt gücü %10.

**Site:** https://huseyin-karaoglu.github.io/idea-atlas/ · **Tartışma:** [analysis/tartisma.md](analysis/tartisma.md)

## Sıralama

| # | Fikir | Alan | Puan | Efor (gün) | Karar |
|---|---|---|---|---|---|
| 1 | [ITP/MOP/SOP kanıt paketi üreteci](ideas/cx-pack.md) | Devreye alma | **84.0** | 12 | Yap |
| 2 | [UPS batarya ömür takibi](ideas/battery-lifecycle.md) | Veri merkezi | **80.0** | 7 | Yap |
| 3 | [OT/IT segmentasyon denetçisi](ideas/ot-segcheck.md) | Güvenlik / Uyum | **79.0** | 7 | Yap |
| 4 | [Kabul kanıt sicili (foto/imza/ölçüm)](ideas/cx-evidence.md) | Devreye alma | **77.0** | 9 | Pilot |
| 5 | [Kapasite what-if simülatörü](ideas/capacity-whatif.md) | Veri merkezi | **77.0** | 10 | Pilot |
| 6 | [Runbook/MOP tutarlılık denetçisi](ideas/runbook-lint.md) | Operasyon | **77.0** | 5 | Pilot |
| 7 | [İlan→beceri haritası](ideas/jd-skills.md) | Kariyer | **75.0** | 7 | Pilot |
| 8 | [CV iddia-kanıt denetçisi](ideas/claim-audit.md) | Kariyer | **72.0** | 6 | Pilot |
| 9 | [Kanıt portfolyosu üreteci](ideas/portfolio-gen.md) | Kariyer | **72.0** | 5 | Pilot |
| 10 | [Kritik yedek parça öngörüsü](ideas/spare-parts.md) | Operasyon | **70.0** | 5 | Pilot |
| 11 | [DORA ICT tedarikçi kaydı](ideas/dora-register.md) | Güvenlik / Uyum | **68.0** | 6 | İzle |
| 12 | [NIS2 kapsam + gap sihirbazı](ideas/nis2-wizard.md) | Güvenlik / Uyum | **67.0** | 5 | İzle |
| 13 | [Küçük colo için DCIM-lite](ideas/dcim-lite.md) | Veri merkezi | **66.0** | 15 | İzle |
| 14 | [Vardiya devir paketi](ideas/handover-kit.md) | Operasyon | **66.0** | 4 | İzle |
| 15 | [Ajan koşu denetim izi](ideas/agent-audit.md) | AI / LLM | **65.0** | 10 | İzle |
| 16 | [Bakım penceresi çakışma planlayıcı](ideas/change-calendar.md) | Veri merkezi | **65.0** | 6 | İzle |
| 17 | [LLM iş yükü bütçe planlayıcı](ideas/llm-budget.md) | AI / LLM | **63.0** | 4 | İzle |
| 18 | [Elektrik tarifesi / peak shaving planlayıcı](ideas/tou-optimizer.md) | Enerji | **63.0** | 6 | İzle |
| 19 | [24/72 saat olay sayacı ve bildirim paketi](ideas/incident-clock.md) | Güvenlik / Uyum | **63.0** | 4 | İzle |
| 20 | [İlan bazlı mülakat soru bankası](ideas/interview-bank.md) | Kariyer | **63.0** | 5 | İzle |
| 21 | [Görev bazlı yerel model değerlendirme](ideas/ai-eval-kit.md) | AI / LLM | **62.0** | 7 | İzle |
| 22 | [Set-point / kWh etki modeli](ideas/cooling-model.md) | Enerji | **60.0** | 8 | Ele |
| 23 | [CRA / SBOM hazırlık kontrolü](ideas/cra-sbom.md) | Güvenlik / Uyum | **60.0** | 6 | Ele |
| 24 | [Bölge/rol ücret bandı](ideas/salary-map.md) | Kariyer | **60.0** | 10 | Ele |
| 25 | [ISO 27001 kanıt klasörü](ideas/iso27-binder.md) | Güvenlik / Uyum | **56.0** | 8 | Ele |
| 26 | [RAG kalite denetçisi](ideas/rag-audit.md) | AI / LLM | **55.0** | 8 | Ele |
| 27 | [Maliyet-duyarlı model yönlendirici](ideas/model-router.md) | AI / LLM | **55.0** | 8 | Ele |
| 28 | [Tedarikçi refakat kaydı](ideas/vendor-access.md) | Operasyon | **55.0** | 3 | Ele |
| 29 | [SLA kredi hesaplayıcı](ideas/sla-credit.md) | Operasyon | **48.0** | 3 | Ele |
| 30 | [Prompt regresyon dedektörü](ideas/prompt-regress.md) | AI / LLM | **45.0** | 6 | Ele |

## Yöntem

1. 30 fikir, 7 alan (AI/LLM, devreye alma, veri merkezi, enerji, güvenlik/uyum, kariyer, operasyon).
2. Her fikir için gerçek rakip taraması yapıldı; link yoksa "doğrulanmadı" olarak kaldı.
3. "Boşluk" iddiası ancak rakip listesiyle birlikte anlamlı: aynı işi yapan varsa fark yazıldı.
4. Efor = tek kişiyle MVP gün sayısı (kaba).
5. Karar eşikleri: ≥78 Yap · 70-77 Pilot · 62-69 İzle · <62 Ele.

## Üst sıradakiler

- **ITP/MOP/SOP kanıt paketi üreteci** (84.0) — Açık kaynak yok; ticari araçlar pahalı ve Türkçe değil.
- **UPS batarya ömür takibi** (80.0) — NUT anlık izler; kapasite testi geçmişi ve ömür tahmini tutmaz.
- **OT/IT segmentasyon denetçisi** (79.0) — Tarayıcılar OT'de riskli; kural/firewall yapılandırmasından statik denetim yok.
- **Kabul kanıt sicili (foto/imza/ölçüm)** (77.0) — Varlık yönetimi var; 'test kanıtı' zinciri (kim, ne zaman, hangi ölçüm) yok.
- **Kapasite what-if simülatörü** (77.0) — Ticari araçlarda var; açık kaynak ve hızlı senaryo yok.

## Kurulum

```bash
git clone https://github.com/huseyin-karaoglu/idea-atlas.git
cd idea-atlas
python3 build.py                 # ideas.json → fikir sayfaları + index
python3 -m http.server 8088      # http://127.0.0.1:8088/
```

Bağımlılık yok; Python 3.10+ yeter.

## Testler

```bash
python3 -m unittest discover -s tests -t . -v   # 5 test
```

## Sınırlar

- Puanlar öznel ağırlıklarla üretilir; pazar doğrulaması değildir.
- Rakip listesi 2026-12 itibarıyladır; link yoksa “doğrulanmadı” olarak kalır.
- Efor tahminleri tek kişilik MVP için kabataslaktır, taahhüt değildir.

## Lisans

MIT — bkz. [LICENSE](LICENSE).
Yazan: **Hüseyin Karaoğlu** — Kritik Altyapı ve Veri Merkezi Yöneticisi · 20+ yıl BT altyapı; 2018'den beri test ve devreye alma.

## Not

Bu bir niyet listesi değil, eleme dosyası. "Ele" kararı da bir sonuçtur: aynı işi yapan güçlü araç varsa
oraya emek vermek kayıptır. Her dosyanın sonunda risk maddesi var; risk gerçekleşirse puan düşer.
