# Karar kaydı — kurul sonrası

Tarih: 2026-12-16 · Girdi: [panel-raporu.md](panel-raporu.md) · Yöntem: 0,6 kendi + 0,4 kurul (hakem başına z-normalize).

## Ne yapıldı

| Fikir | Nihai | Karar | Neden |
|---|---|---|---|
| cx-pack | 84,2 | **İnşa edildi → `dc-commissioning-kit`** | Açık kaynak boşluk + çıktı dosya + saha dili; kurul "runbook-lint aynı CLI'da" dedi, birleştirildi. |
| ot-seg-check | 80,9 | **İnşa edildi** | Denetimde gösterilebilir çıktı; üç durumlu rapor + hash + feragat. |
| runbook-lint | 77,2 | dc-commissioning-kit içinde `lint` komutu | Aynı MOP domaini; ayrı repo bakım yükü. |
| cx-evidence | 76,3 | dc-commissioning-kit içinde `evidence` komutu | Kurul: "ayrı ürün değil, kanıt modülü." |
| capacity-whatif | 77,0 | Beklemede | Kurul: "açık kaynak var" iddiası yanlış; fark fiziksel darboğaz raporunda. |
| battery-lifecycle | 76,3 | Beklemede | Manuel veri girişi disiplini çözülmeden ölür. |

## Kurulun öldürdükleri (16)

En sert üç: `prompt-regress` (promptfoo'nun alt kümesi), `model-router` (LiteLLM + RouteLLM denendi),
`dcim-lite` (NetBox ücretsiz ve yeterli). AI kümesinin tamamı red team'i geçemedi (en yüksek 45).

## Doğrulanan testler

- `dc-commissioning-kit`: 7 test (YAML ayrıştırma, ITP çıktısı, kanıt CSV, lint kuralları, TODO kapısı).
- `ot-seg-check`: 6 test (politika ayrıştırma, üç durum sayımı, reddedilen akış gerekçesi,
  bilinmeyen zone, hash + feragat, uygunsuzda çıkış kodu 1).

## Sıradaki

`capacity-whatif` yalnız "fiziksel darboğaz" kapsamıyla ve örnek saha verisiyle; aksi hâlde
`battery-lifecycle` (test formu girişi) daha savunulabilir. İkisi de yeni kullanıcı görüşmesi ister.
