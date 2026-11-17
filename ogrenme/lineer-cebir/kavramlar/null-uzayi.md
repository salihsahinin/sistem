---
tip: kavram
terim_en: "null space (kernel)"
kaynak_bolumler: [7]
guven: orta
son_teyit: 2026-11-17
---
# Null uzayı (null space, kernel)

## Tanım
Orijine, yani sıfır vektörüne inen tüm vektörlerin kümesi; çekirdek (kernel) olarak da adlandırılır (B07 10:32, B07 10:39).

## Sembol tablosu
| sembol | anlam |
|---|---|
| $\mathbf{v} = \mathbf{0}$ | sağ taraf sıfır vektörse null uzayı tüm çözümleri verir (B07 10:45) |

## Çekirdek
- Lineer dönüşümler orijini sabit tuttuğundan sıfır vektör her zaman orijine iner (B07 9:38).
- Tam ranklı dönüşümde orijine inen tek vektör sıfır vektörün kendisidir (B07 9:46).
- Tam rank olmayan, küçük boyuta sıkıştıran matrislerde orijine inen çok sayıda vektör olabilir (B07 9:52).
- Boyut örnekleri: 2B dönüşüm uzayı doğruya sıkıştırıyorsa, ayrı yönde bir doğru dolusu vektör orijine iner (B07 10:01). 3B dönüşüm düzleme sıkıştırıyorsa bir doğru dolusu vektör orijine iner (B07 10:11). 3B dönüşüm doğruya sıkıştırıyorsa bir düzlem dolusu vektör orijine iner (B07 10:20).
- Denklem sisteminde $\mathbf{v}$ sıfır vektörse, null uzayı tüm olası çözümleri verir (B07 10:45). Genel olarak null uzayı, tüm çözümler kümesinin nasıl görünebileceğini anlamaya yarar (B07 11:12).

## Kanonik örnek
Videoda sayısal bir matrisin null uzayı hesaplanmaz [?]. Geometrik örnekler: yukarıdaki üç boyut durumu (B07 10:01, B07 10:11, B07 10:20). Tabloya dökülmüş hâli:

| dönüşümün çıktısı | girdi boyutu | null uzayı |
|---|---|---|
| 2B girdi, çıktı doğru | 2 | doğru (B07 10:01) |
| 3B girdi, çıktı düzlem | 3 | doğru (B07 10:11) |
| 3B girdi, çıktı doğru | 3 | düzlem (B07 10:20) |

## Tuzaklar
- Null kelimesi "yok" anlamında değil; vektörler "null olur", yani sıfır vektörüne iner (B07 10:39).
- Kapsam: null uzayı yalnız denklem sayısı bilinmeyen sayısına eşit örneklerle bağlanır; hesap yöntemi anlatılmaz (B07 11:24, B07 11:29).

## Bağlantılar
- Önkoşul: [[lineer-donusum]] · [[rank]] · [[sutun-uzayi]]
- Bunu kullanan: [[lineer-denklem-sistemi]]
- Geçtiği bölümler: [[07-inverse-matrices-column-space-null-space]]
