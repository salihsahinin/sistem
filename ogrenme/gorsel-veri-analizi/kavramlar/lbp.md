---
tip: kavram
terim_en: "local binary pattern (LBP)"
kaynak_bolumler: [G21, G22]
guven: orta
durum: izlenmedi
son_teyit: 2026-11-29
---
# `LBP` (local binary pattern)

## Tanım
Her komşuyu merkez pikselle karşılaştırıp büyük ya da eşitse 1, küçükse 0 yazan; bitleri $2^p$ ile tartıp toplayan yerel doku kodudur (G21 c1, G21 c2, G21 c4).

## Sembol tablosu
| sembol | anlam |
|---|---|
| $g_c$ | merkez piksel |
| $g_p$ | $p$. komşu |
| $P$ | komşu sayısı (G21 c8) |
| $R$ | komşuların merkeze uzaklığı (G21 c8) |

## Çekirdek
$$s(g_p - g_c) = \begin{cases}1 & g_p \ge g_c\\ 0 & \text{değilse}\end{cases},\qquad \text{LBP}_{P,R} = \sum_{p=0}^{P-1} s(g_p - g_c)\,2^p$$
(G21 e1)
- $P = 8$ ise kod 0-255 (G21 c6).
- Doku tanımlayıcısı kodların histogramıdır (G21 c13).
- `method="uniform"` az bit geçişli örüntüleri ayrı tutar (G21 c11).

## Kanonik örnek
`[[6, 5, 2], [7, 6, 1], [9, 8, 7]]`, merkez 6, sıra sağdan başlayıp saat yönünün tersine (G21 e1):
komşular 1, 2, 5, 6, 7, 9, 8, 7 → bitler 0 0 0 1 1 1 1 1 → $8 + 16 + 32 + 64 + 128 = 248$ (G21 c5).

## Tuzaklar
- Başlangıç komşusu ve yön tanıma bağlı: soruda verileni kullan (G21 e1 sınav notu).
- Eşit komşu 1 yazılır (G21 c3).
- Uniform için 256 kutu ideal değil (G21 e3 sınav notu).

## Bağlantılar
- Önkoşul: [[histogram]]
- Bunu kullanan: [[oznitelik-vektoru]] · [[glcm]] (karşılaştırma: `GLCM` çift sayar, `LBP` örüntü kodlar, G21 c18)
- Geçtiği bölümler: [[21-local-binary-patterns]] · [[22-applications-and-exam-summary]]
