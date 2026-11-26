---
tip: kavram
terim_en: "stochastic differential equation"
kaynak_bolumler: [F12]
guven: orta
durum: anlasilmadi-sayilir
son_teyit: 2026-11-26
---
# Stokastik diferansiyel denklem (stochastic differential equation)

## Tanım
Fiyatın sonsuz küçük değişimini, kesin bir eğilim artı rastgele bir sarsıntı olarak yazan denklemdir (F12 m8). Formülle:
$$dS(t) = \big(m+\tfrac{1}{2}\sigma^{2}\big)\,S(t)\,dt + \sigma\,S(t)\,dW(t)$$

## Sembol tablosu
| sembol | anlam |
|---|---|
| $S(t)$ | $t$ anındaki fiyat |
| $m$ | sürüklenme parametresi (drift) (F10 m5) |
| $\sigma$ | oynaklık |
| $dt$ | küçük zaman adımı ($\tau$'nun limiti) (F12 m7) |
| $dW(t)$ | Wiener sürecinin küçük artışı (F12 m7) |
| $\tfrac{1}{2}\sigma^{2}$ | klasik analizde olmayan fazladan terim (F12 m5) |

## Çekirdek
1. Bir adımda $\dfrac{S(t+\tau)}{S(t)}=e^{k}$, $k=m\tau+\sigma\xi$ (F12 m1).
2. $e^{x}\approx 1+x+\tfrac12x^{2}$ ile açılır (F12 m2).
3. $\xi=\pm\sqrt{\tau}$ olduğundan $\xi^{2}=\tau$ rastgele değildir; $k^{2}\approx\sigma^{2}\tau$ (F12 m3, F12 m4).
4. Yerine koyunca $\tfrac12\sigma^{2}\tau$ eklenir: $\dfrac{S(t+\tau)}{S(t)}\approx 1+(m+\tfrac12\sigma^{2})\tau+\sigma\xi$ (F12 m5).
5. $\tau\to dt$, yürüyüşün artışı $\to dW$ (F12 m7). Bkz. [[wiener-sureci]], [[rastgele-yuruyus]].
- Birinci terim sürüklenme (kesin eğilim); ikinci terim rastgele sarsıntı (F12 m8).
- Çözüm: $S(t)=S(0)\,e^{\,mt+\sigma W(t)}$ (F12 m8). Bkz. [[lognormal-dagilim]].
- Black-Scholes modelinin başlangıç noktasıdır (F12 m9).

## Kanonik örnek
Kaynakta sayısal örnek yok. Elle işletilecek parça $k^{2}$ açılımıdır: $(m\tau+\sigma\xi)^{2}=m^{2}\tau^{2}+2m\sigma\tau\xi+\sigma^{2}\xi^{2}$, son terim $\sigma^{2}\tau$ olur (F12 m3).

## Tuzaklar
- Kare terimini klasik analizdeki gibi atmak yanlıştır; burada $\sigma^{2}\xi^{2}=\sigma^{2}\tau$ kalır (F12 m5).
- Denklemdeki sürüklenme $m$ değil $m+\tfrac12\sigma^{2}$'dir (F12 m7).

## Bağlantılar
- Önkoşul: [[wiener-sureci]] · [[rastgele-yuruyus]] · [[oynaklik]] · [[logaritmik-getiri]]
- Bunu kullanan: kaynakta yok (sonraki konu Black-Scholes, F12 m9)
- Geçtiği bölümler: [[12-stochastic-differential-equation]]
