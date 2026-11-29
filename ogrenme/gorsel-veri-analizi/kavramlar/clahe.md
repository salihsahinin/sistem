---
tip: kavram
terim_en: "CLAHE (contrast limited adaptive histogram equalization)"
kaynak_bolumler: [G10]
guven: orta
durum: izlenmedi
son_teyit: 2026-11-29
---
# `CLAHE` (contrast limited adaptive histogram equalization)

## Tanım
Görüntüyü karolara bölüp her karoyu ayrı eşitleyen, kontrast artışını `clipLimit` ile sınırlayan yerel eşitlemedir (G10 c19, G10 c20).

## Sembol tablosu
| parametre | anlam |
|---|---|
| `clipLimit` | kontrast artış sınırı (G10 c20) |
| `tileGridSize` | karo ızgarası, ör. `(8, 8)` (G10 c20) |

## Çekirdek
- Global eşitleme bütün görüntüye tek kural uygular; `CLAHE` yerel bölgelerde çalışır (G10 c23, G10 e6).
- Aydınlatma bölgeden bölgeye değişiyorsa `CLAHE` daha uygun (G10 c22).

## Kanonik örnek
```python
# K10c  girdi: img
clahe = cv2.createCLAHE(
    clipLimit=2.0,
    tileGridSize=(8, 8)
)
result = clahe.apply(img)
```
`sayfa.png` (eşit olmayan aydınlatma) üzerinde özgün, `equalizeHist` ve `CLAHE` yan yana karşılaştırılır (G10 e6).

## Tuzaklar
- `clipLimit` yükselirse yerel kontrast da gürültü de artar (G10 c21).
- Global eşitlemenin parametresi yok; `CLAHE`'nin iki parametresi var (G10 e6).

## Bağlantılar
- Önkoşul: [[histogram-esitleme]] · [[histogram]]
- Geçtiği bölümler: [[10-histogram-equalization-and-clahe]]
