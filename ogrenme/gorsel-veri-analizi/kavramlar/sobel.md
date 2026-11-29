---
tip: kavram
terim_en: "Sobel operator and image gradient"
kaynak_bolumler: [G14, G18]
guven: orta
durum: izlenmedi
son_teyit: 2026-11-29
---
# Sobel (Sobel operator and image gradient)

## Tanım
Yatay ve dikey birinci türevi 3x3 çekirdekle hesaplayan operatördür; iki türevden gradyan (gradient) büyüklüğü bulunur (G14 c3, G14 c6).

## Sembol tablosu
| sembol | anlam |
|---|---|
| $G_x$, $G_y$ | yatay ve dikey türev |
| $G$ | gradyan büyüklüğü |
| $K_x$, $K_y$ | Sobel çekirdekleri |

## Çekirdek
- $\nabla I = [\partial I/\partial x,\ \partial I/\partial y]^T$, $G = \sqrt{G_x^2 + G_y^2}$ (G14 e1).
- $K_x$ = `[[-1,0,1],[-2,0,2],[-1,0,1]]`: sağ sütun eklenir, sol çıkarılır, orta satır 2 kat; $K_y$ = `[[-1,-2,-1],[0,0,0],[1,2,1]]` (G14 e2, G14 c6, G14 c8).
- `dx=1, dy=0` yatay, `dx=0, dy=1` dikey türev; `cv2.magnitude` büyüklük (G14 c11, G14 c13).
- Scharr 3x3'te yön doğruluğu daha iyi; `ksize=-1` Scharr çekirdeğini kullanır (G14 c16, G14 c17).
- Harris'in $I_x$, $I_y$ türevleri de Sobel'dir (G18 e2). Bkz. [[harris-kose]].

## Kanonik örnek
`kamera.png` 373-375. satır, 276-278. sütun `[[216 85 61] [174 78 60] [127 68 60]]` (G14 e2):
- $G_x = -450$ (soldan sağa parlaklık düşüyor), $G_y = -124$, $G = \sqrt{450^2 + 124^2} \approx 466{,}8$ (G14 e2, G14 c7-c9).

## Tuzaklar
- Sobel çıktısı float olmalı: `cv2.CV_32F`; negatif sonuç `uint8`'de kaybolur (G14 e3 sınav notu, G14 c10). Bkz. [[uint8-tasmasi]].
- Göstermek için `normalize` ya da `convertScaleAbs` ile 8 bite indirilir (G14 c14).
- `ksize` büyük her zaman iyi değil (G14 c15).
- Plan tuzak listesi `CV_64F` der, senaryo kodu `CV_32F` kullanır (P §4, K14a).

## Bağlantılar
- Önkoşul: [[konvolusyon]]
- Bunu kullanan: [[canny]] · [[harris-kose]] · [[shi-tomasi]]
- Geçtiği bölümler: [[14-edge-detection]] · [[18-harris-corner-detection]]
