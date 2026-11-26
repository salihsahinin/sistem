---
tip: kavram
terim_en: "risk-free asset"
kaynak_bolumler: [F01, F02, F03, F04, F05]
guven: orta
durum: kitap+video
son_teyit: 2026-11-26
---
# Risksiz varlık (risk-free asset)

## Tanım
Yarınki değeri bugünden belli olan menkul kıymettir: banka mevduatı, tahvil (F01 m3). Fiyatı $A$ ile, bir adımlık getirisi $r$ ile gösterilir (F01 ortak; F04 m4).

## Sembol tablosu
| sembol | anlam |
|---|---|
| $A(n)$ | $n$ anındaki fiyat (F01 ortak) |
| $r$ | bir adımlık risksiz getiri; $A(1) = A(0)(1 + r)$ (F01 ortak) |
| $y$ | portföydeki tahvil adedi (F03 m1) |

## Çekirdek
- Tek yoldan gider: $A(0)$ ve $A(1)$ ikisi de bellidir (F02 m2). Bu yüzden getirisinde belirsizlik yoktur ve riski sıfırdır (F03 m8).
- Banka borcu da aynı yoldan büyür: $35$ dolar borç, $8\%$ faizle $35 \cdot 1{,}08 = 37{,}80$ olur (F04 m6). Borç almak, tahvil açığa satmak gibi okunabilir [kaynak dışı].
- Fiyatı serbest değildir: $S(0) = A(0)$ ise arbitraj yok ilkesi $S^d < A(1) < S^u$ ister (F02 m3). Bkz. [[arbitraj]].

## Kanonik örnek
$A(0) = 100$, $A(1) = 115$ ise getiri $\%15$; tamamı tahvil portföyünde risk sıfırdır (F03 m8). Aynı fiyatla $A(0) = 100$, $A(1) = 108$ iken faiz $r = 8\%$ (F04 girdi).

## Tuzaklar
- "Risksiz" ödemenin belli olması demektir; getirinin sıfır olması demek değildir (F03 m8).

## Bağlantılar
- Önkoşul: yok
- Bunu kullanan: [[portfoy]] · [[forward-sozlesmesi]] · [[replikasyon]] · [[arbitraj]]
- Karşıtı: [[riskli-varlik]]
- Geçtiği bölümler: [[01-market-and-model-assumptions]] · [[02-one-step-binomial-model]] · [[03-portfolio-return-and-risk]] · [[04-forward-contracts]] · [[05-call-option-and-replication]]
