---
tip: kavram
terim_en: "Cramer's rule"
kaynak_bolumler: [12]
guven: orta
son_teyit: 2026-11-17
---
# Cramer kuralı (Cramer's rule)

## Tanım
Determinantı sıfır olmayan bir doğrusal denklem sisteminde her bilinmeyeni, bir sütunu sağ taraf vektörüyle değiştirilmiş matrisin determinantının tüm matrisin determinantına bölümü olarak veren kural (B12 8:40, 9:11, 10:13).

## Sembol tablosu
| sembol | anlam |
|---|---|
| $(x,y)$ | bilinmeyen girdi vektörü (B12 1:46) |
| çıktı vektörü | sistemin sağ tarafı; örnekte $(-4,-2)$ (B12 1:46) |
| $\det$ | tüm matrisin determinantı, alan ölçekleme çarpanı (B12 8:04) |

## Çekirdek
- Nokta çarpımlarıyla çözme yanlış ama yönlendiricidir; dönüşüm nokta çarpımlarını korumaz (B12 3:51, 3:54).
- Koordinat alan olarak okunur: $\hat\imath$ ve $(x,y)$ paralelkenarı $y$'ye, $(x,y)$ ve $\hat\jmath$ paralelkenarı $x$'e eşit işaretli alanlıdır (B12 5:47, 6:35).
- Dönüşüm bütün alanları aynı çarpanla ölçekler; bu çarpan determinanttır (B12 8:04). Bkz. [[determinant]].
- $y$: çıktı uzayında birinci sütun ile çıktı vektörünün gerdiği paralelkenarın alanı, $\det\cdot y$'dir; matris ilk sütun + çıktı vektörü ile kurulur (B12 8:13, 8:33, 8:59).
- $x$: çıktı vektörü ile ikinci sütunun gerdiği alan, $\det\cdot x$'tir (B12 9:36, 9:53).
- Veri yalnız çıktı uzayından gelir: matrisin sütunları ve çıktı vektörü (B12 10:06).
- Genelleme: $n$ bilinmeyen için koordinat, diğer baz vektörleri ve vektörün gerdiği paralelyüzlünün işaretli hacmidir (B12 7:24, 7:38).
- Pratik değer: Gauss eleme her zaman daha hızlıdır; kural kuramı pekiştirmek ve estetik içindir (B12 0:51, 1:11). Bkz. [[lineer-denklem-sistemi]].
- Kapsam: determinant sıfırsa kural uygulanmaz; ya çözüm yoktur ya da çok vardır (B12 2:46, 2:57).

## Kanonik örnek
Çıktı $(-4,-2)$ olan 2x2 sistemde (matris transkriptte verilmez [?]): $x$ için değiştirilmiş matrisin determinantı $4+2=6$, tüm matrisin determinantı 2, dolayısıyla $x=6/2=3$. $y$ için değiştirilmiş determinant 4, $y=4/2=2$ (B12 10:22, 10:36). Başlangıç girdisi $(3,2)$ ile uyuşur (B12 10:31, 10:47).

## Tuzaklar
- Nokta çarpımının dönüşümde korunduğunu varsaymak (B12 3:54).
- Kuralı en hızlı yöntem sanmak (B12 0:51).
- İşaretli alanda vektör sırasını karıştırmak: $\hat\imath$ ilk vektör sayılır (B12 6:22).

## Bağlantılar
Önkoşul: [[determinant]] · [[lineer-denklem-sistemi]] · [[nokta-carpimi]] · [[yonelim]]. Geçtiği bölüm: [[12-cramers-rule]].
