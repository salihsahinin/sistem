---
tip: kavram
terim_en: "NumPy array indexing"
kaynak_bolumler: [G05, G06, G07, G16]
guven: orta
durum: filmden-izlendi
son_teyit: 2026-11-29
---
# NumPy indeksleme (NumPy array indexing)

## Tanım
OpenCV'de görüntü bir NumPy dizisidir; piksel `img[y, x]` ile okunur ve yazılır: ilk indeks satır, ikinci sütun, indeks 0'dan başlar (G05 c2, G05 c6, G05 c7).

## Sembol tablosu
| ifade | anlam |
|---|---|
| `img.shape` | `(h, w)` gri, `(h, w, c)` renkli (G05 c10, G05 c20) |
| `img.dtype` | veri tipi; görüntüde `uint8` (G05 c4) |
| `img[y, x]` | satır $y$, sütun $x$ (P §4) |
| `img[y:y+h, x:x+w]` | `ROI` dilimi (G16 c19) |
| `img.copy()` | bağımsız kopya (G05 c23) |

## Çekirdek
- Orijin sol üst; $x$ sağa, $y$ aşağı artar; çizimde $(x, y)$, dizide `[y, x]` (G06 c3, G06 c4).
- shape önce yüksekliği verir; `cv2.resize` ise boyutu (genişlik, yükseklik) ister (G05 c11, G07 c17).
- `=` kopya üretmez; iki ad aynı diziyi gösterir (G05 c22).
- Yanlış dosya yolunda `imread` `None` döner (G05 c12).

## Kanonik örnek
```python
# K05b
import numpy as np
goruntu = np.zeros((5, 5), dtype=np.uint8)
goruntu[2, 3] = 200
print("Piksel değeri:", goruntu[2, 3])
```
Çıktı 200; hücre üçüncü satır, dördüncü sütundur (G05 e3, G05 c7). `K05g`'de `referans[0, 0] = 255` sonrası `orijinal[0, 0]` 255, `kopya[0, 0]` 0 (G05 e8).

## Tuzaklar
- `img[y, x]`: önce satır, sonra sütun (G05 e8 sınav notu).
- (w, h) ile shape (h, w) farkı (G07 e5 sınav notu).
- `ROI` dilimi önce satır: `img[y:y+h, x:x+w]` (G16 e6 sınav notu).

## Bağlantılar
- Önkoşul: [[piksel-ve-goruntu-matrisi]]
- Bunu kullanan: [[bgr-rgb-sirasi]] · [[uint8-tasmasi]] · [[ters-esleme]] · [[kontur]]
- Geçtiği bölümler: [[05-images-as-numpy-arrays]] · [[06-geometric-transformations-and-translation]] · [[07-image-scaling-and-interpolation]] · [[16-contours-and-shape-descriptors]]
