---
tip: kavram
terim_en: "gray-level co-occurrence matrix (GLCM)"
kaynak_bolumler: [G20, G21, G22]
guven: orta
durum: izlenmedi
son_teyit: 2026-11-29
---
# `GLCM` (gray-level co-occurrence matrix)

## Tanım
Belirli uzaklık $d$ ve açı $\theta$'daki piksel çiftlerinde $(i, j)$ gri seviye ikilisinin kaç kez geçtiğini sayan matristir (G20 c6, G20 c7).

## Sembol tablosu
| sembol | anlam |
|---|---|
| $P(i,j)$ | $i$ seviyesinin $j$ komşusuyla eşleşme sayısı (ya da olasılığı) |
| $d$, $\theta$ | uzaklık ve açı; $d=1$, $\theta=0$ sağ komşu (G20 c7) |
| $P_{sym} = P + P^T$ | simetrik `GLCM` (G20 e2) |

## Çekirdek
- `symmetric=True` transpozu ekler; `normed=True` toplama böler (G20 c11, G20 c12).
- contrast $= \sum P(i,j)(i-j)^2$: köşegenden uzak çift = büyük sıçrama (G20 e3).
- homogeneity $= \sum \frac{P(i,j)}{1+(i-j)^2}$: köşegene yakın çift = benzer komşu (G20 e3).
- `ASM` $= \sum P^2$, energy $= \sqrt{\text{ASM}}$; correlation satır-sütun ilişkisi (G20 e3, G20 c18).
- `graycomatrix` 4 boyutlu dizi döner (seviye, seviye, uzaklık, açı) (G22 c10).

## Kanonik örnek
A = `[[0,0,1,1],[0,0,1,1],[0,2,2,2],[2,2,3,3]]`, $d = 1$, $\theta = 0$ (G20 e2, G20 e3):
1. $P$ = `[[2,2,1,0],[0,2,0,0],[0,0,3,1],[0,0,0,1]]`, toplam 12.
2. $P_{sym}$ = `[[4,2,1,0],[2,4,0,0],[1,0,6,1],[0,0,1,2]]`, toplam 24.
3. contrast $= 14/24 = 0{,}58$; homogeneity 0,81; `ASM` 0,1458; energy 0,3819; correlation 0,7195.

## Tuzaklar
- energy = kök `ASM`, `ASM` ile aynı değil (G20 e5 sınav notu).
- Açılar radyan: `np.pi / 4` (G20 e5 sınav notu).
- Karşılaştırmada aynı $d$ ve $\theta$ (G20 e5 sınav notu).
- Histogramı aynı iki görüntünün `GLCM`'si farklı olabilir (G20 c19).

## Bağlantılar
- Önkoşul: [[histogram]]
- Bunu kullanan: [[oznitelik-vektoru]] · [[lbp]] (karşılaştırma)
- Geçtiği bölümler: [[20-texture-analysis-and-glcm]] · [[21-local-binary-patterns]] · [[22-applications-and-exam-summary]]
