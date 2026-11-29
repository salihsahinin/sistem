---
tip: bolum
bolum: 21
baslik: "Yerel ikili örüntü: LBP"
hafta: "hafta 7"
ham: "jarvis/cc/film/gva-v1/senaryo-B.md, Bölüm 21 · LBP"
durum: izlenmedi
son_teyit: 2026-11-29
---
# G21 · Yerel ikili örüntü: `LBP` (Local binary patterns)

## Tek cümle
`LBP` her komşuyu merkezle karşılaştırıp 1/0 biti yazar, bitleri $2^p$ ile tartıp toplar; doku tanımlayıcısı bu kodların histogramıdır (G21 c1, G21 c4, G21 c13).

## Tanımlar
- `LBP` (local binary pattern): komşu merkezden büyük ya da eşitse 1, küçükse 0 (G21 c1, G21 c2). Bkz. [[lbp]].
- $P = 8$ olunca kod 0-255 arası tamsayı (G21 c6).
- $P$ komşu sayısı, $R$ komşuların merkeze uzaklığı; $P = 8$, $R = 1$ yaygın başlangıç (G21 c8, G21 c9).
- `method="uniform"` az bit geçişi olan örüntüleri ayrı tutar (G21 c11).
- `GLCM` çift sayar, `LBP` yerel örüntüyü kodlar; ikisi birlikte kullanılabilir (G21 c18, G21 c19). Bkz. [[glcm]].

## Formüller
- $s(g_p - g_c) = 1$ eğer $g_p \ge g_c$, değilse 0 (G21 e1).
- $\text{LBP}_{P,R} = \sum_{p=0}^{P-1} s(g_p - g_c)\, 2^p$ (G21 e1).

## Elle hesap
Girdi `[[6, 5, 2], [7, 6, 1], [9, 8, 7]]`, merkez $g_c = 6$; $p = 0$ sağ komşudan başlar, saat yönünün tersine: sağ, sağ üst, üst, sol üst, sol, sol alt, alt, sağ alt (G21 e1).

| $p$ | konum | $g_p$ | bit | $2^p$ |
|---|---|---|---|---|
| 0 | sağ | 1 | 0 | 1 |
| 1 | sağ üst | 2 | 0 | 2 |
| 2 | üst | 5 | 0 | 4 |
| 3 | sol üst | 6 | 1 | 8 |
| 4 | sol | 7 | 1 | 16 |
| 5 | sol alt | 9 | 1 | 32 |
| 6 | alt | 8 | 1 | 64 |
| 7 | sağ alt | 7 | 1 | 128 |

Kod: $8 + 16 + 32 + 64 + 128 = 248$ (G21 e1, G21 c5). Sol üstteki 6 merkeze eşit olduğu için 1 (G21 c3).

## Kod kalıpları ve ne döndürür
Kod K21a:
```python
from skimage.feature import (
    local_binary_pattern)
gri = cv2.imread("tugla.png",
                 cv2.IMREAD_GRAYSCALE)
P = 8
R = 1
lbp = local_binary_pattern(
    gri,
    P=P,
    R=R,
    method="uniform"
)
```
Ne döndürür: girdiyle aynı boyda kod görüntüsü (G21 c10, G21 c12, G22 e2).

Kod K21b:
```python
# girdi: lbp (K21a sonucu)
hist, sinirlar = np.histogram(
    lbp.ravel(),
    bins=256,
    range=(0, 256),
    density=True
)
print("Öznitelik sayısı:", len(hist))
print("Dolu kutu:", (hist > 0).sum())
```
Ne döndürür: `Öznitelik sayısı: 256` (bins=256'dan) ve az sayıda dolu kutu; dolu kutu sayısı senaryoda yazılı değil (G21 e3, G21 c16).

## Sınav tuzakları
- Başlangıç komşusu ve yön tanıma bağlı: soruda verileni kullan (G21 e1 sınav notu, G21 c7).
- Eşitlik 1 sayılır ($\ge$) (G21 c2).
- Uniform için 256 kutu ideal değil; kutu sayısı $P$ ve method ile uyumlu seçilmeli (G21 e3 sınav notu, G21 c17).
- `density=True` histogramı olasılık yoğunluğu olarak normalize eder (G21 c15).

## Sonraki bölüme köprü
Köşe, `GLCM` ve `LBP` özniteliklerini tek vektörde birleştirmek ve sınav özeti: [[22-applications-and-exam-summary]].

## Kavramlar
[[lbp]] · [[glcm]] · [[histogram]] · [[oznitelik-vektoru]]
