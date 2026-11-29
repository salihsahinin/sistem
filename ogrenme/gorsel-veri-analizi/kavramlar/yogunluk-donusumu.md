---
tip: kavram
terim_en: "intensity transformation"
kaynak_bolumler: [G09, G04]
guven: orta
durum: kismen-izlendi
son_teyit: 2026-11-29
---
# Yoğunluk dönüşümü (intensity transformation)

## Tanım
Her pikselin değerini bir $T$ kuralıyla değiştiren dönüşüm, $g = T(f)$; geometri değişmez, parlaklık ve kontrast değişir (G09 c1, G09 c2).

## Sembol tablosu
| dönüşüm | formül (G09 e4-e7) |
|---|---|
| doğrusal (parlaklık, kontrast) | $g = \alpha f + \beta$ |
| negatif | $I' = 255 - I$ |
| log | $s = c\log(1 + r)$ |
| gamma | $I' = I^\gamma$ |
| min-max | $I' = a + \frac{I - I_{min}}{I_{max} - I_{min}}(b - a)$ |

## Çekirdek
- $\beta$ parlaklık ekler, histogram kayar; $\alpha$ farkları açar ya da daraltır; çok yüksek kontrastta 255'te doyma olur (G09 c3, G09 c11, G09 c12).
- Log koyu tonları açar, parlakları sıkıştırır; `np.log1p` sıfır sorununu önler (G09 c16, G09 c17).
- $\gamma < 1$ aydınlatır, $\gamma > 1$ karartır; `cv2.LUT` 256 değerlik tabloyu uygular (G09 c20, G09 c21).
- Min-max en küçüğü $a$'ya, en büyüğü $b$'ye taşır (G09 c22).
- Kontrastın basit ölçüsü $C = I_{max} - I_{min}$ (G04 e3).

## Kanonik örnek
Negatif: 40 → 215, 200 → 55 (G09 c15). Min-max: `dusuk_kontrast.png` 70-159 → 0-255 (K09f, G09 c23). $\beta = 30$: 100 → 130 (G09 e1).

## Tuzaklar
- Toplamadan önce geniş tipe çevir (G09 c6). Bkz. [[uint8-tasmasi]].
- Tek bir aşırı piksel min ve maksı bozabilir (G09 c24).
- Normalizasyon olmayan ayrıntıyı ortaya çıkarmaz (G09 c25).
- `convertScaleAbs` mutlak değer alıp `uint8`'e çevirir (G09 c13).

## Bağlantılar
- Önkoşul: [[histogram]] · [[uint8-tasmasi]]
- Bunu kullanan: [[histogram-esitleme]]
- Geçtiği bölümler: [[09-intensity-transformations]] · [[04-image-file-formats-and-basic-properties]]
