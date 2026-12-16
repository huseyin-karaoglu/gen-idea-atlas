# Maliyet-duyarlı model yönlendirici

**Alan:** AI / LLM · **Puan:** 55.0/100 · **Karar:** Ele · **Efor:** ~8 gün

## Problem
Her istek en pahalı modele gidiyor; ucuz model çoğu işi görebilir.

## Kim kullanır
API maliyeti yüksek ürünler

## Mevcut çözümler
- [LiteLLM](https://docs.litellm.ai/)
- [OpenRouter](https://openrouter.ai/)

## Boşluk
Yönlendirme var; kalite taban çizgisi ve otomatik geri düşüş ölçümü zayıf.

## MVP (ilk sürüm)
Kural + ölçümlü fallback + tasarruf raporu

## Talep / kanıt
- https://docs.litellm.ai/

## Risk
Altyapı ürünü; güven ve ölçek gerekir.

## Puanlama
| Ölçüt | Puan (0-5) | Ağırlık |
|---|---|---|
| Talep | 3 | %30 |
| Farklılaşma | 2 | %25 |
| Düşük efor | 3 | %15 |
| Kişisel uyum | 3 | %20 |
| Kanıt gücü | 3 | %10 |
