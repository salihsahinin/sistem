---
tip: kavram
terim_en: "BGR vs RGB channel order"
kaynak_bolumler: [G05, G12]
guven: orta
durum: filmden-izlendi
son_teyit: 2026-11-29
---
# BGR-RGB sırası (`BGR` vs `RGB` channel order)

## Tanım
OpenCV renkli görüntüyü kanalları B, G, R sırasıyla okur; Matplotlib R, G, B bekler (G05 c14, G05 c15).

## Sembol tablosu
| sabit | anlam |
|---|---|
| `cv2.COLOR_BGR2RGB` | `BGR` → `RGB` (G05 c17) |
| `cv2.COLOR_BGR2GRAY` | `BGR` → gri (G05 c19) |
| `cv2.COLOR_BGR2HSV` | `BGR` → `HSV` (G12 c6) |

## Çekirdek
- Dönüştürmeden gösterilen görüntüde renkler karışır (G05 c15).
- Aynı pikselin `BGR` ve `RGB` üçlüsünde ilk ve son sayı yer değiştirir (G05 c16).
- Çözüm tek satır: `cv2.cvtColor(bgr, cv2.COLOR_BGR2RGB)` (G05 c17).
- Dönüşüm sabitleri `BGR`'den başlar çünkü OpenCV'nin okuduğu dizi `BGR`'dir (G12 c6).

## Kanonik örnek
```python
# K05d
import cv2
bgr = cv2.imread("ornek.jpg")
rgb = cv2.cvtColor(bgr, cv2.COLOR_BGR2RGB)
print(bgr[100, 100], rgb[100, 100])
```
İki üçlünün ilk ve üçüncü sayısı yer değiştirir (G05 e5); üçlülerin sayıları senaryoda yazılı değil.

## Tuzaklar
- OpenCV `BGR` okur, Matplotlib `RGB` bekler (G05 e5 sınav notu; plan bilinen tuzak listesinde ilk sırada, P §4).
- `cv2.split(img)` doğrudan uygulanırsa kanallar b, g, r sırasıyla gelir; senaryo önce `RGB`'ye çevirir (K12a) [?].

## Bağlantılar
- Önkoşul: [[rgb-renk-uzayi]] · [[numpy-indeksleme]]
- Bunu kullanan: [[hsv]]
- Geçtiği bölümler: [[05-images-as-numpy-arrays]] · [[12-hsv-color-segmentation]]
