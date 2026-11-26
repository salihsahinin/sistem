---
tip: bolum
bolum: 2
baslik: "Tek adımlı binom modeli"
hafta: "hafta 1"
ham: "jarvis/cc/film/finmat-v1/senaryo.md, Bölüm 2 · Tek adımlı binom modeli"
durum: kitap+video
son_teyit: 2026-11-26
---
# F02 · Tek adımlı binom modeli (One-step binomial model)

## Tek cümle
Bugünkü hisse ve tahvil fiyatları eşitse, arbitraj yok ilkesi tahvilin yarınki değerinin hissenin iki olası fiyatı arasında kalmasını zorunlu kılar: $S^d < A(1) < S^u$ (F02 m3, F02 m7).

## Ana fikirler
- En basit model tek adımdır: bugün ve yarın; hisse ya yukarı ya aşağı gider (F02 m1). Bkz. [[binom-agaci]].
- Yukarı fiyat $S^u$, aşağı fiyat $S^d$; olasılıklar $p$ ve $1-p$ (F02 m1). Bkz. [[riskli-varlik]].
- Tahvil tek yoldan gider: $A(0)$ ve $A(1)$ ikisi de bellidir (F02 m2). Bkz. [[risksiz-varlik]].
- **Önerme:** $S(0) = A(0)$ ise $S^d < A(1) < S^u$ (F02 m3).
- $A(1)$ bandın altındaysa borçla hisse alınır ve kesin kâr kalır (F02 m4, F02 m5). Bkz. [[arbitraj]].
- $A(1)$ bandın üstündeyse hisse açığa satılır, para tahvile yatırılır; yine kesin kâr kalır (F02 m6). Bkz. [[aciga-satis]].
- Sonuç: arbitraj yoksa risksiz getiri aşağı ile yukarı arasındadır (F02 m7).

## Akış
1. **Ağaç.** $100 \to 120,\ 104$; dallarda $p$ ve $1-p$ (F02 m1).
2. **Tahvil.** $100 \to A(1)$ düz ok (F02 m2).
3. **Önerme ve band.** Sayı ekseninde $104$ kırmızı, $120$ yeşil çentik; aradaki bölge sarı bant (F02 m3).
4. **A(1) = 103.** $100$ dolar borç al, hisseyi al; sonuçlar $+17$ ve $+1$ (F02 m4).
5. **Arbitraj adı.** Hisse düşse bile borç ödenir ve para kalır (F02 m5).
6. **A(1) = 125.** Hisseyi açığa sat, paranı tahvile yatır; sonuçlar $+5$ ve $+21$ (F02 m6).
7. **Sonuç.** Nokta banda döner (örnek $110$), hesaplar söner, önerme kutulanır (F02 m7).

## Formüller ve örnekler
Girdi: $S(0) = A(0) = 100$, $S^u = 120$, $S^d = 104$ (F02 girdi).

$$S(0) = A(0) \;\Rightarrow\; S^d < A(1) < S^u$$

**Durum A: $A(1) = 103$ (bandın altında).** (F02 m4, F02 m5)
1. Bugün $100$ dolar borç alınır, hisse alınır; cepten para çıkmaz.
2. Yarın borç $103$ olur.
3. Hisse $120$ olursa: $120 - 103 = +17$.
4. Hisse $104$ olursa: $104 - 103 = +1$.
5. İki durumda da kâr pozitiftir; sermaye sıfırdır: arbitraj.

**Durum B: $A(1) = 125$ (bandın üstünde).** (F02 m6)
1. Hisse açığa satılır, $100$ dolar tahvile yatırılır.
2. Yarın tahvil $125$ eder.
3. Hisse $120$ ise geri alma maliyeti $120$: $125 - 120 = +5$.
4. Hisse $104$ ise: $125 - 104 = +21$.

Denetim sayıları: $17$, $1$, $5$, $21$ (F02 denetim).

## Tuzaklar
- Önerme yalnız bugünkü fiyatlar eşitken yazılmıştır: $S(0) = A(0)$ (F02 m3).
- Eşitsizlik katıdır; $A(1)$ uçlardan birine eşit olamaz (F02 m3, F02 m7). Sınır durumunun ayrıca incelendiği kaynakta görünmüyor [?].

## Sonraki bölüme köprü
Portföy kavramı gelir: hisse ve tahvil birlikte tutulunca getirinin ortalaması ve riski nasıl hesaplanır. Bkz. [[03-portfolio-return-and-risk]].

## Kavramlar
[[arbitraj]] · [[risksiz-varlik]] · [[riskli-varlik]] · [[aciga-satis]] · [[binom-agaci]] · [[d-r-u-kosulu]]
