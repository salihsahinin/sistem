---
tip: bolum
bolum: 10
baslik: "Sürekli zamana doğru: rastgele yürüyüş"
hafta: "hafta 4"
ham: "jarvis/cc/film/finmat-v1/senaryo.md Bölüm 10 ve anlatim-v2.md Bölüm 10"
durum: anlasilmadi-sayilir
son_teyit: 2026-11-26
---
# F10 · Sürekli zamana doğru: rastgele yürüyüş (Random Walk)

## Tek cümle
Bir birim zamanı N parçaya bölüp N'yi büyütmeden önce, her adımı "sürüklenme artı rastgele kısım" olarak yazarız; rastgele kısımların toplamı simetrik rastgele yürüyüştür (F10 m5, F10 m6).

## Ana fikirler
Her fikirde sembol tanımı verilir.

- **Adımı küçült.** Bir birim zaman N eşit parçaya bölünür. Bir adımın süresi $\tau = \tfrac{1}{N}$. Sonra $N \to \infty$ yapılacak (F10 m1). Bkz. [[rastgele-yuruyus]].
- **Logaritmik getiri toplanır.** $k(n) = \ln(1+K(n))$, n. adımın logaritmik getirisidir; $K(n)$ o adımın getirisi. Her adımda iki değer alır, her birinin olasılığı $\tfrac{1}{2}$: $\ln(1+u)$ ya da $\ln(1+d)$ (F10 m2). Bkz. [[logaritmik-getiri]].
- **m ve sigma karesi.** Bir birim zamandaki toplam getirinin ortalamasına $m$, varyansına $\sigma^{2}$ denir. N bağımsız adım olduğu için ikisi de N katıdır (F10 m3).
- **Tek adımın ortalaması ve sapması.** Tersine çevirince $E(k(n)) = m\tau$ ve standart sapma $\sigma\sqrt{\tau}$ çıkar. Her adım $m\tau \pm \sigma\sqrt{\tau}$ değeridir (F10 m4, F10 T). Bkz. [[oynaklik]].
- **Rastgeleliği ayır.** $\xi(n) = \pm\sqrt{\tau}$ (yarı yarıya artı ya da eksi) yazılır; $k(n) = m\tau + \sigma\,\xi(n)$. $m\tau$ kısmına **sürüklenme (drift)**, $\sigma\xi(n)$ kısmına rastgele kısım denir (F10 m5).
- **Toplayınca yürüyüş çıkar.** $w(n) = \xi(1) + \cdots + \xi(n)$, $w(0)=0$. Buna **simetrik rastgele yürüyüş (symmetric random walk)** denir (F10 m6). Bkz. [[rastgele-yuruyus]].
- **Fiyat kapalı biçimde yazılır.** $S(t) = S(0)\,e^{\,mt + \sigma w(t)}$, $t = n\tau$ (F10 m7, F10 T).
- **N büyüyünce yol şekle yaklaşır.** N = 4, 16, 64, 256 için yollar küçülen adımlarla sıklaşır (F10 m8).

## Akış
1. Gerçek piyasada fiyat günde binlerce kez değişir; birim zamanı N parçaya böl, $\tau = 1/N$ (F10 m1).
2. Logaritmik getiriyle çalış; her adımda yarı yarıya iki değer (F10 m2).
3. Bir birim zamanın toplam getirisi: ortalama $m$, varyans $\sigma^{2}$ (F10 m3).
4. Tek adım: ortalama $m\tau$, standart sapma $\sigma\sqrt{\tau}$ (F10 m4).
5. Rastgele kısmı $\xi(n)$ ile ayır; $m\tau$ sürüklenmedir (F10 m5).
6. $\xi$'leri topla: $w(n)$ simetrik rastgele yürüyüş (F10 m6).
7. Logaritmik getiriler toplandığı için $S(t)$ kapalı yazılır (F10 m7).
8. N = 4, 16, 64, 256: adımlar küçülür, yol tanıdık bir şekle yakınsar (F10 m8).

## Formüller ve örnekler
Tek adımın logaritmik getirisi (F10 m2):
$$k(n) = \ln(1+K(n)) = \begin{cases} \ln(1+u) & \text{olasılık } \tfrac{1}{2} \\ \ln(1+d) & \text{olasılık } \tfrac{1}{2} \end{cases}$$

Bir birim zamanda toplam (F10 m3):
$$m = E\big(k(1)+\cdots+k(N)\big) = N\,E(k(n)), \qquad \sigma^{2} = N\,\mathrm{Var}(k(n))$$

Tek adım (F10 m4): $E(k(n)) = m\tau$, $\sqrt{\mathrm{Var}(k(n))} = \sigma\sqrt{\tau}$, dolayısıyla $k(n) = m\tau \pm \sigma\sqrt{\tau}$.

Ayrıştırma (F10 m5): $\xi(n) = \pm\sqrt{\tau}$ ve $k(n) = m\tau + \sigma\,\xi(n)$.

Yürüyüş (F10 m6): $w(n) = \xi(1)+\xi(2)+\cdots+\xi(n)$, $w(0)=0$.

Fiyat (F10 m7): $S(t) = S(0)\,e^{\,mt + \sigma w(t)}$, $t = n\tau$.

**Sayısal örnek (F10 m6).** Ders notundaki artışlar (adım boyu 1 birim): $+1, +1, -1, +1, -1, -1, -1, +1, +1, +1, +1$. Yürüyüşün değerleri: $0, 1, 2, 1, 2, 1, 0, -1, 0, 1, 2, 3$. Denetim: kaynaktaki denetim satırı da aynı on iki değeri verir.

**Grafik girdisi (F10 m8).** $N = 4, 16, 64, 256$; her adım $\pm 1/\sqrt{N}$; sabit tohum 7.

### Nereden geliyor
- **Ortalama ve sapma (F10 T).** $m = N\,E(k(n))$ denkleminin iki yanı N'ye bölünür: $E(k(n)) = \tfrac{m}{N} = m\tau$, çünkü $\tfrac{1}{N} = \tau$. Varyans için aynı: $\mathrm{Var}(k(n)) = \tfrac{\sigma^{2}}{N} = \sigma^{2}\tau$. Standart sapma varyansın kareköküdür: $\sigma\sqrt{\tau}$. Yarı yarıya iki değer alan değişken ortalamadan tam bir standart sapma uzaktadır; bu yüzden $m\tau \pm \sigma\sqrt{\tau}$.
- **Fiyat formülü (F10 T).**
$$\ln\frac{S(t)}{S(0)} = k(1)+\cdots+k(n) = n\,m\tau + \sigma\big(\xi(1)+\cdots+\xi(n)\big) = m\,t + \sigma\,w(t)$$
Toplam logaritmik getiri adımların toplamıdır. n tane $m\tau$ toplamı $m\,t$ eder, çünkü $t = n\tau$. $\xi$'lerin toplamı yürüyüşün kendisidir. İki yanın üstelini alınca fiyat formülü çıkar.

## Tuzaklar
yok (kaynak bu bölümde yanılgı uyarısı vermiyor). Okurun karıştırabileceği nokta: adım boyu bu bölümde iki yerde farklıdır; ders notu örneğinde 1 birim, limit grafiklerinde $\pm 1/\sqrt{N}$ (F10 m6, F10 m8).

## Sonraki bölüme köprü
Yürüyüşün t anındaki değeri çok sayıda küçük bağımsız adımın toplamıdır. Bu toplam merkezi limit teoremiyle normale yaklaşır; limit süreç Wiener sürecidir (F11 m1, F11 m5). Bkz. [[11-central-limit-theorem-and-wiener-process]].

## Kavramlar
[[rastgele-yuruyus]] · [[logaritmik-getiri]] · [[oynaklik]] · [[lognormal-dagilim]] · [[binom-agaci]] · [[09-martingale-property]]
