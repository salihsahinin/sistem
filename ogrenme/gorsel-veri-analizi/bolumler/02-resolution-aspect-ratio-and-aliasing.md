---
tip: bolum
bolum: 2
baslik: "Çözünürlük, en-boy oranı, aliasing"
hafta: "hafta 2"
ham: "jarvis/cc/film/gva-v1/senaryo-A.md, Bölüm 02 · Çözünürlük, en-boy oranı, aliasing"
durum: filmden-izlendi
son_teyit: 2026-11-29
---
# G02 · Çözünürlük, en-boy oranı, aliasing (Resolution, aspect ratio and aliasing)

## Tek cümle
Çözünürlük örnek sayısıdır, kalite değildir; yetersiz örnekleme ince deseni yanlış desene çevirir (aliasing) (G02 c1, G02 c4, G02 c8).

## Tanımlar
- Çözünürlük (resolution): genişlik çarpı yükseklik kadar örnek (G02 c1). Bkz. [[ornekleme-ve-nicemleme]].
- Örnek sayısı azaldıkça ayrıntı kaybolur (512, 64, 16 piksel şeridi) (G02 c2, G02 e1).
- Ton sayısı azalınca bantlaşma (banding) başlar (G02 c3, G02 e2).
- Yüksek çözünürlük otomatik olarak yüksek kalite değildir; bulanık görüntü de 512 x 512 olabilir (G02 c4, G02 c5).
- Kaliteyi optik, odak, gürültü, sıkıştırma ve bit derinliği de belirler (G02 c6).
- En-boy oranı (aspect ratio) $W/H$ (G02 c7).
- Aliasing: yetersiz örneklemenin ince deseni yanlış desene çevirmesi; belirtisi basamaklı kenar ve moiré (G02 c8, G02 c9). Bkz. [[aliasing]].

## Formüller
- Piksel sayısı: $N_{pixel} = W \times H$ (G02 e1).
- En-boy oranı: $\frac{W}{H} = \frac{1920}{1080} = \frac{16}{9}$ (G02 e3).
- Nyquist-Shannon koşulu: $f_s \ge 2 f_{max}$ (G02 e4, G02 c10).

## Elle hesap
- $1280 \times 720 = 921.600$ piksel (G02 e1).
- 4 tonlu nicemleme: `(img // 64) * 85` (G02 e2; görsel üretim ifadesi).

## Kod kalıpları ve ne döndürür
Ekrana gelen kod bloğu yok. Görsel üretiminde kullanılan çağrı: `cv2.resize(img, (n, n), interpolation=cv2.INTER_AREA)` (G02 e1). Ayrıntı [[07-image-scaling-and-interpolation]].

## Sınav tuzakları
- Çözünürlük ile kalite aynı şey değildir (G02 c4; plan tepe kavramı "çözünürlük ≠ kalite", P §3).
- Örnekleme frekansı en yüksek frekansın en az iki katı olmalıdır (G02 c10).

## Sonraki bölüme köprü
Tek sayılı gri pikselden üç kanallı renkli piksele ve bellek hesabına: [[03-color-spaces-and-image-memory]].

## Kavramlar
[[ornekleme-ve-nicemleme]] · [[aliasing]] · [[piksel-ve-goruntu-matrisi]]
