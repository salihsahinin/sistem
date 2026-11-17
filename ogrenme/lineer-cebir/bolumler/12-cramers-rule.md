---
tip: bolum
bolum: 12
baslik: "Cramer's rule, explained geometrically | Chapter 12, Essence of linear algebra"
kaynak: "https://www.youtube.com/watch?v=jBsC34PxzoM&list=PLZHQObOWTQDPD3MizzM2xVFitgF8hE_ab&index=12"
ham: "ogrenme/kaynaklar/3b1b-essence-of-linear-algebra/Cramer's rule, explained geometrically _ Chapter 12, Essence of linear algebra.md"
yayin: 2019-03-17
izlendi: 2026-11-17
---
# B12 · Cramer kuralı, geometrik açıklama (Cramer's rule, explained geometrically)

## Tek cümle
Bir koordinat, baz vektörleri ve bilinmeyen vektörün gerdiği paralelkenarın (3 boyutta paralelyüzlünün) işaretli alanı olarak okunabilir; dönüşüm bütün alanları determinant kadar ölçeklediği için her koordinat, çıktı uzayındaki bir determinantın tüm matrisin determinantına bölünmesiyle bulunur (B12 5:47, 8:04, 8:40).

## Ana fikirler
- Kuralın yeri: Cramer kuralı doğrusal denklem sistemi çözmenin en iyi yolu değildir; Gauss eleme her zaman daha hızlıdır. Öğrenme gerekçesi kuramı pekiştirmek ve sonucun güzelliğidir (B12 0:51, 1:03, 1:11, 1:20). Bkz. [[cramer-kurali]].
- Kurulum: bilinen matris, bilinmeyen $(x,y)$ vektörünü bilinen bir çıktıya dönüştürür; çıktı vektörü matrisin sütunlarının $x$ ve $y$ ağırlıklı doğrusal bileşimidir (B12 1:46, 2:19). Bkz. [[lineer-denklem-sistemi]], [[lineer-kombinasyon]].
- Kapsam: determinant sıfır olmayan durum; her girdi bir çıktıya, her çıktı bir girdiye düşer (B12 2:57, 3:07). Determinant sıfırsa ya hiçbir girdi hedefe düşmez ya da çok sayıda girdi düşer (B12 2:46). Bkz. [[determinant]].
- Yanlış ama doğru yönde ilk fikir: koordinatları, dönüşmüş vektörlerin nokta çarpımıyla bulmak. Çoğu dönüşümde nokta çarpımları korunmaz (B12 3:18, 3:51, 3:54). Bkz. [[nokta-carpimi]].
- Nokta çarpımları korunan dönüşümlere "orthonormal transformations" denir; baz vektörlerini dik ve birim uzunlukta bırakır, dönme matrisleridir (B12 4:31, 4:39, 4:45). Bu durumda $x$ ve $y$, çıktı vektörünün matrisin sütunlarıyla nokta çarpımlarıdır (B12 4:57, 5:13).
- Anahtar fikir: bir koordinatı alan olarak okumak. $\hat\imath$ ile $(x,y)$'nin gerdiği paralelkenarın işaretli alanı $y$'dir; $(x,y)$ ile $\hat\jmath$'nın gerdiği paralelkenarın alanı $x$'tir (B12 5:47, 6:35, 6:45). Bkz. [[yonelim]].
- Dönüşümden sonra bu alanlar ölçeklenir; hepsi aynı oranda, determinant kadar (B12 7:55, 8:04).
- Çözüm: sütunlarından biri çıktı vektörüyle değiştirilmiş matrisin determinantı, tüm matrisin determinantıyla bölünür (B12 8:40, 9:11). Bkz. [[cramer-kurali]].
- Genelleme: 3 boyutta bir koordinat, diğer iki baz vektörü ve bilinmeyen vektörün gerdiği paralelyüzlünün işaretli hacmidir (B12 6:50 ile 7:38).

## Akış
- **Introduction to Cramer's rule.** Sayısal hesapların neden öğretici olduğu; kuralın en iyi yöntem olmadığı (B12 0:00 ile 1:28).
- **Geometric view of linear systems.** Sistem, matrisin bilinmeyen girdiyi bilinen çıktıya dönüştürmesi; determinant sıfır olmayan durum (B12 1:28 ile 3:14).
- **Using dot products.** Nokta çarpımlı yanlış yol, orthonormal özel durum (B12 3:18 ile 5:23).
- **Coordinates as areas and volumes.** Koordinatları alan ve hacim olarak okumak (B12 5:26 ile 7:52).
- **The geometry of Cramer's rule.** Alanın determinantla ölçeklenmesi ve $y$ ile $x$ formülleri (B12 7:55 ile 10:13).
- **Sanity check and generalization.** Sayısal doğrulama ve yüksek boyut (B12 10:19 ile 11:38).

## Formüller ve örnekler
**Kurulum (B12 1:46 ile 2:19).** İki bilinmeyenli iki denklem; bilinmeyen vektör $(x,y)$, çıktı $(-4,-2)$. Matrisin girdileri transkriptte yazılmaz, ekranda gösterilir [?]. Çıktı, matrisin sütunlarının $x$ ve $y$ ile ağırlıklı toplamıdır.

**Koordinat = alan (B12 5:47 ile 6:45).**
- $\hat\imath$ ve $(x,y)$ paralelkenarının alanı = taban (1) $\times$ yükseklik ($y$ koordinatı) $= y$ (B12 5:54).
- $(x,y)$ ve $\hat\jmath$ paralelkenarının alanı $= x$ (B12 6:35).
- $y$ negatifse işaretli alan da negatiftir; $\hat\imath$ ilk vektör sayılır (B12 6:22).

**3 boyutlu karşılık (B12 6:54 ile 7:48).** $z$ koordinatı, $\hat\imath$, $\hat\jmath$ ve vektörün gerdiği paralelyüzlünün işaretli hacmidir; taban $\hat\imath$ ve $\hat\jmath$ karesi (alan 1) olduğundan hacim yüksekliğe, yani üçüncü koordinata eşittir. Vektörlerin sırası önemlidir; sağ el kuralı kullanılır.

**$y$ formülü (B12 8:13 ile 9:11).**
1. $\hat\imath$'nın düştüğü yer matrisin birinci sütunudur; $(x,y)$'nin düştüğü yer verilen çıktı vektörüdür.
2. Bu iki vektörün gerdiği paralelkenar, $y$ alanlı paralelkenarın dönüşmüş halidir; alanı $\det \cdot y$ olur (B12 8:33).
3. Dolayısıyla $y = \dfrac{\text{çıktı uzayındaki yeni alan}}{\det(\text{matris})}$ (B12 8:40).
4. Yeni alan: ilk sütunu matrisinkiyle aynı, ikinci sütunu çıktı vektörü olan matrisin determinantıdır (B12 8:59, 9:11).

**$x$ formülü (B12 9:25 ile 10:06).** $x$ alanlı paralelkenar $(x,y)$ ve $\hat\jmath$ ile gerilir; dönüşmüş hali çıktı vektörü ile matrisin ikinci sütunuyla gerilir; alanı determinant kadar çarpılır. $x = \dfrac{\text{yeni alan}}{\det}$; yeni alan, ilk sütunu çıktı vektörü, ikinci sütunu matrisin ikinci sütunu olan matrisin determinantıdır.

**Doğrulama (B12 10:19 ile 10:47).**
- Üstteki değiştirilmiş matrisin determinantı: $4 + 2 = 6$ (B12 10:22).
- Alttaki (tüm matrisin) determinantı: 2 (B12 10:22).
- $x = 6/2 = 3$; başlangıç girdisinin $x$ koordinatı da 3'tür (B12 10:22, 10:31).
- $y = 4/2 = 2$; başlangıç girdisinin $y$ koordinatı da 2'dir (B12 10:36, 10:47).

Videoda bu sayılar ekrandaki matris ve çıktı vektörüyle gösterilir; matrisin girdileri transkriptte yer almaz, bu yüzden determinantların satır satır açılımı yazılamaz [?].

## Videonun uyardığı yanılgılar
- "Dönüşümden sonra da nokta çarpımları aynı kalır" yanlıştır: aynı yöne bakan iki vektör dönüşümden sonra negatif nokta çarpımına geçebilir; dik baz vektörleri dik kalmayabilir; çoğu vektör uzadığı için nokta çarpımları çoğunlukla büyür (B12 3:54, 4:00, 4:12, 4:24).
- Cramer kuralı pratikte en hızlı yöntem değildir (B12 0:51).

## Açık sorular / sonraki bölüme köprü
- Video 3 boyutlu genellemeyi izleyiciye egzersiz olarak bırakır: $z$ koordinatının hacim olarak okunması, dönüşümden sonra hacme ne olduğu ve hacmi hesaplamanın yolları (B12 10:47 ile 11:38).
- Determinant sıfır olan durum bu videoda ele alınmaz (B12 2:57).
- Bu bölüm [[06-the-determinant]], [[07-inverse-matrices-column-space-null-space]] ve [[09-dot-products-and-duality]] bilgisini varsayar (B12 0:39).

## Kavramlar
[[cramer-kurali]] · [[determinant]] · [[lineer-denklem-sistemi]] · [[nokta-carpimi]] · [[yonelim]] · [[lineer-kombinasyon]] · [[ters-matris]]
