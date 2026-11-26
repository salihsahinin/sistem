---
tip: soru
soru: 2
baslik: "Arbitraj ilkesi: d < r < u olduğunu gösteriniz"
hafta: "sınıfın sınav tahmini (çıkmış sorularda doğrudan yok)"
ham: "jarvis/cc/film/finmat-cikmis/bolum_2.py"
durum: video
son_teyit: 2026-11-26
---
# S2 · Arbitraj yoksa $d<r<u$ (No-arbitrage condition)

Not: bu soru çıkmış sorularda doğrudan yoktur; sınıfın sınav tahminidir. Vize 2021 soru 1 tam bu koşulun bozulduğu örnektir (S2 soru-kartı).

## Soru
Tek adımlı binom modelinde arbitraj yoksa $d<r<u$ olduğunu gösteriniz (S2 soru-kartı).
Model: $S(1)=S(0)(1+u)$ ya da $S(0)(1+d)$, $d<u$; $A(1)=A(0)(1+r)$ (S2 soru-kartı). Bkz. [[riskli-varlik]], [[risksiz-varlik]].

## Çözüm adımları

### Arbitraj tanımı (S2 tanım)
$V$ portföyün değeridir. Arbitraj, şu üç koşulu sağlayan portföydür. Bkz. [[arbitraj]], [[portfoy]].
- $V(0)=0$: başlangıçta cepten para çıkmaz.
- $V(1)\ge0$: sonda hiçbir senaryoda zarar yok.
- $V(1)>0$: en az bir senaryoda kazanç var.

Arbitraj ilkesi: piyasada böyle bir portföy yoktur.

### Sezgi: sayı doğrusu (S2 sezgi)
Hissenin getirisi iki uçtan biridir: $d=-0{,}1$ ya da $u=0{,}2$; hisse bugün 100 dolardır. Banka faizi $r$ kesindir.
- $r$ aralığın içindeyse (örnek 0,1): hisse yükselirse bankayı geçer, düşerse geride kalır; kesin kazanan yok.
- $r>u$ ($r=0{,}25$): banka her durumda hisseyi yener. Hisseyi açığa sat (+100), 100'ü bankaya yatır. Bir adım sonra $100\cdot1{,}25=125$; hisseyi geri almak 120 ya da 90'dır. Kalan $125-120=+5$ ya da $125-90=+35$. Bkz. [[aciga-satis]].
- $r<d$ ($r=-0{,}15$): hisse en kötü durumda bile bankadan iyidir. Bankadan 100 borç al, 1 hisse al. Borç $100\cdot0{,}85=85$ olur; hisse 120 ya da 90 eder. Kalan $120-85=+35$ ya da $90-85=+5$.

### İspat, durum 1: $r\ge u$ (S2 durum-1)
Strateji: 1 hisse açığa sat, $S(0)$'ı bankaya yatır.
- $V(0)=-S(0)+S(0)=0$.
- $V(1)=S(0)(1+r)-S(1)$ (bankadaki para eksi geri alım fiyatı).
- Yukarı: $V(1)=S(0)(1+r)-S(0)(1+u)=S(0)(r-u)\ge0$.
- Aşağı: $V(1)=S(0)(1+r)-S(0)(1+d)=S(0)(r-d)>0$ ($r\ge u>d$ olduğundan).
- Zarar yok, bir durumda kesin kazanç var: arbitraj.

### İspat, durum 2: $r\le d$ (S2 durum-2)
Strateji: bankadan $S(0)$ borç al, 1 hisse al.
- $V(0)=S(0)-S(0)=0$.
- $V(1)=S(1)-S(0)(1+r)$.
- Yukarı: $V(1)=S(0)(u-r)>0$ ($u>d\ge r$).
- Aşağı: $V(1)=S(0)(d-r)\ge0$.
- Yine arbitraj.

İki durum da arbitraj verdiğinden, arbitraj yoksa $r$ ne $u$'dan büyük-eşit ne $d$'den küçük-eşit olabilir: $d<r<u$. Film önerisi: sınavda bu iki durum yeter; tam puan için tersini de bir satırda göster (S2 durum-2).

### Tersi: $d<r<u$ ise arbitraj yoktur (S2 tersi)
Herhangi bir portföy: $x$ hisse, $y$ tahvil, $V(0)=xS(0)+yA(0)=0$, yani $yA(0)=-xS(0)$.
- $V(1)=xS(1)+yA(0)(1+r)=xS(1)-xS(0)(1+r)$.
- Yukarı: $V(1)=xS(0)(u-r)$. Aşağı: $V(1)=xS(0)(d-r)$.
- $u-r>0$ ve $d-r<0$. İki sonuç zıt işaretlidir. $x>0$ ise aşağıda zarar, $x<0$ ise yukarıda zarar, $x=0$ ise kazanç yok. Arbitraj yok.

### $p_*$ bağlantısı (S2 p*)
$p_*=\frac{r-d}{u-d}$ ve $u>d$ olduğundan payda pozitiftir. Bkz. [[risk-notr-olasilik]].
- $p_*>0\iff r-d>0\iff r>d$.
- $p_*<1\iff r-d<u-d\iff r<u$.
- Sonuç: $0<p_*<1\iff d<r<u$. Yani koşul, $p_*$'ın gerçek bir olasılık olması demektir. Koşul bozulursa $p_*$ 0-1 aralığından taşar (S2 p*). Bkz. [[d-r-u-kosulu]].

## Sınavda yazılacak cevap
1. Arbitraj tanımını yaz: $V(0)=0$, $V(1)\ge0$, $V(1)>0$ (en az bir senaryoda) (S2 tanım).
2. $r\ge u$ olsun: 1 hisse açığa sat, $S(0)$'ı bankaya yatır. $V(0)=0$; yukarıda $S(0)(r-u)\ge0$, aşağıda $S(0)(r-d)>0$. Arbitraj, çelişki (S2 durum-1).
3. $r\le d$ olsun: $S(0)$ borç al, 1 hisse al. $V(0)=0$; yukarıda $S(0)(u-r)>0$, aşağıda $S(0)(d-r)\ge0$. Arbitraj, çelişki (S2 durum-2).
4. Sonuç: $d<r<u$.
5. Tam puan için tersi: $d<r<u$ ise $V(1)$ iki durumda $xS(0)(u-r)$ ve $xS(0)(d-r)$, zıt işaretli, arbitraj yok (S2 tersi).

## Bağlantılar
[[02-one-step-binomial-model]] · [[07-binomial-tree-model]] · [[08-expected-price-and-risk-neutral-probability]] · [[arbitraj]] · [[aciga-satis]] · [[d-r-u-kosulu]] · [[risk-notr-olasilik]] · [[portfoy]]
