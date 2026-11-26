---
tip: kavram
terim_en: "binomial distribution"
kaynak_bolumler: [F07, S1]
guven: orta
durum: video
son_teyit: 2026-11-26
---
# Binom dağılımı (binomial distribution)

## Tanım
$n$ bağımsız adımdan tam $i$ tanesinin yukarı çıkma olasılığıdır: $P=\binom{n}{i}p^i(1-p)^{n-i}$ (F07 m8). Binom ağacında fiyatın dağılımı budur.

## Sembol tablosu
| sembol | anlam |
|---|---|
| $n$ | adım sayısı |
| $i$ | yukarı adım sayısı, $i=0,1,\dots,n$ |
| $p$ | bir adımda yukarı olasılığı |
| $\binom{n}{i}$ | $n$ adımdan $i$ tanesini seçme sayısı, yani aynı fiyata varan yol sayısı (F07 m8) |

## Çekirdek
- İki parça çarpılır: yol sayısı ve bir yolun olasılığı (F07 m8).
- Bir yolun olasılığı yalnız $i$'ye bağlıdır, sıraya bağlı değildir: $p^i(1-p)^{n-i}$ (F07 T).
- Aynı fiyata varan yolların olasılıkları toplanır (F07 T).
- $n=10$, $p=0{,}5$ için on bir fiyat vardır, ortadakiler olası, uçlar nadirdir; çan eğrisi şimdiden görünür (F07 m9). En yüksek olasılık $252/1024=0{,}246$.

## Kanonik örnek
$n=3$, $i=2$ (F07 T): üç sıra, her biri $p^2(1-p)$, toplam $3p^2(1-p)$. Sayılarla $p=0{,}4$: $3\cdot0{,}096=0{,}288$ (S1 b). Dağılımın tamamı: $0{,}064+0{,}288+0{,}432+0{,}216=1$ (S1 b).

## Tuzaklar
- Kombinasyon çarpanını unutmak: tek yolun olasılığı 0,096, fiyatın olasılığı 0,288 (S1 b).
- Olasılıklar toplamı 1 etmelidir; sağlama olarak kullan (S1 b).

## Bağlantılar
- Önkoşul: [[binom-agaci]]
- Bunu kullanan: [[merkezi-limit-teoremi]]
- Geçtiği bölümler: [[07-binomial-tree-model]] · [[s1-three-step-binomial-tree]]
