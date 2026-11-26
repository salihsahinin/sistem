---
tip: bolum
bolum: 7
baslik: "Binom ağacı modeli"
hafta: "hafta 3"
ham: "jarvis/cc/film/finmat-v1/senaryo.md, Bölüm 7 (anlatım: anlatim-v2.md, Bölüm 7)"
durum: video
son_teyit: 2026-11-26
---
# F07 · Binom ağacı modeli (Binomial tree model)

## Tek cümle
Binom ağacı modelinde her adımda fiyat $p$ olasılıkla $u$ kadar yükselir, $1-p$ olasılıkla $d$ kadar düşer; $n$ adımda fiyatı yalnız yukarı adım sayısı $i$ belirler ve $i$ binom dağılımına uyar (F07 m2, F07 m7, F07 m8).

## Ana fikirler
- Model iki koşulla tanımlanır (F07 m1). Bkz. [[binom-agaci]].
- Koşul bir: tek adımlık getiriler bağımsız ve aynı dağılımlıdır; $-1<d<u$, $0<p<1$ (F07 m2).
- Koşul iki: risksiz getiri $r$ her adımda aynıdır ve $d<r<u$ (F07 m3). Bkz. [[d-r-u-kosulu]], [[risksiz-varlik]].
- Ağaç birleşir: yukarı-aşağı ile aşağı-yukarı aynı fiyata varır (F07 m5).
- Fiyatı yolun sırası değil, yukarı adım sayısı belirler (F07 m6).
- Genel fiyat: $S(n)=S(0)(1+u)^i(1+d)^{n-i}$ (F07 m7). Bkz. [[binom-agaci]].
- $i$ yukarı adımlı yol sayısı $\binom{n}{i}$, her yolun olasılığı $p^i(1-p)^{n-i}$ (F07 m8). Bkz. [[binom-dagilimi]].
- $n=10$ adımda dağılım çan eğrisine benzer (F07 m9). Bkz. [[merkezi-limit-teoremi]].

## Akış
1. Model adı konur: binom ağacı modeli (F07 m1).
2. Koşul bir: bağımsız, aynı dağılımlı getiriler (F07 m2).
3. Koşul iki: $d<r<u$ (F07 m3).
4. Örnek ağacın ilk adımı: 100 → 110, 95 (F07 m4).
5. İkinci adım: dört yol, üç fiyat (F07 m5).
6. Üçüncü adım: dört fiyat (F07 m6).
7. Genel fiyat formülü (F07 m7).
8. Yol sayısı ve olasılık (F07 m8, F07 T).
9. On adımlık dağılım (F07 m9).

## Formüller ve örnekler
**Tek adımlık getiri** (F07 m2):
$$K(n)=\begin{cases}u & p\\ d & 1-p\end{cases}$$

**Örnek ağaç** (F07 m4): $S(0)=100$, $u=0{,}10$, $d=-0{,}05$.
- Adım 1: 110 ve 95.
- Adım 2 (F07 m5): 121; 104,5; 90,25. Olasılıklar $p^2$, $2p(1-p)$, $(1-p)^2$.
- Adım 3 (F07 m6): 133,1; 114,95; 99,28; 85,74 (denetim değerleri 99,275 ve 85,7375).

**Genel fiyat** (F07 m7):
$$S(n)=S(0)\,(1+u)^{i}\,(1+d)^{n-i}$$

**Fiyatın olasılığı** (F07 m8):
$$P=\binom{n}{i}\,p^{i}\,(1-p)^{n-i},\quad i=0,1,\dots,n$$

**Dağılım örneği** (F07 m9): $n=10$, $p=0{,}5$, $S(0)=1$, $u=0{,}1$, $d=-0{,}1$. On bir olası fiyat vardır. En yüksek çubuk $252/1024=0{,}246$.

### Nereden geliyor
Küçük örnek: $n=3$, $i=2$ (F07 T).
- Üç sıra vardır: yukarı-yukarı-aşağı, yukarı-aşağı-yukarı, aşağı-yukarı-yukarı.
- Her sıranın olasılığı aynıdır: $p\cdot p\cdot(1-p)=p^2(1-p)$.
- Sıra sayısı $\binom{3}{2}=3$. Olasılıklar toplanır: $P=3\,p^2(1-p)$.

Denetim sayıları: 110; 95; 121; 104,5; 90,25; 133,1; 114,95; 99,275; 85,7375; 252/1024 = 0,246 (F07 m4 - F07 m9).

## Tuzaklar
- Üçüncü adımda sekiz yol vardır ama yalnız dört fiyat (F07 m6, anlatım v2 madde 6); yol sayısıyla fiyat sayısını karıştırma.
- Adımlar bağımsızdır: dünkü hareket bugünü etkilemez (F07 m2, anlatım v2 madde 2).
- Fiyatı yolun sırası değil, yukarı adım sayısı belirler (F07 m6).

## Sonraki bölüme köprü
Ağaçta $n$ adım ilerleyince ortalama fiyatın nereye vardığı sorulur: [[08-expected-price-and-risk-neutral-probability]] (F08 m1).

## Kavramlar
[[binom-agaci]] · [[binom-dagilimi]] · [[getiri]] · [[d-r-u-kosulu]] · [[risksiz-varlik]] · [[riskli-varlik]]
