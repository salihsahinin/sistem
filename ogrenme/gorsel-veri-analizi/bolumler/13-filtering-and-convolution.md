---
tip: bolum
bolum: 13
baslik: "Filtreleme ve konvolüsyon"
hafta: "hafta 5-6"
ham: "jarvis/cc/film/gva-v1/senaryo-B.md, Bölüm 13 · Filtreleme ve konvolüsyon"
durum: izlenmedi
son_teyit: 2026-11-29
---
# G13 · Filtreleme ve konvolüsyon (Filtering and convolution)

## Tek cümle
Filtrelemede küçük bir çekirdek görüntü üstünde kayar, altındaki sayıları ağırlıkla çarpıp toplar; çekirdeğin ağırlıkları filtrenin türünü (ortalama, Gaussian, keskinleştirme) belirler (G13 c1, G13 c2, G13 c4).

## Tanımlar
- Filtreleme (filtering): pikselin yeni değeri kendisi ve komşularından hesaplanır; ağırlık matrisine çekirdek (kernel) denir (G13 c1, G13 c2). Bkz. [[konvolusyon]].
- Ortalama çekirdeğinde dokuz ağırlığın hepsi $1/9$ (G13 c3).
- OpenCV aslında korelasyon hesaplar; simetrik çekirdekte konvolüsyonla aynı sonuç (G13 c7).
- Gaussian filtre merkeze büyük, uzağa küçük ağırlık verir; `sigmaX` büyüdükçe çan genişler; kenar algılamadan önce gürültüyü azaltmak için kullanılır (G13 c10, G13 c11, G13 c12). Bkz. [[gaussian-filtre]].
- Median filtre komşuları sıralar ve ortadakini seçer; tuz-biber gürültüsünde ortalamadan iyi (G13 c13, G13 c16). Bkz. [[median-filtre]].
- Bilateral filtre hem uzaklığa hem yoğunluk benzerliğine bakar; kenarı korumaya çalışır, daha yavaş (G13 c18, G13 c20).
- Keskinleştirme (sharpening) komşular arası farkı büyütür; unsharp masking bulanık kopyayı çıkarıp kalan ayrıntıyı geri ekler (G13 c22, G13 c25). Bkz. [[keskinlestirme]].

## Formüller
- $I'(x,y) = \sum_i \sum_j K(i,j)\, I(x-i,\, y-j)$ (G13 e1).
- $G(x,y) = \frac{1}{2\pi\sigma^2} e^{-\frac{x^2+y^2}{2\sigma^2}}$ (G13 e2).
- Unsharp (G13 e5): $I_{blur} = G_\sigma * I$, $D = I - I_{blur}$, $I_{sharp} = I + \alpha D$; $\alpha = 0{,}5$ için $I + 0{,}5(I - I_{blur}) = 1{,}5\,I - 0{,}5\,I_{blur}$.

## Elle hesap
**Ortalama filtre** (G13 e1). Girdi `kamera.png` satır 130-134, sütun 260-264:
```
[[107 126 180 179 152]
 [178 170 165 160 140]
 [189 164 162 172 127]
 [184 170 173 157 168]
 [191 175 189 186 185]]
```
İlk 3x3 pencere: $\frac{1}{9}(107+126+180+178+170+165+189+164+162) = \frac{1441}{9} = 160{,}1$; `cv2.blur` `uint8` sonucu 160 (G13 e1, G13 c5).

**Median filtre** (G13 e3). Girdi `gurultulu.png` satır 68-70, sütun 197-199: `[[150 152 125] [79 255 66] [51 52 58]]`. Sıralı: 51 52 58 66 79 125 150 152 255; medyan 79; ortalama 109,8 (G13 e3, G13 c14, G13 c15).

**Keskinleştirme çekirdeği** (G13 e5): merkez 5, dört komşu -1, köşeler 0.

## Kod kalıpları ve ne döndürür
Kod K13a:
```python
img = cv2.imread("goruntu.jpg")
blurred = cv2.blur(img, (5, 5))
```
Ne döndürür: 5x5 ortalama ile yumuşatılmış görüntü (G13 c8).

Kod K13b:
```python
img = cv2.imread("goruntu.jpg")
gaussian = cv2.GaussianBlur(
    img,
    (5, 5),
    sigmaX=1.2
)
```
Ne döndürür: $\sigma = 1{,}2$ Gaussian ile yumuşatılmış görüntü (G13 e2).

Kod K13c:
```python
img = cv2.imread("gurultulu.png")
blurred = cv2.blur(img, (5, 5))
median = cv2.medianBlur(img, 5)
```
Ne döndürür: ortalama ve median sonuçları; tuz-biberde median daha temiz (G13 e3, G13 c16).

Kod K13d:
```python
img = cv2.imread("goruntu.jpg")
bilateral = cv2.bilateralFilter(
    img,
    d=9,
    sigmaColor=75,
    sigmaSpace=75
)
```
Ne döndürür: kenarları koruyarak yumuşatılmış görüntü; `d` komşuluk çapı, `sigmaColor` yoğunluk farkı, `sigmaSpace` uzaklık duyarlılığı (G13 c19).

Kod K13e:
```python
img = cv2.imread("goruntu.jpg")
kernel = np.array([
    [0, -1, 0],
    [-1, 5, -1],
    [0, -1, 0]
], dtype=np.float32)
sharp = cv2.filter2D(img, -1, kernel)
```
Ne döndürür: keskinleştirilmiş görüntü; `-1` çıktının girdiyle aynı derinlikte olacağını söyler (G13 c24).

Kod K13f:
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
Ne döndürür: unsharp masking sonucu, $\alpha = 0{,}5$ (G13 c26).

Karşılaştırma (G13 e4): ortalama · komşuluk ortalaması · basit yumuşatma; Gaussian · ağırlıklı ortalama · rastgele gürültü; median · komşuluk medyanı · tuz-biber; bilateral · uzaklık ve yoğunluk ağırlığı · kenar koruyarak yumuşatma.

## Sınav tuzakları
- Çekirdek boyutu pozitif tek sayı: (5, 5) (G13 e2 sınav notu).
- `medianBlur`'da çekirdek boyutu tek ve 1'den büyük (G13 c17).
- `addWeighted(img, 1.5, blur, -0.5, 0)` ise $\alpha = 0{,}5$ (G13 e5 sınav notu).
- Keskinleştirme yeni ayrıntı üretmez; gürültüyü de büyütür (G13 c27).
- Filtre seçimi gürültünün türüne ve korunacak ayrıntıya bağlıdır (G13 c21).

## Sonraki bölüme köprü
Çekirdek ağırlıkları farka duyarlı seçilince filtre kenar bulur: [[14-edge-detection]].

## Kavramlar
[[konvolusyon]] · [[gaussian-filtre]] · [[median-filtre]] · [[keskinlestirme]] · [[uint8-tasmasi]]
