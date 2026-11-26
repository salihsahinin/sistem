---
tip: soru
soru: 1
baslik: "Üç adımlı binom ağacı"
hafta: "çıkmış soru: vize 2021 soru 4 (varyant: final 2021)"
ham: "jarvis/cc/film/finmat-cikmis/bolum_1.py"
durum: video
son_teyit: 2026-11-26
---
# S1 · Üç adımlı binom ağacı (Three-step binomial tree)

Not: c şıkkı risk-nötr koşullu beklenen değer kullanır; bu kısım `anlasilmadi-sayilir` kapsamındadır. Önce [[kosullu-beklenen-deger]] ve [[martingale]] sayfalarına bak.

## Soru
Verilenler (S1 soru-kartı): $S(0)=110$ dolar, $u=0{,}2$, $d=-0{,}1$, $r=0{,}1$, $p=0{,}4$.
- a) Üç adımlı fiyat ağacını çiz.
- b) $P(S(3)>110)$ nedir?
- c) $E_*(S(3)\mid S(2)=89{,}1)$ nedir?

Bu sorunun kaynağı vize 2021 soru 4'tür. Finalde varyant olarak $P$ ile $P_*$ karşılaştırması sorulmuştur (S1 varyant).

## Çözüm adımları

### a) Ağaç (S1 a)
Kural: yükselirse fiyat $1+u=1{,}2$ ile, düşerse $1+d=0{,}9$ ile çarpılır. Bkz. [[binom-agaci]].
- Adım 1: $110\cdot1{,}2=132$; $110\cdot0{,}9=99$.
- Adım 2: $132\cdot1{,}2=158{,}4$; $132\cdot0{,}9=118{,}8$ ve $99\cdot1{,}2=118{,}8$ (aynı düğüm, çarpmada sıra önemsiz); $99\cdot0{,}9=89{,}1$.
- Adım 3: $158{,}4\cdot1{,}2=190{,}08$; $158{,}4\cdot0{,}9=142{,}56$ ($118{,}8\cdot1{,}2$ ile aynı); $118{,}8\cdot0{,}9=106{,}92$; $89{,}1\cdot0{,}9=80{,}19$.
- Kısa yol: $S(3)=S(0)(1+u)^i(1+d)^{3-i}$, $i$ yukarı adım sayısı. Örnek $i=2$: $110\cdot1{,}2^2\cdot0{,}9=142{,}56$ (S1 a).

Ağacın son sütunu: 190,08; 142,56; 106,92; 80,19.

### b) $P(S(3)>110)$ (S1 b)
110'u geçen fiyatlar 190,08 ve 142,56'dır.
- $P(190{,}08)=p^3=0{,}4^3=0{,}064$ (tek yol, üç kez yukarı).
- 142,56 için iki yukarı, bir aşağı gerekir; üç yol vardır: yukarı-yukarı-aşağı, yukarı-aşağı-yukarı, aşağı-yukarı-yukarı.
- Tek yolun olasılığı: $0{,}4\cdot0{,}4\cdot0{,}6=0{,}096$.
- $P(142{,}56)=\binom{3}{2}p^2(1-p)=3\cdot0{,}096=0{,}288$. Bkz. [[binom-dagilimi]].
- Toplam: $P(S(3)>110)=0{,}064+0{,}288=0{,}352\approx0{,}35$ (soru iki ondalık basamak ister).

Genel kalıp: $P(i\text{ yukarı})=\binom{3}{i}p^i(1-p)^{3-i}$. Sağlama: $0{,}064+0{,}288+0{,}432+0{,}216=1$. Burada $i=1$ için 0,432 ve $i=0$ için 0,216'dır (S1 b).

### c) $E_*(S(3)\mid S(2)=89{,}1)$ (S1 c)
Koşul: ikinci adımda 89,1 düğümündeyiz; buradan yalnız iki yere gidilir, yukarı 106,92, aşağı 80,19. Gerçek $p=0{,}4$ değil, risk-nötr $p_*$ kullanılır. Bkz. [[risk-notr-olasilik]].
- $p_*=\frac{r-d}{u-d}=\frac{0{,}1-(-0{,}1)}{0{,}2-(-0{,}1)}=\frac{0{,}2}{0{,}3}=\frac{2}{3}$. Aşağı olasılığı $1-\frac23=\frac13$.
- $E_*=\tfrac23\cdot106{,}92+\tfrac13\cdot80{,}19=71{,}28+26{,}73=98{,}01$.

**Kısa yol** (S1 kısa-yol): $E_*(S(n+1)\mid S(n))=S(n)(1+r)$, yani $89{,}1\cdot1{,}1=98{,}01$. Bkz. [[martingale]].

Yıldız unutulursa ($p=0{,}4$ ile): $0{,}4\cdot106{,}92+0{,}6\cdot80{,}19=90{,}88$, yanlış sonuç (S1 kısa-yol).

### Varyant: final 2021 (S1 varyant)
$P_*(S(3)>110)=p_*^3+3p_*^2(1-p_*)=\frac{8}{27}+\frac{12}{27}=\frac{20}{27}\approx0{,}74$.
Gerçek olasılık 0,35 idi; $P_*$ daha büyük çünkü $p_*=\frac23>p=0{,}4$.

## Sınavda yazılacak cevap
**a)** Çarpanlar $1{,}2$ ve $0{,}9$. Son sütun 190,08; 142,56; 106,92; 80,19; ara düğümler 132, 99, 158,4, 118,8, 89,1 (S1 a).

**b)** $P=p^3+3p^2(1-p)=0{,}064+0{,}288=0{,}352\approx0{,}35$ (S1 b).

**c)** $p_*=\frac{r-d}{u-d}=\frac23$; $E_*=\frac23\cdot106{,}92+\frac13\cdot80{,}19=98{,}01$. Kısa yolla doğrula: $89{,}1\cdot1{,}1=98{,}01$. Film önerisi: sınavda kısa yolu yaz, vaktin varsa uzun yolla sağla (S1 kısa-yol).

**Final varyantı:** $P_*=\frac{20}{27}\approx0{,}74$ (S1 varyant).

## Bağlantılar
[[07-binomial-tree-model]] · [[08-expected-price-and-risk-neutral-probability]] · [[09-martingale-property]] · [[binom-agaci]] · [[binom-dagilimi]] · [[risk-notr-olasilik]] · [[kosullu-beklenen-deger]] · [[martingale]]
