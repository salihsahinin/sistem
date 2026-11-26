---
tip: kavram
terim_en: "arbitrage"
kaynak_bolumler: [F01, F02, F04, F05]
guven: orta
durum: kitap+video
son_teyit: 2026-11-26
---
# Arbitraj (arbitrage)

## Tanım
Sıfır sermayeyle, zarar riski olmadan kâr etmektir (F01 m6). **Arbitraj yok ilkesi** (no-arbitrage), piyasada böyle bir fırsatın bulunmadığını kabul eder; dersin belkemiğidir (F01 m6).

## Sembol tablosu
| sembol | anlam |
|---|---|
| $A(n)$ | risksiz varlığın fiyatı (F01 m3) |
| $S(n)$ | riskli varlığın fiyatı (F01 m4) |
| $r$ | bir adımlık risksiz getiri (F04 m4) |
| $F$ | forward fiyatı (F04 m1) |

## Çekirdek
- Arbitraj fırsatı gösterilirken sermaye sıfır tutulur: borç alınır ya da hisse açığa satılır (F02 m4, F02 m6). Bkz. [[aciga-satis]].
- Fırsat varsa fiyat piyasada yaşayamaz; ilke bu yüzden fiyatları belirler: bundan sonraki her fiyat bu ilkeden çıkar (F01 m6; anlatım v2).
- Üç kullanım: tahvil getirisi hisse fiyatları arasında kalır (F02 m7); forward fiyatı faizle büyümüş hisse fiyatıdır (F04 m8); opsiyon fiyatı replikasyon maliyetidir (F05 m8).

## Kanonik örnek
$S(0) = A(0) = 100$, $S^u = 120$, $S^d = 104$, $A(1) = 103$ (F02 girdi, F02 m4):
1. $100$ dolar borç al, hisse al.
2. Yarın borç $103$. Hisse $120$ ise $120 - 103 = +17$; $104$ ise $104 - 103 = +1$.
3. Sermaye sıfır, kayıp imkânsız: arbitraj (F02 m5).

Forward örneği: $F = 39{,}20$, $S(0) = 35$, $r = 8\%$; borçla hisse al, kısa forward gir; kâr $39{,}20 - 37{,}80 = 1{,}40$ (F04 m5, F04 m6, F04 m7).

## Tuzaklar
- Kazancın küçük olması arbitrajı ortadan kaldırmaz; ölçüt kayıp olasılığının sıfır olmasıdır (F02 m5).
- Arbitraj yok ilkesi modelin altı kabulünden biridir (F01 m5, F01 m6).

## Bağlantılar
- Önkoşul: [[risksiz-varlik]] · [[riskli-varlik]] · [[aciga-satis]]
- Bunu kullanan: [[forward-sozlesmesi]] · [[replikasyon]] · [[alim-opsiyonu]] · [[d-r-u-kosulu]]
- Geçtiği bölümler: [[01-market-and-model-assumptions]] · [[02-one-step-binomial-model]] · [[04-forward-contracts]] · [[05-call-option-and-replication]]
