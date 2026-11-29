---
tip: kavram
terim_en: "image memory size"
kaynak_bolumler: [G03]
guven: orta
durum: filmden-izlendi
son_teyit: 2026-11-29
---
# Görüntü belleği (image memory size)

## Tanım
Sıkıştırılmamış görüntünün bellekte kapladığı yer: $M \cdot N \cdot C \cdot \text{bit}/8$ bayt (P §3 bölüm 03 tepe kavram).

## Sembol tablosu
| sembol | anlam |
|---|---|
| $M, N$ | yükseklik ve genişlik (piksel) |
| $C$ | kanal sayısı (gri 1, `RGB` 3) |
| bit | kanal başına bit derinliği (8 bitte 1 bayt) |

## Çekirdek
- 8 bitlik `RGB` görüntünün belleği $W \cdot H \cdot 3$ bayt (G03 c12).
- MiB'e çevirmek için $1024^2$ ile bölünür (G03 e4).
- Kodda bu sayıyı `nbytes` verir (G03 c14).

## Kanonik örnek
$1920 \times 1080 \times 3 = 6.220.800$ bayt $\approx 5{,}93$ MiB (G03 e4, G03 c13). $512 \times 512 \times 3 = 786.432$ bayt (G03 e5).

## Tuzaklar
- Bu bellek boyutudur, diskteki dosya boyutu değildir; dosya formatı sıkıştırır (G04 c1) [kaynak dışı yorum].

## Bağlantılar
- Önkoşul: [[piksel-ve-goruntu-matrisi]] · [[rgb-renk-uzayi]]
- Bunu kullanan: [[kayipli-kayipsiz-sikistirma]]
- Geçtiği bölümler: [[03-color-spaces-and-image-memory]]
