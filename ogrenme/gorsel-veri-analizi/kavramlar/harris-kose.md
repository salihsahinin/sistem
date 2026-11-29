---
tip: kavram
terim_en: "Harris corner detector"
kaynak_bolumler: [G18, G19]
guven: orta
durum: izlenmedi
son_teyit: 2026-11-29
---
# Harris köşe (Harris corner detector)

## Tanım
Pencere içindeki türev çarpımlarından yapı tensörü $M$'yi kurup $R = \det(M) - k\,[\mathrm{iz}(M)]^2$ yanıtıyla köşe arayan yöntemdir (G18 c7, G18 c10).

## Sembol tablosu
| sembol | anlam |
|---|---|
| $I_x, I_y$ | Sobel türevleri (G18 c6) |
| $M$ | yapı tensörü (structure tensor) (G18 e2) |
| $\lambda_1, \lambda_2$ | $M$'nin özdeğerleri (G18 c9) |
| $k$ | Harris sabiti, genellikle 0,04-0,06 (G18 c18) |

## Çekirdek
$$M = \begin{bmatrix} \sum I_x^2 & \sum I_x I_y \\ \sum I_x I_y & \sum I_y^2 \end{bmatrix},\qquad R = \det(M) - k\,[\mathrm{trace}(M)]^2$$
(G18 e2, G18 e3)
- $\det(M) = \lambda_1 \lambda_2$, $\mathrm{iz}(M) = \lambda_1 + \lambda_2$ (G18 c11).
- Büyük pozitif $R$ köşe, negatif $R$ kenar, sıfıra yakın düz (G18 c15).

## Kanonik örnek
9x9 görüntü, sağ alt 5x5 blok 1; köşe penceresi (satır 3-5, sütun 3-5): $M = [[52, 16], [16, 52]]$, $R = 52 \cdot 52 - 16^2 - 0{,}04 \cdot 104^2 = 2015{,}4$, $\lambda = 36, 68$. Kenar penceresi $R = -368{,}6$ ($\lambda = 0, 96$); düz pencere $R = 0$ (G18 e2, G18 e3).

## Tuzaklar
- `cornerHarris` float32 ister (G18 e4 sınav notu).
- Eşik katsayısı 0,01 evrensel değil (G18 e5 sınav notu).
- `ksize` pozitif tek sayı (G18 c25).
- Gürültü ve ölçekten etkilenir (G18 c26).

## Bağlantılar
- Önkoşul: [[sobel]]
- Bunu kullanan: [[shi-tomasi]] · [[oznitelik-vektoru]]
- Geçtiği bölümler: [[18-harris-corner-detection]] · [[19-shi-tomasi-corner-detection]]
