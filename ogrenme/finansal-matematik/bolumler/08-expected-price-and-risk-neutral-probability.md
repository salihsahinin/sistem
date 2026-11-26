---
tip: bolum
bolum: 8
baslik: "Beklenen fiyat ve risk-nötr olasılık"
hafta: "hafta 3"
ham: "jarvis/cc/film/finmat-v1/senaryo.md, Bölüm 8 (anlatım: anlatim-v2.md, Bölüm 8)"
durum: video
son_teyit: 2026-11-26
---
# F08 · Beklenen fiyat ve risk-nötr olasılık (Expected price and risk-neutral probability)

## Tek cümle
Hissenin beklenen getirisi $E(K)$, banka getirisi $r$'ye eşit olduğunda ortaya çıkan olasılık $p_*=\frac{r-d}{u-d}$ risk-nötr olasılıktır; fiyatlama aracıdır, gerçek olasılık değildir (F08 m6, F08 m7, F08 m8).

## Ana fikirler
- $n$ adım sonraki beklenen fiyat $E(S(n))=S(0)(1+E(K(1)))^n$ (F08 m2).
- Banka karşılığı $S(0)(1+r)^n$; kıyaslanacak iki sayı $E(K)$ ve $r$'dir (F08 m3). Bkz. [[risksiz-varlik]].
- Tek adımda $E(K)=p\,u+(1-p)\,d$: $d$ ile $u$ arasında $p$ ağırlıklı denge noktası (F08 m4). Bkz. [[beklenen-getiri-ve-risk]].
- $p$ büyükse hisse ortalamada bankayı yener; $p$ küçükse banka kazanır (F08 m5).
- $E(K)=r$ olunca $p=p_*$ olur, risk-nötr olasılık (F08 m6). Bkz. [[risk-notr-olasilik]].
- Çözüm: $p_*=\frac{r-d}{u-d}$ (F08 m7, F08 T). Bkz. [[risk-notr-olasilik]].
- $p_*$ gerçek olasılık değildir; fiyatlamada $p$ yerine $p_*$ belirleyicidir, Bölüm 5'te $p$'nin kaybolma sebebi budur (F08 m8). Bkz. [[replikasyon]].
- Sınama: Bölüm 5 opsiyonu $p_*$ ile 12,50 çıkar, replikasyon fiyatıyla aynıdır (F08 T). Bkz. [[alim-opsiyonu]].

## Akış
1. Soru: $E(S(n))$ nedir? (F08 m1)
2. Bağımsızlık ile beklenti çarpanlara dağılır (F08 m2).
3. Banka karşılığıyla kıyas (F08 m3).
4. $E(K)=p\,u+(1-p)\,d$, sayı doğrusunda denge noktası (F08 m4).
5. $p$ değişince nokta $d$'den $u$'ya kayar (F08 m5).
6. $E(K)=r$ durumu, $p_*$ adı (F08 m6).
7. Denklemin çözümü (F08 m7).
8. $p_*$'ın gerçek olasılık olmadığı uyarısı (F08 m8).
9. Sınama bloğu, Bölüm 5 opsiyonu (F08 T).

## Formüller ve örnekler
Girdi: $u=0{,}10$, $d=-0{,}05$, $r=0{,}05$ (F08 girdi).

**Beklenen fiyat** (F08 m2):
$$E(S(n))=E\big(S(0)(1+K(1))\cdots(1+K(n))\big)=S(0)\,(1+E(K(1)))^{n}$$

**Banka** (F08 m3): $S(0)(1+r)^{n}$.

**Tek adım beklentisi** (F08 m4):
$$E(K(1))=p\,u+(1-p)\,d$$
Sayı doğrusunda uçlar $d=-0{,}05$ (kırmızı), $u=0{,}10$ (yeşil); $r=0{,}05$ sarı çentiktir.

**Sınır durumu** (F08 m6, F08 m7):
$$p_*\,u+(1-p_*)\,d=r\;\Rightarrow\;p_*=\frac{r-d}{u-d}$$
Sayısal: $\frac{0{,}05-(-0{,}05)}{0{,}10-(-0{,}05)}=\frac{2}{3}\approx0{,}67$ (F08 m7).

### Nereden geliyor
Parantezi aç: $p_*\,u+d-p_*\,d=r$ (F08 T). $p_*$'lı terimleri topla: $p_*(u-d)=r-d$. İki yanı $(u-d)$'ye böl: $p_*=\frac{r-d}{u-d}$ (F08 T).

### Sınama: Bölüm 5 opsiyonu
Girdi $u=0{,}30$, $d=-0{,}10$, $r=0{,}08$ (F08 T):
$$p_*=\frac{0{,}08-(-0{,}10)}{0{,}30-(-0{,}10)}=0{,}45$$
$$C(0)=\frac{p_*\cdot30+(1-p_*)\cdot0}{1+r}=\frac{13{,}5}{1{,}08}=12{,}50$$
Getiri tablosunun risk-nötr ortalaması 13,5'tir; bugüne indirilince 12,50 çıkar. Replikasyonla bulunan fiyatla aynıdır (F08 T).

Denetim sayısı: $p_*=2/3\approx0{,}67$ (F08 m7).

## Tuzaklar
- $p_*$ hissenin gerçek yükselme olasılığı değildir; fiyatlama için kullanılan hesap aracıdır (F08 m8).
- Fiyatı $p_*$ belirler, $p$ değil; Bölüm 5'te $p$'nin ortadan kaybolması bundandır (F08 m8).
- $p>p_*$ ise hisse ortalamada bankayı yener ($E(K)>r$); $p<p_*$ ise banka kazanır (F08 m5).

## Sonraki bölüme köprü
$p_*$ gerçek olasılığın yerine konunca risk-nötr dünya doğar; orada iskontolu fiyatın adil oyun olduğu gösterilir: [[09-martingale-property]] (F09 m1).

## Kavramlar
[[risk-notr-olasilik]] · [[beklenen-getiri-ve-risk]] · [[binom-agaci]] · [[replikasyon]] · [[alim-opsiyonu]] · [[d-r-u-kosulu]]
