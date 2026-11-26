---
tip: kavram
terim_en: "no-arbitrage condition d < r < u"
kaynak_bolumler: [F07, S2]
guven: orta
durum: video
son_teyit: 2026-11-26
---
# $d<r<u$ koşulu (no-arbitrage condition)

## Tanım
Tek adımlı binom modelinde arbitraj olmamasının eşdeğer koşuludur: banka getirisi $r$, hissenin iki getirisi $d$ ile $u$ arasında olmalıdır (S2 soru-kartı, F07 m3). Aynı koşul $0<p_*<1$ demektir (S2 p*).

## Sembol tablosu
| sembol | anlam |
|---|---|
| $d$, $u$ | hissenin aşağı ve yukarı getirisi, $d<u$ |
| $r$ | bankanın bir adımlık getirisi |
| $V(n)$ | portföyün $n$ anındaki değeri |
| $p_*$ | $\frac{r-d}{u-d}$ |

## Çekirdek
- $r\ge u$ ise 1 hisse açığa sat, $S(0)$'ı bankaya yat: $V(0)=0$, $V(1)=S(0)(r-u)\ge0$ ya da $S(0)(r-d)>0$; arbitraj (S2 durum-1).
- $r\le d$ ise bankadan $S(0)$ borç al, 1 hisse al: $V(1)=S(0)(u-r)>0$ ya da $S(0)(d-r)\ge0$; arbitraj (S2 durum-2).
- Tersi: $d<r<u$ ise herhangi bir portföyün $V(1)$ değerleri $xS(0)(u-r)$ ve $xS(0)(d-r)$, zıt işaretli, arbitraj yok (S2 tersi).
- $p_*>0\iff r>d$ ve $p_*<1\iff r<u$; yani $0<p_*<1\iff d<r<u$ (S2 p*).

## Kanonik örnek
$d=-0{,}1$, $u=0{,}2$, hisse 100. $r=0{,}25$ ise açığa sat, bankaya yat: bir adım sonra 125; geri alım 120 ya da 90; kalan $+5$ ya da $+35$ (S2 sezgi). $r=-0{,}15$ ise 100 borç al, hisse al: borç 85; hisse 120 ya da 90; kalan $+35$ ya da $+5$ (S2 sezgi).

## Tuzaklar
- Koşul bozulursa $p_*$ 0-1 aralığından taşar (S2 p*).
- Sınavda iki durum yeter; tam puan için tersi de bir satırda yazılır (S2 durum-2).
- Bu soru çıkmış sorularda doğrudan yok, sınıfın tahminidir (S2 soru-kartı).

## Bağlantılar
- Önkoşul: [[arbitraj]] · [[aciga-satis]] · [[portfoy]]
- Bunu kullanan: [[risk-notr-olasilik]] · [[binom-agaci]]
- Geçtiği bölümler: [[07-binomial-tree-model]] · [[s2-no-arbitrage-d-r-u]]
