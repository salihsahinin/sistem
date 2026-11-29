---
tip: kavram
terim_en: "RGB color space"
kaynak_bolumler: [G03, G12]
guven: orta
durum: filmden-izlendi
son_teyit: 2026-11-29
---
# `RGB` renk uzayı (`RGB` color space)

## Tanım
Her piksel kırmızı, yeşil, mavi olmak üzere üç sayı taşır; her kanal 0-255 (G03 c2, G03 c3).

## Sembol tablosu
| sembol | anlam |
|---|---|
| $I(x,y) = [R, G, B]$ | renkli piksel (G03 e1) |
| $C$ | kanal sayısı; `RGB`'de 3 (G03 e4) |

## Çekirdek
- Toplam renk sayısı $256^3 = 16.777.216$ (G03 e1).
- `RGB` küpü: köşelerde siyah $(0,0,0)$, beyaz $(255,255,255)$, kırmızı $(255,0,0)$, yeşil $(0,255,0)$, mavi $(0,0,255)$ (G03 e2).
- Üç kanal ayrılınca her biri gri bir görüntüdür; `cv2.split` ile ayrılır (G03 c4, G12 c2).
- `RGB`'de renk ile parlaklık ayrışmaz; renk analizi zorlaşır, bu yüzden `HSV` kullanılır (G03 c6). Bkz. [[hsv]].

## Kanonik örnek
`sekiller.png`'de kırmızı daire R kanalında parlak, B kanalında koyudur (G12 c3).

## Tuzaklar
- OpenCV kanalları B, G, R sırasıyla tutar (G05 c14). Bkz. [[bgr-rgb-sirasi]].
- Tek kanal rengi kesin söylemez; ışık da etkiler (G12 c4).

## Bağlantılar
- Önkoşul: [[piksel-ve-goruntu-matrisi]]
- Bunu kullanan: [[hsv]] · [[bgr-rgb-sirasi]] · [[goruntu-bellegi]]
- Geçtiği bölümler: [[03-color-spaces-and-image-memory]] · [[12-hsv-color-segmentation]]
