---
tip: kavram
terim_en: "replication"
kaynak_bolumler: [F05]
guven: orta
durum: video
son_teyit: 2026-11-26
---
# Replikasyon (replication)

## Tanım
Bir getiri tablosunu (payoff) hisse ve tahvilden kurulu bir portföyle, her durumda aynı değeri verecek biçimde kopyalamaktır; bu portföye replikasyon portföyü denir (F05 m4).

## Sembol tablosu
| sembol | anlam |
|---|---|
| $x$ | hisse adedi (F05 m4) |
| $y$ | tahvil adedi; negatif ise borç (F05 m6) |
| $C(1)$ | kopyalanacak getiri (F05 m4) |

## Çekirdek
- Koşul: $x\,S(1) + y\,A(1) = C(1)$ her durumda (F05 m4). İki durum, iki denklem, iki bilinmeyen (F05 m5). Bkz. [[portfoy]].
- Yarın aynı değerdeyse bugün de aynı fiyatta olmalıdır; yoksa arbitraj doğar (F05 m8). Bkz. [[arbitraj]].
- Çözümde olasılık yoktur; bu yüzden fiyat gerçek $p$'ye bağlı değildir (F05 m9). Bkz. [[risk-notr-olasilik]].

## Kanonik örnek
$A(1) = 108$, $S(1) = 130$ ya da $90$, getiri $30$ ya da $0$ (F05 girdi):
1. $130x + 108y = 30$ ve $90x + 108y = 0$ (F05 m5).
2. Çıkarma: $40x = 30$, $x = 0{,}75$; $y = -0{,}625$ (F05 m6).
3. Sağlama: $0{,}75 \cdot 130 - 0{,}625 \cdot 108 = 30$; $0{,}75 \cdot 90 - 0{,}625 \cdot 108 = 0$ (F05 m7).
4. Maliyet: $0{,}75 \cdot 100 - 0{,}625 \cdot 100 = 12{,}50$ (F05 m8).

## Tuzaklar
- $y$'nin eksi işareti borçlanmadır (F05 m6).
- Hisse iki durumda aynı fiyatı verirse sistem çözülemez; kaynakta bu durum incelenmiyor [?].

## Bağlantılar
- Önkoşul: [[portfoy]] · [[riskli-varlik]] · [[risksiz-varlik]] · [[arbitraj]]
- Bunu kullanan: [[alim-opsiyonu]] · [[risk-notr-olasilik]]
- Geçtiği bölümler: [[05-call-option-and-replication]]
