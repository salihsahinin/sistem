---
tip: kavram
terim_en: "convolution"
kaynak_bolumler: [G13, G14]
guven: orta
durum: izlenmedi
son_teyit: 2026-11-29
---
# Konvolüsyon (convolution)

## Tanım
Küçük bir ağırlık matrisinin (çekirdek, kernel) görüntü üstünde kayıp her konumda altındaki sayılarla çarpılıp toplanmasıdır; sonuç pikselin yeni değeridir (G13 c1, G13 c2, G13 c4).

## Sembol tablosu
| sembol | anlam |
|---|---|
| $K(i,j)$ | çekirdek ağırlığı |
| $I(x,y)$ | girdi |
| $I'(x,y)$ | çıktı |

## Çekirdek
$$I'(x,y) = \sum_i \sum_j K(i,j)\, I(x-i,\, y-j)$$
(G13 e1)
- Pencere bir piksel kayar, aynı hesap her konumda tekrarlanır (G13 c6).
- OpenCV aslında korelasyon hesaplar; simetrik çekirdekte sonuç aynıdır (G13 c7).
- Çekirdek seçimi filtreyi belirler: ortalama ($1/9$), Gaussian, keskinleştirme, Sobel (G13 c3, G14 e2). Bkz. [[gaussian-filtre]] · [[keskinlestirme]] · [[sobel]].
- Genel çekirdek `cv2.filter2D(img, -1, kernel)` ile uygulanır (K13e).

## Kanonik örnek
`kamera.png` 130-132. satır, 260-262. sütun, ortalama çekirdeği (G13 e1):
$$\frac{1}{9}(107+126+180+178+170+165+189+164+162) = \frac{1441}{9} = 160{,}1$$
`cv2.blur` `uint8` sonucu 160 (G13 c5).

## Tuzaklar
- Çekirdek boyutu pozitif tek sayı (G13 e2 sınav notu).
- Çıktı `uint8` ise kesir atılır (160,1 → 160) (G13 c5).

## Bağlantılar
- Önkoşul: [[piksel-ve-goruntu-matrisi]]
- Bunu kullanan: [[gaussian-filtre]] · [[keskinlestirme]] · [[sobel]] · [[laplacian-ve-log]] · [[median-filtre]] (karşıt: doğrusal değil)
- Geçtiği bölümler: [[13-filtering-and-convolution]] · [[14-edge-detection]]
