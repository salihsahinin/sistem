---
tip: bolum
bolum: 12
baslik: "Stokastik diferansiyel denklem"
hafta: "hafta 5"
ham: "jarvis/cc/film/finmat-v1/senaryo.md Bölüm 12 ve anlatim-v2.md Bölüm 12"
durum: anlasilmadi-sayilir
son_teyit: 2026-11-26
---
# F12 · Stokastik diferansiyel denklem (Stochastic Differential Equation)

## Tek cümle
Fiyatın küçük bir zaman adımındaki değişimini açınca, klasik analizde olmayan fazladan bir $\tfrac{1}{2}\sigma^{2}$ terimi doğar ve $dS = (m+\tfrac{1}{2}\sigma^{2})S\,dt + \sigma S\,dW$ denklemi çıkar (F12 m5, F12 m7).

## Ana fikirler
- **Bir adımda fiyat $e^{k}$ ile çarpılır.** $\dfrac{S(t+\tau)}{S(t)} = e^{k}$, $k = m\tau + \sigma\xi$. Burada $\tau$ adım süresi, $\xi = \pm\sqrt{\tau}$ rastgele kısım, $m$ sürüklenme, $\sigma$ oynaklık (F12 m1). Bkz. [[oynaklik]].
- **Üstel küçük k için açılır.** $e^{x} \approx 1 + x + \tfrac{1}{2}x^{2}$ (F12 m2).
- **Kilit nokta: $\xi^{2} = \tau$.** $\xi$ artı ya da eksi $\sqrt{\tau}$ olduğundan karesi her zaman tam $\tau$'dur; rastgelelik kaybolur (F12 m3). Bkz. [[rastgele-yuruyus]].
- **Hızlı küçülenler atılır.** $m^{2}\tau^{2}$ ve $2m\sigma\tau\xi$ terimleri $\tau$'dan hızlı küçülür; geriye $k^{2} \approx \sigma^{2}\tau$ kalır (F12 m4).
- **Fazladan terim.** Kare terimi klasik analizde atılırdı; burada atılamaz ve $\tfrac{1}{2}\sigma^{2}\tau$ doğar (F12 m5).
- **Limit.** $\tau \to dt$, yürüyüşün artışı $\to dW$ (Wiener sürecinin artışı) (F12 m7). Bkz. [[wiener-sureci]].
- **Denklem iki parçadır.** Birinci terim sürüklenme (fiyatın kesin eğilimi), ikinci terim rastgele sarsıntı; büyüklüğünü $\sigma$ belirler (F12 m8).
- **Çözüm bilinir.** $S(t) = S(0)\,e^{\,mt+\sigma W(t)}$ (F12 m8). Bkz. [[lognormal-dagilim]].
- **Önemi.** Denklem Black-Scholes modelinin başlangıç noktasıdır (F12 m9).

## Akış
1. Küçük zaman adımında $S(t+\tau)/S(t) = e^{k}$ (F12 m1).
2. $e^{x}$ açılımı (F12 m2).
3. $k^{2}$ üç parçaya açılır; $\xi^{2}=\tau$ (F12 m3).
4. $\tau$'dan hızlı küçülen terimler atılır (F12 m4).
5. Yerine koyunca $\tfrac{1}{2}\sigma^{2}$ terimi çıkar (F12 m5).
6. İki yanı $S(t)$ ile çarp: fiyat farkı; $\xi = w(t+\tau)-w(t)$ (F12 m6).
7. Limit: $dt$, $dW$; denklem kutuya alınır (F12 m7).
8. Sürüklenme ve rastgele sarsıntı; çözüm bilinir (F12 m8).
9. Black-Scholes'a köprü (F12 m9).

## Formüller ve örnekler
Adım (F12 m1): $\dfrac{S(t+\tau)}{S(t)} = e^{k}$, $k = m\tau+\sigma\xi$.

Açılım (F12 m2): $e^{k} \approx 1 + k + \tfrac{1}{2}k^{2}$.

Kare (F12 m3):
$$k^{2} = (m\tau+\sigma\xi)^{2} = m^{2}\tau^{2} + 2m\sigma\,\tau\,\xi + \sigma^{2}\xi^{2}, \qquad \xi^{2}=\tau$$

Atma (F12 m4): ilk terim $\tau^{2}$ mertebesinde, ikinci $\tau^{3/2}$ mertebesinde (kaynaktaki not); kalan $k^{2} \approx \sigma^{2}\tau$.

Yerine koyma (F12 m5):
$$\frac{S(t+\tau)}{S(t)} \approx 1 + m\tau + \sigma\xi + \tfrac{1}{2}\sigma^{2}\tau = 1 + \big(m+\tfrac{1}{2}\sigma^{2}\big)\tau + \sigma\,\xi$$

Fiyat farkı (F12 m6):
$$S(t+\tau)-S(t) \approx \big(m+\tfrac{1}{2}\sigma^{2}\big)S(t)\,\tau + \sigma S(t)\big(w(t+\tau)-w(t)\big)$$

Limit (F12 m7):
$$dS(t) = \big(m+\tfrac{1}{2}\sigma^{2}\big)\,S(t)\,dt + \sigma\,S(t)\,dW(t)$$

Çözüm (F12 m8): $S(t) = S(0)\,e^{\,mt+\sigma W(t)}$.

Bu bölümde sayısal örnek ve ayrı türetme bloğu (`T.`) yoktur; türetmenin kendisi akıştır (F12 m1 - m7).

## Tuzaklar
- **Klasik analiz alışkanlığı.** Kare terimini atmak klasik analizde doğrudur; burada $\xi^{2}=\tau$ rastgele olmadığı için atılamaz ve $\tfrac{1}{2}\sigma^{2}$ doğar (F12 m5).
- **Hangi terimler atılır.** Yalnız $\tau$'dan hızlı küçülen iki terim atılır; $\sigma^{2}\xi^{2} = \sigma^{2}\tau$ terimi atılmaz (F12 m4).

## Sonraki bölüme köprü
Film hafta 1-5'in sonudur. Denklem, dersin ikinci yarısındaki Black-Scholes modelinin başlangıcıdır (F12 m9).

## Kavramlar
[[stokastik-diferansiyel-denklem]] · [[wiener-sureci]] · [[rastgele-yuruyus]] · [[lognormal-dagilim]] · [[oynaklik]] · [[11-central-limit-theorem-and-wiener-process]]
