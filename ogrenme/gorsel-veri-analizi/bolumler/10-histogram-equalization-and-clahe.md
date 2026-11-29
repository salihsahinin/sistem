---
tip: bolum
bolum: 10
baslik: "Histogram, eşitleme, CLAHE"
hafta: "hafta 5-6"
ham: "jarvis/cc/film/gva-v1/senaryo-A.md, Bölüm 10 · Histogram, eşitleme, CLAHE"
durum: izlenmedi
son_teyit: 2026-11-29
---
# G10 · Histogram, eşitleme, `CLAHE` (Histogram equalization and `CLAHE`)

## Tek cümle
Histogram eşitleme kümülatif histogramı dönüşüm olarak kullanıp tonları 0-255 aralığına yayar; `CLAHE` aynı işi karolarda, kontrast sınırıyla yapar (G10 c8, G10 c19, G10 c20).

## Tanımlar
- Histogram: her yoğunluk değerinin kaç kez geçtiği; 8 bit gri görüntüde 256 kutu; yer bilgisi vermez (G10 c1, G10 c2, G10 c3). Bkz. [[histogram]].
- `cv2.calcHist` beş parametre alır: görüntü, kanal, maske, kutu, aralık; aralık `[0, 256]`, 256 dahil değil (G10 c4, G10 c5).
- Kümülatif histogram (cumulative histogram): $k$'ye kadar olan sayıların toplamı; son değeri toplam piksel sayısı (G10 c6, G10 c7).
- Histogram eşitleme (histogram equalization): kümülatif toplamı dönüşüm olarak kullanır; sık tonlar birbirinden uzaklaşır (G10 c8, G10 c14). Bkz. [[histogram-esitleme]].
- `CLAHE`: görüntüyü karolara böler, her karoyu ayrı eşitler; `clipLimit` kontrast artışını sınırlar, `tileGridSize` karo sayısını seçer (G10 c19, G10 c20). Bkz. [[clahe]].
- Global eşitleme bütün görüntüye tek kural uygular; aydınlatma bölgeden bölgeye değişiyorsa `CLAHE` daha uygundur (G10 c22, G10 c23).

## Formüller
- $h(k) = \#\{(x,y) \mid I(x,y) = k\}$ (G10 e1).
- $H(k) = \sum_{i=0}^{k} h(i)$ (G10 e2).
- Sürekli biçim: $s = (L-1)\int_0^r p_r(w)\,dw$; ayrık biçim: $s_k = (L-1)\sum_{i=0}^{k}\frac{h(i)}{MN}$ (G10 e3).

## Elle hesap
8x8 görüntü (64 piksel), 8 ton ($L = 8$), $h(k)$ senaryodan; diğer satırlar senaryonun formülüyle (G10 e3, G10 c11-c13):

| $k$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|---|
| $h(k)$ | 8 | 16 | 12 | 10 | 6 | 6 | 4 | 2 |
| $H(k)$ | 8 | 24 | 36 | 46 | 52 | 58 | 62 | 64 |
| $7 H(k)/64$ | 0,88 | 2,63 | 3,94 | 5,03 | 5,69 | 6,34 | 6,78 | 7,00 |
| $s$ (yuvarla) | 1 | 3 | 4 | 5 | 6 | 6 | 7 | 7 |

$H$ satırının ilk üç değeri (8, 24, 36) senaryoda yazılıdır (G10 c11); kalan $H$, 3. ve 4. satırlar (hesap). Örnek sütun $k = 2$: $7 \cdot 36 / 64 = 3{,}9375 \to 4$ (hesap).

## Kod kalıpları ve ne döndürür
```python
# K10a
import cv2
img = cv2.imread("dusuk_kontrast.png",
                 cv2.IMREAD_GRAYSCALE)
hist = cv2.calcHist(
    [img],    # görüntü listesi
    [0],      # kanal
    None,     # maske yok
    [256],    # bölme sayısı
    [0, 256]  # değer aralığı
)
cdf = hist.ravel().cumsum()
print(cdf[-1])
```
Ne döndürür: `262144.0` = $512 \times 512$ toplam piksel (G10 e2, G10 c7).

```python
# K10b
import cv2
img = cv2.imread("dusuk_kontrast.png",
                 cv2.IMREAD_GRAYSCALE)
equalized = cv2.equalizeHist(img)
print(img.min(), img.max())
print(equalized.min(), equalized.max())
```
Ne döndürür: `70 159` ve `0 255` (G10 e4, G10 c16).

```python
# K10c  girdi: img
clahe = cv2.createCLAHE(
    clipLimit=2.0,
    tileGridSize=(8, 8)
)
result = clahe.apply(img)
```
Ne döndürür: 8x8 karoda yerel eşitlenmiş görüntü (G10 e5).

## Sınav tuzakları
- Aralık `[0, 256]`: üst sınır dahil değil (G10 c5).
- Eşitleme sonrası histogram tam düz olmaz; değerler ayrıktır (G10 e4, G10 c17).
- Eşitleme gürültüyü de belirginleştirebilir (G10 c18).
- `clipLimit` yükselirse yerel kontrast da gürültü de artar (G10 c21).
- Karşılaştırma (G10 e6): global eşitleme tüm görüntü, parametre yok; `CLAHE` yerel bölgeler, `clipLimit` ve `tileGridSize`.

## Sonraki bölüme köprü
Tek görüntünün tonları yerine iki görüntü arasında piksel piksel işlem ve maske: [[11-image-arithmetic-and-masking]].

## Kavramlar
[[histogram]] · [[histogram-esitleme]] · [[clahe]] · [[yogunluk-donusumu]]
