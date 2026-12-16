# Runbook/MOP tutarlılık denetçisi

**Alan:** Operasyon · **Puan:** 77.0/100 · **Karar:** Pilot · **Efor:** ~5 gün

## Problem
MOP'larda eksik rollback, sahipsiz adım, belirsiz kriter var.

## Kim kullanır
İşletme/kalite yöneticisi

## Mevcut çözümler
- [Markdown linter](https://github.com/DavidAnson/markdownlint)

## Boşluk
Metin linter var; 'operasyonel eksik' (rollback, checkpoint, sahip) denetimi yok.

## MVP (ilk sürüm)
MOP şablonu + kural seti + eksik raporu

## Talep / kanıt
- https://icarusops.com/data-center-mop-guide/

## Risk
Küçük araç; danışmanlıkla anlam kazanır.

## Puanlama
| Ölçüt | Puan (0-5) | Ağırlık |
|---|---|---|
| Talep | 3 | %30 |
| Farklılaşma | 4 | %25 |
| Düşük efor | 5 | %15 |
| Kişisel uyum | 5 | %20 |
| Kanıt gücü | 2 | %10 |
