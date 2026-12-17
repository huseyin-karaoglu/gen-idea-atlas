# Tartışma — 30 fikrin okunması

Bu dosya sıralamayı **savunur** ve nerede yanılabileceğimizi yazar. Amaç liste değil, karar.

## 1. Dört küme, dört farklı kader

**A. Kanıt ve uyum araçları** (cx-pack, cx-evidence, ot-seg-check, runbook-lint, dora-register)
Piyasada ya ticari ve pahalı (CxAlloy, GRC platformları) ya da hiç yok. Açık kaynak boşluğu gerçek.
Ortak özellik: **çıktı bir dosya** — denetimde gösterilebilir. Bu, "yaptım" demek yerine "buyur" demeyi
sağladığı için hem ürün hem mülakat malzemesi.

**B. Kapasite ve enerji** (capacity-whatif, battery-lifecycle, tou-optimizer, cooling-model)
Talep yüksek (EED raporlaması, PUE baskısı) ama **veri müşteride**. Araç tek başına satmaz; ya
danışmanlıkla ya da "ölçüm şablonu" olarak paketlenir. Bu kümede kazanç, aracın doğruluğundan çok
girdiyi kolaylaştırmasından gelir.

**C. AI gözlemlenebilirlik** (agent-audit, ai-eval-kit, rag-audit, prompt-regress, model-router)
En kalabalık küme: Langfuse, promptfoo, Ragas, LiteLLM. Hepsi iyi ve ücretsiz. Buraya girmek
"ben de yaptım" demektir. Tek savunulabilir fark: **Türkçe görev seti + tehlikeli hata sınıfı**
(para/emniyet hatası ayrı sayılsın). O da ürün değil, içerik.

**D. Kariyer araçları** (claim-audit, jd-skills, portfolio-gen, interview-bank)
Kendi hikâyene en yakın, ama müşterisi zor: iş arayanlar ödeme yapmıyor, İK ise "kanıt" istemiyor.
Bu küme **ürün olarak zayıf, vitrin olarak güçlü**: claim-audit fikri, kendi kanıt tabanının
ürünleşmiş hali; mülakatta anlatılması kolay.

## 2. İlk beş ve neden

1. **cx-pack** — açık kaynak boşluk + senin 20 yıllık saha dili + çıktı dosya. Üçü aynı anda.
2. **cx-evidence** — cx-pack'in kaçınılmaz ikizi; tek başına da satar (denetim kanıtı).
3. **capacity-whatif** — her DC yöneticisinin sorduğu soru; ticari araçlar ağır.
4. **battery-lifecycle** — NUT izler ama ömür/test geçmişi tutmaz; niş ve savunulabilir.
5. **ot-seg-check** — teknik, niş, "kanıt" üretir; satışı zor ama itibarı yüksek.

## 3. Elenenler ve gerekçesi

| Fikir | Neden ele |
|---|---|
| dcim-lite | NetBox + OpenDCIM + GLPI üçlüsü karşısında "daha basit" tek fark; savunulamaz. |
| llm-budget, vram | Hazır hesaplayıcılar var (llm.co, benchlm); ürünleşmez. |
| nis2-wizard | Ücretsiz araçlar (nisd2.eu, Cyberday, Advisera) pazarı doldurmuş. |
| salary-map | Veri lisansı ve doğruluk riski; yanlış rakam itibar yakar. |
| sla-credit, vendor-access | Mini-lab'da zaten var; ayrı ürün gereksiz. |

## 4. Karar kuralları (kill criteria)

- **İki hafta kuralı:** MVP'ye başladıktan sonra 14 gün içinde 3 gerçek kullanıcıyla konuşulmadıysa dur.
- **Tek cümle kuralı:** Rakip listesine bakıp "bizim farkımız şu" cümlesi kurulamıyorsa fikir elenir.
- **Kanıt kuralı:** "Talep var" cümlesi bir URL'ye dayanmıyorsa o fikir 5 puan üstünden 3'ü geçemez.
- **Bakım kuralı:** Yayımlanan araç 3 ayda bir güncelleme almıyorsa arşive taşınır (ölü repo, boş repodan kötüdür).

## 5. 90 gün planı

| Hafta | İş | Çıktı |
|---|---|---|
| 1 | cx-pack şablon seti (10 ITP + 5 MOP) | repo iskeleti + 15 şablon |
| 2 | YAML→PDF üretimi + 3 örnek proje | çalışan CLI |
| 3 | cx-evidence ile birleştir (kanıt alanı) | tek repo, iki modül |
| 4-5 | 5 devreye alma yöneticisiyle görüşme | kullanım notları + 2 vaka |
| 6 | İlk sürüm yayını + README + demo | GitHub Pages |
| 7-8 | capacity-whatif prototipi (tek dosya) | demo |
| 9-12 | Hangisi tuttuysa oraya yoğunlaş; diğerini arşivle | karar kaydı |

## 6. Ters kanıt — fikri ne değiştirir

- CxAlloy veya benzeri bir ticari oyuncu ücretsiz katman açarsa: cx-pack puanı 78 → 60.
- Langfuse "denetim dosyası" özelliği yayımlarsa: agent-audit elenir.
- NetBox'a basit güç/kapasite modülü gelirse: capacity-whatif puanı düşer.
- Türkiye'de veri merkezi sayısı beklenen büyümeyi yapmazsa: B kümesi tamamı 10 puan kaybeder.

## 7. Kişisel uyum notu

Mülakatta en iyi anlatılan üç fikir: **cx-pack** ("kabul kanıtını üreten aracı ben yazdım"),
**capacity-whatif** ("kapasite sorusunu ölçüyle yanıtlıyorum"), **claim-audit** ("CV'mdeki her cümle
kanıtlı"). Üçü de mevcut iş geçmişine yaslanıyor; uydurma hikâye gerektirmiyor.
