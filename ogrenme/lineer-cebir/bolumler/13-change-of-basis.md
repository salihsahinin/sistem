---
tip: bolum
bolum: 13
baslik: "Change of basis | Chapter 13, Essence of linear algebra"
kaynak: "https://www.youtube.com/watch?v=P2LTAUO1TdA&list=PLZHQObOWTQDPD3MizzM2xVFitgF8hE_ab&index=13"
ham: "ogrenme/kaynaklar/3b1b-essence-of-linear-algebra/Change of basis _ Chapter 13, Essence of linear algebra.md"
yayin: 2016-09-11
izlendi: 2026-11-17
---
# B13 · Baz değişimi (Change of basis)

## Tek cümle
Farklı baz vektörleri kullanan iki kişi aynı vektörü farklı sayılarla tarif eder; bir kişinin baz vektörlerini sütun yapan matris onun dilinden bizim diline çevirir, tersi ters yönde çevirir, $A^{-1} M A$ ise bir dönüşümü başka birinin gözünden gösterir (B13 5:18, 8:35, 11:58).

## Ana fikirler
- Standart koordinat sistemi: $(3,2)$ demek $3\hat\imath + 2\hat\jmath$; sayılar ölçekleyicidir, $\hat\imath$ ve $\hat\jmath$ sistemin örtük varsayımlarını taşır (B13 0:27, 0:55, 1:02). Bkz. [[baz]].
- Vektörleri sayı kümelerine çeviren her yönteme koordinat sistemi, $\hat\imath$ ve $\hat\jmath$'ya standart sistemin baz vektörleri denir (B13 1:17). Bkz. [[vektor]].
- Başka bir baz: Jennifer'ın $b_1$ ve $b_2$ baz vektörleri vardır; aynı vektörü $(5/3, 1/3)$ ile tarif eder (B13 1:35, 2:01). Bkz. [[baz]].
- Jennifer'ın baz vektörleri bizim dilimizde $b_1=(2,1)$, $b_2=(-1,1)$; kendi sisteminde ise $(1,0)$ ve $(0,1)$'dir (B13 2:44, 2:59).
- Izgara bir inşadır; uzayın kendine ait bir ızgarası yoktur. Orijin ortaktır, çünkü $(0,0)$ her vektörü 0 ile ölçekleyince çıkar (B13 3:26, 3:38, 3:53, 3:59).
- Jennifer'ın dilinden bizim diline çeviri: baz vektörlerini sütun yapan matrisle çarpmak (B13 5:18). Bkz. [[matris-vektor-carpimi]].
- Doğrusal dönüşüm açısından: bu matris $\hat\imath$ ve $\hat\jmath$'yı Jennifer'ın baz vektörlerine taşır; sayısal olarak onun dilinden bizim diline çevirir (B13 5:39, 6:44). Bkz. [[lineer-donusum]].
- Sezgi: matris, "Jennifer'ı yanlış anladığımız vektörü" (aynı sayılarla bizim sistemimizdeki vektörü), onun kastettiği gerçek vektöre dönüştürür (B13 7:00). 
- Ters yön: bizim dilimizden Jennifer'ın diline çeviri için ters matris kullanılır (B13 7:32, 8:46). Bkz. [[ters-matris]].
- Bir dönüşümün başka baza göre matrisi: sırayla baz değişimi, dönüşüm, ters baz değişimi; $A^{-1} M A$ (B13 10:23 ile 11:19). Bkz. [[baz-degisimi]].
- Yorum: $A^{-1} M A$ "matematiksel empati"dir; ortadaki matris dönüşümü bizim gördüğümüz gibi, dıştaki ikisi bakış açısı kaymasıdır, çarpımın tamamı dönüşümü başkasının gördüğü gibi verir (B13 11:58, 12:07, 12:16).

## Akış
- **Introduction to basis.** Koordinatlar ölçekleyici olarak; standart baz (B13 0:00 ile 1:30).
- **Alternate basis vectors.** Jennifer'ın bazı; aynı vektör için farklı sayılar (B13 1:30 ile 3:38).
- **Translating vectors.** Izgara bir inşa; orijin ortak; çeviri sorusu ve $(-1,2)$ örneği (B13 3:38 ile 5:08).
- **Change of basis matrix.** Çeviri matris-vektör çarpımıdır; geometrik ve sayısal bakış (B13 5:18 ile 7:14).
- **Inverse transformation.** $(3,2)$'nin Jennifer'ın sistemindeki karşılığı (B13 7:18 ile 8:50).
- **Transforming matrices.** 90 derece dönmenin Jennifer'ın dilinde matrisi (B13 8:55 ile 12:07).
- **Conclusion and empathy.** $A^{-1} M A$'nın yorumu; öz vektör videosuna köprü (B13 11:58 ile 12:22).

## Formüller ve örnekler
**Kurulum (B13 2:44 ile 3:06).** Bizim dilimizde $b_1 = (2,1)$, $b_2 = (-1,1)$. Baz değişimi matrisi (sütunlar Jennifer'ın baz vektörleri, bizim koordinatlarımızla):
$$A = \begin{bmatrix} 2 & -1 \\ 1 & 1 \end{bmatrix}.$$

**Jennifer'ın $(-1,2)$'si bizim dilimizde (B13 4:18 ile 5:03).**
1. Jennifer'ın koordinatları $(-1,2)$ demek $-1\cdot b_1 + 2\cdot b_2$ (B13 4:29).
2. Bizim sistemimizde $-1\cdot(2,1) + 2\cdot(-1,1)$ (B13 4:39, 4:49).
3. Sonuç $(-4,1)$ (B13 4:57). Adım adım: $x$ için $-2-2=-4$; $y$ için $-1+2=1$.

**Ters matris ve $(3,2)$ (B13 7:18 ile 8:27).**
1. Bizim $(3,2)$'miz Jennifer'ın sisteminde $(5/3, 1/3)$ (B13 7:18).
2. $A^{-1}$'in sütunları $(1/3, -1/3)$ ve $(1/3, 2/3)$ (B13 7:58).
3. Çarpım: $A^{-1}\begin{bmatrix}3\\2\end{bmatrix} = 3\begin{bmatrix}1/3\\-1/3\end{bmatrix} + 2\begin{bmatrix}1/3\\2/3\end{bmatrix} = (1+2/3,\; -1+4/3) = (5/3, 1/3)$ (B13 8:11). Ara adımlar videoda yazılmaz; hesap sonuçla uyuşur [kaynak dışı].
4. Doğrulama yönü: $(5/3,1/3)$ demek $\tfrac53 b_1 + \tfrac13 b_2$ (B13 2:06).

**90 derece dönme (B13 9:12 ile 11:58).**
1. Bizim matrisimiz: $\hat\imath \mapsto (0,1)$, $\hat\jmath \mapsto (-1,0)$ (B13 9:25). Yani $M = \begin{bmatrix}0 & -1\\ 1 & 0\end{bmatrix}$.
2. Kolon kolon çevirmek yeterli değildir (B13 10:06, 10:07).
3. Yöntem: Jennifer'ın vektörünü önce $A$ ile bizim diline çevir; sonra $M$ ile (soldan) dönüştür; sonra $A^{-1}$ ile (soldan) tekrar onun diline çevir (B13 10:27, 10:43, 10:53).
4. Üçlü çarpım $A^{-1} M A$'nın sütunları $(1/3, 5/3)$ ve $(-2/3, -1/3)$ (B13 11:26).
5. Jennifer bu matrisi kendi koordinatlarındaki bir vektörle çarparsa, 90 derece dönmüş halini kendi koordinatlarında alır (B13 11:44).

## Videonun uyardığı yanılgılar
- Dönme matrisinin sütunlarını Jennifer'ın diline çevirmek yetmez: o sütunlar bizim baz vektörlerimizin gittiği yerleri bizim dilimizde söyler; Jennifer'ın matrisi onun baz vektörlerinin gittiği yerleri onun dilinde söylemelidir (B13 9:59 ile 10:20).
- Baz değişimi matrisi geometrik olarak "ızgaramızı Jennifer'ın ızgarasına" dönüştürür ama sayısal olarak onun dilinden bizim diline çevirir; bu ters görünür (B13 6:44, 6:47).
- Çarpım sırası: matrisler soldan uygulanır (B13 10:43, 10:53).

## Açık sorular / sonraki bölüme köprü
- Neden alternatif koordinat sistemleriyle ilgileniriz sorusu bu videoda cevaplanmaz; sonraki video (özvektör ve özdeğer) önemli bir örnek verir (B13 12:07, 12:22). Özvektör bu tabanın kavram listesinde yoktur.
- Bu bölüm [[03-linear-transformations-and-matrices]] ve [[04-matrix-multiplication-as-composition]] bilgisini varsayar (B13 8:55, 9:06).

## Kavramlar
[[baz-degisimi]] · [[baz]] · [[vektor]] · [[matris]] · [[matris-vektor-carpimi]] · [[matris-carpimi]] · [[lineer-donusum]] · [[ters-matris]]
