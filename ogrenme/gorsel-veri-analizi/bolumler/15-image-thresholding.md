---
tip: bolum
bolum: 15
baslik: "Eşikleme"
hafta: "hafta 5-6"
ham: "jarvis/cc/film/gva-v1/senaryo-B.md, Bölüm 15 · Eşikleme"
durum: izlenmedi
son_teyit: 2026-11-29
---
# G15 · Eşikleme (Image thresholding)

## Tek cümle
Eşikleme her pikseli bir $T$ ile karşılaştırır; $T$ kullanıcıdan (global), yakın çevreden (adaptive) ya da histogramdan otomatik (Otsu) gelir (G15 c1, G15 c19).

## Tanımlar
- Eşikleme (thresholding): binary türde $T$'den büyükse 255, değilse 0 (G15 c1, G15 c2). Bkz. [[esikleme]].
- `cv2.threshold` iki şey döner: eşik ve görüntü (G15 c4).
- Beş tür: `THRESH_BINARY`, `THRESH_BINARY_INV`, `THRESH_TRUNC`, `THRESH_TOZERO`, `THRESH_TOZERO_INV` (G15 c6-c9).
- Adaptive threshold: her piksel için eşik yakın çevreden; `MEAN_C` ortalama, `GAUSSIAN_C` ağırlıklı ortalama (G15 c12, G15 c14).
- Otsu: sınıflar arası varyansı en büyük yapan $T$'yi seçer; iki tepeli histogramda iyi çalışır (G15 c16, G15 c18). Bkz. [[otsu-esikleme]].

## Formüller
- $I'(x,y) = 255$ eğer $I(x,y) > T$; $0$ eğer $I(x,y) \le T$ (G15 e1).
- Adaptive: $T$ = yerel ortalama $- C$ (G15 e3).
- Otsu: $\sigma_B^2(T) = \omega_0(T)\,\omega_1(T)\,[\mu_0(T) - \mu_1(T)]^2$ (G15 e4).

## Elle hesap
Girdi satırı `[30, 90, 127, 128, 160, 200, 250, 60]`, $T = 127$, maks 255 (G15 e2):

| tür | çıktı |
|---|---|
| `THRESH_BINARY` | 0 0 0 255 255 255 255 0 |
| `THRESH_BINARY_INV` | 255 255 255 0 0 0 0 255 |
| `THRESH_TRUNC` | 30 90 127 127 127 127 127 60 |
| `THRESH_TOZERO` | 0 0 0 128 160 200 250 0 |
| `THRESH_TOZERO_INV` | 30 90 127 0 0 0 0 60 |

127'ye eşit piksel eşik üstü sayılmaz: koşul büyüktür (G15 c10).

## Kod kalıpları ve ne döndürür
Kod K15a:
```python
img = cv2.imread("goruntu.jpg",
                 cv2.IMREAD_GRAYSCALE)
_, binary = cv2.threshold(
    img,
    127,
    255,
    cv2.THRESH_BINARY
)
```
Ne döndürür: `(eşik, görüntü)`; `_` eşiği atar, `binary` 0/255 görüntü (G15 c3, G15 c4).

Kod K15b:
```python
img = cv2.imread("sayfa.png",
                 cv2.IMREAD_GRAYSCALE)
_, global_ = cv2.threshold(
    img, 127, 255, cv2.THRESH_BINARY)
adaptive = cv2.adaptiveThreshold(
    img,
    255,
    cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
    cv2.THRESH_BINARY,
    21,
    5
)
```
Ne döndürür: global ve adaptive ikili görüntüler; 21 komşuluk boyutu, 5 eşikten çıkarılan $C$ (G15 c13).

Kod K15c:
```python
img = cv2.imread("madeni.png",
                 cv2.IMREAD_GRAYSCALE)
blur = cv2.GaussianBlur(img, (5, 5), 0)
threshold_value, otsu = cv2.threshold(
    blur,
    0,
    255,
    cv2.THRESH_BINARY + cv2.THRESH_OTSU
)
print("Otsu eşiği:", threshold_value)
```
Ne döndürür: Otsu'nun seçtiği eşik ve ikili görüntü; eşik sayısı senaryoda yazılı değil (G15 e4, G15 c17).

Karşılaştırma (G15 e5): global · kullanıcı belirler · homojen aydınlatma; adaptive · yerel hesaplanır · gölgeli belge; Otsu · histogramdan otomatik · iki sınıf belirgin.

## Sınav tuzakları
- `threshold` iki değer döner: eşik ve görüntü (G15 e1 sınav notu).
- `TRUNC` ikili maske üretmez (G15 c8).
- Eşiğe eşit piksel (127) binary'de 0 olur (G15 c10).
- Otsu'da eşik parametresine 0 yazılır; seçilen eşik ilk dönüş değeridir (G15 c17).
- Adaptive komşuluk boyutu tek sayı (G15 c13).
- Maske siyah-beyaz göründü diye doğru sayılmaz; nesnenin bütünlüğüne bakılır (G15 c20).

## Sonraki bölüme köprü
İkili görüntüden nesne sınırlarını ve şekil ölçülerini çıkarmak: [[16-contours-and-shape-descriptors]].

## Kavramlar
[[esikleme]] · [[otsu-esikleme]] · [[histogram]] · [[goruntu-maskesi]] · [[gaussian-filtre]]
