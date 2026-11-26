---
tip: kavram
terim_en: "call option"
kaynak_bolumler: [F05]
guven: orta
durum: video
son_teyit: 2026-11-26
---
# Alım opsiyonu (call option)

## Tanım
Hisseyi ileride $X$ fiyatından alma hakkıdır; hak, zorunluluk değildir (F05 m1). Forward zorunluluk, opsiyon haktır (F05 m1; anlatım v2).

## Sembol tablosu
| sembol | anlam |
|---|---|
| $X$ | kullanım fiyatı (strike price) (F05 m1) |
| $C(0)$ | opsiyonun bugünkü fiyatı (F05 m2) |
| $C(1)$ | opsiyonun yarınki getirisi (payoff) (F05 m4) |

## Çekirdek
- Hisse $X$'in üstündeyse hak kullanılır ve kazanç hisse fiyatı eksi $X$'tir; altındaysa kullanılmaz ve kazanç $0$'dır (F05 m2).
- Yarınki getiri iki sayıdır; bugünkü fiyat ise bilinmez. Fiyat, aynı getiriyi veren hisse ve tahvil portföyünün maliyetine eşittir (F05 m3, F05 m8). Bkz. [[replikasyon]].
- Yukarı çıkma olasılığı bilinmez ve fiyatta kullanılmaz (F05 m3, F05 m9). Bkz. [[arbitraj]].

## Kanonik örnek
$S(0) = 100$, $S(1) = 130$ ya da $90$, $X = 100$, $A(1) = 108$ (F05 girdi):
1. Getiri tablosu: $130 - 100 = 30$ ve $0$ (F05 m2).
2. Replikasyon: $x = 0{,}75$, $y = -0{,}625$ (F05 m6).
3. $C(0) = 0{,}75 \cdot 100 - 0{,}625 \cdot 100 = 12{,}50$ (F05 m8).

## Tuzaklar
- Getiri hiçbir zaman negatif değildir (F05 m2); ödenen bugünkü fiyat ise ayrıca hesaplanır.
- $p$ hesaba girmez (F05 m9).

## Bağlantılar
- Önkoşul: [[riskli-varlik]] · [[risksiz-varlik]] · [[portfoy]]
- Bunu kullanan: [[risk-notr-olasilik]]
- Geçtiği bölümler: [[05-call-option-and-replication]]
