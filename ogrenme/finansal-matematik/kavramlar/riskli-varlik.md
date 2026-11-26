---
tip: kavram
terim_en: "risky asset"
kaynak_bolumler: [F01, F02, F03, F04, F05]
guven: orta
durum: kitap+video
son_teyit: 2026-11-26
---
# Riskli varlık (risky asset)

## Tanım
Yarınki değeri belli olmayan menkul kıymettir: hisse senedi, döviz, altın, emtia (F01 m4). Fiyatı $S$ ile gösterilir.

## Sembol tablosu
| sembol | anlam |
|---|---|
| $S(n)$ | $n$ anındaki fiyat (F01 ortak) |
| $S^u$, $S^d$ | tek adımda yukarı ve aşağı fiyat (F02 m1) |
| $p$ | yukarı hareketin gerçek olasılığı (F01 ortak) |
| $x$ | portföydeki hisse adedi (F03 m1) |

## Çekirdek
- Belirsizlik modelde iki değerle temsil edilir: ya $S^u$ ya $S^d$ (F02 m1). Bkz. [[binom-agaci]].
- Fiyat rastgeledir ama hep pozitiftir; bu iki model sadeleştirmesidir (F01 m5).
- Riski, getirinin standart sapmasıdır; tahvile göre daha yüksek beklenen getiri risk üstlenmeyi gerektirir (F03 m6, F03 m8). Bkz. [[beklenen-getiri-ve-risk]].
- Açığa satılabilir (F01 m5). Bkz. [[aciga-satis]].

## Kanonik örnek
$S(0) = 70$; yarın $95$ (olasılık $0{,}65$) ya da $60$ (olasılık $0{,}35$) (F03 girdi). Başka örnek: $S(0) = 100$, $S^u = 120$, $S^d = 104$ (F02 girdi).

## Tuzaklar
- Gerçek olasılık $p$ opsiyon fiyatında kullanılmaz (F05 m9).
- Hissenin fiyat aralığı tahvil getirisini kısıtlar, tersi değil: $S^d < A(1) < S^u$ (F02 m7).

## Bağlantılar
- Önkoşul: [[risksiz-varlik]]
- Bunu kullanan: [[portfoy]] · [[beklenen-getiri-ve-risk]] · [[forward-sozlesmesi]] · [[alim-opsiyonu]] · [[binom-agaci]]
- Geçtiği bölümler: [[01-market-and-model-assumptions]] · [[02-one-step-binomial-model]] · [[03-portfolio-return-and-risk]] · [[04-forward-contracts]] · [[05-call-option-and-replication]]
