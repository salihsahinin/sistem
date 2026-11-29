---
tip: kavram
terim_en: "perspective transformation (homography)"
kaynak_bolumler: [G08]
guven: orta
durum: filmden-izlendi
son_teyit: 2026-11-29
---
# Perspektif dönüşüm (perspective transformation, homography)

## Tanım
Eğik çekilmiş bir düzlemi karşıdan görünür yapan 3x3 homografi dönüşümüdür; paralellik korunmak zorunda değildir (G08 c18, G08 c19).

## Sembol tablosu
| sembol | anlam |
|---|---|
| $H$ | 3x3 homografi matrisi (G08 e6) |
| $\lambda$ | ortak ölçek (G08 e6) |

## Çekirdek
$$\lambda\begin{bmatrix}x'\\y'\\1\end{bmatrix}=H\begin{bmatrix}x\\y\\1\end{bmatrix}$$
(G08 e6)
- 9 eleman var ama ölçek ortak: 8 serbestlik; bu yüzden 4 nokta eşleşmesi gerekir (G08 c20, G08 c21).
- `getPerspectiveTransform` $H$'yi bulur, `warpPerspective` uygular (G08 c22).
- Affine'den fark: affine 3 nokta ve 2x3, perspektif 4 nokta ve 3x3 (G08 c23). Bkz. [[affine-donusum]].

## Kanonik örnek
`belge.jpg` köşeleri `[[120, 40], [400, 80], [430, 320], [70, 290]]` (sol-üst, sağ-üst, sağ-alt, sol-alt) → `[[0, 0], [400, 0], [400, 300], [0, 300]]`; `H.shape` = `(3, 3)`, sonuç 400 x 300 (K08d, G08 e6).

## Tuzaklar
- Perspektifte nokta sırası yanlışsa sonuç bozulur (G08 e7 sınav notu).
- `warpPerspective` çıktı boyutu (genişlik, yükseklik): `(400, 300)` (K08d).

## Bağlantılar
- Önkoşul: [[affine-donusum]] · [[ters-esleme]]
- Geçtiği bölümler: [[08-rotation-flip-affine-and-perspective]]
