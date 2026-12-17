# Repo adlandırma standardı — v1

Amaç: GitHub'da 9 repo yan yana geldiğinde hangisinin ne olduğu **ada bakarak** anlaşılsın.
Standart, portföy repoları için zorunlu; GitHub'ın zorunlu kıldığı iki istisna dışında.

## Biçim

```
<alan>-<konu>[-<tip>]
```

| Parça | Kural | Örnek |
|---|---|---|
| alan | 2–3 harf, sabit liste | `dc`, `ot`, `ai`, `ops`, `gen` |
| konu | 1–2 kelime, küçük harf, tire ile | `energy`, `field`, `commissioning`, `seg` |
| tip | opsiyonel; yoksa araç kendi başına anlaşılır | `kit`, `check`, `lab`, `atlas` |

**Alanlar:** `dc` veri merkezi / kritik tesis · `ot` endüstriyel kontrol ve OT güvenliği ·
`ai` LLM ve ajan sistemleri · `ops` IT operasyonu / ITSM · `gen` çok alanlı (alan bağımsız).

**Tipler:** `kit` üreteç/araç seti · `check` denetleyici (çıkış koduyla kapı) · `lab` çok araçlı
vitrin · `atlas` araştırma/koleksiyon.

## Kurallar

1. Tamamı küçük harf, ASCII; ayırıcı yalnız tire. Alt çizgi, boşluk, nokta yok.
2. En fazla 30 karakter. Sürüm numarası ada girmez (`-v2`, `-2027` yok); sürüm etiketle verilir.
3. Kişi adı ada girmez (sahip zaten URL'de). Fiil değil, **nesne** adı kullanılır.
4. Tek konu tek repo: aynı işi yapan ikinci repo açılacaksa önce mevcut repo'ya komut/modül olarak
   eklenir (ör. `lint`, `evidence` komutları `dc-commissioning-kit` içinde).
5. Yeniden adlandırma sonrası **her yerde** güncellenir: README, `pyproject.toml` Homepage,
   kişisel site, profil README, kanıt sicili, açık issue'lar. Eski URL'ye link bırakılmaz.

## Mevcut repolar (2026-12-17)

| Repo | Alan | Konu | Tip | Durum |
|---|---|---|---|---|
| `dc-energy-kit` | dc | energy | kit | uygun |
| `dc-field-kit` | dc | field | kit | uygun |
| `dc-commissioning-kit` | dc | commissioning | kit | uygun · eski ad: `cx-kit` |
| `ot-seg-check` | ot | seg | check | uygun · eski ad: `ot-segcheck` |
| `gen-tool-lab` | gen | tool | lab | uygun · eski ad: `mini-lab` |
| `gen-idea-atlas` | gen | idea | atlas | uygun · eski ad: `idea-atlas` |

## İstisnalar

- `huseyin-karaoglu.github.io` — GitHub kullanıcı sitesi; ad zorunlu.
- `huseyin-karaoglu` — GitHub profil README reposu; ad zorunlu.
- `company-os` — özel operasyon reposu, portföy dışı; adlandırma standardı kapsamı dışında.

## Neden bu standart

Alan öneki, işe alan kişinin 9 repoyu tararken "veri merkezi tarafı nerede" sorusunu tek bakışta
yanıtlar. Tip soneki, aynı alandaki iki artefaktı (üreteç mi, denetleyici mi) ayırır. Sürüm ve kişi
adının yasaklanması, rename sonrası ada bağımlı kırılmaları ve "hk-final-v2" türü çöpü engeller.
