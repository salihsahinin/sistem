---
tip: kavram
terim_en: "sampling and quantization"
kaynak_bolumler: [G01, G02]
guven: orta
durum: filmden-izlendi
son_teyit: 2026-11-29
---
# Örnekleme ve nicemleme (sampling and quantization)

## Tanım
Süreklinden ayrığa iki adım: örnekleme konumu ayrıklaştırır (eşit aralıkla nokta alır), nicemleme değeri ayrıklaştırır (her noktayı en yakın seviyeye yuvarlar) (G01 c7, G01 c8, G01 c9).

## Sembol tablosu
| sembol | anlam |
|---|---|
| $Q(f)$ | nicemlenmiş değer (G01 e3) |
| $e(x,y)$ | nicemleme hatası (G01 e3) |
| $b$ | bit derinliği (G01 e4) |
| $L = 2^b$ | seviye sayısı (G01 e4) |

## Çekirdek
- Örnekleme uzaysal ayrıntıyı, nicemleme ton ayrıntısını belirler (G01 c11).
- Hata: $e(x,y) = f(x,y) - Q(f(x,y))$ (G01 e3).
- Seviye sayısı bit derinliğinden gelir: $L = 2^b$ (G01 c12).
- Az örnek ayrıntıyı siler (512, 64, 16 piksel), az ton bantlaşma (banding) üretir (G02 c2, G02 c3).
- Çözünürlük $N_{pixel} = W \times H$ (G02 e1).

## Kanonik örnek
$b = 1 \to 2$, $8 \to 256$, $12 \to 4.096$, $16 \to 65.536$ seviye (G01 e4). 1280 x 720 görüntüde 921.600 piksel (G02 e1).

## Tuzaklar
- Daha fazla bit tek başına daha iyi görüntü değildir (G01 c15).
- Yüksek çözünürlük yüksek kalite değildir (G02 c4).

## Bağlantılar
- Önkoşul: [[piksel-ve-goruntu-matrisi]]
- Bunu kullanan: [[aliasing]] · [[goruntu-bellegi]]
- Geçtiği bölümler: [[01-digital-image-representation]] · [[02-resolution-aspect-ratio-and-aliasing]]
