# Kurul raporu — 4 rol, 30 fikir

Kurul: saha/devreye alma · ürün-pazar · uyum-denetim · red team.
Nihai puan = 0,6 × kendi puanım + 0,4 × kurul puanı (kurul puanı hakem başına z-normalize edilir;
tabloda "ham → z" olarak görünür). Amaç fikirleri öldürmek değil,
**hangi fikrin tek kişiyle 2 haftada ayağa kalkacağını** ayıklamak.

## Sıralama

| # | Fikir | Alan | Kendi | Kurul (ham → z) | Nihai | Karar |
|---|---|---|---|---|---|---|
| 1 | [ITP/MOP/SOP kanıt paketi üreteci](ideas/cx-pack.md) | Devreye alma | 84.0 | 85 → 84.6 | **84.2** | build |
| 2 | [OT/IT segmentasyon denetçisi](ideas/ot-seg-check.md) | Güvenlik / Uyum | 79.0 | 68 → 83.8 | **80.9** | build |
| 3 | [Runbook/MOP tutarlılık denetçisi](ideas/runbook-lint.md) | Operasyon | 77.0 | 72 → 77.5 | **77.2** | pilot |
| 4 | [Kapasite what-if simülatörü](ideas/capacity-whatif.md) | Veri merkezi | 77.0 | 71 → 76.9 | **77.0** | pilot |
| 5 | [Kabul kanıt sicili (foto/imza/ölçüm)](ideas/cx-evidence.md) | Devreye alma | 77.0 | 68 → 75.2 | **76.3** | pilot |
| 6 | [UPS batarya ömür takibi](ideas/battery-lifecycle.md) | Veri merkezi | 80.0 | 60 → 70.8 | **76.3** | pilot |
| 7 | [DORA ICT tedarikçi kaydı](ideas/dora-register.md) | Güvenlik / Uyum | 68.0 | 55 → 86.9 | **75.6** | pilot |
| 8 | [Ajan koşu denetim izi](ideas/agent-audit.md) | AI / LLM | 65.0 | 45 → 89.1 | **74.6** | pilot |
| 9 | [Kanıt portfolyosu üreteci](ideas/portfolio-gen.md) | Kariyer | 72.0 | 56 → 75.2 | **73.3** | pilot |
| 10 | [CV iddia-kanıt denetçisi](ideas/claim-audit.md) | Kariyer | 72.0 | 54 → 73.8 | **72.7** | pilot |
| 11 | [İlan→beceri haritası](ideas/jd-skills.md) | Kariyer | 75.0 | 43 → 66.0 | **71.4** | izle |
| 12 | [24/72 saat olay sayacı ve bildirim paketi](ideas/incident-clock.md) | Güvenlik / Uyum | 63.0 | 64 → 80.9 | **70.2** | build |
| 13 | [Elektrik tarifesi / peak shaving planlayıcı](ideas/tou-optimizer.md) | Enerji | 63.0 | 47 → 79.7 | **69.7** | pilot |
| 14 | [CRA / SBOM hazırlık kontrolü](ideas/cra-sbom.md) | Güvenlik / Uyum | 60.0 | 46 → 78.8 | **67.5** | pilot |
| 15 | [Kritik yedek parça öngörüsü](ideas/spare-parts.md) | Operasyon | 70.0 | 46 → 63.1 | **67.2** | kill ⚠ |
| 16 | [Görev bazlı yerel model değerlendirme](ideas/ai-eval-kit.md) | AI / LLM | 62.0 | 27 → 74.2 | **66.9** | kill ⚠ |
| 17 | [NIS2 kapsam + gap sihirbazı](ideas/nis2-wizard.md) | Güvenlik / Uyum | 67.0 | 31 → 65.3 | **66.3** | kill ⚠ |
| 18 | [LLM iş yükü bütçe planlayıcı](ideas/llm-budget.md) | AI / LLM | 63.0 | 22 → 70.0 | **65.8** | kill ⚠ |
| 19 | [Bakım penceresi çakışma planlayıcı](ideas/change-calendar.md) | Veri merkezi | 65.0 | 27 → 61.7 | **63.7** | kill ⚠ |
| 20 | [Vardiya devir paketi](ideas/handover-kit.md) | Operasyon | 66.0 | 37 → 58.1 | **62.8** | kill ⚠ |
| 21 | [İlan bazlı mülakat soru bankası](ideas/interview-bank.md) | Kariyer | 63.0 | 37 → 61.7 | **62.5** | kill ⚠ |
| 22 | [Set-point / kWh etki modeli](ideas/cooling-model.md) | Enerji | 60.0 | 30 → 64.4 | **61.8** | kill ⚠ |
| 23 | [Küçük colo için DCIM-lite](ideas/dcim-lite.md) | Veri merkezi | 66.0 | 20 → 55.3 | **61.7** | kill ⚠ |
| 24 | [ISO 27001 kanıt klasörü](ideas/iso27-binder.md) | Güvenlik / Uyum | 56.0 | 34 → 68.0 | **60.8** | kill ⚠ |
| 25 | [RAG kalite denetçisi](ideas/rag-audit.md) | AI / LLM | 55.0 | 18 → 66.7 | **59.7** | kill ⚠ |
| 26 | [Maliyet-duyarlı model yönlendirici](ideas/model-router.md) | AI / LLM | 55.0 | 12 → 61.7 | **57.7** | kill ⚠ |
| 27 | [Bölge/rol ücret bandı](ideas/salary-map.md) | Kariyer | 60.0 | 22 → 51.1 | **56.4** | kill ⚠ |
| 28 | [SLA kredi hesaplayıcı](ideas/sla-credit.md) | Operasyon | 48.0 | 45 → 67.4 | **55.8** | kill ⚠ |
| 29 | [Tedarikçi refakat kaydı](ideas/vendor-access.md) | Operasyon | 55.0 | 29 → 53.7 | **54.5** | kill ⚠ |
| 30 | [Prompt regresyon dedektörü](ideas/prompt-regress.md) | AI / LLM | 45.0 | 8 → 58.3 | **50.3** | kill ⚠ |

## Kurulun yükselttikleri (+5 ve üzeri)

- **DORA ICT tedarikçi kaydı** (68.0 → 75.6): Alıcısı ve tarihi en net fikir; register'ı banka dosyalıyor, senin tarafın colo cevap paketi.
- **Ajan koşu denetim izi** (65.0 → 74.6): Dış baskı gerçek ama aynı işi yapan 4 açık kaynak proje 0-1 yıldızda; alıcı yok.
- **24/72 saat olay sayacı ve bildirim paketi** (63.0 → 70.2): Denetimde ilk soru 'ne zaman haberdar oldunuz'; mühürlü zaman çizelgesi gerçek kanıt.
- **Elektrik tarifesi / peak shaving planlayıcı** (63.0 → 69.7): Satılabilir hizmetin motoru: kendi sayaç verinizle imzalanabilir tasarruf rakamı.
- **CRA / SBOM hazırlık kontrolü** (60.0 → 67.5): CRA 2027 gerçek son tarih; kalan fark checklist raporu ve kopyalanabilir.
- **SLA kredi hesaplayıcı** (48.0 → 55.8): Deterministik hesap itiraz dosyasında işe yarar ama dar özellik.
- **Prompt regresyon dedektörü** (45.0 → 50.3): promptfoo CI regresyonu + llm-rubric veriyor; fikir onun alt kümesi.

## Kurulun düşürdükleri (−5 ve altı)

- yok

## Elenenler (kill)

- **Kritik yedek parça öngörüsü** — Veri yoksa model kurulamaz.
- **Görev bazlı yerel model değerlendirme** — Fark yalnız içerik; ürünleşecek şey yok.
- **NIS2 kapsam + gap sihirbazı** — Anket çıktısına kimse lisans ödemez.
- **LLM iş yükü bütçe planlayıcı** — Tek seferlik kullanım + sürekli veri bakımı.
- **Bakım penceresi çakışma planlayıcı** — Ağ etkisi: doldurulmazsa ürün boş.
- **Vardiya devir paketi** — ITSM tarafından yutulur; kanıt değeri yok.
- **İlan bazlı mülakat soru bankası** — İşveren tarafında yasaklı soru riski.
- **Set-point / kWh etki modeli** — Model hatasının bedeli müşterinin SLA'sı.
- **Küçük colo için DCIM-lite** — Geçiş maliyeti satın almayı öldürür.
- **ISO 27001 kanıt klasörü** — Otomasyonlu rakipler ve hazır kitlerle ikame.
- **RAG kalite denetçisi** — Değer kodda değil müşteri korpusunda = danışmanlık.
- **Maliyet-duyarlı model yönlendirici** — 7/24 proxy bakımı tek kişiyi bitirir.
- **Bölge/rol ücret bandı** — Yanlış bant yanıltıcı ticari uygulama iddiası.
- **SLA kredi hesaplayıcı** — Eksik/fazla kredi para kaybı.
- **Tedarikçi refakat kaydı** — KVKK ve fiziksel güvenlik riski tek kişilik araca verilmez.
- **Prompt regresyon dedektörü** — Sıfır savunma hattı.

## Kurul notları

4 rol, 30 fikir. Red team 6 AI fikrinin hiçbirini geçirmedi (en yüksek 45). Ürün hakemi puanlarının sistematik 10-20 düşük olduğunu belirtti; hakem başına z-normalizasyon uygulandı. Ortak bulgu: 'Talep/kanıt' alanlarında rakip URL'si var, talep kanıtı yok.

## Karar

Top 3: **ITP/MOP/SOP kanıt paketi üreteci**, **OT/IT segmentasyon denetçisi**, **Runbook/MOP tutarlılık denetçisi**.
Bu üçü için repo açılır; geri kalanlar `İzle`/`Ele` olarak dosyalarında kalır.
