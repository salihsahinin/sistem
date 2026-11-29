---
tip: kavram
terim_en: "HSV color space"
kaynak_bolumler: [G03, G12]
guven: orta
durum: filmden-izlendi
son_teyit: 2026-11-29
---
# `HSV` (`HSV` color space)

## Tanım
Rengi üç sezgisel parçaya ayıran renk uzayı: ton (hue), doygunluk (saturation), değer (value) (G03 c7).

## Sembol tablosu
| sembol | anlam |
|---|---|
| $H$ | ton, dairesel açı; matematikte $[0^\circ, 360^\circ)$, OpenCV'de 0-179 (G03 e3, G12 c7) |
| $S$ | doygunluk, canlılık; OpenCV 0-255 (G03 c9, G12 c8) |
| $V$ | değer, parlaklık göstergesi; OpenCV 0-255 (G03 c10, G12 c8) |

## Çekirdek
- Ton dairesel olduğu için 1° ile 359° komşudur (G03 c8).
- Doygunluk çok düşükse ton anlamsızlaşır; değer ışıktan tam bağımsız değildir (G03 c9, G03 c10).
- OpenCV $H$ = derece / 2, çünkü 360 değer 8 bite sığmaz (G12 e2; gerekçe [kaynak dışı]).
- Renk seçmek için `cv2.cvtColor(img, cv2.COLOR_BGR2HSV)` ve `cv2.inRange` (G12 c6, G12 c9). Bkz. [[goruntu-maskesi]].

## Kanonik örnek
Kırmızı H şeridinin iki ucundadır; iki aralık gerekir: `[0, 100, 80]`-`[10, 255, 255]` ve `[170, 100, 80]`-`[179, 255, 255]` (K12c-1, G12 c10). Sarı elips merkezinde $H \approx 26$, aralık dışı → maske 0 (G12 e3).

## Tuzaklar
- OpenCV'de H 0-179; S ve V 0-255 (G12 e2 sınav notu).
- Eşikler evrensel değildir; kamera ve ışığa göre ayarlanır (G12 c14).

## Bağlantılar
- Önkoşul: [[rgb-renk-uzayi]] · [[bgr-rgb-sirasi]]
- Bunu kullanan: [[goruntu-maskesi]] · [[esikleme]]
- Geçtiği bölümler: [[03-color-spaces-and-image-memory]] · [[12-hsv-color-segmentation]]
