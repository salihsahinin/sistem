---
tip: bolum
bolum: 7
baslik: "Ölçekleme ve interpolasyon"
hafta: "hafta 3-4"
ham: "jarvis/cc/film/gva-v1/senaryo-A.md, Bölüm 07 · Ölçekleme ve interpolasyon"
durum: filmden-izlendi
son_teyit: 2026-11-29
---
# G07 · Ölçekleme ve interpolasyon (Image scaling and interpolation)

## Tek cümle
Ölçekleme koordinatı katsayıyla çarpar; büyütmede yeni pikselin değeri interpolasyonla (en yakın, bilineer, bikübik), küçültmede `INTER_AREA` ile alan ortalamasından gelir (G07 c1, G07 c7, G07 c15).

## Tanımlar
- Ölçekleme (scaling): $s_x$ yatay, $s_y$ dikey katsayı; eşitse en-boy oranı korunur, değilse biçim bozulur (G07 c1, G07 c2).
- `cv2.resize` ile `fx`, `fy` katsayı olarak verilir (G07 c3).
- Ters eşleme hedef pikseli kaynakta iki hücre arasına düşürür (G07 c6). Bkz. [[ters-esleme]].
- Bilineer interpolasyon (bilinear interpolation): en yakın dört pikselin uzaklıkla ağırlıklı ortalaması; önce yatayda iki ara değer, sonra dikeyde tek sonuç (G07 c7, G07 c8, G07 c9). Bkz. [[interpolasyon]].
- En yakın komşu (nearest neighbor) tek pikseli kopyalar: hızlı, basamaklı; bikübik (bicubic) 4x4 komşu, daha keskin (G07 c12, G07 c13).
- Küçültmede `INTER_AREA` alan ortalaması alır; en yakın komşu ince deseni bozar (G07 c15, G07 c16).

## Formüller
- $x' = s_x x,\quad y' = s_y y$ (G07 e1).
- Kaynak koordinatı: $x = \frac{x' + 0{,}5}{s} - 0{,}5$ (G07 e3).
- $I(x,y) = \sum_{i=0}^{1}\sum_{j=0}^{1} w_{ij}\, I(x_i, y_j)$ (G07 e3).

## Elle hesap
Kaynak 4x4 dizi `a` (K07b), hedef 8x8, hedef hücre $(y = 1, x = 3)$, $s = 2$ (G07 e3):
1. $x = (3 + 0{,}5)/2 - 0{,}5 = 1{,}25$; $y = (1 + 0{,}5)/2 - 0{,}5 = 0{,}25$.
2. Dört komşu: (0,1)=20, (0,2)=30, (1,1)=60, (1,2)=70.
3. Yatay: üst $20 + 0{,}25 \cdot (30 - 20) = 22{,}5$; alt $60 + 0{,}25 \cdot (70 - 60) = 62{,}5$.
4. Dikey: $22{,}5 + 0{,}25 \cdot (62{,}5 - 22{,}5) = 32{,}5$.
5. OpenCV sabit noktalı hesapla tam sayı tutar: `b[1, 3]` = 32 (G07 e3, G07 c11).

## Kod kalıpları ve ne döndürür
```python
# K07a
import cv2
goruntu = cv2.imread("ornek.jpg")
buyutulmus = cv2.resize(
    goruntu,
    None,
    fx=1.5,
    fy=1.5,
    interpolation=cv2.INTER_CUBIC
)
print("Özgün:", goruntu.shape)
print("Yeni:", buyutulmus.shape)
```
Ne döndürür: iki shape; özgün 512 piksel, 1,5 katla 768 piksel (G07 c4).

```python
# K07b
import cv2
import numpy as np
a = np.array([
    [10, 20, 30, 40],
    [50, 60, 70, 80],
    [90, 100, 110, 120],
    [130, 140, 150, 160]], np.uint8)
b = cv2.resize(a, (8, 8),
    interpolation=cv2.INTER_LINEAR)
print(b[1, 3])
```
Ne döndürür: `32` (G07 e3).

```python
# K07c
import cv2
goruntu = cv2.imread("ornek.jpg")
parca = goruntu[90:154, 180:244]
yakin = cv2.resize(parca, (256, 256),
    interpolation=cv2.INTER_NEAREST)
cift = cv2.resize(parca, (256, 256),
    interpolation=cv2.INTER_LINEAR)
kubik = cv2.resize(parca, (256, 256),
    interpolation=cv2.INTER_CUBIC)
```
Ne döndürür: 64x64 parçanın üç büyütülmüş kopyası: basamaklı, yumuşak, daha keskin (G07 e4).

```python
# K07d
import cv2
goruntu = cv2.imread("tugla.png")
yakin = cv2.resize(goruntu, (64, 64),
    interpolation=cv2.INTER_NEAREST)
kucuk = cv2.resize(
    goruntu,
    (64, 64),
    interpolation=cv2.INTER_AREA
)
```
Ne döndürür: iki 64x64 küçültme; `INTER_NEAREST` deseni bozar, `INTER_AREA` düzgün (G07 e5).

## Sınav tuzakları
- `cv2.resize` boyutu (genişlik, yükseklik) ister; shape (h, w) döner (G07 e5 sınav notu, G07 c17).
- Etiket görüntüsünde `INTER_NEAREST`: ara değer üretmez (G07 e5 sınav notu, G07 c18).
- Bikübik gerçekte olmayan ayrıntıyı geri getirmez (G07 c14).
- Elle bilineer 32,5, OpenCV çıktısı 32 (G07 c11).

## Sonraki bölüme köprü
Ölçeklemenin yanında döndürme, aynalama ve nokta eşleşmesinden kurulan affine ve perspektif dönüşüm: [[08-rotation-flip-affine-and-perspective]].

## Kavramlar
[[interpolasyon]] · [[ters-esleme]] · [[affine-donusum]] · [[aliasing]]
