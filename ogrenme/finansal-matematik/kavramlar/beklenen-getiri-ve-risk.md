---
tip: kavram
terim_en: "expected return and risk"
kaynak_bolumler: [F03]
guven: orta
durum: kitap+video
son_teyit: 2026-11-26
---
# Beklenen getiri ve risk (expected return and risk)

## Tanım
**Beklenen getiri**, olası getirilerin olasılıklarla tartılmış ortalamasıdır. **Risk**, getirinin standart sapmasıdır: gerçekleşen getiri ortalamadan ne kadar uzağa düşebilir (F03 m5, F03 m6).

## Sembol tablosu
| sembol | anlam |
|---|---|
| $K_V$ | portföy getirisi, $\dfrac{V(1)-V(0)}{V(0)}$ (F03 m4) |
| $E(K_V)$ | beklenen getiri (F03 m5) |
| $\sigma_V$ | risk, standart sapma (F03 m7) |
| $p$, $1-p$ | iki durumun olasılığı (F03 m3) |

## Çekirdek
- Ortalama tek başına her şeyi söylemez (F03 m6); saçılma ayrıca ölçülür.
- Hesap üç adımdır: her sapmanın karesi alınır, olasılıkla tartılır, karekök alınır (F03 m7).
- Tamamı tahvil portföyünde getiri kesin, risk sıfırdır; yüksek beklenen getiri risk üstlenmeyi gerektirir (F03 m8). Bkz. [[risksiz-varlik]], [[riskli-varlik]].

## Kanonik örnek
Girdi: $V(0) = 7000$, $V(1) = 8630$ (olasılık $0{,}65$) ya da $7230$ ($0{,}35$) (F03 m2, F03 m3).
1. $K_V = 0{,}2329$ ve $0{,}0329$ (F03 denetim).
2. $E(K_V) = 0{,}65 \cdot 0{,}2329 + 0{,}35 \cdot 0{,}0329 = 0{,}1629 \approx \%16$ (F03 m5).
3. $\sigma_V = \sqrt{0{,}65\,(0{,}2329 - 0{,}1629)^2 + 0{,}35\,(0{,}0329 - 0{,}1629)^2} \approx 0{,}095$ (F03 m7); denetim değeri $0{,}0954$.

## Tuzaklar
- Ders notunda risk $0{,}05$ yazıyor; aynı girdilerle hesap $0{,}0954$ veriyor; film hesaplanan değeri kullanır (F03 denetim).

## Bağlantılar
- Önkoşul: [[portfoy]] · [[riskli-varlik]]
- Bunu kullanan: [[getiri]] · [[oynaklik]]
- Geçtiği bölümler: [[03-portfolio-return-and-risk]]
