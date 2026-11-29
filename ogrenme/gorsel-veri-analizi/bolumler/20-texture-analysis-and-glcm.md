---
tip: bolum
bolum: 20
baslik: "Doku ve GLCM"
hafta: "hafta 7"
ham: "jarvis/cc/film/gva-v1/senaryo-B.md, Bölüm 20 · Doku ve GLCM"
durum: izlenmedi
son_teyit: 2026-11-29
---
# G20 · Doku ve `GLCM` (Texture analysis and `GLCM`)

## Tek cümle
Histogram konumu bilmediği için doku, belirli uzaklık ve açıdaki piksel çiftlerini sayan `GLCM` ile ölçülür; kontrast, homojenlik, enerji ve korelasyon bu matristen hesaplanır (G20 c5, G20 c6, G20 c13-c18).

## Tanımlar
- Doku (texture): yoğunlukların uzayda nasıl dağıldığı ve tekrar ettiği; komşu pikseller arasındaki ilişkiden anlaşılır (G20 c1, G20 c2).
- Histogramı aynı iki görüntünün dokusu farklı olabilir (G20 c4). Bkz. [[histogram]].
- `GLCM` (gray-level co-occurrence matrix): piksel çiftlerini sayar; $d = 1$, $\theta = 0$ her pikseli sağ komşusuyla eşler (G20 c6, G20 c7). Bkz. [[glcm]].
- `symmetric=True`: çifti ters sırada da sayar, matrise transpozu eklenir; `normed=True`: her hücre toplama bölünür (G20 c11, G20 c12).
- Kontrast her hücreyi köşegene uzaklığın karesiyle tartar; homojenlik köşegene yakın çiftleri ödüllendirir (G20 c13, G20 c16).
- `ASM` olasılıkların kareler toplamı, enerji (energy) onun karekökü; korelasyon satır ve sütun yoğunlukları arası ilişki (G20 c17, G20 c18).

## Formüller
- Entropi: $H = -\sum_i p(i) \log_2 p(i)$ (G20 e1).
- $P_{sym} = P + P^T$; $P_{norm}(i,j) = P_{sym}(i,j) / 24$; $\sum_i \sum_j P(i,j) = 1$ (G20 e2).
- $\text{contrast} = \sum_{i,j} P(i,j)\,(i-j)^2$ (G20 e3).
- $\text{homogeneity} = \sum_{i,j} \frac{P(i,j)}{1+(i-j)^2}$ (G20 e3).
- $\text{ASM} = \sum P^2$, $\text{energy} = \sqrt{\text{ASM}}$ (G20 e3).

## Elle hesap
Görüntü A (4 seviye) (G20 e1):
```
[[0,0,1,1],
 [0,0,1,1],
 [0,2,2,2],
 [2,2,3,3]]
```
1. $d = 1$, $\theta = 0$: her satırda üç çift, toplam 12 çift. İlk satır: (0,0), (0,1), (1,1) (G20 c8, G20 c9, G20 c10).
2. `GLCM` $P$ = `[[2,2,1,0],[0,2,0,0],[0,0,3,1],[0,0,0,1]]`, toplam 12 (G20 e2).
3. Simetrik $P_{sym} = P + P^T$ = `[[4,2,1,0],[2,4,0,0],[1,0,6,1],[0,0,1,2]]`, toplam 24 (G20 e2).
4. Normalize: her hücre / 24 (G20 e2).
5. Kontrast: köşegen dışı sıfır olmayan hücreler (G20 e3):
$$\frac{2\cdot 1 + 2\cdot 1 + 1\cdot 4 + 1\cdot 4 + 1\cdot 1 + 1\cdot 1}{24} = \frac{14}{24} = 0{,}58$$
6. Homojenlik 0,81 (G20 e3, G20 c16).

Denetim sayıları (ön hesap, G20 e3): contrast 0,5833; homogeneity 0,8083; `ASM` 0,1458; energy 0,3819; correlation 0,7195.

Görüntü B `[[0,1,0,1],[1,0,1,0],[2,2,3,2],[0,2,3,2]]` A ile aynı histograma sahip, kontrastı farklı (G20 e1, G20 c19). B'nin sayıları senaryoda yazılı değil.

## Kod kalıpları ve ne döndürür
Kod K20a:
```python
from skimage.feature import (
    graycomatrix, graycoprops)
gri = cv2.imread("tugla.png",
                 cv2.IMREAD_GRAYSCALE)
glcm = graycomatrix(
    gri,
    distances=[1],
    angles=[0, np.pi / 4,
            np.pi / 2, 3 * np.pi / 4],
    levels=256,
    symmetric=True,
    normed=True)
```
Ne döndürür: 4 boyutlu dizi (seviye, seviye, uzaklık, açı) (G22 e2, G22 c10); burada 256 x 256 x 1 x 4 (hesap, parametrelerden) [?].

Kod K20b:
```python
# girdi: glcm, graycoprops (K20a sonucu)
for ozellik in ["contrast", "homogeneity",
                "energy", "correlation"]:
    degerler = graycoprops(glcm, ozellik)
    print(ozellik, degerler.round(2))
```
Ne döndürür: her özellik için uzaklık ve açı başına ayrı değer, burada dört sayı (G20 c25). Tuğla ve çim değerleri senaryoda yazılı değil.

## Sınav tuzakları
- energy = kök `ASM`, `ASM` ile aynı değil (G20 e5 sınav notu, G20 c27).
- Açılar radyan: `np.pi / 4` (G20 e5 sınav notu, G20 c28).
- Karşılaştırırken aynı $d$ ve $\theta$ kullanılır (G20 e5 sınav notu, G20 c29).
- `levels=256` sekiz bitlik görüntü içindir (G20 c23).
- Yüksek kontrast tek başına kusur kanıtı değildir; ışık da etkiler (G20 c30).

## Sonraki bölüme köprü
Çift saymak yerine yerel örüntüyü bitlerle kodlayan ikinci doku ölçüsü: [[21-local-binary-patterns]].

## Kavramlar
[[glcm]] · [[histogram]] · [[lbp]] · [[oznitelik-vektoru]]
