---
tip: kavram
terim_en: "median filter"
kaynak_bolumler: [G13]
guven: orta
durum: izlenmedi
son_teyit: 2026-11-29
---
# Median filtre (median filter)

## Tanım
Komşuluktaki değerleri sıralayıp ortadakini seçen filtredir (G13 c13).

## Sembol tablosu
| parametre | anlam |
|---|---|
| `ksize` (ör. 5) | çekirdek boyutu; tek ve 1'den büyük (G13 c17) |

## Çekirdek
- Aşırı değer (tuz pikseli 255) sıralamada uca gider, medyanı etkilemez; ortalama ise ona çekilir (G13 c14, G13 c15).
- Bu yüzden tuz-biber gürültüsünde ortalamadan iyi çalışır (G13 c16, G13 e4).
- Bir çekirdekle çarpıp toplama değildir; sıralama işlemidir (G13 c13) [doğrusal olmama yorumu kaynak dışı].

## Kanonik örnek
`gurultulu.png` 68-70. satır, 197-199. sütun: `[[150 152 125] [79 255 66] [51 52 58]]` (G13 e3).
Sıralı: 51 52 58 66 79 125 150 152 255 → medyan 79; ortalama 109,8 (G13 e3).
```python
img = cv2.imread("gurultulu.png")
blurred = cv2.blur(img, (5, 5))
median = cv2.medianBlur(img, 5)
```
(K13c)

## Tuzaklar
- `medianBlur`'un ikinci parametresi tek tamsayıdır, tuple değil (K13c; `blur` ise `(5, 5)` alır).

## Bağlantılar
- Önkoşul: [[konvolusyon]] (karşılaştırma için)
- Geçtiği bölümler: [[13-filtering-and-convolution]]
