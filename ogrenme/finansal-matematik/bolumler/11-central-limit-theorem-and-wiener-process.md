---
tip: bolum
bolum: 11
baslik: "Merkezi limit teoremi ve Wiener süreci"
hafta: "hafta 5"
ham: "jarvis/cc/film/finmat-v1/senaryo.md Bölüm 11 ve anlatim-v2.md Bölüm 11"
durum: anlasilmadi-sayilir
son_teyit: 2026-11-26
---
# F11 · Merkezi limit teoremi ve Wiener süreci (Central Limit Theorem and Wiener Process)

## Tek cümle
Ölçekli rastgele yürüyüşün t anındaki değeri küçük bağımsız adımların toplamıdır; merkezi limit teoremi bu toplamın normale yaklaştığını söyler ve limit süreç Wiener sürecidir (F11 m1, F11 m2, F11 m5).

## Ana fikirler
- **Yürüyüş bir toplamdır.** $w_N(t) = \xi(1)+\cdots+\xi(Nt)$, her adım $\xi(n) = \pm\tfrac{1}{\sqrt{N}}$. N, bir birim zamandaki adım sayısıdır; t anına kadar $Nt$ adım atılır (F11 m1). Bkz. [[rastgele-yuruyus]].
- **Merkezi limit teoremi (central limit theorem).** Bağımsız, aynı dağılımlı çok sayıda değişkenin toplamı, $\sqrt{n}$'e bölününce normale yaklaşır: $X \sim N(0,1)$ (F11 m2). Bkz. [[merkezi-limit-teoremi]].
- **Ölçeklenmiş adım artı-eksi 1'dir.** $x(n) = \dfrac{k(n) - m\tau}{\sigma\sqrt{\tau}} = \pm 1$; ortalaması 0, varyansı 1 (F11 m2).
- **Çubuklar çana oturur.** t = 1 anında yürüyüşün değerleri N = 4, 16, 64 için çizilir; N büyüdükçe standart normal yoğunluğa oturur (F11 m3, F11 m4).
- **Limit süreç Wiener sürecidir.** $w_N(t) \to W(t) = \sqrt{t}\,X$. Adı **Wiener süreci (Wiener process)**, ya da Brown hareketi (F11 m5). Bkz. [[wiener-sureci]].
- **Beş özellik.** $W(0)=0$, $E(W(t))=0$, $\mathrm{Var}(W(t))=t$, artışlar bağımsız, $W(t) \sim N(0,t)$. İlk dördünü yürüyüş de taşır (F11 m6, F11 m7).
- **Fark.** W(t) her $t \ge 0$ için tanımlıdır ve tam normaldir; yürüyüş yalnız $t = n/N$ anlarında tanımlıdır ve limitte normaldir (F11 m6, F11 m7).
- **Fiyata dönüş.** $\ln S(t)$ normal dağılır; $S(t)$ lognormaldir. $\sigma$ **oynaklıktır (volatility)** (F11 m8). Bkz. [[lognormal-dagilim]], [[oynaklik]].

## Akış
1. Yürüyüş çok sayıda küçük bağımsız adımın toplamıdır (F11 m1).
2. Merkezi limit teoremi: toplam normale yaklaşır; adımlar ölçeklenince artı-eksi 1, ortalama 0, varyans 1 (F11 m2).
3. t = 1 için N = 4 çubukları: konum $(2j-N)/\sqrt{N}$ (F11 m3).
4. N = 16 ve 64: çubuklar sıklaşır; turuncu eğri standart normal yoğunluk (F11 m4).
5. Limit: $W(t) = \sqrt{t}\,X$ (F11 m5, F11 T).
6. Beş özellik tablosu, iki sütun: $W(t)$ ve $w_N(t)$ (F11 m6, F11 T).
7. İlk dört özellik ortak; son ikisi fark (F11 m7).
8. $S(t) = S(0)\,e^{\,mt+\sigma W(t)}$; lognormal; oynaklık (F11 m8).

## Formüller ve örnekler
Merkezi limit teoremi (F11 m2):
$$\frac{x(1)+x(2)+\cdots+x(n)}{\sqrt{n}} \longrightarrow X \sim N(0,1)$$

N = 4 için olası değerler, t = 1 (F11 m3): beş değer; konum $(2j-N)/\sqrt{N}$, $j = 0,\dots,4$. Çubuk yüksekliği yoğunluk olarak $\binom{N}{j}2^{-N}\cdot\sqrt{N}/2$.

Standart normal yoğunluk (F11 m4): $\tfrac{1}{\sqrt{2\pi}}\,e^{-x^{2}/2}$.

Limit (F11 m5): $w_N(t) \xrightarrow{N\to\infty} W(t) = \sqrt{t}\,X$.

Özellik tablosu (F11 m6):

| Wiener $W(t)$ | yürüyüş $w_N(t)$ |
|---|---|
| $W(0)=0$ | $w_N(0)=0$ |
| $E(W(t))=0$ | $E(w_N(t))=0$ |
| $\mathrm{Var}(W(t))=t$ | $\mathrm{Var}(w_N(t))=t$ |
| artışlar bağımsız | artışlar bağımsız |
| normal: $N(0,t)$ | normal değil, limitte normal |
| her $t\ge 0$ için tanımlı | yalnız $t=n/N$ anlarında |

Fiyat (F11 m8):
$$S(t) = S(0)\,e^{\,mt+\sigma W(t)}, \qquad \ln S(t) \sim N\big(\ln S(0)+mt,\ \sigma^{2}t\big)$$

### Nereden geliyor
- **Neden $\sqrt{t}$ (F11 T).**
$$w_N(t) = \frac{x(1)+\cdots+x(Nt)}{\sqrt{N}} = \sqrt{t}\cdot\frac{x(1)+\cdots+x(Nt)}{\sqrt{Nt}} \longrightarrow \sqrt{t}\,X$$
t anına kadar $Nt$ adım atılır; her biri artı-eksi $1/\sqrt{N}$. Paydayı $\sqrt{Nt}$ yapmak için dışarı $\sqrt{t}$ çıkar. Kalan kesir merkezi limit teoremindeki kesirdir; normale gider.
- **Neden varyans t (F11 T).** $\mathrm{Var}(w_N(t)) = Nt\cdot\tfrac{1}{N} = t$. $Nt$ bağımsız adım var, her birinin varyansı $1/N$; bağımsız adımların varyansları toplanır.

## Tuzaklar
- Yürüyüş ile Wiener süreci aynı şey değildir: ilk dört özellik ortaktır, ama yürüyüş normal değildir ve yalnız adım anlarında tanımlıdır (F11 m7).
- $W(t) = \sqrt{t}\,X$ ifadesindeki $X$ standart normaldir; varyansı t değil 1'dir. Varyans $\sqrt{t}$ çarpanının karesinden gelir [kaynak dışı, F11 m5 ile F11 T'den çıkarım].

## Sonraki bölüme köprü
Fiyat formülünde $W(t)$ var. Küçük bir zaman adımında fiyat değişimi yazılırsa stokastik diferansiyel denklem çıkar (F12 m1). Bkz. [[12-stochastic-differential-equation]].

## Kavramlar
[[merkezi-limit-teoremi]] · [[wiener-sureci]] · [[rastgele-yuruyus]] · [[binom-dagilimi]] · [[lognormal-dagilim]] · [[oynaklik]] · [[10-random-walk]]
