---
tip: bolum
bolum: 12
baslik: "Renkli görüntü ve HSV segmentasyonu"
hafta: "hafta 5-6"
ham: "jarvis/cc/film/gva-v1/senaryo-A.md, Bölüm 12 · Renkli görüntü ve HSV segmentasyonu"
durum: izlenmedi
son_teyit: 2026-11-29
---
# G12 · Renkli görüntü ve `HSV` segmentasyonu (`HSV` color segmentation)

## Tek cümle
Görüntü `HSV`'ye çevrilir, `inRange` alt ve üst sınır arasındaki pikselleri beyaz yapar; kırmızı H şeridinin iki ucunda olduğu için iki aralık `bitwise_or` ile birleşir (G12 c6, G12 c9, G12 c10, G12 c13).

## Tanımlar
- `cv2.split` görüntüyü üç kanala böler; tek kanal rengi kesin söylemez, ışık da etkiler (G12 c2, G12 c4). Bkz. [[rgb-renk-uzayi]].
- `HSV` ton, doygunluk ve değeri ayırır; renk seçmek kolaylaşır (G12 c5). Bkz. [[hsv]].
- OpenCV'de H 0-179 (derecenin yarısı), S ve V 0-255 (G12 c7, G12 c8).
- `inRange`: sınırlar arasındaki piksel 255, dışı 0 (G12 c9). Bkz. [[goruntu-maskesi]].
- Eşikler evrensel değildir; kamera ve ışığa göre ayarlanır (G12 c14).

## Formüller
OpenCV $H$ = derece / 2 (G12 e2).

## Elle hesap
Tek piksel `inRange` denetimi (G12 e3):
- Kırmızı daire merkez pikseli: $0 \le H \le 10$, $100 \le S \le 255$, $80 \le V \le 255$ üçü de sağlanır → maske 255. Pikselin `HSV` sayıları senaryoda yazılı değil (çıktıdan alınır).
- Sarı elips merkez pikseli $(x = 350, y = 265)$: $H \approx 26$, aralık dışı → maske 0 (G12 e3, G12 c12).

## Kod kalıpları ve ne döndürür
```python
# K12a
import cv2
img = cv2.imread("sekiller.png")
rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
r, g, b = cv2.split(rgb)
```
Ne döndürür: üç tek kanallı gri görüntü; kırmızı daire R'de parlak, B'de koyu (G12 e1, G12 c3).

```python
# K12b
import cv2
img = cv2.imread("sekiller.png")
hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
print(hsv[110, 320])
```
Ne döndürür: kırmızı dairenin merkez pikselinin `[H S V]` üçlüsü (G12 e2); sayılar senaryoda yazılı değil.

```python
# K12c-1
import cv2
import numpy as np
img = cv2.imread("sekiller.png")
hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
lower_red_1 = np.array([0, 100, 80])
upper_red_1 = np.array([10, 255, 255])
lower_red_2 = np.array([170, 100, 80])
upper_red_2 = np.array([179, 255, 255])
```

```python
# K12c-2  girdi: img, hsv, lower_red_1, upper_red_1, lower_red_2, upper_red_2
mask1 = cv2.inRange(hsv, lower_red_1,
                    upper_red_1)
mask2 = cv2.inRange(hsv, lower_red_2,
                    upper_red_2)
mask = cv2.bitwise_or(mask1, mask2)
result = cv2.bitwise_and(img, img,
                         mask=mask)
```
Ne döndürür: `mask1`, `mask2`, birleşik `mask` (0/255) ve yalnız kırmızı nesnenin kaldığı `result` (G12 e3, G12 c13).

## Sınav tuzakları
- OpenCV'de H 0-179; S ve V 0-255 (G12 e2 sınav notu).
- Kırmızı iki aralık ister: [0, 10] ve [170, 179] (G12 e3, G12 c10).
- `img[110, 320]` satır 110, sütun 320'dir (bkz. [[numpy-indeksleme]]).

## Sonraki bölüme köprü
Piksel değerini tek başına değil komşularıyla birlikte değiştirmek: [[13-filtering-and-convolution]].

## Kavramlar
[[hsv]] · [[goruntu-maskesi]] · [[bgr-rgb-sirasi]] · [[rgb-renk-uzayi]] · [[esikleme]]
