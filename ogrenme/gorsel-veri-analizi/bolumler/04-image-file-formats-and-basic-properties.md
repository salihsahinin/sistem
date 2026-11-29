---
tip: bolum
bolum: 4
baslik: "Dosya formatları ve temel özellikler"
hafta: "hafta 2"
ham: "jarvis/cc/film/gva-v1/senaryo-A.md, Bölüm 04 · Dosya formatları ve temel özellikler"
durum: filmden-izlendi
son_teyit: 2026-11-29
---
# G04 · Dosya formatları ve temel özellikler (Image file formats and basic properties)

## Tek cümle
Format sıkıştırmayı belirler (`JPEG` kayıplı, `PNG` kayıpsız); kontrast $I_{max} - I_{min}$ ile, dağılım histogramla okunur (G04 c2, G04 c7, G04 c9).

## Tanımlar
- Dosya formatı sıkıştırmayı, bit derinliğini ve şeffaflığı belirler (G04 c1).
- `JPEG` çoğunlukla kayıplı (fotoğraf); `PNG` kayıpsız, alfa kanalı taşıyabilir (grafik, ekran görüntüsü, metin); `TIFF` seçenekli, metadata (tıbbi, bilimsel); `BMP` sıkıştırmasız ya da az (G04 e1, G04 c2, G04 c3). Bkz. [[kayipli-kayipsiz-sikistirma]].
- Kayıpsızda pikseller aynen geri gelir; kayıplıda değişir, sıkıştırma arttıkça bloklaşma görünür (G04 c4, G04 c5).
- Kontrastın basit ölçüsü en büyük eksi en küçük değerdir (G04 c7).
- Dinamik aralık da aynı farkla ölçülür; bit derinliğiyle aynı kavram değildir (G04 e3).
- Histogram $h(k)$: değeri $k$ olan piksel sayısı (G04 c9). Bkz. [[histogram]].
- Gürültü (noise): istenmeyen değişim; Gaussian ve tuz-biber (salt-and-pepper) en bilinenleri; kaynak sensör, düşük ışık, iletim, sıkıştırma (G04 c13, G04 e5).

## Formüller
- $C = I_{max} - I_{min}$ (G04 e3).
- $h(k) = n_k$ (G04 e4).

## Elle hesap
`dusuk_kontrast.png` için $C = 159 - 70 = 89$ (G04 e3, G04 c8).

## Kod kalıpları ve ne döndürür
```python
# K04
import cv2
img = cv2.imread("dusuk_kontrast.png",
                 cv2.IMREAD_GRAYSCALE)
print(img.min(), img.max())
```
Ne döndürür: `70 159` (G04 e3, G04 c8).

## Sınav tuzakları
- Histogram piksellerin nerede olduğunu göstermez, yalnız dağılımı gösterir (G04 c12).
- Sola yığılma koyu, sağa yığılma parlak, dar dağılım düşük kontrast (G04 c10, G04 c11).
- Kayıplı ile kayıpsız farkı sayıyla ölçülür: `PNG`'de ortalama mutlak fark sıfır, `JPEG` kalitesi düştükçe büyür (G04 c6, G04 e2).

## Sonraki bölüme köprü
Kavramlar koda geçer: OpenCV'de görüntü bir NumPy dizisidir: [[05-images-as-numpy-arrays]].

## Kavramlar
[[kayipli-kayipsiz-sikistirma]] · [[histogram]] · [[ornekleme-ve-nicemleme]]
