---
tip: kavram
terim_en: "affine transformation"
kaynak_bolumler: [G08, G06]
guven: orta
durum: filmden-izlendi
son_teyit: 2026-11-29
---
# Affine dönüşüm (affine transformation)

## Tanım
Öteleme, döndürme, ölçekleme ve kaydırmayı (shear) birleştiren doğrusal dönüşüm artı ötelemedir; paralel doğrular paralel kalır (G08 c11, G08 c13).

## Sembol tablosu
| sembol | anlam |
|---|---|
| $a, b, c, d$ | doğrusal kısım (G08 e4) |
| $t_x, t_y$ | öteleme (G08 e4) |
| $M$ | OpenCV'nin 2x3 matrisi (G06 c12) |

## Çekirdek
$$\begin{bmatrix}x'\\y'\end{bmatrix}=\begin{bmatrix}a&b\\c&d\end{bmatrix}\begin{bmatrix}x\\y\end{bmatrix}+\begin{bmatrix}t_x\\t_y\end{bmatrix}$$
(G08 e4)
- Öteleme özel durumu: $M = [[1, 0, d_x], [0, 1, d_y]]$ (K06a).
- Döndürme: `getRotationMatrix2D(merkez, açı, ölçek)` yine 2x3 $M$ verir (G08 c5).
- Kaydırma: $x' = x + ky$ (G08 c12).
- 3 nokta eşleşmesi 6 denklem verir, 2x3 matrisin 6 bilinmeyeni çözülür; `getAffineTransform` hesaplar, `warpAffine` uygular (G08 c15, G08 c16).

## Kanonik örnek
25° döndürmede $M$'nin ilk sayıları $\cos 25^\circ \approx 0{,}91$, $\sin 25^\circ \approx 0{,}42$ (G08 e2). `K08c`: kaynak `[[50, 50], [200, 50], [50, 200]]` → hedef `[[70, 80], [220, 60], [90, 230]]` (G08 e5).

## Tuzaklar
- Kaynak noktalar aynı doğru üzerinde olmamalıdır (G08 c17).
- Affine'de açılar korunmayabilir (G08 c13).
- Çıktı boyutu aynı kalırsa döndürmede köşeler kesilir (G08 c7).

## Bağlantılar
- Önkoşul: [[ters-esleme]] · [[numpy-indeksleme]]
- Bunu kullanan: [[perspektif-donusum]] (genelleştirme)
- Geçtiği bölümler: [[08-rotation-flip-affine-and-perspective]] · [[06-geometric-transformations-and-translation]]
