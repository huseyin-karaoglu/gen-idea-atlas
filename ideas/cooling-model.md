# Set-point / kWh etki modeli

**Alan:** Enerji · **Puan:** 60.0/100 · **Karar:** Ele · **Efor:** ~8 gün

## Problem
'1 °C düşürürsek ne olur?' sorusu ölçümsüz yanıtlanıyor.

## Kim kullanır
DC işletme, enerji sorumlusu

## Mevcut çözümler
- [ASHRAE rehberi](https://www.ashrae.org/)

## Boşluk
Rehber var; tesise özel hızlı model/hesap yok.

## MVP (ilk sürüm)
Basit ısı dengesi + kWh/°C katsayısı + uyarı

## Talep / kanıt
- Henüz doğrulanmış talep kanıtı yok (zayıf sinyal)

## Risk
Model hatası yanlış karar üretir; belirsizlik açık yazılmalı.

## Puanlama
| Ölçüt | Puan (0-5) | Ağırlık |
|---|---|---|
| Talep | 3 | %30 |
| Farklılaşma | 3 | %25 |
| Düşük efor | 3 | %15 |
| Kişisel uyum | 4 | %20 |
| Kanıt gücü | 1 | %10 |
