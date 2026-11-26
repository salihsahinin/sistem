---
tip: kavram
terim_en: "risk-neutral probability"
kaynak_bolumler: [F08, F09, S1, S2]
guven: orta
durum: video
son_teyit: 2026-11-26
---
# Risk-nötr olasılık (risk-neutral probability)

## Tanım
Hissenin beklenen getirisini banka getirisi $r$'ye eşitleyen yukarı olasılığıdır: $p_*=\frac{r-d}{u-d}$ (F08 m6, F08 m7). Gerçek olasılık değil, fiyatlama için hesap aracıdır (F08 m8). Diğer adı martingale olasılığıdır (F09 m9).

## Sembol tablosu
| sembol | anlam |
|---|---|
| $p_*$ | risk-nötr olasılık |
| $p$ | hissenin gerçek yukarı olasılığı |
| $E(K)=p\,u+(1-p)\,d$ | tek adımlık beklenen getiri (F08 m4) |
| $r$ | risksiz getiri |
| $E_*$ | $p_*$ ile alınan beklenen değer |

## Çekirdek
- $E(K)$, $d$ ile $u$ arasında $p$ ağırlıklı denge noktasıdır; $p$ büyükse $u$'ya yaklaşır (F08 m4, F08 m5).
- $E(K)=r$ olan özel $p$ aranır: $p_*u+(1-p_*)d=r$ (F08 m6).
- Çözüm: parantezi aç, $p_*(u-d)=r-d$, $(u-d)$'ye böl (F08 T).
- Opsiyon fiyatını $p_*$ belirler, $p$ değil; $C(0)=\frac{p_*C_u+(1-p_*)C_d}{1+r}$ biçimindeki hesap Bölüm 5 replikasyon fiyatıyla aynı çıkar (F08 T).

## Kanonik örnek
$u=0{,}10$, $d=-0{,}05$, $r=0{,}05$: $p_*=\frac{0{,}05-(-0{,}05)}{0{,}10-(-0{,}05)}=\frac23\approx0{,}67$ (F08 m7). Bir de $u=0{,}40$, $d=-0{,}10$, $r=0{,}10$: $p_*=\frac25$ (F09 m4). Çıkmış soruda $u=0{,}2$, $d=-0{,}1$, $r=0{,}1$: $p_*=\frac23$ (S1 c).

## Tuzaklar
- Gerçek $p$ ile karıştırma; $p=0{,}4$ ile hesap 90,88, $p_*=\frac23$ ile 98,01 (S1 kısa-yol).
- $p_*$ ancak $d<r<u$ ise 0 ile 1 arasındadır (S2 p*). Bkz. [[d-r-u-kosulu]].

## Bağlantılar
- Önkoşul: [[binom-agaci]] · [[beklenen-getiri-ve-risk]]
- Bunu kullanan: [[martingale]] · [[kosullu-beklenen-deger]] · [[replikasyon]]
- Geçtiği bölümler: [[08-expected-price-and-risk-neutral-probability]] · [[09-martingale-property]] · [[s1-three-step-binomial-tree]] · [[s2-no-arbitrage-d-r-u]]
