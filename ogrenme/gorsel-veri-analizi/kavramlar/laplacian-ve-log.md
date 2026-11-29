---
tip: kavram
terim_en: "Laplacian and Laplacian of Gaussian (LoG)"
kaynak_bolumler: [G14]
guven: orta
durum: izlenmedi
son_teyit: 2026-11-29
---
# Laplacian ve LoG (Laplacian and Laplacian of Gaussian)

## Tanım
Laplacian ikinci türevdir: değişimin nasıl değiştiğini ölçer; LoG önce Gaussian ile yumuşatıp sonra Laplacian alır (G14 c18, G14 c20).

## Sembol tablosu
| sembol | anlam |
|---|---|
| $\nabla^2 I$ | Laplacian |
| $G_\sigma * I$ | Gaussian ile yumuşatılmış görüntü |

## Çekirdek
- $\nabla^2 I = \frac{\partial^2 I}{\partial x^2} + \frac{\partial^2 I}{\partial y^2}$ (G14 e5).
- $\mathrm{LoG}(I) = \nabla^2 (G_\sigma * I)$ (G14 e5).
- İkinci türev gürültüye çok duyarlıdır; LoG bu yüzden önce yumuşatır (G14 c19, G14 c20).

## Kanonik örnek
```python
img = cv2.imread("goruntu.jpg",
                 cv2.IMREAD_GRAYSCALE)
lap = cv2.Laplacian(img, cv2.CV_32F,
                    ksize=3)
lap_display = cv2.convertScaleAbs(lap)
blur = cv2.GaussianBlur(img, (5, 5), 1.2)
log_result = cv2.Laplacian(
    blur, cv2.CV_32F, ksize=3)
display = cv2.convertScaleAbs(log_result)
```
(K14d)

## Tuzaklar
- Karşılaştırma tablosu (G14 e7): Laplacian ikinci türev, gürültüye duyarlı; LoG Gaussian + ikinci türev, sigma seçimi önemli.
- Çıktı float derinlikte alınır (`CV_32F`), gösterimde `convertScaleAbs` (K14d).

## Bağlantılar
- Önkoşul: [[sobel]] · [[gaussian-filtre]] · [[konvolusyon]]
- Geçtiği bölümler: [[14-edge-detection]]
