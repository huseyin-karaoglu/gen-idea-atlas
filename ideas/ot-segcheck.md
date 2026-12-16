# OT/IT segmentasyon denetçisi

**Alan:** Güvenlik / Uyum · **Puan:** 79.0/100 · **Karar:** Yap · **Efor:** ~7 gün

## Problem
BMS/SCADA'nın BT'den yalıtıldığı iddia ediliyor; kanıtı yok.

## Kim kullanır
Kritik tesis BT/OT güvenliği

## Mevcut çözümler
- [Nessus/ticari tarayıcı](https://www.tenable.com/)

## Boşluk
Tarayıcılar OT'de riskli; kural/firewall yapılandırmasından statik denetim yok.

## MVP (ilk sürüm)
Firewall/switch config + beklenen akış → fazla izin raporu

## Talep / kanıt
- Henüz doğrulanmış talep kanıtı yok (zayıf sinyal)

## Risk
Config formatları çok; başlangıçta tek üretici (Cisco/Aruba) hedeflenmeli.

## Puanlama
| Ölçüt | Puan (0-5) | Ağırlık |
|---|---|---|
| Talep | 4 | %30 |
| Farklılaşma | 5 | %25 |
| Düşük efor | 4 | %15 |
| Kişisel uyum | 4 | %20 |
| Kanıt gücü | 1 | %10 |
