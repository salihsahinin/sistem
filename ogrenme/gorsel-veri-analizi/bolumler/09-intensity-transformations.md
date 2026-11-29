---
tip: bolum
bolum: 9
baslik: "Yoğunluk dönüşümleri"
hafta: "hafta 3-4"
ham: "jarvis/cc/film/gva-v1/senaryo-A.md, Bölüm 09 · Yoğunluk dönüşümleri"
durum: kismen-izlendi
son_teyit: 2026-11-29
---
# G09 · Yoğunluk dönüşümleri (Intensity transformations)

## Tek cümle
Yoğunluk dönüşümü her pikselin değerini bir $T$ kuralıyla değiştirir; `uint8` 255'i aşınca başa sardığı için önce geniş tipe çevrilir, sonra `np.clip` ile sınırlanır (G09 c1, G09 c6, G09 c9).

## Tanımlar
- Yoğunluk dönüşümü (intensity transformation): $g = T(f)$; geometri değişmez, yalnız parlaklık ve kontrast değişir (G09 c1, G09 c2). Bkz. [[yogunluk-donusumu]].
- Parlaklık: her piksele sabit $\beta$ eklenir; histogram $\beta$ kadar sağa kayar (G09 c3, G09 c5). Bkz. [[histogram]].
- Taşma (overflow): `uint8` 255'ten büyük sayı tutamaz; $250 + 20$ başa sarar ve 14 olur (G09 c6, G09 c7, G09 c8). Bkz. [[uint8-tasmasi]].
- Kontrast: $g = \alpha f + \beta$; $\alpha$ büyükse farklar açılır, çok yüksek kontrastta açık bölgeler 255'te doyar (G09 c10, G09 c11, G09 c12).
- `convertScaleAbs` aynı işi yapar ama mutlak değer alıp `uint8`'e çevirir (G09 c13).
- Negatif: $255 - I$ (G09 c14).
- Log dönüşümü koyu tonları açar, parlakları sıkıştırır; `np.log1p` sıfırda logaritma sorununu önler (G09 c16, G09 c17).
- Gamma: $I^\gamma$; $\gamma < 1$ orta tonları aydınlatır, $\gamma > 1$ karartır; `cv2.LUT` 256 değerlik tabloyu uygular (G09 c19, G09 c20, G09 c21).
- Min-max normalizasyon: en küçüğü $a$'ya, en büyüğü $b$'ye taşır (G09 c22).

## Formüller
- $g(x,y) = T\big(f(x,y)\big)$ (G09 e1).
- $g = \alpha f + \beta$ (G09 e4).
- $I' = 255 - I$, $s = c\log(1 + r)$ (G09 e5).
- $I' = I^{\gamma}$ (G09 e6).
- $I' = a + \frac{I - I_{min}}{I_{max} - I_{min}}(b - a)$ (G09 e7).
- Taşma: $250 + 20 = 270 \to 270 - 256 = 14$ (G09 e3).

## Elle hesap
- $\beta = 30$: 100 → 130 (G09 e1).
- Taşma: `uint8` 250 + 20 = 14; `int16` ve `clip` ile 255 (G09 e3).
- Negatif: 40 → 215, 200 → 55 (G09 e5, G09 c15).
- Min-max: 70-159 aralığı 0-255'e yayılır (G09 e7, G09 c23).

## Kod kalıpları ve ne döndürür
```python
# K09a
import cv2
import numpy as np
gri = cv2.imread("ornek.jpg",
                 cv2.IMREAD_GRAYSCALE)
beta = 30
sonuc = np.clip(
    gri.astype(np.int16) + beta,
    0,
    255
).astype(np.uint8)
```
Ne döndürür: 30 birim aydınlatılmış `uint8` görüntü; histogram 30 birim sağa kayar (G09 e2).

```python
# K09b
import numpy as np
a = np.array([250], dtype=np.uint8)
print(a + 20)
genis = a.astype(np.int16)
sonuc = np.clip(genis + 20, 0, 255)
print(sonuc.astype(np.uint8))
```
Ne döndürür: `[14]` ve `[255]` (G09 e3).

```python
# K09c  girdi: gri
alpha = 1.2
beta = 25
sonuc = np.clip(
    alpha * gri.astype(np.float32) + beta,
    0,
    255
).astype(np.uint8)
```
Ne döndürür: kontrastı ve parlaklığı artmış `uint8` görüntü; tek satırlık karşılığı `cv2.convertScaleAbs(gri, alpha=1.2, beta=25)` (G09 e4).

```python
# K09d
import cv2
import numpy as np
img = cv2.imread("goruntu.jpg",
                 cv2.IMREAD_GRAYSCALE)
negative = 255 - img
img_float = img.astype(np.float32)
log_img = np.log1p(img_float)
log_img = cv2.normalize(
    log_img, None, 0, 255, cv2.NORM_MINMAX
)
log_img = log_img.astype(np.uint8)
```
Ne döndürür: negatif ve 0-255'e normalize edilmiş log görüntü (G09 e5, G09 c18).

```python
# K09e
import cv2
import numpy as np
img = cv2.imread("goruntu.jpg")
gamma = 0.7
table = np.array([
    ((i / 255.0) ** gamma) * 255
    for i in range(256)
]).astype(np.uint8)
corrected = cv2.LUT(img, table)
```
Ne döndürür: $\gamma = 0{,}7$ ile orta tonları aydınlanmış görüntü (G09 e6).

```python
# K09f
import cv2
img = cv2.imread("dusuk_kontrast.png",
                 cv2.IMREAD_GRAYSCALE)
normalized = cv2.normalize(
    img,
    None,
    alpha=0,
    beta=255,
    norm_type=cv2.NORM_MINMAX
)
print(img.min(), img.max())
print(normalized.min(), normalized.max())
```
Ne döndürür: `70 159` ve `0 255` (G09 e7).

## Sınav tuzakları
- `uint8`: 250 + 20 = 14; önce `int16`, sonra `clip` (G09 e3 sınav notu).
- Tek bir aşırı piksel min ve maksı bozabilir (G09 c24).
- Normalizasyon olmayan ayrıntıyı ortaya çıkarmaz (G09 c25).
- Plan tablosu taşma örneğini "250 + 10" yazar, senaryo kaynak slaytı izleyip "250 + 20 = 270" kullanır (senaryo-A Bölüm 09 notu).

## Sonraki bölüme köprü
Histogramı kaydırmak yerine yeniden dağıtmak: [[10-histogram-equalization-and-clahe]].

## Kavramlar
[[yogunluk-donusumu]] · [[uint8-tasmasi]] · [[histogram]]
