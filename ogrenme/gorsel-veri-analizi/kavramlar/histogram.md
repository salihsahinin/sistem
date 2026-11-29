---
tip: kavram
terim_en: "image histogram"
kaynak_bolumler: [G04, G10, G20]
guven: orta
durum: filmden-izlendi
son_teyit: 2026-11-29
---
# Histogram (image histogram)

## Tanım
$h(k)$, değeri $k$ olan piksel sayısıdır; 8 bit gri görüntüde 256 kutu vardır (G04 c9, G10 c2).

## Sembol tablosu
| sembol | anlam |
|---|---|
| $h(k) = n_k$ | $k$ değerli piksel sayısı (G04 e4) |
| $H(k) = \sum_{i=0}^{k} h(i)$ | kümülatif histogram (G10 e2) |

## Çekirdek
- Sola yığılma koyu, sağa yığılma parlak, dar dağılım düşük kontrast (G04 c10, G04 c11).
- Histogram dağılımı verir, piksellerin yerini vermez (G04 c12, G10 c3).
- Kümülatif histogramın son değeri toplam piksel sayısıdır (G10 c7).
- `cv2.calcHist` parametreleri: görüntü listesi, kanal, maske, kutu sayısı, aralık `[0, 256]` (K10a, G10 c4).
- Parlaklık eklemek histogramı sağa kaydırır (G09 c5).

## Kanonik örnek
`dusuk_kontrast.png` (512 x 512): `cdf[-1]` = 262144.0 (K10a, G10 c7). Aynı histogramlı iki 4x4 görüntü (A, B) farklı dokuya sahip (G20 e1).

## Tuzaklar
- Aralık `[0, 256]`: 256 dahil değil (G10 c5).
- Histogram konumu bilmediği için doku için `GLCM` gerekir (G20 c5). Bkz. [[glcm]].

## Bağlantılar
- Önkoşul: [[piksel-ve-goruntu-matrisi]]
- Bunu kullanan: [[histogram-esitleme]] · [[otsu-esikleme]] · [[lbp]] · [[glcm]] · [[yogunluk-donusumu]]
- Geçtiği bölümler: [[04-image-file-formats-and-basic-properties]] · [[10-histogram-equalization-and-clahe]] · [[20-texture-analysis-and-glcm]]
