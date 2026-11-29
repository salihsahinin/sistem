---
tip: kavram
terim_en: "aliasing"
kaynak_bolumler: [G02, G07]
guven: orta
durum: filmden-izlendi
son_teyit: 2026-11-29
---
# Aliasing (aliasing)

## Tanım
Yetersiz örneklemenin ince desenleri yanlış ve geniş desenlere çevirmesidir (G02 c8).

## Sembol tablosu
| sembol | anlam |
|---|---|
| $f_s$ | örnekleme frekansı (G02 e4) |
| $f_{max}$ | sinyaldeki en yüksek frekans (G02 e4) |

## Çekirdek
- Belirtileri basamaklı kenarlar ve moiré desenleridir (G02 c9).
- Nyquist-Shannon koşulu: $f_s \ge 2 f_{max}$ (G02 e4, G02 c10).
- Küçültmede en yakın komşu tek piksel seçtiği için ince deseni bozar; `INTER_AREA` alan ortalamasıyla düzgün sonuç verir (G07 c15, G07 c16). Bkz. [[interpolasyon]].

## Kanonik örnek
Çapraz çizgili 512 x 512 desen `INTER_NEAREST` ile 64 x 64'e küçültülünce yanlış geniş çizgiler (moiré) görünür (G02 e4).

## Tuzaklar
- Küçültmede `INTER_NEAREST` kullanmak aliasing üretir (G07 e5).

## Bağlantılar
- Önkoşul: [[ornekleme-ve-nicemleme]]
- Bunu kullanan: [[interpolasyon]]
- Geçtiği bölümler: [[02-resolution-aspect-ratio-and-aliasing]] · [[07-image-scaling-and-interpolation]]
