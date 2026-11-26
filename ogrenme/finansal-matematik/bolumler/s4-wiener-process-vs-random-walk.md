---
tip: soru
soru: 4
baslik: "Wiener süreci ile rastgele yürüyüş: benzerlik ve fark"
hafta: "çıkmış soru: vize 2021 soru 2b"
ham: "jarvis/cc/film/finmat-cikmis/bolum_4.py (Bolum4)"
durum: anlasilmadi-sayilir
son_teyit: 2026-11-26
---
# S4 · Wiener süreci ile rastgele yürüyüş (Wiener Process vs Random Walk)

## Soru
Vize 2021, soru 2b: **Wiener süreci (Brown hareketi) ile rastgele yürüyüş arasında iki benzerlik yazınız** (S4 soru-karti).

Not: fark sorusu çıkmış sorularda yoktur; "bu yıl gelebilecek hali: iki fark yazınız" sınıfın sınav tahminidir (S4 soru-karti). 2021'de tam puan alan öğrenci cevabı yalnız ikisini yazmıştı: ortalama 0 ve varyans $t$ (S4 benzerlikler).

## Çözüm adımları
Kullanılan kavramlar: [[rastgele-yuruyus]], [[wiener-sureci]], [[merkezi-limit-teoremi]], [[binom-dagilimi]].

**1. Tanımlar (S4 tanimlar).**
- **Rastgele yürüyüş (random walk).** Bir birim zamanı N eşit parçaya böl. Her adımda yazı tura at: yazı gelirse $1/\sqrt{N}$ yukarı, tura gelirse $1/\sqrt{N}$ aşağı. $t$ anına kadar $Nt$ adım atılır:
$$w_N(t) = \frac{x(1)+x(2)+\cdots+x(Nt)}{\sqrt{N}}, \qquad x(i) = \pm 1$$
Her adım yarı yarıya $+1$ ya da $-1$.
- **Wiener süreci.** N büyütülür; adımlar küçülür ve sıklaşır, yol pürüzlü bir eğriye yaklaşır:
$$W(t) = \lim_{N\to\infty} w_N(t)$$
Brown hareketi (Brownian motion) aynı şeyin öbür adıdır.

**2. Benzerlikler, dört tane; sınavda ikisi yeter (S4 benzerlikler).**

| # | özellik | yürüyüş | Wiener |
|---|---|---|---|
| 1 | başlangıç | $w_N(0)=0$ | $W(0)=0$ |
| 2 | ortalama | $E(w_N(t))=0$ | $E(W(t))=0$ |
| 3 | varyans | $\mathrm{Var}(w_N(t))=t$ | $\mathrm{Var}(W(t))=t$ |
| 4 | artışlar | bağımsız | bağımsız |

Gerekçeler (S4 benzerlikler):
- Ortalama: $E(x(i)) = \tfrac12(+1)+\tfrac12(-1) = 0$. Adımın ortalaması 0 olduğundan toplamın da 0.
- Varyans: bir adımın varyansı $1/N$; $t$ anına kadar $Nt$ bağımsız adım var: $\mathrm{Var}(w_N(t)) = Nt\cdot\tfrac{1}{N} = t$.
- Artışlar: ayrı zaman aralıklarındaki değişimler birbirini etkilemez.

**3. Farklar, dört tane (S4 farklar).**

| # | konu | yürüyüş | Wiener |
|---|---|---|---|
| 1 | zaman | kesikli: yalnız $t=n/N$ anları | sürekli: her $t\ge 0$ |
| 2 | dağılım | binom: sonlu sayıda değer | tam normal: $W(t)\sim N(0,t)$ |
| 3 | yol | sabit boyda ($\pm 1/\sqrt{N}$) sıçrar | sürekli; hiçbir yerde türevi yok |
| 4 | ilişki | yaklaşım (sonlu N) | limit (N sonsuza) |

Köprü merkezi limit teoremidir: N büyüdükçe binom normale yaklaşır (S4 farklar). Wiener yolu kopmaz ama her noktada kırıktır (S4 farklar). Fark sorulursa en güvenli ikili: **kesikli-sürekli zaman** ve **binom-normal dağılım** (S4 farklar).

**4. Sınav öncesi tek ekran (S4 sinav-karti).** Dört sorunun formülleri:

| konu | formül |
|---|---|
| ağaç fiyatı | $S(n) = S(0)\,(1+u)^{i}\,(1+d)^{n-i}$ |
| olasılık | $P(i\ \text{yukarı}) = \binom{n}{i}\,p^{i}\,(1-p)^{n-i}$ |
| risk-nötr | $p_* = \dfrac{r-d}{u-d}$, $\quad E_*\big(S(n+1)\mid S(n)\big) = S(n)(1+r)$ |
| arbitraj yok | $d<r<u \iff 0<p_*<1$ |
| Wiener | $W(0)=0,\ E(W(t))=0,\ \mathrm{Var}(W(t))=t,\ W(t)\sim N(0,t)$ |

Okuma notları (S4 sinav-karti): ağaçta fiyatı yukarı adım sayısı belirler; olasılık = yol sayısı çarpı tek yolun olasılığı; yıldızlı $p_*$ görürsen kısa yol "şimdiki fiyat çarpı $(1+r)$"; Wiener: sıfırdan başlar, ortalama 0, varyans $t$, normal dağılır, artışlar bağımsız.

## Sınavda yazılacak cevap
**Benzerlik (iki yeter):**
1. İkisi de sıfırdan başlar: $w_N(0)=0$, $W(0)=0$.
2. İkisinin ortalaması her $t$ için 0'dır; varyansı $t$'dir: $E=0$, $\mathrm{Var}=t$. (Gerekçe: bir adımın ortalaması 0, varyansı $1/N$; $Nt$ bağımsız adım.)

İstenirse: artışlar bağımsızdır.

**Fark sorulursa (sınıf tahmini):** yürüyüş kesikli zamanlı ve binom dağılımlıdır; Wiener süreci sürekli zamanlıdır ve tam normal dağılımlıdır, $W(t)\sim N(0,t)$. Wiener süreci yürüyüşün $N\to\infty$ limitidir.

## Tuzaklar
- Normallik benzerlik değil farktır: yürüyüş yalnız limitte normaldir, Wiener süreci tam normaldir; benzerlik listesine yazılmaz (S4 farklar).
- 2021'de tam puan alan cevap yalnız ortalama ve varyansı yazmıştı; dördünü yazmak zorunlu değildir (S4 benzerlikler).
- Fark sorusunun geleceği kesin değildir; yalnız sınıfın tahminidir (S4 soru-karti).

## Kavramlar
[[rastgele-yuruyus]] · [[wiener-sureci]] · [[merkezi-limit-teoremi]] · [[binom-dagilimi]] · [[binom-agaci]] · [[d-r-u-kosulu]] · [[risk-notr-olasilik]] · [[11-central-limit-theorem-and-wiener-process]] · [[s3-scenario-tree-risk-neutral-and-arbitrage]]
