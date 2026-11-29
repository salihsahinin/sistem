---
tip: bolum
bolum: 6
baslik: "Geometrik dönüşüm: eşleme ve öteleme"
hafta: "hafta 3-4"
ham: "jarvis/cc/film/gva-v1/senaryo-A.md, Bölüm 06 · Geometrik dönüşüm: eşleme ve öteleme"
durum: filmden-izlendi
son_teyit: 2026-11-29
---
# G06 · Geometrik dönüşüm: eşleme ve öteleme (Geometric transformations and translation)

## Tek cümle
Geometrik dönüşüm piksellerin değerini değil yerini değiştirir; OpenCV ters eşlemeyle her hedef hücreye kaynaktan değer alır ve ötelemeyi 2x3 matrisle uygular (G06 c1, G06 c9, G06 c12).

## Tanımlar
- Genel biçim: yeni koordinat eski koordinatın bir $T$ fonksiyonudur; türleri öteleme, ölçekleme, döndürme, aynalama, kaydırma (shear), affine, perspektif (G06 c2, G06 e1).
- Orijin sol üst köşede; $x$ sağa, $y$ aşağı artar; çizimde $(x, y)$, dizide `goruntu[y, x]` (G06 c3, G06 c4). Bkz. [[numpy-indeksleme]].
- İleri eşleme (forward mapping): her kaynak piksel yeni yerine gönderilir; büyütmede boş hedef hücre kalır (G06 c6, G06 c7).
- Ters eşleme (inverse mapping): her hedef hücre için kaynağa geri bakılır; her hücre değer alır; OpenCV bu yolu kullanır (G06 c8, G06 c9). Bkz. [[ters-esleme]].
- Öteleme (translation): $x$'e $d_x$, $y$'ye $d_y$ eklenir; homojen koordinatla matris çarpımı olur (G06 c10, G06 c11).
- `borderMode` boş kalan kenarın doldurulmasını seçer: sabit, tekrar, yansıma (G06 c16, G06 c17).

## Formüller
- $\begin{bmatrix}x'\\y'\end{bmatrix} = T\left(\begin{bmatrix}x\\y\end{bmatrix}\right)$ (G06 e1).
- $x' = x + d_x,\quad y' = y + d_y$ (G06 e4).
- Homojen biçim (G06 e4):
$$\begin{bmatrix}x'\\y'\\1\end{bmatrix}=\begin{bmatrix}1&0&d_x\\0&1&d_y\\0&0&1\end{bmatrix}\begin{bmatrix}x\\y\\1\end{bmatrix}$$
  OpenCV yalnız ilk iki satırı ister: 2x3 matris $M$ (G06 c12).

## Elle hesap
Ters eşleme, $d_x = 30$, $d_y = -10$, hedef $(x', y') = (130, 90)$ (G06 e6):
$$x = x' - d_x = 130 - 30 = 100,\qquad y = y' - d_y = 90 - (-10) = 100$$
Yani `sonuc[90, 130]` = `goruntu[100, 100]` (G06 c15).

Büyütme örneği (2 kat): ileri eşlemede $x' = 2x$, $y' = 2y$ yalnız çift indeksli hücreleri doldurur; ters eşlemede $x = x'/2$, $y = y'/2$ (aşağı yuvarlama) hepsini doldurur (G06 e3).

## Kod kalıpları ve ne döndürür
```python
# K06a
import cv2
import numpy as np
goruntu = cv2.imread("ornek.jpg")
h, w = goruntu.shape[:2]
dx = 30
dy = -10
M = np.float32([
    [1, 0, dx],
    [0, 1, dy]
])
sonuc = cv2.warpAffine(goruntu, M, (w, h))
```
Ne döndürür: aynı boyda ötelenmiş görüntü; dışarı taşan kısım kesilir, boş yer sıfırla (siyah) dolar (G06 c14).

```python
# K06b  girdi: goruntu, M, w, h
sonuc = cv2.warpAffine(
    goruntu,
    M,
    (w, h),
    borderMode=cv2.BORDER_REPLICATE
)
```
Ne döndürür: boş kenarı kenar pikselini tekrar ederek dolduran görüntü; diğer seçenekler `BORDER_CONSTANT`, `BORDER_REFLECT` (G06 e7).

## Sınav tuzakları
- $dy = -10$: görüntü yukarı gider, çünkü $y$ aşağı artar (G06 e7 sınav notu).
- `warpAffine` çıktı boyutu `(w, h)` sırasıyla verilir (G06 c13).
- Çizimde $(x, y)$, dizide `[y, x]` (G06 c4).

## Sonraki bölüme köprü
Ters eşleme hedef pikseli kaynakta iki hücre arasına düşürünce değer nereden gelir: [[07-image-scaling-and-interpolation]].

## Kavramlar
[[ters-esleme]] · [[affine-donusum]] · [[numpy-indeksleme]]
