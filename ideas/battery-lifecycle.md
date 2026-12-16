# UPS batarya ömür takibi

**Alan:** Veri merkezi · **Puan:** 80.0/100 · **Karar:** Yap · **Efor:** ~7 gün

## Problem
Batarya testleri kağıtta; değişim ne zaman, hangi banka, kanıtı ne?

## Kim kullanır
Kritik tesis işletmesi

## Mevcut çözümler
- [NUT (izleme)](https://networkupstools.org/)
- [NUT deposu](https://github.com/networkupstools/nut)

## Boşluk
NUT anlık izler; kapasite testi geçmişi ve ömür tahmini tutmaz.

## MVP (ilk sürüm)
Test kaydı + direnç/kapasite eğrisi + değişim takvimi

## Talep / kanıt
- https://networkupstools.org/features.html

## Risk
Test verisi girişi manuel; benimsenme disiplin ister.

## Puanlama
| Ölçüt | Puan (0-5) | Ağırlık |
|---|---|---|
| Talep | 4 | %30 |
| Farklılaşma | 4 | %25 |
| Düşük efor | 4 | %15 |
| Kişisel uyum | 5 | %20 |
| Kanıt gücü | 2 | %10 |
