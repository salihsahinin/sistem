---
tip: kavram
terim_en: "image mask"
kaynak_bolumler: [G11, G12, G15]
guven: orta
durum: izlenmedi
son_teyit: 2026-11-29
---
# Görüntü maskesi (image mask)

## Tanım
Hangi piksellerin işleme gireceğini söyleyen ikili görüntü: beyaz (sıfırdan farklı) seçer, siyah dışarıda bırakır (G11 c14, G11 c15).

## Sembol tablosu
| sembol | anlam |
|---|---|
| $M(x,y)$ | maske değeri (G11 e5) |
| $R(x,y)$ | maskelenmiş sonuç (G11 e5) |

## Çekirdek
$R(x,y) = I(x,y)$ eğer $M(x,y) \neq 0$, değilse $0$ (G11 e5).
- Bit düzeyinde işlemler: `bitwise_and`, `bitwise_or`, `bitwise_xor`, `bitwise_not` (G11 e5, G11 c13).
- Maske elle çizilebilir (`cv2.circle`), renk aralığından (`cv2.inRange`) ya da eşiklemeden üretilebilir (K11d, G12 c9, G15 c2).
- İki maske `bitwise_or` ile birleşir; `bitwise_and(img, img, mask=mask)` nesneyi keser (G12 c13).

## Kanonik örnek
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
Yalnız dairenin içi korunur (G11 c17).

## Tuzaklar
- Maske nesne bulmaz; yalnız seçim yapar (G11 c18).
- Maske siyah-beyaz göründü diye doğru sayılmaz (G15 c20).
- Maske iyileştirme (morfoloji) sınav kapsamı dışıdır; tabanda yok (P §1).

## Bağlantılar
- Önkoşul: [[uint8-tasmasi]] · [[hsv]]
- Bunu kullanan: [[esikleme]] · [[kontur]]
- Geçtiği bölümler: [[11-image-arithmetic-and-masking]] · [[12-hsv-color-segmentation]] · [[15-image-thresholding]]
