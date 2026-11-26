---
tip: bolum
bolum: 1
baslik: "Piyasa ve model"
hafta: "hafta 1"
ham: "jarvis/cc/film/finmat-v1/senaryo.md, Bölüm 1 · Piyasa ve model varsayımları"
durum: kitap+video
son_teyit: 2026-11-26
---
# F01 · Piyasa ve model varsayımları (Market and model assumptions)

## Tek cümle
Piyasada iki tür menkul kıymet vardır, risksiz ve riskli; model altı sadeleştirmeyle kurulur ve altıncısı, arbitraj yok ilkesi, dersin belkemiğidir (F01 m1, F01 m5, F01 m6).

## Ana fikirler
- Filmin tek sorusu: belirsiz bir geleceğe bugün nasıl fiyat biçilir (F01 m1). Bu soru bütün bölümleri bağlar.
- Piyasada alınıp satılan şeylere menkul kıymet (security) denir; iki türü vardır (F01 m2).
- **Risksiz** menkul kıymetin yarınki değeri bugünden bellidir: banka mevduatı, tahvil (F01 m3). Fiyatı $A$ ile gösterilir. Bkz. [[risksiz-varlik]].
- **Riskli** menkul kıymetin yarınki değeri belli değildir: hisse senedi, döviz, altın, emtia (F01 m4). Fiyatı $S$ ile gösterilir. Bkz. [[riskli-varlik]].
- Gerçek piyasa karmaşıktır; model kurmak için altı sadeleştirme kabul edilir (F01 m5).
- Üç sadeleştirme serbest alım satımla ilgilidir: bölünebilirlik, likidite, açığa satış (F01 m5). Bkz. [[aciga-satis]].
- Altıncı sadeleştirme: sıfır sermayeyle, zarar riski olmadan kâr edilemez; buna arbitraj yok ilkesi denir (F01 m6). Bkz. [[arbitraj]].
- Bundan sonraki her fiyat bu ilkeden çıkar (F01 m6; anlatım v2).

## Akış
1. **Açılış soru.** Tek mavi fiyat noktası $100$ ve ondan açılan olası yollar yelpazesi gösterilir; film sorusu sorulur (F01 m1).
2. **Menkul kıymet.** Kavram tanımlanır, iki türe ayrılır (F01 m2).
3. **Risksiz dal.** $A(0) \to A(1)$ tek ok; örnekler mevduat ve tahvil (F01 m3).
4. **Riskli dal.** $S(0)$ noktasından iki yöne çatal; örnekler hisse, döviz, altın, emtia (F01 m4).
5. **Altı sadeleştirme.** Ekranda numaralı altı madde belirir (F01 m5).
6. **Arbitraj yok.** Altıncı madde vurgulanır, diğerleri solar (F01 m6).

## Formüller ve örnekler
Bu bölümde hesap yoktur; yalnız gösterim kurulur (F01 m3, F01 m4). Anlatım v2 yalnızca sayısız bir arbitraj tanımı verir: sıfır sermaye, zarar riski yok, kâr (F01 m6).

Altı sadeleştirme (F01 m5):

| no | sadeleştirme | İngilizce |
|---|---|---|
| 1 | rastgelelik: fiyat rastgeledir | randomness |
| 2 | fiyatlar pozitiftir | positivity |
| 3 | bölünebilirlik, likidite, açığa satış serbesttir; kesirli bile alınıp satılır | divisibility, liquidity, short selling |
| 4 | ödeme gücü: kimse iflas etmez | solvency |
| 5 | kesikli fiyat birimi: fiyatlar küçük birimlerle değişir | discrete unit prices |
| 6 | arbitraj yok | no-arbitrage |

Eşleme: 1-2-3-4-5 maddeleri anlatımda "Fiyat rastgeledir ama hep pozitiftir" / "İstediğin kadar alıp satabilirsin" / "Kimse iflas etmez; fiyatlar küçük birimlerle değişir" cümleleriyle geçer (F01 m5).

## Tuzaklar
- Risksiz ve riskli ayrımı varlığın türüne göre değil, yarınki değerinin bugünden belli olup olmamasına göredir (F01 m3, F01 m4).
- Arbitraj yok ilkesi bir gözlem değil, modelin kabulüdür; sonraki fiyatlar bu kabulden çıkar (F01 m5, F01 m6).

## Sonraki bölüme köprü
İlk basit model tek adımlı binom modelidir: hisse bir adımda iki değer alır ve arbitraj yok ilkesi tahvil getirisini ikisinin arasına hapseder. Bkz. [[02-one-step-binomial-model]].

## Kavramlar
[[risksiz-varlik]] · [[riskli-varlik]] · [[aciga-satis]] · [[arbitraj]]
