---
tip: bolum
bolum: 11
baslik: "Görüntü aritmetiği ve maske"
hafta: "hafta 5-6"
ham: "jarvis/cc/film/gva-v1/senaryo-A.md, Bölüm 11 · Görüntü aritmetiği ve maske"
durum: izlenmedi
son_teyit: 2026-11-29
---
# G11 · Görüntü aritmetiği ve maske (Image arithmetic and masking)

## Tek cümle
Görüntüler aynı konumdaki pikseller arasında toplanır ve çıkarılır; NumPy `uint8` toplaması taşar (200 + 100 = 44), `cv2.add` doyurur (255) (G11 c2, G11 c5, G11 c6).

## Tanımlar
- İşlem aynı konumdaki pikseller arasında yapılır; boyut ve kanal sayısı aynı olmalı (G11 c2, G11 c3).
- NumPy `uint8` taşar; `cv2.add` doyurur (saturation): 255'i geçen 255'te kalır (G11 c5, G11 c6). Bkz. [[uint8-tasmasi]].
- `addWeighted` ağırlıklı toplar; son parametre $\gamma$ sabit parlaklık katkısı (G11 c9, G11 c10).
- `absdiff` mutlak fark; fark görüntüsünde yalnız değişen pikseller parlar (G11 c11, G11 c12).
- Bit düzeyinde işlemler: and, or, xor, not (G11 c13).
- Maske (mask): hangi piksellerin işleme gireceğini söyler; beyaz seçer, siyah dışarıda bırakır; nesne bulmaz (G11 c14, G11 c15, G11 c18). Bkz. [[goruntu-maskesi]].

## Formüller
- $C(x,y) = A(x,y) + B(x,y)$ (G11 e1).
- $C = \alpha A + \beta B + \gamma$ (G11 e3).
- $D = |A - B|$ (G11 e4).
- Maske (G11 e5): $R(x,y) = I(x,y)$ eğer $M(x,y) \neq 0$; $R(x,y) = 0$ eğer $M(x,y) = 0$.

## Elle hesap
$200 + 100$: NumPy $300 - 256 = 44$; OpenCV 255 (G11 e2, G11 c5).

## Kod kalıpları ve ne döndürür
```python
# K11a
import cv2
import numpy as np
a = np.array([[200]], dtype=np.uint8)
b = np.array([[100]], dtype=np.uint8)
print("NumPy:", a + b)
print("OpenCV:", cv2.add(a, b))
```
Ne döndürür: `NumPy: [[44]]`, `OpenCV: [[255]]` (G11 e2).

```python
# K11b
import cv2
a = cv2.imread("goruntu.jpg")
b = cv2.imread("tugla.png")
result = cv2.add(a, b)
blend = cv2.addWeighted(
    a, 0.7,
    b, 0.3,
    0
)
```
Ne döndürür: doymalı toplam ve %70 / %30 karışım (G11 e3, G11 c9).

```python
# K11c
import cv2
a = cv2.imread("gri.png",
               cv2.IMREAD_GRAYSCALE)
b = cv2.imread("gurultulu.png",
               cv2.IMREAD_GRAYSCALE)
difference = cv2.absdiff(a, b)
```
Ne döndürür: yalnız gürültü noktalarının parladığı fark görüntüsü (G11 e4).

```python
# K11d
import cv2
import numpy as np
img = cv2.imread("goruntu.jpg")
h, w = img.shape[:2]
mask = np.zeros((h, w), dtype=np.uint8)
center = (w // 2, h // 2)
radius = min(h, w) // 4
cv2.circle(mask, center, radius, 255,
           thickness=-1)
result = cv2.bitwise_and(img, img,
                         mask=mask)
```
Ne döndürür: yalnız merkezdeki dairenin içi korunmuş, dışı siyah görüntü (G11 c16, G11 c17).

## Sınav tuzakları
- `a + b` taşar (44), `cv2.add` doyurur (255) (G11 e2 sınav notu).
- Veri tipi sonucun kendisi kadar önemlidir (G11 c7).
- `thickness=-1` içi dolu daire çizer (G11 c16).

## Sonraki bölüme köprü
Maskeyi elle çizmek yerine renk aralığından üretmek: [[12-hsv-color-segmentation]].

## Kavramlar
[[goruntu-maskesi]] · [[uint8-tasmasi]] · [[histogram]]
