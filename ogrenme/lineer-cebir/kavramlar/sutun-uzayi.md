---
tip: kavram
terim_en: "column space"
kaynak_bolumler: [7, 8]
guven: orta
son_teyit: 2026-11-17
---
# Sütun uzayı (column space)

## Tanım
Matrisin tüm olası çıktılarının kümesi; bir doğru, bir düzlem ya da tüm uzay olabilir (B07 8:54). Matrisin sütunlarının span'idir (B07 9:16).

## Sembol tablosu
| sembol | anlam |
|---|---|
| sütunlar | baz vektörlerinin iniş yerleri (B07 9:06) |
| boyut | rank (B07 9:23) |

## Çekirdek
- Sütunlar baz vektörlerinin nereye indiğini söyler; dönüşmüş baz vektörlerinin span'i tüm olası çıktıları verir (B07 9:06). Adın kaynağı budur (B07 9:04).
- Sıfır vektör her zaman sütun uzayındadır; çünkü lineer dönüşümler orijini sabit tutar (B07 9:38).
- Denklem sisteminde çözümün var olup olmadığını sütun uzayı belirler: $\mathbf{v}$ bu uzayın içindeyse çözüm vardır (B07 7:30, B07 11:12).
- Rank, sütun uzayının boyutudur; sütun sayısına eşitse tam rank (B07 9:23, B07 9:29).
- Kare olmayan matriste: 3x2 matrisin sütun uzayı 3B içinde orijinden geçen 2B bir düzlemdir (B08 1:57).

## Kanonik örnek
Sütunları $(2, -1, -2)$ ve $(0, 1, 1)$ olan 3x2 matris (B08 1:33): iki sütunun span'i, yani sütun uzayı, 3B uzayda orijinden geçen düzlemdir (B08 1:57, kural B07 9:16). Boyut 2 olduğundan rank 2 (B08 2:07).

## Tuzaklar
- Sütun uzayı girdi uzayının değil, çıktı uzayının bir altkümesidir; kare olmayan matriste girdi ve çıktı uzayları ayrı yaşar (B08 1:07).
- Determinant sıfır olsa da $\mathbf{v}$ sütun uzayı üzerindeyse çözüm olabilir (B07 7:26, B07 7:30).

## Bağlantılar
- Önkoşul: [[span]] · [[baz]] · [[matris]]
- Bunu kullanan: [[rank]] · [[lineer-denklem-sistemi]] · [[kare-olmayan-matris]]
- Karşı kavram: [[null-uzayi]]
- Geçtiği bölümler: [[07-inverse-matrices-column-space-null-space]] · [[08-nonsquare-matrices]]
