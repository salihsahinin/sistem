---
tip: bolum
bolum: 5
baslik: "Opsiyon fiyatlama: replikasyon"
hafta: "hafta 2"
ham: "jarvis/cc/film/finmat-v1/senaryo.md, Bölüm 5 · Alım opsiyonu ve replikasyon"
durum: video
son_teyit: 2026-11-26
---
# F05 · Alım opsiyonu ve replikasyon (Call option and replication)

## Tek cümle
Opsiyonun fiyatı, onunla aynı getiriyi veren hisse ve tahvil portföyünün bugünkü maliyetine eşittir; örnekte $C(0) = 12{,}50$ ve olasılık $p$ hesaba girmez (F05 m8, F05 m9).

## Ana fikirler
- Alım opsiyonu (call option), hisseyi ileride $X$ fiyatından alma hakkıdır; zorunluluk değildir (F05 m1). Bkz. [[alim-opsiyonu]].
- $X$ kullanım fiyatıdır (strike price); örnekte $X = 100$ (F05 m1).
- Getiri tablosu (payoff): hisse $130$ ise opsiyon $30$, hisse $90$ ise $0$ (F05 m2).
- Soru, bu hakka bugün kaç dolar ödeneceğidir; yukarı çıkma olasılığı bilinmez (F05 m3).
- Fikir: aynı getiriyi $x$ hisse ve $y$ tahvil ile taklit etmek; bu portföye replikasyon denir (F05 m4). Bkz. [[replikasyon]].
- İki durum, iki denklem, iki bilinmeyen; çözüm $x = 0{,}75$, $y = -0{,}625$ (F05 m5, F05 m6). Bkz. [[portfoy]].
- Eksi işareti borç demektir (F05 m6; anlatım v2). Bkz. [[aciga-satis]].
- Yarın aynı değerdeyse bugün de aynı fiyatta olmalıdır; yoksa arbitraj doğar (F05 m8). Bkz. [[arbitraj]].

## Akış
1. **Tanım.** Opsiyon, $X = 100$ (F05 m1).
2. **Getiri tablosu.** Hisse ağacı $100 \to 130,\ 90$; opsiyon ağacı $C(0)=? \to 30,\ 0$ (F05 m2).
3. **Soru.** $C(0)=?$ (F05 m3).
4. **Replikasyon fikri.** $x\,S(1) + y\,A(1) = C(1)$ (F05 m4).
5. **Denklemler.** $130x + 108y = 30$ ve $90x + 108y = 0$ (F05 m5).
6. **Çözüm.** $x = 0{,}75$, $y = -0{,}625$ (F05 m6).
7. **Sağlama.** Portföy yarın $30$ ya da $0$ eder (F05 m7).
8. **Fiyat.** $C(0) = 12{,}50$ (F05 m8).
9. **Sonuç.** Fiyat $12{,}5$; $p$ kullanılmadı (F05 m9).

## Formüller ve örnekler
Girdi: $A(0) = 100$, $A(1) = 108$, $S(0) = 100$, $S(1) = 130$ ya da $90$, $X = 100$ (F05 girdi).

1. Getiri: yukarıda $130 - 100 = 30$, aşağıda $0$ (F05 m2).
2. Denklem sistemi:
$$130\,x + 108\,y = 30, \qquad 90\,x + 108\,y = 0$$
(F05 m5)
3. Taraf tarafa çıkarma: $40x = 30$, buradan $x = 0{,}75$; ikinci denklemden $y = -0{,}625$ (F05 m6).
4. Sağlama:
$$0{,}75 \cdot 130 - 0{,}625 \cdot 108 = 30, \qquad 0{,}75 \cdot 90 - 0{,}625 \cdot 108 = 0$$
(F05 m7)
5. Bugünkü fiyat:
$$C(0) = x\,S(0) + y\,A(0) = 0{,}75 \cdot 100 - 0{,}625 \cdot 100 = 12{,}50$$
(F05 m8)

Yorum: $0{,}75$ hisse alınır, $62{,}5$ dolar borçlanılır (F05 m7). Anlatım v2 maliyeti $75 - 62{,}5 = 12{,}50$ diye yazar (F05 m8).

Denetim sayıları: $x = 0{,}75$, $y = -0{,}625$, $C(0) = 12{,}50$ (F05 denetim).

## Tuzaklar
- Gerçek olasılık $p$ fiyatta hiç yer almaz (F05 m3, F05 m9). Sebebi sonraki bölümlerde risk-nötr olasılıkla açıklanır (F08 m8). Bkz. [[risk-notr-olasilik]].
- $y$ negatiftir; bu hata değil, borçlanma anlamına gelir (F05 m6).

## Sonraki bölüme köprü
Tek adımın ötesinde getiri kavramı çok adımlı dünyaya taşınır. Bkz. [[06-return-and-log-return]]. Replikasyondan $p$'nin neden kaybolduğu [[08-expected-price-and-risk-neutral-probability]] sayfasında açıklanır.

## Kavramlar
[[alim-opsiyonu]] · [[replikasyon]] · [[portfoy]] · [[arbitraj]] · [[aciga-satis]] · [[risk-notr-olasilik]]
