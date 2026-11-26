---
tip: bolum
bolum: 4
baslik: "Forward sözleşmesi"
hafta: "hafta 2"
ham: "jarvis/cc/film/finmat-v1/senaryo.md, Bölüm 4 · Forward sözleşmesi"
durum: kitap+video
son_teyit: 2026-11-26
---
# F04 · Forward sözleşmesi (Forward contracts)

## Tek cümle
Arbitrajsız forward fiyatı, bugünkü hisse fiyatının faizle büyümüş hâlidir: $F = S(0)(1 + r)$ (F04 m8).

## Ana fikirler
- Forward sözleşmesi, riskli bir varlığı ileride bugün sabitlenen $F$ fiyatından alma ya da satma anlaşmasıdır (F04 m1). Bkz. [[forward-sozlesmesi]].
- Almayı kabul eden **uzun** (long), satmayı kabul eden **kısa** (short) pozisyondadır (F04 m2).
- Sözleşmeye girerken kimse kimseye para ödemez (F04 m2; anlatım v2).
- Uzun taraf $S(1) > F$ ise kazanır: $S(1) - F$; kısa taraf $S(1) < F$ ise: $F - S(1)$ (F04 m3).
- $F$ rastgele seçilemez: $39{,}20$ örneğinde risksiz kâr doğar (F04 m4, F04 m7). Bkz. [[arbitraj]].
- Kârı sıfırlayan tek fiyat, borcun büyüdüğü değerdir (F04 m8). Bkz. [[risksiz-varlik]].
- Türetme: $F$ fazla yüksekse borçla alım stratejisi, fazla düşükse ters strateji kâr bırakır; tek seçenek eşitliktir (F04 T). Bkz. [[aciga-satis]].

## Akış
1. **Tanım.** Zaman çizgisi $0$ (F sabitlenir) ve $1$ (teslim tarihi) (F04 m1).
2. **Taraflar.** Uzun: F öder, hisseyi alır; kısa: hisseyi verir, F alır (F04 m2).
3. **Getiri.** $S(1) - F$ ve $F - S(1)$ (F04 m3).
4. **Veri.** $S(0) = 35$, $r = 8\%$, $F = 39{,}20$ (F04 m4).
5. **Bugün.** $35$ borç, hisse alımı, kısa forward; toplam $0$ (F04 m5).
6. **Teslim günü.** Hisse teslim edilir, borç ödenir (F04 m6).
7. **Kâr.** Kalan $1{,}40$ dolar risksiz kârdır (F04 m7).
8. **Sonuç.** $F = 37{,}80$ (F04 m8).

## Formüller ve örnekler
Girdi: $A(0) = 100$, $A(1) = 108$, $S(0) = 35$, $F = 39{,}20$ (F04 girdi); $r = 8\%$ (F04 m4).

1. Bugün: $+35$ (borç), $-35$ (hisse alımı), kısa forward; toplam $0$ (F04 m5).
2. Teslim günü: $+39{,}20$ (hisse teslimi) ve $-35 \cdot 1{,}08 = -37{,}80$ (borç) (F04 m6).
3. Kâr: $39{,}20 - 37{,}80 = 1{,}40$ (F04 m7).
4. Arbitrajsız fiyat:
$$F = S(0)\,(1 + r) = 35 \cdot 1{,}08 = 37{,}80$$
(F04 m8)

**Nereden geliyor** (F04 T):
- $F > S(0)(1+r)$: borçla hisse al, kısa forward gir; kâr $F - S(0)(1+r) > 0$.
- $F < S(0)(1+r)$: açığa sat, faize yatır, uzun forward al; kâr $S(0)(1+r) - F > 0$.
- İki yönde de kâr kalmaması için tek seçenek:
$$F = S(0)\,(1+r)$$

Denetim sayıları: $37{,}80$ ve $1{,}40$ (F04 denetim).

## Tuzaklar
- $F$ hissenin beklenen gelecek fiyatı değildir; kaynakta yalnız faizle büyütülmüş bugünkü fiyat olarak çıkar (F04 m8, F04 T).
- Uzun ve kısa taraf aynı hesapla ters işaretli kazanır; kazancın işareti $S(1)$ ile $F$ karşılaştırmasına bağlıdır (F04 m3).

## Sonraki bölüme köprü
Zorunluluk yerine hak tanımlanır: alım opsiyonu. Fiyatı replikasyonla bulunur. Bkz. [[05-call-option-and-replication]].

## Kavramlar
[[forward-sozlesmesi]] · [[arbitraj]] · [[risksiz-varlik]] · [[riskli-varlik]] · [[aciga-satis]]
