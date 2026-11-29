---
tip: kavram
terim_en: "Canny edge detector"
kaynak_bolumler: [G14]
guven: orta
durum: izlenmedi
son_teyit: 2026-11-29
---
# Canny (Canny edge detector)

## Tanım
Gradyan bilgisini beş adımda ince ve tutarlı bir kenar haritasına çeviren çok aşamalı algoritmadır (G14 c21, G14 c28).

## Sembol tablosu
| parametre | anlam |
|---|---|
| `threshold1` | alt eşik; altı atılır (G14 c23) |
| `threshold2` | üst eşik; üstü güçlü kenar (G14 c23) |

## Çekirdek
Beş adım (G14 e6):
1. Gaussian yumuşatma.
2. Gradyan büyüklüğü ve yönü.
3. İnce olmayanı bastırma (kalın kenarı inceltme).
4. Çift eşik: üstü güçlü, arası zayıf, altı atılır.
5. Zayıf kenar güçlü bir kenara bağlıysa korunur (G14 c24).

## Kanonik örnek
```python
img = cv2.imread("goruntu.jpg",
                 cv2.IMREAD_GRAYSCALE)
edges = cv2.Canny(img,
                  threshold1=80,
                  threshold2=160)
blur = cv2.GaussianBlur(img, (5, 5), 1.0)
edges2 = cv2.Canny(blur,
                   threshold1=60,
                   threshold2=150)
```
(K14e) Çıktı yalnız 0 ve 255 içerir (G22 c8); önce blur gereksiz küçük kenarları azaltır (G14 c26).

## Tuzaklar
- Canny yalnız gradyan değildir (G14 c21).
- Eşikler düşükse gürültü kenar olur, yüksekse gerçek kenar kaybolur (G14 c25).

## Bağlantılar
- Önkoşul: [[sobel]] · [[gaussian-filtre]]
- Geçtiği bölümler: [[14-edge-detection]] · [[22-applications-and-exam-summary]]
