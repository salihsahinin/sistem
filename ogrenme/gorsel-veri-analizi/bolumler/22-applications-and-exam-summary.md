---
tip: bolum
bolum: 22
baslik: "Uygulamalar ve sınav özeti"
hafta: "hafta 7"
ham: "jarvis/cc/film/gva-v1/senaryo-B.md, Bölüm 22 · Uygulamalar ve sınav özeti"
durum: izlenmedi
son_teyit: 2026-11-29
---
# G22 · Uygulamalar ve sınav özeti (Applications and exam summary)

## Tek cümle
Köşe, `GLCM` ve `LBP` öznitelikleri tek vektörde birleştirilir ve $z = (x - \mu)/\sigma$ ile aynı ölçeğe getirilir; sınavda en çok "fonksiyon ne alır, ne döner" sorulur (G22 c1, G22 c3, G22 c6).

## Tanımlar
- Birleşik öznitelik vektörü: köşe sayısı, contrast, homogeneity, `LBP` histogramı... (G22 e1, G22 c1). Bkz. [[oznitelik-vektoru]].
- Aralıklar farklıdır: köşe sayısı yüzlerce, homojenlik 0-1 (G22 c2).
- Standartlaştırma (standardization): $z = (x - \mu)/\sigma$ (G22 c3).
- $\mu$ ve $\sigma$ yalnız eğitim verisinden öğrenilir; test verisi kullanılırsa veri sızıntısı (data leakage) olur (G22 c4).
- Aydınlatma kontrol edilmezse model kusuru değil ışığı öğrenir (G22 c5).

## Formüller
- $z = \frac{x - \mu}{\sigma}$ (G22 e1).

## Elle hesap
Senaryoda elle hesap yok.

## Kod kalıpları ve ne döndürür
Fonksiyon → ne döner tablosu (G22 e2):

| fonksiyon | ne döner |
|---|---|
| `cv2.threshold` | (eşik, görüntü) |
| `cv2.findContours` | (konturlar, hiyerarşi) |
| `cv2.Sobel` | float türev dizisi |
| `cv2.Canny` | 0/255 kenar haritası |
| `cv2.cornerHarris` | R haritası, float32 |
| `cv2.goodFeaturesToTrack` | (N, 1, 2) nokta dizisi ya da None |
| `graycomatrix` | 4 boyutlu dizi (seviye, seviye, uzaklık, açı) |
| `local_binary_pattern` | kod görüntüsü |

Tablonun örnek sütununu üreten kod (filmde ekrana gelmez):

Kod K22a (ekrana gelmez):
```python
from skimage.feature import (
    graycomatrix, local_binary_pattern)
g = cv2.imread("goruntu.jpg", 0)
t, b = cv2.threshold(g, 127, 255, 0)
c, h = cv2.findContours(b, 0, 2)
gx = cv2.Sobel(g, cv2.CV_32F, 1, 0)
e = cv2.Canny(g, 80, 160)
R = cv2.cornerHarris(np.float32(g), 2, 3,
                     0.04)
k = cv2.goodFeaturesToTrack(g, 100,
                            0.01, 10)
glcm = graycomatrix(g, [1], [0, np.pi / 2],
                    levels=256)
lbp = local_binary_pattern(g, 8, 1)
print(t, b.shape, len(c), gx.dtype,
      np.unique(e), R.dtype, k.shape,
      glcm.shape, lbp.shape)
```
Ne döndürür: eşik, shape'ler, kontur sayısı, `float32`, `[0 255]`, `float32` ve dizilerin shape'leri; somut sayılar senaryoda yazılı değil (G22 e2, G22 c7-c10).

## Sınav tuzakları
- $\mu$ ve $\sigma$ yalnız eğitim verisinden: yoksa veri sızıntısı (G22 e1 sınav notu).
- `threshold` ve `findContours` ikişer değer döner (G22 c7).
- Sobel float, Canny yalnız 0 ve 255 döner (G22 c8).
- `graycomatrix` dört boyutludur (G22 c10).
- İyi analiz algoritmayı koşmak değil, parametreyi gerekçelendirmektir (G22 c11).
- Plan'daki bilinen tuzak listesi (P §4): BGR-RGB sırası; `img[y, x]` sırası; (w, h) ile shape (h, w) farkı; `uint8` taşması; `cv2.add` doyurur; çekirdek boyutu tek sayı; Sobel'de float derinlik; OpenCV'de H 0-179; `threshold` iki değer döner; `findContours` ikili görüntü ister; `cornerHarris` float32 ister.

## Sonraki bölüme köprü
Son bölüm. Başa dönüş: [[01-digital-image-representation]].

## Kavramlar
[[oznitelik-vektoru]] · [[harris-kose]] · [[shi-tomasi]] · [[glcm]] · [[lbp]] · [[esikleme]] · [[kontur]] · [[sobel]] · [[canny]] · [[bgr-rgb-sirasi]] · [[uint8-tasmasi]] · [[numpy-indeksleme]] · [[hsv]] · [[konvolusyon]]
