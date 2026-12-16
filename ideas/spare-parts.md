# Kritik yedek parça öngörüsü

**Alan:** Operasyon · **Puan:** 70.0/100 · **Karar:** Pilot · **Efor:** ~5 gün

## Problem
Hangi parçadan kaç adet tutulmalı? Karar hisse dayalı.

## Kim kullanır
DC işletme, satın alma

## Mevcut çözümler
- [Ticari EAM](https://www.ibm.com/products/maximo)

## Boşluk
EAM var; tedarik süresi × arıza hızı hesabı açık kaynak değil.

## MVP (ilk sürüm)
Parça listesi + MTBF + tedarik süresi → stok seviyesi

## Talep / kanıt
- Henüz doğrulanmış talep kanıtı yok (zayıf sinyal)

## Risk
Veri girişi; müşteri disiplini gerekir.

## Puanlama
| Ölçüt | Puan (0-5) | Ağırlık |
|---|---|---|
| Talep | 3 | %30 |
| Farklılaşma | 3 | %25 |
| Düşük efor | 5 | %15 |
| Kişisel uyum | 5 | %20 |
| Kanıt gücü | 1 | %10 |
