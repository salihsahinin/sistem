---
tip: bolum
bolum: 3
baslik: "Renk: gri, RGB, HSV, kanal, bellek"
hafta: "hafta 2"
ham: "jarvis/cc/film/gva-v1/senaryo-A.md, Bölüm 03 · Renk: gri, RGB, HSV, kanal, bellek"
durum: filmden-izlendi
son_teyit: 2026-11-29
---
# G03 · Renk: gri, `RGB`, `HSV`, kanal, bellek (Color spaces and image memory)

## Tek cümle
Renkli görüntü $H \times W \times C$ boyutlu bir tensördür; 8 bitlik `RGB` görüntünün belleği $W \cdot H \cdot 3$ bayttır (G03 c11, G03 c12).

## Tanımlar
- Gri görüntü tek kanaldır; renkli görüntüde her piksel üç sayı taşır: kırmızı, yeşil, mavi (G03 c1, G03 c2). Bkz. [[rgb-renk-uzayi]].
- Her kanal 0-255; toplam 16,7 milyon renk (G03 c3).
- Üç kanal ayrılınca her biri gri bir görüntüdür (G03 c4).
- `RGB` küpü: köşelerde siyah $(0,0,0)$, beyaz $(255,255,255)$ ve ana renkler (G03 c5, G03 e2).
- `RGB`'de renk ile parlaklık ayrışmaz (G03 c6).
- `HSV`: ton (hue), doygunluk (saturation), değer (value) (G03 c7). Bkz. [[hsv]].
- Ton dairesel bir açıdır: 1° ile 359° komşudur (G03 c8).
- Doygunluk çok düşükse ton anlamsızlaşır; değer ışıktan tam bağımsız değildir (G03 c9, G03 c10).
- Bellek = $M \cdot N \cdot C \cdot \text{bit}/8$ (P §3 tepe kavram). Bkz. [[goruntu-bellegi]].

## Formüller
- $I(x,y) = [R, G, B]$ (G03 e1).
- $256^3 = 16.777.216$ (G03 e1).
- $H \in [0^\circ, 360^\circ)$ (G03 e3).
- Tensör boyutu $H \times W \times C$ (G03 e4).

## Elle hesap
Bellek (G03 e4, G03 c13):
$$1920 \times 1080 \times 3 = 6.220.800 \text{ bayt}, \qquad 6.220.800 / 1024^2 \approx 5{,}93 \text{ MiB}$$
Küçük örnek: $512 \times 512 \times 3 = 786.432$ bayt (G03 e5, G03 c14).

## Kod kalıpları ve ne döndürür
```python
# K03
import cv2
goruntu = cv2.imread("ornek.jpg")
print("Veri tipi:", goruntu.dtype)
print("Dizi boyutu:", goruntu.shape)
print("Bellek (bayt):", goruntu.nbytes)
print("Bellek (MiB):",
      goruntu.nbytes / (1024 ** 2))
```
Ne döndürür: `nbytes` bayt cinsinden bellek; 512 x 512 x 3 görüntü için 786432 (G03 e5). `dtype` ve `shape` değerleri senaryoda yazılı değil; bölüm 05'e göre `uint8` ve üç sayılı shape (G05 c4, G05 c10).

## Sınav tuzakları
- Gri görüntü 2B dizidir; kanal boyutu yoktur (G03 e4).
- MiB hesabında $1024^2$ ile bölünür (G03 e4).

## Sonraki bölüme köprü
Görüntü diske hangi biçimde yazılır, kayıplı sıkıştırma ne kaybettirir, histogram ne gösterir: [[04-image-file-formats-and-basic-properties]].

## Kavramlar
[[rgb-renk-uzayi]] · [[hsv]] · [[goruntu-bellegi]] · [[piksel-ve-goruntu-matrisi]]
