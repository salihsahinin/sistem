---
tip: bolum
bolum: 16
baslik: "Kontur, şekil ölçüleri, ROI, işlem hattı"
hafta: "hafta 5-6"
ham: "jarvis/cc/film/gva-v1/senaryo-B.md, Bölüm 16 · Kontur, şekil ölçüleri, ROI, işlem hattı"
durum: izlenmedi
son_teyit: 2026-11-29
---
# G16 · Kontur, şekil ölçüleri, `ROI`, işlem hattı (Contours and shape descriptors)

## Tek cümle
`findContours` ikili görüntüden nesne sınırlarını nokta dizisi olarak çıkarır; alan, çevre ve dairesellik $C = 4\pi A / P^2$ bu dizilerden hesaplanır (G16 c1, G16 c2, G16 c8).

## Tanımlar
- Kontur (contour): nesnenin sınırını oluşturan noktalar dizisi (G16 c1). Bkz. [[kontur]].
- `cv2.findContours` ikili görüntü ister; `RETR_EXTERNAL` yalnız en dış konturlar, `CHAIN_APPROX_SIMPLE` gereksiz ara noktaları atar; kontur listesi ve hiyerarşi döner (G16 c2, G16 c3, G16 c4).
- Alan ve çevre piksel birimindedir; `arcLength`'teki `True` kapalı kontur demektir (G16 c9, G16 c10).
- Dairesellik (circularity): daire 1'e en yakın, üçgen en düşük (G16 c11).
- `boundingRect` eksene paralel kutu $(x, y, w, h)$; `minAreaRect` döndürülmüş en sıkı kutu (G16 c15, G16 c16).
- Ağırlık merkezi (centroid): $c_x = m_{10}/m_{00}$, $c_y = m_{01}/m_{00}$ (G16 c17).
- `ROI` (region of interest): görüntünün ilgilenilen bölgesi; dilim `img[y:y+h, x:x+w]` (G16 c18, G16 c19). Bkz. [[numpy-indeksleme]].
- İşlem hattı: oku → renk uzayı → gürültü azalt → eşikle → maskeyi temizle → kontur → ölç → kaydet (G16 e6, G16 c21).

## Formüller
- $C = \frac{4\pi A}{P^2}$ (G16 e2, G16 e3).
- $c_x = m_{10}/m_{00}$, $c_y = m_{01}/m_{00}$ (G16 c17).

## Elle hesap
Girdi: `b = np.zeros((6, 6), np.uint8); b[1:5, 1:5] = 255` (6x6 ızgarada 4x4 beyaz kare) (G16 e2):
1. `CHAIN_APPROX_SIMPLE` köşeleri: (1,1) (1,4) (4,4) (4,1); noktalar piksel merkezinde, kenar uzunluğu 3 (G16 c5, G16 c6).
2. $A = 3 \cdot 3 = 9$ (piksel sayısı 16 olduğu hâlde) (G16 c7).
3. $P = 4 \cdot 3 = 12$ (G16 c8).
4. $C = \frac{4\pi \cdot 9}{144} = \frac{36\pi}{144} \approx 0{,}79$ (ön hesap 0,785) (G16 e2).

Eşik şeridi: `sekiller.png` `THRESH_BINARY_INV` ile eşik 127'de 3 kontur, eşik 250'de 4 kontur; gri değeri 190 olan sarı elips 127'de kaybolur (G16 e4, G16 c13).

## Kod kalıpları ve ne döndürür
Kod K16a:
```python
img = cv2.imread("maske.png",
                 cv2.IMREAD_GRAYSCALE)
_, binary = cv2.threshold(
    img, 127, 255, cv2.THRESH_BINARY)
contours, hierarchy = cv2.findContours(
    binary,
    cv2.RETR_EXTERNAL,
    cv2.CHAIN_APPROX_SIMPLE
)
print("Kontur sayısı:", len(contours))
```
Ne döndürür: `(contours, hierarchy)`; sayı senaryoda yazılı değil (G16 e1, G16 c4).

Kod K16b:
```python
# girdi: contours (K16a sonucu)
import math
for i, contour in enumerate(contours):
    area = cv2.contourArea(contour)
    perimeter = cv2.arcLength(contour, True)
    circularity = 4 * math.pi * area / (
        perimeter ** 2)
    print(i, round(area), round(perimeter),
          round(circularity, 2))
```
Ne döndürür: her kontur için sıra, alan, çevre, dairesellik; daire 1'e en yakın (G16 e3, G16 c11). Sayılar senaryoda yazılı değil.

Kod K16c:
```python
img = cv2.imread("sekiller.png")
gray = cv2.cvtColor(img,
                    cv2.COLOR_BGR2GRAY)
_, binary = cv2.threshold(
    gray, 250, 255, cv2.THRESH_BINARY_INV)
contours, _ = cv2.findContours(
    binary,
    cv2.RETR_EXTERNAL,
    cv2.CHAIN_APPROX_SIMPLE
)
```
Ne döndürür: eşik 250 ile 4 kontur (127 ile 3) (G16 e4).

Kod K16d:
```python
# girdi: img, contours (K16c sonucu)
output = img.copy()
for contour in contours:
    x, y, w, h = cv2.boundingRect(contour)
    cv2.rectangle(output, (x, y),
        (x + w, y + h), (0, 255, 0), 2)
    box = cv2.boxPoints(
        cv2.minAreaRect(contour))
    cv2.polylines(output, [box.astype(
        "int32")], True, (255, 0, 0), 2)
```
Ne döndürür: üstüne yeşil eksen paralel ve mavi döndürülmüş kutular çizilmiş `output` (G16 e5).

Kod K16f:
```python
# girdi: output, contours (K16d sonucu)
for contour in contours:
    M = cv2.moments(contour)
    if M["m00"] == 0:
        continue
    cx = int(M["m10"] / M["m00"])
    cy = int(M["m01"] / M["m00"])
    cv2.circle(output, (cx, cy), 5,
               (0, 0, 255), -1)
```
Ne döndürür: her nesnenin ağırlık merkezine kırmızı nokta eklenmiş `output` (G16 e5).

Kod K16e:
```python
img = cv2.imread("goruntu.jpg")
x, y, w, h = 100, 80, 300, 200
roi = img[y:y+h, x:x+w]
print(roi.shape)
```
Ne döndürür: `ROI` shape'i; dilim gereği `(200, 300, 3)` (hesap, kod ifadesinden; senaryoda çıktı yazılı değil) [?].

## Sınav tuzakları
- `findContours` ikili görüntü ister (G16 e1 sınav notu).
- `ROI` dilimi `img[y:y+h, x:x+w]`: önce satır (G16 e6 sınav notu).
- `contourArea` sınırın içini ölçer; 4x4 karede 9, piksel sayısı 16 (G16 c7).
- Eşikleme yanlışsa konturlar da yanlıştır (G16 c14).
- `ROI`'de bulunan kontur `ROI` koordinatındadır; orijinale çizerken x ve y eklenir (G16 c20).

## Sonraki bölüme köprü
Ölçülen sayılar bir vektörde toplanınca öznitelik olur: [[17-feature-extraction]].

## Kavramlar
[[kontur]] · [[esikleme]] · [[numpy-indeksleme]] · [[oznitelik-vektoru]]
