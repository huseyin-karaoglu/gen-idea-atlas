# CRA / SBOM hazırlık kontrolü

**Alan:** Güvenlik / Uyum · **Puan:** 60.0/100 · **Karar:** Ele · **Efor:** ~6 gün

## Problem
CRA 2027'de ürün güvenliği şartları getiriyor; SBOM ve destek süresi hazır mı?

## Kim kullanır
Donanım/yazılım üreticisi KOBİ

## Mevcut çözümler
- [Syft (SBOM)](https://github.com/anchore/syft)

## Boşluk
SBOM üretimi var; CRA gereksinim eşlemesi ve boşluk raporu yok.

## MVP (ilk sürüm)
SBOM içe al + CRA madde kontrol listesi + boşluk raporu

## Talep / kanıt
- https://github.com/anchore/syft

## Risk
Düzenleme takvimi kayarsa talep gecikir.

## Puanlama
| Ölçüt | Puan (0-5) | Ağırlık |
|---|---|---|
| Talep | 2 | %30 |
| Farklılaşma | 4 | %25 |
| Düşük efor | 4 | %15 |
| Kişisel uyum | 3 | %20 |
| Kanıt gücü | 2 | %10 |
