---
tip: kavram
terim_en: "uint8 overflow and saturation"
kaynak_bolumler: [G09, G11, G14]
guven: orta
durum: kismen-izlendi
son_teyit: 2026-11-29
---
# uint8 taşması (uint8 overflow and saturation)

## Tanım
`uint8` yalnız 0-255 tutar; 255'i aşan NumPy sonucu başa sarar (taşma, overflow), `cv2.add` ise 255'te durdurur (doyma, saturation) (G09 c6, G09 c7, G11 c6).

## Sembol tablosu
| işlem | sonuç |
|---|---|
| NumPy `uint8` $a + b$ | $(a + b) - 256$ eğer $a + b > 255$ (G09 e3, G11 c5) |
| `cv2.add(a, b)` | $\min(a + b, 255)$ (G11 c6) |
| `np.clip(x, 0, 255)` | aralığa sınırlama (G09 c9) |

## Çekirdek
- Taşmada parlak piksel birden koyulaşır (G09 c8).
- Güvenli yol: geniş tipte (`int16`, `float32`) topla, `clip` ile 255'te durdur, sonra `uint8`'e dön (G09 c9).
- Negatif sonuç da `uint8`'de kaybolur; Sobel bu yüzden `CV_32F` ile koşar (G14 c10, G14 c12). Bkz. [[sobel]].

## Kanonik örnek
```python
# K09b
import numpy as np
a = np.array([250], dtype=np.uint8)
print(a + 20)
genis = a.astype(np.int16)
sonuc = np.clip(genis + 20, 0, 255)
print(sonuc.astype(np.uint8))
```
Çıktı `[14]` ($270 - 256$) ve `[255]` (G09 e3). İkinci örnek: $200 + 100$ NumPy'de 44, `cv2.add` ile 255 (K11a, G11 c5, G11 c6).

## Tuzaklar
- `uint8`: 250 + 20 = 14; önce `int16`, sonra `clip` (G09 e3 sınav notu).
- `a + b` taşar (44), `cv2.add` doyurur (255) (G11 e2 sınav notu).
- Plan tablosu "250 + 10" yazar; senaryo ve film "250 + 20" kullanır (senaryo-A Bölüm 09 notu).
- Bu kavramın ana ekranı bölüm 09'un 3. ekranıdır; Salih'in izlediği ilk 10 dakikaya düşüp düşmediği belli değil [?].

## Bağlantılar
- Önkoşul: [[numpy-indeksleme]] · [[piksel-ve-goruntu-matrisi]]
- Bunu kullanan: [[yogunluk-donusumu]] · [[goruntu-maskesi]] · [[sobel]] · [[keskinlestirme]]
- Geçtiği bölümler: [[09-intensity-transformations]] · [[11-image-arithmetic-and-masking]] · [[14-edge-detection]]
