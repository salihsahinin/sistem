---
tip: kavram
terim_en: "portfolio"
kaynak_bolumler: [F03, F05]
guven: orta
durum: kitap+video
son_teyit: 2026-11-26
---
# Portföy (portfolio)

## Tanım
Elde tutulan $x$ adet hisse ve $y$ adet tahvildir; değeri $V(n) = x\,S(n) + y\,A(n)$ (F03 m1).

## Sembol tablosu
| sembol | anlam |
|---|---|
| $x$ | hisse adedi, negatif olabilir (açığa satış) (F03 m1; F01 m5) |
| $y$ | tahvil adedi, negatif ise borç (F05 m6) |
| $V(n)$ | portföyün $n$ anındaki değeri (F03 m1) |
| $K_V$ | portföyün getirisi, $\dfrac{V(1)-V(0)}{V(0)}$ (F03 m4) |

## Çekirdek
- Hisse belirsiz olduğu için portföy yarın iki değer alır (F03 m3).
- Portföy iki iş görür: getirisi ve riski ölçülür (F03 m4 - F03 m7), ya da bir hedef getiriyi taklit etmek için kurulur (F05 m4). Bkz. [[beklenen-getiri-ve-risk]], [[replikasyon]].
- Negatif bileşen kısa pozisyon ya da borçtur: $y = -0{,}625$ borç demektir (F05 m6). Bkz. [[aciga-satis]].

## Kanonik örnek
$x = 40$, $y = 42$; $S(0) = 70$, $A(0) = 100$:
$$V(0) = 40 \cdot 70 + 42 \cdot 100 = 7000$$
Yarın: $V(1) = 8630$ ya da $7230$ ($A(1) = 115$, $S(1) = 95$ ya da $60$) (F03 m2, F03 m3).

## Tuzaklar
- Getiri portföyün başlangıç değerine oranlanır; hisse adedine değil (F03 m4).

## Bağlantılar
- Önkoşul: [[risksiz-varlik]] · [[riskli-varlik]]
- Bunu kullanan: [[beklenen-getiri-ve-risk]] · [[replikasyon]]
- Geçtiği bölümler: [[03-portfolio-return-and-risk]] · [[05-call-option-and-replication]]
