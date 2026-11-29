---
tip: kavram
terim_en: "thresholding"
kaynak_bolumler: [G15, G16, G22]
guven: orta
durum: izlenmedi
son_teyit: 2026-11-29
---
# Eşikleme (thresholding)

## Tanım
Her pikseli bir $T$ değeriyle karşılaştırıp ikili (ya da kırpılmış) görüntü üretmektir; binary türde $T$'den büyükse 255, değilse 0 (G15 c1, G15 c2).

## Sembol tablosu
| sabit | eşik üstü / altı (G15 e2) |
|---|---|
| `THRESH_BINARY` | 255 / 0 |
| `THRESH_BINARY_INV` | 0 / 255 |
| `THRESH_TRUNC` | $T$ / aynen |
| `THRESH_TOZERO` | aynen / 0 |
| `THRESH_TOZERO_INV` | 0 / aynen |

## Çekirdek
- $I'(x,y) = 255$ eğer $I > T$, $0$ eğer $I \le T$ (G15 e1).
- `cv2.threshold` `(eşik, görüntü)` döner (G15 c4).
- Adaptive threshold eşiği her piksel için yakın çevreden alır: $T$ = yerel ortalama $- C$; `MEAN_C` ya da `GAUSSIAN_C` (G15 e3, G15 c12, G15 c14).
- Otsu eşiği histogramdan seçer (G15 c15). Bkz. [[otsu-esikleme]].
- Eşikleme `findContours` öncesinin zorunlu adımıdır (G16 c2). Bkz. [[kontur]].

## Kanonik örnek
Satır `[30, 90, 127, 128, 160, 200, 250, 60]`, $T = 127$ (G15 e2): `THRESH_BINARY` → `0 0 0 255 255 255 255 0`; `THRESH_TRUNC` → `30 90 127 127 127 127 127 60`; `THRESH_TOZERO` → `0 0 0 128 160 200 250 0`.
Adaptive (K15b): `cv2.adaptiveThreshold(img, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C, cv2.THRESH_BINARY, 21, 5)`; 21 komşuluk (tek sayı), 5 sabit $C$ (G15 c13).

## Tuzaklar
- `threshold` iki değer döner: eşik ve görüntü (G15 e1 sınav notu).
- Koşul "büyüktür": 127 = $T$ olan piksel binary'de 0 (G15 c10).
- `TRUNC` ikili maske üretmez (G15 c8).
- Eşikleme yanlışsa konturlar da yanlıştır (G16 c14).

## Bağlantılar
- Önkoşul: [[histogram]] · [[goruntu-maskesi]]
- Bunu kullanan: [[otsu-esikleme]] · [[kontur]]
- Geçtiği bölümler: [[15-image-thresholding]] · [[16-contours-and-shape-descriptors]] · [[22-applications-and-exam-summary]]
