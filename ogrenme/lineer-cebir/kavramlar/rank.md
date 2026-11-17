---
tip: kavram
terim_en: "rank"
kaynak_bolumler: [7, 8]
guven: orta
son_teyit: 2026-11-17
---
# Rank (rank)

## Tanım
Dönüşüm çıktısının boyut sayısı; daha kesin olarak sütun uzayının boyutudur (B07 8:22, B07 9:23).

## Sembol tablosu
| sembol | anlam |
|---|---|
| rank 1 | çıktı bir doğru (B07 8:06) |
| rank 2 | çıktı bir düzlem (B07 8:15) |
| rank 3 | 3B dönüşümün çıktısı tüm 3B uzay (B07 8:47) |
| tam rank (full rank) | rank, sütun sayısına eşit (B07 9:29) |

## Çekirdek
- Determinant sıfır durumları eşit kısıtlayıcı değildir: 3x3 matriste doğruya sıkıştırma, düzleme sıkıştırmaya göre çözüm olması bakımından çok daha zordur (B07 7:43, B07 7:48). Rank bu ayrımı adlandırır (B07 8:02).
- 2x2 matriste en iyi rank 2'dir: baz vektörleri tüm 2B uzayı kapsar ve determinant sıfır değildir (B07 8:28, B07 8:33).
- 3x3 matriste rank 2, çökmüş ama rank 1 kadar çökmemiş durumdur (B07 8:39). Determinantı sıfırdan farklı ve çıktısı tüm uzay ise rank 3'tür (B07 8:47).
- Rank, sütun uzayının boyutu olduğundan sütun sayısına eşit olduğunda matris tam ranktır (B07 9:23, B07 9:29). Tam ranklı dönüşümde orijine inen tek vektör sıfır vektördür (B07 9:46).
- Kare olmayan matris örneği: 2B'den 3B'ye giden bir matrisin sütun uzayı bir düzlemdir; boyutu girdi uzayının boyutuna eşit olduğu için tam ranktır (B08 1:57, B08 2:07).

## Kanonik örnek
3x2 matris, sütunları $(2, -1, -2)$ ve $(0, 1, 1)$ (B08 1:33): sütun uzayı 3B içinde orijinden geçen 2B bir düzlemdir (B08 1:57). Boyut 2, girdi uzayının boyutu 2, yani tam rank (B08 2:07).

## Tuzaklar
- Yalnız "determinant sıfır" demek yeterince ayrıntılı değildir; rank ayrımı gerekir (B07 8:02).
- Rank, kare olmayan matriste de tanımlıdır; tam rankın ölçüsü sütun sayısıdır, satır sayısı değildir (B07 9:29, B08 2:07).

## Bağlantılar
- Önkoşul: [[sutun-uzayi]] · [[determinant]] · [[span]]
- Bunu kullanan: [[null-uzayi]] · [[kare-olmayan-matris]]
- Geçtiği bölümler: [[07-inverse-matrices-column-space-null-space]] · [[08-nonsquare-matrices]]
