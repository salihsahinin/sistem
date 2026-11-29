---
tip: bolum
bolum: 18
baslik: "Köşe tespiti: Harris"
hafta: "hafta 7"
ham: "jarvis/cc/film/gva-v1/senaryo-B.md, Bölüm 18 · Köşe tespiti: Harris"
durum: izlenmedi
son_teyit: 2026-11-29
---
# G18 · Köşe tespiti: Harris (Harris corner detection)

## Tek cümle
Harris, pencere içindeki türev çarpımlarından yapı tensörü $M$'yi kurar ve $R = \det(M) - k\,[\mathrm{iz}(M)]^2$ ile bölgeyi okur: büyük pozitif köşe, negatif kenar, sıfıra yakın düz (G18 c7, G18 c10, G18 c15).

## Tanımlar
- Köşe (corner): yoğunluğun iki farklı yönde birden değiştiği yer; düzde değişim yok, kenarda yalnız kenara dik yönde var (G18 c1, G18 c3, G18 c4, G18 c5). Bkz. [[harris-kose]].
- $I_x$, $I_y$: her pikselin yatay ve dikey türevi (Sobel) (G18 c6). Bkz. [[sobel]].
- Yapı tensörü (structure tensor): pencere içindeki türev çarpımlarının 2x2 toplam matrisi (G18 c7).
- $M$'nin iki özdeğeri iki ana yöndeki değişimin büyüklüğüdür (G18 c9).
- $\det(M)$ özdeğerlerin çarpımı, $\mathrm{iz}(M)$ (trace) toplamı (G18 c11).
- $k$ genellikle 0,04 ile 0,06 arası (G18 c18).

## Formüller
- $M = \begin{bmatrix} \sum I_x^2 & \sum I_x I_y \\ \sum I_x I_y & \sum I_y^2 \end{bmatrix}$ (G18 e2).
- $R = \det(M) - k\,[\mathrm{trace}(M)]^2$ (G18 e3).

## Elle hesap
Görüntü: `I = np.zeros((9,9)); I[4:, 4:] = 1`; türevler `cv2.Sobel(I, cv2.CV_32F, 1, 0, ksize=3)` ve `(0, 1)`; köşe penceresi satır 3-5, sütun 3-5 (G18 e1, G18 e2).
1. Pencere türevleri: $I_x$ = `[[1,1,0],[3,3,0],[4,4,0]]`, $I_y$ = `[[1,3,4],[1,3,4],[0,0,0]]` (G18 e2).
2. $\sum I_x^2 = 1+1+9+9+16+16 = 52$; $\sum I_y^2 = 52$; $\sum I_x I_y = 1+3+3+9 = 16$ (G18 e2, G18 c8; ara toplamlar hesap).
3. $M = \begin{bmatrix}52&16\\16&52\end{bmatrix}$.
4. $R = 52 \cdot 52 - 16^2 - 0{,}04 \cdot 104^2 = 2704 - 256 - 432{,}64 = 2015{,}4$ (G18 e3; ara sayılar hesap).

Üç pencere, $k = 0{,}04$ (G18 e3):

| pencere | $\lambda_1, \lambda_2$ | $R$ |
|---|---|---|
| düz (satır 0-2, sütun 0-2) | 0, 0 | 0 |
| kenar (satır 6-8, sütun 3-5) | 0, 96 | -368,6 |
| köşe (satır 3-5, sütun 3-5) | 36, 68 | 2015,4 |

Kenar penceresi $M = \begin{bmatrix}96&0\\0&0\end{bmatrix}$, $R = -368{,}64$ (G18 e3).

## Kod kalıpları ve ne döndürür
Kod K18a:
```python
goruntu = cv2.imread("satranc.png")
gri = cv2.cvtColor(goruntu,
                   cv2.COLOR_BGR2GRAY)
gri_float = np.float32(gri)
R = cv2.cornerHarris(
    gri_float,
    blockSize=2,
    ksize=3,
    k=0.04
)
sonuc = goruntu.copy()
sonuc[R > 0.01 * R.max()] = [0, 0, 255]
```
Ne döndürür: `R` her piksel için Harris yanıtı (float32 harita); en büyük yanıtın %1'inden büyük pikseller kırmızıya boyanır (G18 c19, G18 c20, G22 e2). `blockSize` komşuluk, `ksize` Sobel çekirdeği, `k` Harris sabiti (G18 c17).

Kod K18b:
```python
goruntu = cv2.imread("goruntu.jpg")
gri = cv2.cvtColor(goruntu,
                   cv2.COLOR_BGR2GRAY)
R = cv2.cornerHarris(np.float32(gri),
                     2, 3, 0.04)
for c in (0.001, 0.01, 0.1):
    print(c, (R > c * R.max()).sum())
```
Ne döndürür: üç eşik katsayısı için aday piksel sayısı; katsayı küçüldükçe sayı artar (G18 e5, G18 c21). Sayılar senaryoda yazılı değil.

## Sınav tuzakları
- `cornerHarris` float32 ister (G18 e4 sınav notu, G18 c16).
- 0,01 evrensel değil, deneysel seçim; $R$'nin büyüklüğü kontrasta bağlı (G18 e5 sınav notu, G18 c23).
- `ksize` pozitif tek sayı: 3, 5 ya da 7 (G18 c25).
- `blockSize` büyürse yakın köşeler zor ayrılır (G18 c24).
- Harris gürültü ve ölçek değişiminden etkilenir (G18 c26).
- $R$'nin işaretinden bölge türünü okumak sorulabilir (G18 c27).

## Sonraki bölüme köprü
$R$ yerine küçük özdeğere bakan yöntem: [[19-shi-tomasi-corner-detection]].

## Kavramlar
[[harris-kose]] · [[sobel]] · [[shi-tomasi]] · [[oznitelik-vektoru]]
