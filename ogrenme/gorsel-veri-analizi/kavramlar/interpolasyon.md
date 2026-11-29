---
tip: kavram
terim_en: "interpolation"
kaynak_bolumler: [G07]
guven: orta
durum: filmden-izlendi
son_teyit: 2026-11-29
---
# İnterpolasyon (interpolation)

## Tanım
Ters eşleme hedef pikseli kaynakta hücreler arasına düşürdüğünde değeri komşulardan hesaplamaktır (G07 c5, G07 c6).

## Sembol tablosu
| sabit | anlam (G07 e4, G07 e5) |
|---|---|
| `INTER_NEAREST` | en yakın komşu: tek pikseli kopyalar, basamaklı |
| `INTER_LINEAR` | bilineer: 4 komşu, yumuşak |
| `INTER_CUBIC` | bikübik: 4x4 komşu, daha keskin |
| `INTER_AREA` | küçültmede alan ortalaması |

## Çekirdek
- Bilineer: en yakın dört pikselin uzaklıkla ağırlıklı ortalaması; önce yatayda iki ara değer, sonra dikeyde tek sonuç (G07 c7, G07 c8, G07 c9).
- $I(x,y) = \sum_{i=0}^{1}\sum_{j=0}^{1} w_{ij}\, I(x_i,y_j)$ (G07 e3).
- Kaynak koordinatı: $x = \frac{x'+0{,}5}{s} - 0{,}5$ (G07 e3).

## Kanonik örnek
`a` = `[[10,20,30,40],[50,60,70,80],...]`, 8x8'e büyütme, hedef $(y=1, x=3)$ (G07 e3):
1. $x = 1{,}25$, $y = 0{,}25$.
2. Üst: $20 + 0{,}25 \cdot 10 = 22{,}5$; alt: $60 + 0{,}25 \cdot 10 = 62{,}5$.
3. Dikey: $22{,}5 + 0{,}25 \cdot 40 = 32{,}5$; OpenCV çıktısı 32 (G07 c10, G07 c11).

## Tuzaklar
- Etiket görüntüsünde `INTER_NEAREST`: ara değer üretmez (G07 e5 sınav notu).
- Bikübik olmayan ayrıntıyı geri getirmez (G07 c14).
- OpenCV sabit noktalı hesapla tam sayı yazar: 32,5 yerine 32 (G07 c11).

## Bağlantılar
- Önkoşul: [[ters-esleme]]
- Bunu kullanan: [[affine-donusum]] · [[perspektif-donusum]] · [[aliasing]]
- Geçtiği bölümler: [[07-image-scaling-and-interpolation]]
