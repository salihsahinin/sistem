---
tip: kavram
terim_en: "histogram equalization"
kaynak_bolumler: [G10]
guven: orta
durum: izlenmedi
son_teyit: 2026-11-29
---
# Histogram eşitleme (histogram equalization)

## Tanım
Kümülatif histogramı dönüşüm olarak kullanıp tonları aralığa yayan işlemdir; sık tonlar birbirinden uzaklaşır (G10 c8, G10 c14).

## Sembol tablosu
| sembol | anlam |
|---|---|
| $h(i)$ | $i$ tonundaki piksel sayısı |
| $MN$ | toplam piksel sayısı |
| $L$ | ton sayısı (8 bitte 256) |
| $s_k$ | $k$ tonunun yeni değeri (G10 e3) |

## Çekirdek
$$s_k = (L-1)\sum_{i=0}^{k}\frac{h(i)}{MN}$$
Sürekli karşılığı $s = (L-1)\int_0^r p_r(w)\,dw$ (G10 e3).
- Adımlar: piksel sayısı → kümülatif toplam → $MN$'ye böl, $L-1$ ile çarp → en yakın tam sayıya yuvarla (G10 c10-c13).
- OpenCV'de tek fonksiyon: `cv2.equalizeHist` (G10 c15).

## Kanonik örnek
64 piksel, 8 ton, $h$ = `[8, 16, 12, 10, 6, 6, 4, 2]` (G10 e3):

| $k$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|---|
| $H(k)$ | 8 | 24 | 36 | 46 | 52 | 58 | 62 | 64 |
| $7H/64$ | 0,88 | 2,63 | 3,94 | 5,03 | 5,69 | 6,34 | 6,78 | 7,00 |
| $s$ | 1 | 3 | 4 | 5 | 6 | 6 | 7 | 7 |

$H$ satırının ilk üçü senaryoda (G10 c11); kalan sayılar (hesap). `K10b`: `dusuk_kontrast.png` 70-159 → 0-255 (G10 c16).

## Tuzaklar
- Sonuç histogramı tam düz olmaz; değerler ayrıktır (G10 c17).
- Gürültüyü de belirginleştirebilir (G10 c18).
- Aydınlatma bölgeden bölgeye değişiyorsa `CLAHE` daha uygun (G10 c22). Bkz. [[clahe]].

## Bağlantılar
- Önkoşul: [[histogram]] · [[yogunluk-donusumu]]
- Bunu kullanan: [[clahe]]
- Geçtiği bölümler: [[10-histogram-equalization-and-clahe]]
