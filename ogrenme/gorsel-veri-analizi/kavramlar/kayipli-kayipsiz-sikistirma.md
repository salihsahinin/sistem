---
tip: kavram
terim_en: "lossy and lossless compression"
kaynak_bolumler: [G04]
guven: orta
durum: filmden-izlendi
son_teyit: 2026-11-29
---
# Kayıplı ve kayıpsız sıkıştırma (lossy and lossless compression)

## Tanım
Kayıpsız sıkıştırmada açılan pikseller aynen geri gelir; kayıplıda değerler değişir (G04 c4, G04 c5).

## Sembol tablosu
| format | sıkıştırma | tipik kullanım (G04 e1) |
|---|---|---|
| `JPEG` | çoğunlukla kayıplı | fotoğraf |
| `PNG` | kayıpsız, alfa kanalı | grafik, ekran görüntüsü, metin |
| `TIFF` | seçenekli, metadata | tıbbi ve bilimsel |
| `BMP` | sıkıştırmasız ya da az | basit yapı |

## Çekirdek
- Format sıkıştırmayı, bit derinliğini ve şeffaflığı belirler (G04 c1).
- Kayıplıda sıkıştırma arttıkça bloklaşma görünür (G04 c5).
- Fark sayıyla ölçülür: ortalama mutlak fark `np.abs(a - b).mean()`; `PNG`'de sıfır, `JPEG` kalitesi düştükçe büyür (G04 e2, G04 c6).

## Kanonik örnek
96 x 96 yüz kırpımı: `PNG` fark 0; `JPEG` kalite 30 ve kalite 5'te fark büyür, kalite 5'te bloklaşma görünür (G04 e2). `JPEG` kopyalarının sayısal farkı senaryoda yazılı değil.

## Tuzaklar
- `PNG` kayıpsızdır; "küçük dosya = kayıplı" eşitliği kurulmaz [kaynak dışı yorum].

## Bağlantılar
- Önkoşul: [[goruntu-bellegi]]
- Geçtiği bölümler: [[04-image-file-formats-and-basic-properties]]
