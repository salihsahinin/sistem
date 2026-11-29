---
tip: bolum
bolum: 8
baslik: "Döndürme, aynalama, affine, perspektif"
hafta: "hafta 3-4"
ham: "jarvis/cc/film/gva-v1/senaryo-A.md, Bölüm 08 · Döndürme, aynalama, affine, perspektif"
durum: filmden-izlendi
son_teyit: 2026-11-29
---
# G08 · Döndürme, aynalama, affine, perspektif (Rotation, flip, affine and perspective)

## Tek cümle
Affine dönüşüm 3 nokta eşleşmesinden 2x3 matrisle, perspektif dönüşüm 4 nokta eşleşmesinden 3x3 homografiyle kurulur (G08 c23).

## Tanımlar
- Döndürme (rotation): nokta orijin etrafında $\theta$ kadar döner; matris kosinüs ve sinüslerden oluşur (G08 c1, G08 c2).
- `getRotationMatrix2D(merkez, açı, ölçek)` 2x3 $M$ üretir; `warpAffine` ile uygulanır (G08 c3, G08 c4, G08 c5).
- Çıktı boyutu aynı kalırsa dönen görüntünün köşeleri kesilir (G08 c7).
- Aynalama (flip): `cv2.flip`; 1 sağ-sol, 0 üst-alt, -1 iki eksen (180° döndürmeyle aynı eşleme) (G08 c8, G08 c9, G08 c10).
- Affine dönüşüm (affine transformation): öteleme, döndürme, ölçekleme ve kaydırmayı birleştirir; paralel doğrular paralel kalır, açılar korunmayabilir (G08 c11, G08 c13). Bkz. [[affine-donusum]].
- Kaydırma (shear): $x' = x + ky$ (G08 c12).
- Perspektif dönüşüm (perspective transformation): eğik çekilmiş düzlemi karşıdan görünür yapar; paralellik korunmak zorunda değil (G08 c18, G08 c19). Bkz. [[perspektif-donusum]].

## Formüller
- Döndürme (G08 e1):
$$\begin{bmatrix}x'\\y'\end{bmatrix}=\begin{bmatrix}\cos\theta&-\sin\theta\\ \sin\theta&\cos\theta\end{bmatrix}\begin{bmatrix}x\\y\end{bmatrix}$$
- Affine genel biçim (G08 e4):
$$\begin{bmatrix}x'\\y'\end{bmatrix}=\begin{bmatrix}a&b\\c&d\end{bmatrix}\begin{bmatrix}x\\y\end{bmatrix}+\begin{bmatrix}t_x\\t_y\end{bmatrix}$$
- Perspektif (G08 e6): $\lambda\begin{bmatrix}x'\\y'\\1\end{bmatrix}=H\begin{bmatrix}x\\y\\1\end{bmatrix}$.

## Elle hesap
- 25° döndürmede $M$'nin ilk sayıları: $\cos 25^\circ \approx 0{,}91$, $\sin 25^\circ \approx 0{,}42$ (G08 e2, G08 c6).
- Affine: 3 nokta → 6 denklem → 6 bilinmeyen (2x3 matris) (G08 e5, G08 c15).
- Perspektif: 9 eleman, ölçek ortak → 8 serbestlik → 4 nokta (G08 e6, G08 c20, G08 c21).

Karşılaştırma (G08 e7):

| özellik | affine | perspektif |
|---|---|---|
| paralel doğrular | paralel kalır | korunmayabilir |
| nokta | 3 | 4 |
| matris | 2x3 | 3x3 |
| fonksiyon | `warpAffine` | `warpPerspective` |

## Kod kalıpları ve ne döndürür
```python
# K08a
import cv2
goruntu = cv2.imread("ornek.jpg")
h, w = goruntu.shape[:2]
merkez = (w / 2, h / 2)
M = cv2.getRotationMatrix2D(merkez, 25, 1.0)
sonuc = cv2.warpAffine(goruntu, M, (w, h))
print(M.round(2))
```
Ne döndürür: 2x3 $M$, iki basamaklı; sol üst iki eleman cos 25° ve sin 25° değerleri (G08 e2). Matrisin tam sayıları senaryoda yazılı değil.

```python
# K08b
import cv2
goruntu = cv2.imread("ornek.jpg")
yatay = cv2.flip(goruntu, 1)
dikey = cv2.flip(goruntu, 0)
iki_eksen = cv2.flip(goruntu, -1)
```
Ne döndürür: üç aynalanmış görüntü (G08 e3).

```python
# K08c
import cv2
import numpy as np
goruntu = cv2.imread("ornek.jpg")
kaynak = np.float32([[50, 50], [200, 50],
                     [50, 200]])
hedef = np.float32([[70, 80], [220, 60],
                    [90, 230]])
M = cv2.getAffineTransform(kaynak, hedef)
h, w = goruntu.shape[:2]
sonuc = cv2.warpAffine(goruntu, M, (w, h))
print(M.round(2))
```
Ne döndürür: 2x3 affine matrisi (G08 e5); sayıları senaryoda yazılı değil.

```python
# K08d
import cv2
import numpy as np
goruntu = cv2.imread("belge.jpg")
kaynak = np.float32([[120, 40], [400, 80],
                     [430, 320], [70, 290]])
hedef = np.float32([[0, 0], [400, 0],
                    [400, 300], [0, 300]])
H = cv2.getPerspectiveTransform(
    kaynak, hedef)
sonuc = cv2.warpPerspective(goruntu, H,
                            (400, 300))
print(H.shape)
```
Ne döndürür: `(3, 3)`; `sonuc` 400 x 300 düzeltilmiş belge (G08 e6).

## Sınav tuzakları
- Perspektifte nokta sırası yanlışsa sonuç bozulur; senaryodaki sıra sol-üst, sağ-üst, sağ-alt, sol-alt (G08 e6, G08 e7 sınav notu).
- Affine kaynak noktaları aynı doğru üzerinde olmamalıdır (G08 c17).
- `flip` kodları: 1, 0, -1 (G08 c9, G08 c10).

## Sonraki bölüme köprü
Pikselin yeri yerine değeri değişir: yoğunluk dönüşümleri ve `uint8` taşması: [[09-intensity-transformations]].

## Kavramlar
[[affine-donusum]] · [[perspektif-donusum]] · [[ters-esleme]] · [[interpolasyon]]
