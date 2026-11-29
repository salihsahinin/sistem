---
tip: kavram
terim_en: "sharpening and unsharp masking"
kaynak_bolumler: [G13]
guven: orta
durum: izlenmedi
son_teyit: 2026-11-29
---
# Keskinleştirme (sharpening and unsharp masking)

## Tanım
Komşular arasındaki farkı büyüten işlemdir; unsharp masking bulanık kopyayı çıkarıp kalan ayrıntıyı geri ekler (G13 c22, G13 c25).

## Sembol tablosu
| sembol | anlam |
|---|---|
| $I_{blur}$ | Gaussian ile bulanıklaştırılmış kopya |
| $D$ | ayrıntı: $I - I_{blur}$ |
| $\alpha$ | ayrıntı katsayısı |

## Çekirdek
- Keskinleştirme çekirdeği: merkez 5, dört komşu -1, köşeler 0 (G13 e5, G13 c23).
- Unsharp: $I_{blur} = G_\sigma * I$, $D = I - I_{blur}$, $I_{sharp} = I + \alpha D$ (G13 e5).
- Açılım: $I + 0{,}5(I - I_{blur}) = 1{,}5\,I - 0{,}5\,I_{blur}$; bu yüzden `addWeighted(img, 1.5, blur, -0.5, 0)` (G13 e5, G13 c26).

## Kanonik örnek
```python
img = cv2.imread("goruntu.jpg")
blur = cv2.GaussianBlur(img, (0, 0),
                        sigmaX=2.0)
sharp = cv2.addWeighted(
    img, 1.5,
    blur, -0.5,
    0
)
```
(K13f) Burada $\alpha = 0{,}5$ (G13 e5 sınav notu).

## Tuzaklar
- `addWeighted(img, 1.5, blur, -0.5, 0)` ise alfa 0,5'tir, 1,5 değil (G13 e5 sınav notu).
- Yeni ayrıntı üretmez; gürültüyü de büyütür (G13 c27).
- `filter2D`'deki `-1` çıktı derinliği = girdi derinliği (G13 c24).

## Bağlantılar
- Önkoşul: [[konvolusyon]] · [[gaussian-filtre]]
- Geçtiği bölümler: [[13-filtering-and-convolution]]
