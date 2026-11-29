---
tip: bolum
bolum: 19
baslik: "Shi-Tomasi ve köşe karşılaştırması"
hafta: "hafta 7"
ham: "jarvis/cc/film/gva-v1/senaryo-B.md, Bölüm 19 · Shi-Tomasi ve köşe karşılaştırması"
durum: izlenmedi
son_teyit: 2026-11-29
---
# G19 · Shi-Tomasi ve köşe karşılaştırması (Shi-Tomasi corner detection)

## Tek cümle
Shi-Tomasi yanıtı iki özdeğerden küçüğüdür, $R = \min(\lambda_1, \lambda_2)$; `goodFeaturesToTrack` bu yanıtla en güçlü köşeleri doğrudan seçer (G19 c1, G19 c4, G19 c10).

## Tanımlar
- Shi-Tomasi: küçük özdeğer bile büyükse nokta iki yönde de ayırt edicidir (G19 c1, G19 c2). Bkz. [[shi-tomasi]].
- `maxCorners` en fazla köşe sayısı, garanti değil; `qualityLevel` en iyi köşeye göre göreli eşik (0,01 = %1); `minDistance` iki köşe arası en küçük piksel uzaklığı (G19 c5, G19 c6, G19 c7).
- `useHarrisDetector=True` ile aynı fonksiyon Harris kullanır (G19 c8). Bkz. [[harris-kose]].
- Köşe noktaları eşleştirme, takip ve kamera kalibrasyonunda kullanılır (G19 c13).

## Formüller
- $R_{ST} = \min(\lambda_1, \lambda_2)$ (G19 e1).

## Elle hesap
Bölüm 18'in üç penceresi (9x9 görüntü, Sobel ksize=3, 3x3 pencere) (G19 e1):

| pencere | $\lambda_1, \lambda_2$ | $\min$ |
|---|---|---|
| düz | 0, 0 | 0 |
| kenar | 0, 96 | 0 |
| köşe | 36, 68 | 36 |

Kenarda küçük özdeğer sıfır, köşede 36 (G19 c3).

## Kod kalıpları ve ne döndürür
Kod K19a:
```python
goruntu = cv2.imread("goruntu.jpg")
gri = cv2.cvtColor(goruntu,
                   cv2.COLOR_BGR2GRAY)
koseler = cv2.goodFeaturesToTrack(
    gri,
    maxCorners=100,
    qualityLevel=0.01,
    minDistance=10)
print(koseler.shape)
```
Ne döndürür: `(N, 1, 2)` biçiminde nokta dizisi ya da `None` (G22 e2); $N$ senaryoda yazılı değil.

Kod K19b:
```python
# girdi: gri, koseler (K19a sonucu)
sonuc = cv2.cvtColor(gri,
                     cv2.COLOR_GRAY2BGR)
if koseler is not None:
    for nokta in koseler:
        x, y = nokta.ravel()
        cv2.circle(sonuc, (int(x), int(y)),
                   4, (0, 0, 255), -1)
```
Ne döndürür: köşelerde kırmızı daireler çizilmiş renkli görüntü; `ravel` her noktayı $x, y$'ye açar (G19 c9).

Karşılaştırma (G19 e3):

| ölçüt | Harris | Shi-Tomasi |
|---|---|---|
| yanıt | det - k·iz² | min(λ1, λ2) |
| kullanım | yanıt haritasını incelemek | güçlü köşe seçip izlemek |
| ortak zayıflık | gürültü, ölçek | gürültü, ölçek |

## Sınav tuzakları
- `maxCorners` en fazla sayıdır, garanti değil (G19 e2 sınav notu).
- `goodFeaturesToTrack` `None` dönebilir; kod `if koseler is not None` ile korunur (K19b, G22 e2).
- İkisinde de adaylar bir eşikle seçilir (G19 c11).

## Sonraki bölüme köprü
Noktadan bölgeye: komşu piksel çiftlerini sayan doku ölçüsü: [[20-texture-analysis-and-glcm]].

## Kavramlar
[[shi-tomasi]] · [[harris-kose]] · [[oznitelik-vektoru]]
