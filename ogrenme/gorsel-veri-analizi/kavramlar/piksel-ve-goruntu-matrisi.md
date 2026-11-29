---
tip: kavram
terim_en: "pixel and image matrix"
kaynak_bolumler: [G01, G03, G05]
guven: orta
durum: filmden-izlendi
son_teyit: 2026-11-29
---
# Piksel ve görüntü matrisi (pixel and image matrix)

## Tanım
Piksel (picture element) adreslenebilen en küçük örnektir; dijital görüntü pikselleri satır ve sütuna dizen ayrık bir matristir, $I[m,n]$ (G01 c2, G01 c6).

## Sembol tablosu
| sembol | anlam |
|---|---|
| $f(x,y)$ | sürekli (analog) görüntü (G01 c5) |
| $I[m,n]$ | ayrık (dijital) görüntü matrisi (G01 c6) |
| $I(r,c)$ | $r$. satır, $c$. sütundaki piksel değeri (G01 c4) |
| $H \times W \times C$ | yükseklik, genişlik, kanal (G03 c11) |

## Çekirdek
- Gri görüntüde her piksel tek sayı, renklide üç sayı taşır (G01 c3, G01 c14).
- 8 bitte değerler 0-255: 0 siyah, 128 orta gri, 255 beyaz (G01 c13, G01 c14).
- Kodda bu matris bir NumPy dizisidir; gri 2B, renkli 3B (G05 c2, G05 c20). Bkz. [[numpy-indeksleme]].

## Kanonik örnek
`kamera.png[120:128, 250:258]` bölgesi büyütülünce 8x8 sayı ızgarası olur; $I(120, 250)$ = 120. satır, 250. sütun (G01 e1, G01 c4). Gri `I(x, y) = 128`, `RGB` `I(x, y) = [128, 65, 210]` (G01 e4).

## Tuzaklar
- Konum satır-sütun sırasıyla yazılır; çizimdeki $(x, y)$ ile karıştırılmamalı (G06 c4).

## Bağlantılar
- Bunu kullanan: [[ornekleme-ve-nicemleme]] · [[rgb-renk-uzayi]] · [[numpy-indeksleme]] · [[goruntu-bellegi]]
- Geçtiği bölümler: [[01-digital-image-representation]] · [[03-color-spaces-and-image-memory]] · [[05-images-as-numpy-arrays]]
