# Ajan koşu denetim izi

**Alan:** AI / LLM · **Puan:** 65.0/100 · **Karar:** İzle · **Efor:** ~10 gün

## Problem
Ajan ne yaptı, hangi aracı çağırdı, hangi dosyayı değiştirdi? Kanıt dağınık.

## Kim kullanır
Ajan kullanan küçük ekipler; denetim isteyen kurumlar

## Mevcut çözümler
- [Langfuse](https://langfuse.com/)
- [AgentOps (liste)](https://www.splunk.com/en_us/blog/learn/best-agent-observability-platforms.html)

## Boşluk
Gözlemlenebilirlik var; 'denetim dosyası' (imzalı, değiştirilemez, olay bazlı) yok.

## MVP (ilk sürüm)
Ajan oturumundan JSONL olay kaydı + hash zinciri + tek sayfa rapor

## Talep / kanıt
- https://langfuse.com/

## Risk
Langfuse/AgentOps aynı boşluğu kapatırsa değer düşer.

## Puanlama
| Ölçüt | Puan (0-5) | Ağırlık |
|---|---|---|
| Talep | 4 | %30 |
| Farklılaşma | 2 | %25 |
| Düşük efor | 3 | %15 |
| Kişisel uyum | 4 | %20 |
| Kanıt gücü | 3 | %10 |
