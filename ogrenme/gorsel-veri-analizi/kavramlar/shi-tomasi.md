---
tip: kavram
terim_en: "Shi-Tomasi corner detector"
kaynak_bolumler: [G19]
guven: orta
durum: izlenmedi
son_teyit: 2026-11-29
---
# Shi-Tomasi (Shi-Tomasi corner detector)

## Tanım
Köşe yanıtını yapı tensörünün küçük özdeğeri olarak alan yöntemdir: $R_{ST} = \min(\lambda_1, \lambda_2)$ (G19 e1, G19 c1).

## Sembol tablosu
| parametre | anlam (G19 c5-c7) |
|---|---|
| `maxCorners` | en fazla köşe sayısı (garanti değil) |
| `qualityLevel` | en iyi köşeye göre göreli eşik; 0,01 = %1 |
| `minDistance` | iki köşe arası en küçük piksel uzaklığı |

## Çekirdek
- Küçük özdeğer bile büyükse nokta iki yönde de ayırt edicidir (G19 c2).
- `cv2.goodFeaturesToTrack` en güçlü köşeleri doğrudan seçer; Harris ise yanıt haritası verir (G19 c4, G19 c10).
- `useHarrisDetector=True` ile aynı fonksiyon Harris kullanır (G19 c8).

## Kanonik örnek
Bölüm 18 pencereleri: düz $\min(0, 0) = 0$; kenar $\min(0, 96) = 0$; köşe $\min(36, 68) = 36$ (G19 e1, G19 c3).

## Tuzaklar
- `maxCorners` en fazla sayıdır, garanti değil (G19 e2 sınav notu).
- Dönüş `(N, 1, 2)` ya da `None`; `ravel` ile $x, y$ açılır (G22 e2, G19 c9).

## Bağlantılar
- Önkoşul: [[harris-kose]] · [[sobel]]
- Bunu kullanan: [[oznitelik-vektoru]]
- Geçtiği bölümler: [[19-shi-tomasi-corner-detection]]
