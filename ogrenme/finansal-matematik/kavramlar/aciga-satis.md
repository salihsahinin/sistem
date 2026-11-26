---
tip: kavram
terim_en: "short selling"
kaynak_bolumler: [F01, F02, F04]
guven: orta
durum: kitap+video
son_teyit: 2026-11-26
---
# Açığa satış (short selling)

## Tanım
Elde olmayan hisseyi satmaktır; sonra geri alınır. Model, açığa satışı serbest kabul eder (F01 m5).

## Sembol tablosu
| sembol | anlam |
|---|---|
| $x < 0$ | açığa satılan hisse adedi [kaynak dışı: işaret gösterimi; kaynak yalnız $y<0$ için borç der (F05 m6)] |
| $S(1)$ | geri alma fiyatı (F02 m6) |

## Çekirdek
- Açığa satışla elde edilen para tahvile yatırılır; teslim gününde hisse geri alınır (F02 m6). Kâr, tahvilin değeri ile geri alma maliyeti arasındaki farktır.
- Bu yüzden $A(1)$ bandın üstündeyse arbitraj vardır (F02 m6). Bkz. [[arbitraj]].
- Forward fiyatı çok düşükse strateji ters çevrilir: açığa sat, faize yatır, uzun forward al (F04 T). Bkz. [[forward-sozlesmesi]].

## Kanonik örnek
$A(1) = 125$, $S^u = 120$, $S^d = 104$: hisse açığa satılır, $100$ dolar tahvile yatırılır. Yarın $125 - 120 = +5$ ya da $125 - 104 = +21$ (F02 m6).

## Tuzaklar
- Açığa satışın kısıtlandığı bir piyasada bu arbitraj kurulamaz; model bunu serbest kabul eder (F01 m5).

## Bağlantılar
- Önkoşul: [[riskli-varlik]] · [[risksiz-varlik]]
- Bunu kullanan: [[arbitraj]] · [[forward-sozlesmesi]]
- Geçtiği bölümler: [[01-market-and-model-assumptions]] · [[02-one-step-binomial-model]] · [[04-forward-contracts]]
