---
tip: kavram
terim_en: "nonsquare matrix"
kaynak_bolumler: [8]
guven: orta
son_teyit: 2026-11-17
---
# Kare olmayan matris (nonsquare matrix)

## Tanım
Satır ve sütun sayısı eşit olmayan matris; farklı boyutlu iki uzay arasındaki lineer dönüşümü temsil eder (B08 0:44, B08 2:17). Sütun sayısı girdi uzayının, satır sayısı çıktı uzayının boyutudur (B08 2:17, B08 2:37).

## Sembol tablosu
| sembol | anlam |
|---|---|
| m x n | m satır, n sütun (3x2: üç satır, iki sütun, B08 1:47) |
| sütun sayısı | girdi uzayındaki baz vektörü sayısı (B08 2:17) |
| satır sayısı | çıktı koordinat sayısı (B08 2:17) |

## Çekirdek
- Lineerlik ölçütü değişmez: ızgara çizgileri paralel ve eşit aralıklı, orijin orijine gider (B08 0:51).
- Girdi ve çıktı vektörleri ayrı uzaylarda yaşar; bu yüzden girdi uzayı solda, çıktı sağda ayrı çizilir (B08 1:00, B08 1:07).
- Matris, her baz vektörünün iniş noktasının koordinatlarının sütun yapılmasıyla kurulur; önceki bölümlerdekiyle aynıdır (B08 1:21, B08 1:27).
- 3x2: iki sütun, yani girdide iki baz vektörü; üç satır, yani iniş noktası üç koordinatla anlatılır. Sonuç 2B'den 3B'ye dönüşümdür (B08 2:17).
- 2x3: üç sütun, yani girdi 3B; iki satır, yani çıktı 2B. 3B'den 2B düzleme dönüşümdür (B08 2:37, B08 3:00).
- 1x2: 2B vektörler sayılara gider; 1B uzay sayı doğrusudur. Her sütunda yalnız bir sayı vardır, o da baz vektörünün indiği sayıdır (B08 3:13, B08 3:17, B08 3:43, B08 3:50).
- 1x2 dönüşümlerde grid çizgisi görüntüsü karıştırıcı olabilir; lineerliğin anlamı, eşit aralıklı noktaların sayı doğrusunda da eşit aralıklı kalmasıdır (B08 3:25).
- 1x2 tür, nokta çarpımıyla güçlü bağlıdır; sonraki videonun konusu (B08 3:59).

## Kanonik örnek
Dönüşüm $\hat{i}$'yi $(2, -1, -2)$'ye, $\hat{j}$'yi $(0, 1, 1)$'e götürür (B08 1:33). Sütunlar bu koordinatlardır; matris üç satır, iki sütun, yani 3x2'dir (B08 1:47):

$$\begin{bmatrix} 2 & 0 \\ -1 & 1 \\ -2 & 1 \end{bmatrix}$$

(Yazılı matris, sütun kuralının uygulamasıdır; altyazıda iniş noktaları sözle verilir.) Sütun uzayı 3B'de orijinden geçen düzlemdir (B08 1:57); girdi uzayının boyutu 2 olduğundan matris tam ranktır (B08 2:07).

## Tuzaklar
- Girdi ve çıktı uzayları aynı değildir; aynı şekilde çizmek yanıltır (B08 1:07).

## Bağlantılar
- Önkoşul: [[matris]] · [[lineer-donusum]] · [[baz]] · [[rank]] · [[sutun-uzayi]]
- Bunu kullanan: [[nokta-carpimi]] · [[dualite]]
- Geçtiği bölümler: [[08-nonsquare-matrices]]

Teyit: İngilizce altyazı (3b1b/captions deposu), 2026-11-17.
