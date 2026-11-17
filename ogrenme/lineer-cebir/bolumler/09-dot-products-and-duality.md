---
tip: bolum
bolum: 9
baslik: "Dot products and duality | Chapter 9, Essence of linear algebra"
kaynak: "https://www.youtube.com/watch?v=LyGKycYT2v0&list=PLZHQObOWTQDPD3MizzM2xVFitgF8hE_ab&index=9"
ham: "ogrenme/kaynaklar/3b1b-essence-of-linear-algebra/Dot products and duality _ Chapter 9, Essence of linear algebra.md"
yayin: 2016-08-24
izlendi: 2026-11-17
---
# B09 · Nokta çarpımı ve dualite (Dot products and duality)

## Tek cümle
Nokta çarpımının "koordinatları çarp, topla" hesabı ile "izdüşüm uzunluğu çarpı uzunluk" geometrisi aynı şeydir, çünkü iki boyuttan sayı doğrusuna giden her doğrusal dönüşümün (1x2 matris) eşi olan tek bir vektör vardır (B09 11:49).

## Ana fikirler
- Hesaplama olarak nokta çarpımı: aynı boyutlu iki vektörün karşılıklı koordinatları çarpılır, çarpımlar toplanır (B09 0:51). Bkz. [[nokta-carpimi]].
- Geometri olarak: $\vec w$, $\vec v$ boyunca izdüşürülür; izdüşümün uzunluğu $\vec v$'nin uzunluğuyla çarpılır; izdüşüm $\vec v$'nin tersine bakıyorsa sonuç negatiftir (B09 1:33, 1:38, 1:46). Bkz. [[nokta-carpimi]].
- İşaret kuralı: genel olarak aynı yöne bakan vektörlerde pozitif, dik vektörlerde sıfır, farklı yöne bakanlarda negatif (B09 1:53, 1:59, 2:05). Anlatıcıya göre nokta çarpımı hakkında hatırlanacak en önemli şey budur: izdüşümleri anlamak ve vektörlerin aynı yöne eğilimli olup olmadığını sınamak için geometrik bir araçtır (B09 12:56, 13:00).
- İzdüşüm tarifi tuhaf biçimde asimetriktir (iki vektöre farklı davranır), buna rağmen sıra fark etmez (B09 2:11, 2:20).
- Tanım simetrik görünmez ama sıra fark etmez. Aynı uzunlukta iki vektörde simetri bunu açıklar; bir vektör 2 ile ölçeklenince simetri bozulur, ama iki yorumda da sonuç tam 2 katına çıkar (B09 2:38, 3:47). Bkz. [[nokta-carpimi]].
- Sayı doğrusuna giden doğrusal dönüşüm: eşit aralıklı noktalar çıktı doğrusunda da eşit aralıklı kalmalıdır; aksi halde dönüşüm doğrusal değildir (B09 4:59). Bkz. [[lineer-donusum]].
- Böyle bir dönüşümün matrisi 1x2'dir: her sütun, bir baz vektörünün düştüğü tek sayıdır (B09 5:23, 5:34). Bkz. [[matris]].
- 1x2 matris ile 2 boyutlu vektör arasında "yan yatırma" eşlemesi vardır: vektörün sayılarını yan yatırınca matris, matrisi dikleştirince vektör çıkar (B09 6:33).
- Birim vektör $\hat u$ ile izdüşüm dönüşümünün matrisi $\hat u$'nun koordinatlarıdır; bu yüzden birim vektörle nokta çarpımı izdüşüm uzunluğudur (B09 10:00, 10:21). Bkz. [[dualite]].
- Birim olmayan vektörde matris, birim durumun katıdır; nokta çarpımı "önce izdüşüm, sonra vektörün uzunluğuyla ölçekleme" olur (B09 10:41, 11:05).
- Dualite: vektörün eşi onun temsil ettiği doğrusal dönüşümdür; sayı doğrusuna giden doğrusal dönüşümün eşi o uzayda belirli bir vektördür (B09 12:31). Derin düzeyde iki vektörü nokta çarpmak, birini dönüşümler dünyasına çevirmektir; vektör, tüm uzayı sayı doğrusuna taşımak yerine ok olarak düşünmeyi kolaylaştıran bir kavramsal kısaltma gibi okunabilir (B09 13:01, 13:30). Bkz. [[dualite]].

## Akış
- **Introduction.** Nokta çarpımı derslerde genelde en başta öğretilir; anlatıcı onu serinin bu kadar ilerisine bıraktı (sona değil, 9. bölüme), çünkü standart giriş yalnız temel vektör bilgisi ister, ama rolü ancak doğrusal dönüşümlerle tam görünür (B09 0:00, 0:29).
- **Dot products.** Hesap tarifi iki sayı listesi için verilir (B09 0:51).
- **Geometric interpretation.** İzdüşüm yorumu ve işaret kuralı; sıranın neden önemsiz olduğu (B09 1:24 ile 3:47).
- **Projection.** Çarp-topla işleminin izdüşümle neden ilgili olduğu sorusu açılır; cevap "dualite" diye anılır (B09 3:56, 4:00).
- **Linear transformations.** Çok boyuttan sayı doğrusuna doğrusal dönüşümler ve 1x2 matrisler; (4,3) örneği (B09 4:22 ile 7:05).
- **Dot product example.** Sayı doğrusunun köşegen kopyası, $\hat u$ ve simetri argümanı (B09 7:14 ile 10:21).
- **Nonunit vectors.** $\hat u$ 3 ile ölçeklenirse ne olur (B09 10:34).
- **Reflection.** Dönüşümün yalnız izdüşümle tanımlanmasına rağmen bir vektöre bağlanması (B09 11:17).
- **Duality.** Terimin tanımı ve nokta çarpımına bakışın özeti (B09 12:09 ile 13:42).

## Formüller ve örnekler
**Hesap örnekleri (B09 1:06, 1:14).** Videoda yalnız ifade yazılır, sonuç verilmez.
- $\begin{bmatrix}1\\2\end{bmatrix}\cdot\begin{bmatrix}3\\4\end{bmatrix} = 1\cdot 3 + 2\cdot 4$ (B09 1:06). Sonuç 11 [kaynak dışı].
- $\begin{bmatrix}6\\2\\8\\3\end{bmatrix}\cdot\begin{bmatrix}1\\8\\5\\3\end{bmatrix} = 6\cdot 1 + 2\cdot 8 + 8\cdot 5 + 3\cdot 3$ (B09 1:14). Sonuç 71 [kaynak dışı].

**Ölçekleme örneği (B09 3:00 ile 3:47).** $2\vec v$ ile $\vec w$ nokta çarpımı $\vec v\cdot\vec w$'nin tam 2 katıdır. Birinci yorum: $\vec w$'nin $\vec v$ üzerindeki izdüşümü değişmez, izdüşülen vektörün uzunluğu 2 katına çıkar. İkinci yorum: $\vec v$'nin $\vec w$ üzerindeki izdüşümü 2 katına çıkar, $\vec w$'nin uzunluğu sabit kalır.

**1x2 dönüşüm örneği (B09 5:46 ile 6:18).** $\hat\imath \mapsto 1$ ve $\hat\jmath \mapsto -2$ olan doğrusal dönüşüm; matrisi $\begin{bmatrix}1 & -2\end{bmatrix}$.
1. $(4,3)$ vektörü $4\hat\imath + 3\hat\jmath$ olarak ayrıştırılır (B09 5:52, 6:01).
2. Doğrusallığın sonucu olarak dönüşümden sonra vektör, $\hat\imath$'nın düştüğü yer 1'in 4 katı artı $\hat\jmath$'nın düştüğü yer $-2$'nin 3 katıdır: $4\cdot 1 + 3\cdot(-2)$ (B09 6:05, 6:09, 6:12).
3. Sonuç $-2$ (B09 6:15).

Bu hesap salt sayısal yapılınca matris-vektör çarpımıdır (B09 6:18); 1x2 matrisi vektöre çarpmak iki vektörün nokta çarpımına benzer (B09 6:25, 6:33).

**İzdüşüm dönüşümü ve $\hat u$ (B09 7:28 ile 10:21).**
1. Sayı doğrusunun bir kopyası uzaya köşegen yerleştirilir; 0 orijindedir; doğrudaki 1 noktasına uzanan 2 boyutlu birim vektör $\hat u$'dur (B09 7:28, 7:36).
2. 2 boyutlu vektörleri bu doğruya izdüşürmek doğrusal bir fonksiyon tanımlar (B09 7:50, 7:59).
3. $\hat\imath$'nın düştüğü sayı: $\hat\imath$ ve $\hat u$ birim vektör olduğundan $\hat\imath$'nın $\hat u$ doğrusuna izdüşümü, $\hat u$'nun x ekseni üzerindeki izdüşümüyle aynı görünür; bu da $\hat u$'nun x koordinatıdır (B09 9:03 ile 9:29).
4. Aynı gerekçeyle $\hat\jmath$'nın düştüğü sayı $\hat u$'nun y koordinatıdır (B09 9:49).
5. Dolayısıyla matris $\hat u$'nun koordinatlarından oluşur; bu matrisle çarpmak $\hat u$ ile nokta çarpımıdır (B09 10:00, 10:08).

**Birim olmayan vektör (B09 10:34 ile 11:05).** $\hat u$ 3 ile ölçeklenir; bütün bileşenleri 3 ile çarpılır; matris $\hat\imath$ ve $\hat\jmath$'yı önceki değerlerin 3 katına götürür.

## Videonun uyardığı yanılgılar
- Örnek yok. Tek dikkat: matris-vektör çarpımı ve nokta çarpımı "iki hesap tesadüfen birbirine benziyor" diye düşünülebilir; video bunun tesadüf olmadığını, dualiteyle bağlandığını söyler (B09 13:08, 13:11).
- Köşegen sayı doğrusu kurulumunda fonksiyonun çıktısı 2 boyutlu vektör değil sayıdır; iki koordinat girer, tek koordinat çıkar. $\hat u$ ise girdi uzayında yaşayan 2 boyutlu vektördür, yalnız sayı doğrusunun gömülmesiyle üst üste biner (B09 8:16, 8:25, 8:29).
- Videonun numaralaması bu bilgi tabanından farklıdır: video kendi içinde doğrusal dönüşüm bölümünü "üçüncü fasıl" diye anar (B09 4:43). Bu tabanda karşılığı [[03-linear-transformations-and-matrices]].

## Açık sorular / sonraki bölüme köprü
- Dualite "kesin tanımlanması zor" bir kavram olarak sunulur; yalnız bu durumdaki hali (vektör ile sayıya giden dönüşüm) verilir (B09 12:16).
- Bir sonraki video dualitenin başka bir örneğini işler: çapraz çarpım (B09 13:42). Bkz. [[10-cross-products]], [[11-cross-products-as-linear-transformations]].
- Teyit: İngilizce altyazı (3b1b/captions deposu), 2026-11-17.

## Kavramlar
[[nokta-carpimi]] · [[dualite]] · [[lineer-donusum]] · [[matris]] · [[matris-vektor-carpimi]] · [[vektor]] · [[baz]]
