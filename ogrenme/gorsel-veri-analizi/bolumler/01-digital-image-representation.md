---
tip: bolum
bolum: 1
baslik: "Görüntü bir sayı tablosudur"
hafta: "hafta 2"
ham: "jarvis/cc/film/gva-v1/senaryo-A.md, Bölüm 01 · Görüntü bir sayı tablosudur"
durum: filmden-izlendi
son_teyit: 2026-11-29
---
# G01 · Görüntü bir sayı tablosudur (Digital image representation)

## Tek cümle
Dijital görüntü, örnekleme ve nicemleme ile süreklinden ayrığa çevrilmiş bir sayı matrisidir; 8 bitte her piksel 0-255 arasında bir sayıdır (G01 c6, G01 c13).

## Tanımlar
- Piksel (picture element): adreslenebilen en küçük örnek; gri görüntüde tek sayı taşır (G01 c2, G01 c3). Bkz. [[piksel-ve-goruntu-matrisi]].
- Konum satır ve sütunla yazılır: $I(120, 250)$ = 120. satır, 250. sütun (G01 c4).
- Gerçek görüntü sürekli $f(x,y)$, dijital görüntü ayrık $I[m,n]$ matrisidir (G01 c5, G01 c6).
- Örnekleme (sampling) konumu, nicemleme (quantization) değeri ayrıklaştırır (G01 c8, G01 c9). Bkz. [[ornekleme-ve-nicemleme]].
- Örnekleme uzaysal ayrıntıyı, nicemleme ton ayrıntısını belirler (G01 c11).
- Bit derinliği (bit depth) seviye sayısını belirler: $L = 2^b$ (G01 c12).
- 0 siyah, 128 orta gri, 255 beyaz; renkli pikselde üç sayı vardır, ör. `RGB` $[128, 65, 210]$ (G01 c14, G01 e4). Bkz. [[rgb-renk-uzayi]].

## Formüller
- Nicemleme hatası: $e(x,y) = f(x,y) - Q(f(x,y))$ (G01 e3, G01 c10).
- Seviye sayısı: $L = 2^b$ (G01 e4).

## Elle hesap
Bit derinliği tablosu (G01 e4):

| $b$ | $L = 2^b$ |
|---|---|
| 1 | 2 |
| 8 | 256 |
| 12 | 4.096 |
| 16 | 65.536 |

## Kod kalıpları ve ne döndürür
Bu bölümde kod bloğu yok; kod bölüm 05'te başlar.

## Sınav tuzakları
- Daha fazla bit tek başına daha iyi görüntü garantisi değildir (G01 c15).
- Örnekleme ile nicemleme karışmamalı: biri konum, biri değer (G01 c8, G01 c9; plan tepe kavramı, P §3).

## Sonraki bölüme köprü
Örnek sayısı (çözünürlük) azalınca ne olur ve yetersiz örnekleme neden yanlış desen üretir: [[02-resolution-aspect-ratio-and-aliasing]].

## Kavramlar
[[piksel-ve-goruntu-matrisi]] · [[ornekleme-ve-nicemleme]] · [[rgb-renk-uzayi]]
