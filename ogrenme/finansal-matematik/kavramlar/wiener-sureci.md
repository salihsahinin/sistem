---
tip: kavram
terim_en: "Wiener process (Brownian motion)"
kaynak_bolumler: [F11, F12, S4]
guven: orta
durum: anlasilmadi-sayilir
son_teyit: 2026-11-26
---
# Wiener süreci (Wiener process, Brown hareketi)

## Tanım
Ölçekli rastgele yürüyüşün $N\to\infty$ limitidir; $t$ anındaki değeri $W(t) = \sqrt{t}\,X$, burada $X$ standart normaldir (F11 m5). Her an tanımlı, kopmayan ama hiçbir yerde türevi olmayan bir yoldur (S4 farklar).

## Sembol tablosu
| sembol | anlam |
|---|---|
| $W(t)$ | $t$ anındaki Wiener süreci değeri |
| $w_N(t)$ | N adımlı ölçekli yürüyüş (F11 m1) |
| $X$ | standart normal değişken, $N(0,1)$ |
| $dW$ | Wiener sürecinin küçük artışı (F12 m7) |

## Çekirdek
Beş özellik (F11 m6, S4 benzerlikler):
1. $W(0)=0$: sıfırdan başlar.
2. $E(W(t))=0$: ortalama sıfır.
3. $\mathrm{Var}(W(t))=t$: belirsizlik zamanla aynı hızla büyür.
4. Artışlar bağımsız: ayrı zaman aralıklarındaki değişimler birbirini etkilemez.
5. $W(t)\sim N(0,t)$: tam normal.

- İlk dördünü yürüyüş de taşır; fark tanım kümesi (her $t\ge0$) ve tam normallik (F11 m7).
- Fiyat modeli: $S(t)=S(0)\,e^{\,mt+\sigma W(t)}$ (F11 m8). Bkz. [[lognormal-dagilim]].
- Limitte yürüyüşün artışı $dW$ olur (F12 m7). Bkz. [[stokastik-diferansiyel-denklem]].

## Kanonik örnek
$t=1$ için $W(1)\sim N(0,1)$; $\mathrm{Var}(w_N(1)) = N\cdot\tfrac{1}{N}=1$ (F11 T). N=16 yürüyüş ve N=3000 adımlı limit yolu karşılaştırması için bkz. (S4 tanimlar).

## Tuzaklar
- Wiener süreci ile yürüyüş eş değildir; farklar için [[s4-wiener-process-vs-random-walk]].
- Yol sürekli ama her noktada kırıktır; türev yoktur (S4 farklar).

## Bağlantılar
- Önkoşul: [[rastgele-yuruyus]] · [[merkezi-limit-teoremi]]
- Bunu kullanan: [[lognormal-dagilim]] · [[stokastik-diferansiyel-denklem]]
- Geçtiği bölümler: [[11-central-limit-theorem-and-wiener-process]] · [[12-stochastic-differential-equation]] · [[s4-wiener-process-vs-random-walk]]
