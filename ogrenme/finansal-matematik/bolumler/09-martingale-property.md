---
tip: bolum
bolum: 9
baslik: "Martingale özelliği"
hafta: "hafta 4"
ham: "jarvis/cc/film/finmat-v1/senaryo.md, Bölüm 9 (anlatım: anlatim-v2.md, Bölüm 9)"
durum: anlasilmadi-sayilir
son_teyit: 2026-11-26
---
# F09 · Martingale özelliği (Martingale property)

## Tek cümle
Risk-nötr olasılıkla bugünkü fiyat biliniyorsa yarınki beklenen fiyat bugünkü fiyat çarpı $(1+r)$'dir; fiyatı $(1+r)^n$'ye bölünce (iskontolu fiyat) ortalamada hiç değişmez, buna martingale denir (F09 m2, F09 m8, F09 m9).

## Ana fikirler
En sade adımlarla, her sembol tanımlı:
1. $S(n)$ hissenin $n$ anındaki fiyatı; $r$ bankanın bir adımlık getirisi; $u$ ve $d$ yukarı ve aşağı getiri; $p_*$ risk-nötr olasılık, yani $p_*u+(1-p_*)d=r$ koşulunu sağlayan olasılık (F09 m1, F08 m6). Bkz. [[risk-notr-olasilik]].
2. $E_*(\cdot)$, $p_*$ ile alınan ortalama demektir (F09 ortak).
3. Koşullu beklenen değer $E_*(S(n+1)\mid S(n))$ şu soruyu cevaplar: bugünkü fiyat $S(n)$ bilindiğine göre yarının ortalaması nedir? (F09 m2). Bkz. [[kosullu-beklenen-deger]].
4. Fiyat $x$ ise yarın ya $x(1+u)$ ya $x(1+d)$ olur; ortalaması $x(1+r)$ eder (F09 m3, F09 T). Bkz. [[kosullu-beklenen-deger]].
5. Yani $E_*(S(n+1)\mid S(n))=S(n)(1+r)$: risk-nötr dünyada hisse ortalamada banka gibi büyür (F09 m1, F09 m2).
6. İskontolu fiyat $\tilde S(n)=\frac{S(n)}{(1+r)^n}$: fiyattan paranın zaman değerini temizler (F09 m7).
7. İskontolu fiyatın beklenen değişimi yoktur: $E_*(\tilde S(n+1)\mid S(n))=\tilde S(n)$. Bu özellik martingale'dir (F09 m8, F09 m9). Bkz. [[martingale]].
8. $p_*$'ın diğer adı martingale olasılığıdır (F09 m9).

## Akış
1. Risk-nötr dünyada beklenen fiyat banka gibi büyür: $E_*(S(n))=S(0)(1+r)^n$ (F09 m1).
2. Güçlü hâl: koşullu beklenen değer (F09 m2).
3. İspat (F09 m3, F09 T).
4. Sayılar: $u=0{,}4$, $d=-0{,}1$, $r=0{,}1$, $p_*=2/5$ (F09 m4).
5. Düğüm 140'tan bir adım ilerleme (F09 m5).
6. Kısa yol $140\cdot1{,}1=154$ (F09 m6).
7. İskontolu fiyat tanımı (F09 m7).
8. İskontolu fiyatın beklenen değeri değişmez (F09 m8, F09 T).
9. Martingale adı (F09 m9).

## Formüller ve örnekler
Girdi: $S(0)=100$, $u=0{,}4$, $d=-0{,}1$, $r=0{,}1$, iki adım (F09 girdi).

**Beklenen fiyat** (F09 m1): $E_*(S(n))=S(0)(1+r)^n$.

**Koşullu hâl** (F09 m2): $E_*\big(S(n+1)\mid S(n)\big)=S(n)(1+r)$.

**İspat** (F09 m3): fiyat $x$ olsun.
$$p_*\,x(1+u)+(1-p_*)\,x(1+d)=x\big(1+p_*u+(1-p_*)d\big)=x(1+r)$$
Gerekçe: $p_*u+(1-p_*)d=r$ ($p_*$'ın tanımı).

### Nereden geliyor (ispat)
$x$'i paranteze al; olasılıkların toplamı 1 eder. İçeride kalan toplam $p_*$'ın tanımı gereği $r$'dir. Sonuç $x(1+r)$ (F09 T).

**Sayılar** (F09 m4): $p_*=\frac{0{,}1-(-0{,}1)}{0{,}4-(-0{,}1)}=\frac{2}{5}$ (yukarı), aşağı $\frac{3}{5}$. Ağaç: 100; 140, 90; 196, 126, 81.

**Düğüm 140** (F09 m5): bir adım sonra 196 ya da 126.
$$\tfrac{2}{5}\cdot196+\tfrac{3}{5}\cdot126=154$$
**Kısa yol** (F09 m6): $140\cdot1{,}1=154$. İki sonuç aynıdır.

**İskontolu fiyat** (F09 m7):
$$\tilde S(n)=\frac{S(n)}{(1+r)^n}$$

**Martingale eşitliği** (F09 m8):
$$E_*\big(\tilde S(n+1)\mid S(n)\big)=\tilde S(n)$$
Sağlama: $\frac{154}{1{,}1^2}=\frac{140}{1{,}1}=127{,}27$ (F09 m8).

### Nereden geliyor (martingale eşitliği)
$$E_*\big(\tilde S(n+1)\mid S(n)\big)=\frac{E_*(S(n+1)\mid S(n))}{(1+r)^{n+1}}=\frac{S(n)(1+r)}{(1+r)^{n+1}}=\frac{S(n)}{(1+r)^n}=\tilde S(n)$$
Payda sabit bir sayıdır, beklentinin dışına çıkar. Paydaki beklentiyi az önce bulduk: $S(n)(1+r)$. Bir $(1+r)$ sadeleşir; geriye bugünkü iskontolu fiyat kalır (F09 T).

Denetim sayıları: 140; 90; 196; 126; 81; 154; 127,27 (F09 m4 - F09 m8).

## Tuzaklar
- $p_*$ gerçek olasılık değildir; yıldızsız $p=0{,}4$ ile hesap farklı sonuç verir (F08 m8; ayrıca S1 kısa-yol).
- Martingale özelliği ham fiyat için değil, iskontolu fiyat için geçerlidir; ham fiyat ortalamada $(1+r)$ kat büyür (F09 m2, F09 m8).
- Koşullu beklenen değer bugünkü fiyatın bilindiğini varsayar; bilinmeyen $S(n)$ için ayrı düşünülür (F09 m2).

## Sonraki bölüme köprü
Fiyat modelleri sürekli zamana taşınırken adımlar rastgele yürüyüşe dönüşür: [[10-random-walk]] (F10).

## Kavramlar
[[martingale]] · [[kosullu-beklenen-deger]] · [[risk-notr-olasilik]] · [[binom-agaci]] · [[d-r-u-kosulu]]
