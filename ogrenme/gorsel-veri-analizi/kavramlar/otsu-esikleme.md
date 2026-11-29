---
tip: kavram
terim_en: "Otsu's thresholding"
kaynak_bolumler: [G15]
guven: orta
durum: izlenmedi
son_teyit: 2026-11-29
---
# Otsu eşikleme (Otsu's thresholding)

## Tanım
Histogramı iki sınıfa ayıran ve sınıflar arası varyansı en büyük yapan $T$'yi otomatik seçen eşiklemedir (G15 c15, G15 c16).

## Sembol tablosu
| sembol | anlam |
|---|---|
| $\omega_0(T), \omega_1(T)$ | eşiğin solu (sınıf 0) ve sağındaki (sınıf 1) piksel oranları [kaynak dışı açıklama] |
| $\mu_0(T), \mu_1(T)$ | iki sınıfın ortalamaları [kaynak dışı açıklama] |
| $\sigma_B^2(T)$ | sınıflar arası varyans (G15 e4) |

## Çekirdek
$$\sigma_B^2(T) = \omega_0(T)\,\omega_1(T)\,[\mu_0(T) - \mu_1(T)]^2$$
(G15 e4)
- İki tepeli histogramda iyi çalışır; aydınlatma değişiyorsa zorlanır (G15 c18).
- Önce Gaussian ile yumuşatmak senaryo kodunda yer alır (K15c).

## Kanonik örnek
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
(K15c) Seçilen eşik ilk dönüş değeridir; sayısı senaryoda yazılı değil (G15 c17).

## Tuzaklar
- Eşik parametresine 0 yazılır; Otsu onu yok sayıp kendi eşiğini seçer (G15 c17).
- Bayrak toplamla verilir: `cv2.THRESH_BINARY + cv2.THRESH_OTSU` (K15c).
- Gölgeli belgede adaptive threshold daha uygundur (G15 e5). Bkz. [[esikleme]].

## Bağlantılar
- Önkoşul: [[histogram]] · [[esikleme]] · [[gaussian-filtre]]
- Geçtiği bölümler: [[15-image-thresholding]]
