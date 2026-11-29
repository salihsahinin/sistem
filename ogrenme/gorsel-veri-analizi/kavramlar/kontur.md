---
tip: kavram
terim_en: "contour and shape descriptors"
kaynak_bolumler: [G16, G22]
guven: orta
durum: izlenmedi
son_teyit: 2026-11-29
---
# Kontur (contour and shape descriptors)

## Tanım
Bir nesnenin sınırını oluşturan noktalar dizisidir; `cv2.findContours` ikili görüntüden çıkarır (G16 c1, G16 c2).

## Sembol tablosu
| sembol / fonksiyon | anlam |
|---|---|
| $A$ | alan, `cv2.contourArea` (G16 e2) |
| $P$ | çevre, `cv2.arcLength(contour, True)` (G16 c10) |
| $C = 4\pi A / P^2$ | dairesellik (circularity) (G16 e3) |
| $m_{00}, m_{10}, m_{01}$ | momentler, `cv2.moments` (G16 c17) |
| `boundingRect` | eksen paralel kutu $(x, y, w, h)$ (G16 c15) |
| `minAreaRect` | döndürülmüş en sıkı kutu (G16 c16) |

## Çekirdek
- `RETR_EXTERNAL` yalnız en dış konturlar; `CHAIN_APPROX_SIMPLE` gereksiz ara noktaları atar (G16 c3).
- `findContours` `(contours, hierarchy)` döner (G16 c4, G22 e2).
- Daire dairesellikte 1'e en yakın, üçgen en düşük (G16 c11).
- Ağırlık merkezi: $c_x = m_{10}/m_{00}$, $c_y = m_{01}/m_{00}$ (G16 c17).

## Kanonik örnek
`b = np.zeros((6, 6), np.uint8); b[1:5, 1:5] = 255` (G16 e2):
1. Köşeler (1,1) (1,4) (4,4) (4,1); kenar uzunluğu 3.
2. $A = 9$ (piksel sayısı 16), $P = 12$.
3. $C = 36\pi / 144 \approx 0{,}79$.

## Tuzaklar
- `findContours` ikili görüntü ister (G16 e1 sınav notu).
- `contourArea` piksel sayısı değildir: sınırın içi (G16 c7).
- Alan ve çevre piksel birimindedir (G16 c9).
- Eşik değişince kontur sayısı değişir: `sekiller.png`'de 127 → 3, 250 → 4 (G16 e4).
- Kontur yaklaştırma, çokgen bulma, moment ayrıntıları ve bağlı bileşen analizi sınav dışıdır; tabanda yok (P §1).

## Bağlantılar
- Önkoşul: [[esikleme]] · [[goruntu-maskesi]] · [[numpy-indeksleme]]
- Bunu kullanan: [[oznitelik-vektoru]]
- Geçtiği bölümler: [[16-contours-and-shape-descriptors]] · [[22-applications-and-exam-summary]]
