# Görev bazlı yerel model değerlendirme

**Alan:** AI / LLM · **Puan:** 62.0/100 · **Karar:** İzle · **Efor:** ~7 gün

## Problem
Model seçimi 'hissediyorum' ile yapılıyor; görev bazlı ölçüm yok.

## Kim kullanır
Kendi modelini koşan ekipler

## Mevcut çözümler
- [promptfoo](https://www.promptfoo.dev/)
- [Ragas/DeepEval (liste)](https://agnost.ai/blog/llm-evaluation-frameworks/)
- [Inspect (liste)](https://www.cognee.ai/llm-agent-evaluation-tools)

## Boşluk
Araçlar var; 'tehlikeli hata' (para/emniyet) kategorisi ve Türkçe görev seti yok.

## MVP (ilk sürüm)
10 görevlik Türkçe set + tehlikeli hata sınıfı + maliyet/gecikme tablosu

## Talep / kanıt
- https://agnost.ai/blog/llm-evaluation-frameworks/

## Risk
Kalabalık alan; farklılaşma yalnız dil/veri setinden gelir.

## Puanlama
| Ölçüt | Puan (0-5) | Ağırlık |
|---|---|---|
| Talep | 3 | %30 |
| Farklılaşma | 2 | %25 |
| Düşük efor | 4 | %15 |
| Kişisel uyum | 4 | %20 |
| Kanıt gücü | 3 | %10 |
