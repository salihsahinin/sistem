---
tip: kavram
terim_en: "Gaussian filter"
kaynak_bolumler: [G13, G14, G15]
guven: orta
durum: izlenmedi
son_teyit: 2026-11-29
---
# Gaussian filtre (Gaussian filter)

## Tanım
Merkeze büyük, uzağa küçük ağırlık veren, ağırlıkları Gauss çanından gelen yumuşatma filtresidir (G13 c10).

## Sembol tablosu
| sembol | anlam |
|---|---|
| $\sigma$ | standart sapma; büyüdükçe çan genişler (G13 c11) |
| `sigmaX` | yatay standart sapma (G13 c11) |
| `(5, 5)` | çekirdek genişliği ve yüksekliği (G13 c8) |

## Çekirdek
$$G(x,y) = \frac{1}{2\pi\sigma^2} e^{-\frac{x^2+y^2}{2\sigma^2}}$$
(G13 e2)
- Rastgele gürültüde güçlü (G13 e4).
- Kenar algılamadan önce gürültüyü azaltmak için kullanılır: LoG'de, Canny'de, Otsu öncesinde (G13 c12, G14 c20, K14e, K15c).
- Unsharp masking'de bulanık kopyayı üretir (K13f). Bkz. [[keskinlestirme]].

## Kanonik örnek
```python
img = cv2.imread("goruntu.jpg")
gaussian = cv2.GaussianBlur(
    img,
    (5, 5),
    sigmaX=1.2
)
```
(K13b) Çekirdek ağırlıkları `cv2.getGaussianKernel(5, 1.2)` dış çarpımından: merkez büyük, köşe küçük (G13 e2).

## Tuzaklar
- Çekirdek boyutu pozitif tek sayı (G13 e2 sınav notu).
- `(0, 0)` boyut verilirse boyut `sigmaX`'ten hesaplanır (K13f'de kullanılır; açıklama [kaynak dışı]).

## Bağlantılar
- Önkoşul: [[konvolusyon]]
- Bunu kullanan: [[canny]] · [[laplacian-ve-log]] · [[keskinlestirme]] · [[otsu-esikleme]]
- Geçtiği bölümler: [[13-filtering-and-convolution]] · [[14-edge-detection]] · [[15-image-thresholding]]
