---
tip: bolum
bolum: 14
baslik: "Kenar algılama"
hafta: "hafta 5-6"
ham: "jarvis/cc/film/gva-v1/senaryo-B.md, Bölüm 14 · Kenar algılama"
durum: izlenmedi
son_teyit: 2026-11-29
---
# G14 · Kenar algılama (Edge detection)

## Tek cümle
Kenar yoğunluğun hızlı değiştiği yerdir; Sobel ve Scharr birinci türevi, Laplacian ikinci türevi verir, Canny bunları beş adımda ince ve tutarlı bir kenar haritasına çevirir (G14 c1, G14 c27, G14 c28).

## Tanımlar
- Kenar (edge): yoğunluğun hızlı değiştiği yer; türev orada tepe yapar (G14 c1, G14 c2).
- Gradyan (gradient): yatay ve dikey değişimi tutan vektör; büyüklüğü $G$ (G14 c3, G14 c4). Bkz. [[sobel]].
- Kenar haritası sınır adayı verir; nesneyi tanımaz (G14 c5).
- Sobel $K_x$ sağ sütunu ekler, sol sütunu çıkarır, orta satır 2 kat (G14 c6).
- Scharr: 3x3'te yön doğruluğu daha iyi türev; Sobel'de `ksize=-1` Scharr çekirdeğini kullanır (G14 c16, G14 c17).
- Laplacian: ikinci türev, gürültüye çok duyarlı; LoG önce Gaussian sonra Laplacian (G14 c18, G14 c19, G14 c20). Bkz. [[laplacian-ve-log]].
- Canny: yumuşatma → gradyan büyüklüğü ve yönü → ince olmayanı bastırma (non-maximum suppression) → çift eşik → zayıfı güçlüye bağlama (G14 e6, G14 c21, G14 c22). Bkz. [[canny]].

## Formüller
- $\nabla I = \left[\frac{\partial I}{\partial x},\ \frac{\partial I}{\partial y}\right]^T$, $G = \sqrt{G_x^2 + G_y^2}$ (G14 e1).
- $K_x = \begin{bmatrix}-1&0&1\\-2&0&2\\-1&0&1\end{bmatrix}$, $K_y = \begin{bmatrix}-1&-2&-1\\0&0&0\\1&2&1\end{bmatrix}$ (G14 e2).
- $\nabla^2 I = \frac{\partial^2 I}{\partial x^2} + \frac{\partial^2 I}{\partial y^2}$, $\mathrm{LoG}(I) = \nabla^2 (G_\sigma * I)$ (G14 e5).

## Elle hesap
Sobel, girdi `kamera.png` satır 373-375, sütun 276-278 (G14 e2):
```
[[216  85  61]
 [174  78  60]
 [127  68  60]]
```
1. $G_x = (-216 + 61) + (-2 \cdot 174 + 2 \cdot 60) + (-127 + 60) = -450$ (soldan sağa parlaklık düşüyor) (G14 c7).
2. $G_y = -(216 + 2 \cdot 85 + 61) + (127 + 2 \cdot 68 + 60) = -124$ (G14 c8).
3. $G = \sqrt{450^2 + 124^2} \approx 466{,}8$ (G14 e2, G14 c9).
`cv2.Sobel` merkez değeriyle aynı (G14 e2). Ara toplamlar (hesap).

## Kod kalıpları ve ne döndürür
Kod K14a:
```python
img = cv2.imread("goruntu.jpg",
                 cv2.IMREAD_GRAYSCALE)
gx = cv2.Sobel(img, cv2.CV_32F,
               dx=1, dy=0, ksize=3)
gy = cv2.Sobel(img, cv2.CV_32F,
               dx=0, dy=1, ksize=3)
magnitude = cv2.magnitude(gx, gy)
display_magnitude = cv2.normalize(
    magnitude, None, 0, 255,
    cv2.NORM_MINMAX).astype("uint8")
abs_gx = cv2.convertScaleAbs(gx)
```
Ne döndürür: `gx`, `gy` float türev dizileri (negatif ve kesirli değer korunur), `magnitude` büyüklük, gösterim için 8 bite indirilmiş `display_magnitude` ve `abs_gx` (G14 c11-c14).

Kod K14b:
```python
img = cv2.imread("goruntu.jpg",
                 cv2.IMREAD_GRAYSCALE)
sonuc = []
for k in (3, 5, 7):
    gx = cv2.Sobel(img, cv2.CV_32F,
                   1, 0, ksize=k)
    sonuc.append(cv2.convertScaleAbs(gx))
```
Ne döndürür: üç `ksize` için yatay türev görüntüsü listesi (G14 e4).

Kod K14c:
```python
img = cv2.imread("goruntu.jpg",
                 cv2.IMREAD_GRAYSCALE)
sobel_x = cv2.Sobel(img, cv2.CV_32F,
                    1, 0, ksize=3)
scharr_x = cv2.Scharr(img, cv2.CV_32F,
                      1, 0)
```
Ne döndürür: Sobel X ve Scharr X float türevleri (G14 e4).

Kod K14d:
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
Ne döndürür: Laplacian ve LoG sonuçlarının 8 bit gösterimleri (G14 e5).

Kod K14e:
```python
img = cv2.imread("goruntu.jpg",
                 cv2.IMREAD_GRAYSCALE)
edges = cv2.Canny(img,
                  threshold1=80,
                  threshold2=160)
blur = cv2.GaussianBlur(img, (5, 5), 1.0)
edges2 = cv2.Canny(blur,
                   threshold1=60,
                   threshold2=150)
```
Ne döndürür: yalnız 0 ve 255 içeren iki kenar haritası; önce blur uygulanan daha az küçük kenar içerir (G14 c26, G22 c8).

## Sınav tuzakları
- Sobel çıktısı float olmalı: `cv2.CV_32F`; negatif sonuç `uint8`'de kaybolur (G14 e3 sınav notu, G14 c10).
- `threshold2` üstü güçlü kenar, `threshold1` altı atılır; arası güçlüye bağlıysa korunur (G14 c23, G14 c24).
- Eşikler düşükse gürültü kenar olur, yüksekse gerçek kenar kaybolur (G14 c25).
- `ksize` büyük her zaman iyi değildir (G14 c15).
- Plan sınav notu listesi "Sobel'de CV_64F" yazar; senaryo kodu `CV_32F` kullanır (P §4, G14 e3). İkisi de float derinliktir.

## Sonraki bölüme köprü
Kenar yerine bölge: pikseli bir eşikle nesne ya da arka plan diye ayırmak: [[15-image-thresholding]].

## Kavramlar
[[sobel]] · [[canny]] · [[laplacian-ve-log]] · [[gaussian-filtre]] · [[konvolusyon]] · [[uint8-tasmasi]]
