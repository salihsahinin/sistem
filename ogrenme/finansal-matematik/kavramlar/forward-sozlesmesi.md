---
tip: kavram
terim_en: "forward contract"
kaynak_bolumler: [F04]
guven: orta
durum: kitap+video
son_teyit: 2026-11-26
---
# Forward sözleşmesi (forward contract)

## Tanım
Riskli bir varlığı ileride, bugün sabitlenen $F$ fiyatından alma ya da satma anlaşmasıdır (F04 m1). Arbitrajsız $F$, bugünkü fiyatın faizle büyümüş hâlidir: $F = S(0)(1+r)$ (F04 m8).

## Sembol tablosu
| sembol | anlam |
|---|---|
| $F$ | forward fiyatı (F04 m1) |
| $S(0)$, $S(1)$ | bugünkü ve teslim günündeki hisse fiyatı (F04 m3) |
| $r$ | risksiz getiri (F04 m4) |

## Çekirdek
- Almayı kabul eden uzun (long forward), satmayı kabul eden kısa (short forward) pozisyondadır; girişte para el değiştirmez (F04 m2).
- Getiri: uzun taraf $S(1) - F$, kısa taraf $F - S(1)$ (F04 m3).
- $F$ serbest seçilemez. Fazla yüksekse borçla hisse al ve kısa forward gir: kâr $F - S(0)(1+r)$. Fazla düşükse ters strateji: açığa sat, faize yatır, uzun forward al: kâr $S(0)(1+r) - F$. Tek çıkış eşitliktir (F04 T). Bkz. [[arbitraj]], [[aciga-satis]].

## Kanonik örnek
$S(0) = 35$, $r = 8\%$, $F = 39{,}20$ (F04 m4):
1. Bugün $35$ borç al, hisseyi al, kısa forward gir; toplam $0$ (F04 m5).
2. Teslim: $+39{,}20$; borç $-35 \cdot 1{,}08 = -37{,}80$ (F04 m6).
3. Kâr $1{,}40$; risksiz, bu yüzden $F = 39{,}20$ yaşayamaz (F04 m7).
4. Doğru fiyat $F = 35 \cdot 1{,}08 = 37{,}80$ (F04 m8).

## Tuzaklar
- $F$ gelecekteki fiyat tahmini değildir; kaynakta yalnız arbitrajsız fiyat olarak türetilir (F04 m8).

## Bağlantılar
- Önkoşul: [[riskli-varlik]] · [[risksiz-varlik]] · [[arbitraj]]
- Bunu kullanan: [[alim-opsiyonu]] (hak yönüyle karşıtlık, F05 m1)
- Geçtiği bölümler: [[04-forward-contracts]]
