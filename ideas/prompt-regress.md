# Prompt regresyon dedektörü

**Alan:** AI / LLM · **Puan:** 45.0/100 · **Karar:** Ele · **Efor:** ~6 gün

## Problem
Prompt değişince hangi çıktıların bozulduğu görülmüyor.

## Kim kullanır
Prompt/agent geliştiren ekip

## Mevcut çözümler
- [promptfoo](https://www.promptfoo.dev/)
- [Langfuse eval](https://langfuse.com/docs)

## Boşluk
Diff/regresyon var; 'onaylı çıktı taban çizgisi' ve iş kuralı kontrolü zayıf.

## MVP (ilk sürüm)
Taban çizgisi + semantik diff + kural ihlali listesi

## Talep / kanıt
- https://www.promptfoo.dev/

## Risk
Doğrudan promptfoo ile çakışır.

## Puanlama
| Ölçüt | Puan (0-5) | Ağırlık |
|---|---|---|
| Talep | 2 | %30 |
| Farklılaşma | 1 | %25 |
| Düşük efor | 4 | %15 |
| Kişisel uyum | 3 | %20 |
| Kanıt gücü | 2 | %10 |
