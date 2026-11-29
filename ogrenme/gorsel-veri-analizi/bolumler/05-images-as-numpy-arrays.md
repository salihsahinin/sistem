---
tip: bolum
bolum: 5
baslik: "Python'da görüntü bir NumPy dizisidir"
hafta: "hafta 3-4"
ham: "jarvis/cc/film/gva-v1/senaryo-A.md, Bölüm 05 · Python'da görüntü bir NumPy dizisidir"
durum: filmden-izlendi
son_teyit: 2026-11-29
---
# G05 · Python'da görüntü bir NumPy dizisidir (Images as NumPy arrays)

## Tek cümle
OpenCV görüntüyü `uint8` NumPy dizisi olarak, renkli görüntüyü `BGR` sırasıyla okur; piksel `img[y, x]` ile, önce satır sonra sütun adreslenir (G05 c2, G05 c4, G05 c14, P §4).

## Tanımlar
- Kurulum: `python -m pip install opencv-python numpy matplotlib` (G05 e1, G05 c1).
- OpenCV'de görüntü NumPy dizisidir; `shape` boyutu, `dtype` veri tipini verir; `uint8` = 0-255 (G05 c2, G05 c4). Bkz. [[numpy-indeksleme]].
- `goruntu[2, 3]`: ilk indeks satır, ikinci sütun; indeks 0'dan başlar, yani üçüncü satır ve dördüncü sütun (G05 c6, G05 c7).
- Renkli görüntünün shape'i üç sayı: yükseklik, genişlik, kanal (G05 c10, G05 c11).
- Dosya yolu yanlışsa `imread` hata vermez, `None` döner (G05 c12).
- OpenCV `BGR` okur, Matplotlib `RGB` bekler (G05 c14, G05 c15). Bkz. [[bgr-rgb-sirasi]].
- Gri görüntünün shape'i iki sayıdır (G05 c20).
- `=` kopya üretmez, iki ad aynı diziyi gösterir; bağımsız kopya `copy()` (G05 c22, G05 c23).

## Formüller
Bu bölümde formül yok.

## Elle hesap
`BGR` ile `RGB`: piksel (100, 100) için iki üçlünün ilk ve üçüncü sayısı yer değiştirir (G05 e5, G05 c16). Sayısal üçlü senaryoda yazılı değil.

## Kod kalıpları ve ne döndürür
```python
# K05a
import numpy as np
gri = np.zeros((4, 5), dtype=np.uint8)
print(gri)
print("Boyut:", gri.shape)
print("Veri tipi:", gri.dtype)
```
Ne döndürür: 4 satır 5 sütun sıfır dizisi, boyut `(4, 5)`, tip `uint8` (G05 e2, G05 c3, G05 c4).

```python
# K05b
import numpy as np
goruntu = np.zeros((5, 5), dtype=np.uint8)
goruntu[2, 3] = 200
print("Piksel değeri:", goruntu[2, 3])
```
Ne döndürür: `200` (G05 e3).

```python
# K05c
import cv2
goruntu = cv2.imread("ornek.jpg")
print("Dizi boyutu:", goruntu.shape)
print("Yükseklik:", goruntu.shape[0])
print("Genişlik:", goruntu.shape[1])
print("Kanal sayısı:", goruntu.shape[2])
```
Ne döndürür: `(yükseklik, genişlik, kanal)`; sayılar senaryoda yazılı değil (G05 e4).

```python
# K05d
import cv2
bgr = cv2.imread("ornek.jpg")
rgb = cv2.cvtColor(bgr, cv2.COLOR_BGR2RGB)
print(bgr[100, 100], rgb[100, 100])
```
Ne döndürür: aynı pikselin iki üçlüsü; ilk ve son sayı yer değiştirmiş (G05 c16).

```python
# K05e
import cv2
gri = cv2.imread(
    "ornek.jpg",
    cv2.IMREAD_GRAYSCALE
)
renkli = cv2.imread("ornek.jpg")
gri2 = cv2.cvtColor(renkli,
                    cv2.COLOR_BGR2GRAY)
print(gri.shape, gri2.shape)
```
Ne döndürür: iki tane iki sayılı shape (G05 e6, G05 c20).

```python
# K05f
import cv2
gri = cv2.imread("ornek.jpg",
                 cv2.IMREAD_GRAYSCALE)
basarili = cv2.imwrite("ornek_gri.png", gri)
print("Kaydetme başarılı mı?", basarili)
```
Ne döndürür: `True` (G05 c21).

```python
# K05g
import numpy as np
orijinal = np.zeros((4, 4), dtype=np.uint8)
referans = orijinal
kopya = orijinal.copy()
referans[0, 0] = 255
print("Orijinal:", orijinal[0, 0])
print("Kopya:", kopya[0, 0])
```
Ne döndürür: `Orijinal: 255`, `Kopya: 0` (G05 e8).

## Sınav tuzakları
- OpenCV `BGR` okur, Matplotlib `RGB` bekler; çözüm `cv2.cvtColor(..., cv2.COLOR_BGR2RGB)` (G05 e5, G05 c17).
- `img[y, x]`: önce satır, sonra sütun (G05 e8).
- shape önce yüksekliği verir (G05 c11).
- Yanlış yolda `imread` sessizce `None` döner (G05 c12).
- `referans = orijinal` kopya değildir (G05 c22).

## Sonraki bölüme köprü
Dizi indeksleri koordinat olunca piksellerin yerini değiştiren dönüşümler gelir: [[06-geometric-transformations-and-translation]].

## Kavramlar
[[numpy-indeksleme]] · [[bgr-rgb-sirasi]] · [[piksel-ve-goruntu-matrisi]] · [[rgb-renk-uzayi]]
