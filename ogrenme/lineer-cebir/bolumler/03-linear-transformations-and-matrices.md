---
tip: bolum
bolum: 3
baslik: "Linear transformations and matrices | Chapter 3, Essence of linear algebra"
kaynak: "https://www.youtube.com/watch?v=kYB8IZa5AuE&list=PLZHQObOWTQDPD3MizzM2xVFitgF8hE_ab&index=3"
ham: "ogrenme/kaynaklar/3b1b-essence-of-linear-algebra/Linear transformations and matrices _ Chapter 3, Essence of linear algebra.md"
yayin: 2016-08-08
izlendi: 2026-11-17
---
# B03 · Lineer Dönüşümler ve Matrisler (Linear Transformations and Matrices)

## Tek cümle
Lineer dönüşüm, ızgara çizgilerini paralel ve eşit aralıklı, orijini sabit tutan bir uzay hareketidir; baz vektörlerinin nereye indiğini veren dört sayı onu tamamen belirler ve matris bu sayıları sütun olarak paketler (B03 2:39, B03 6:04, B03 6:18).

## Ana fikirler
- Dönüşüm (transformation) fonksiyonun süslü adıdır; lineer cebirde girdi ve çıktısı vektör olan dönüşümler incelenir (B03 0:47, B03 0:53). Bkz. [[lineer-donusum]].
- Dönüşümü hareket olarak görselleştirmek: her girdi vektörü çıktı vektörüne gider; vektörler nokta olarak düşünülünce uzaydaki her nokta başka bir noktaya hareket eder (B03 1:11, B03 1:48). Bkz. [[lineer-donusum]].
- Görsel olarak lineer dönüşümün iki özelliği: bütün doğrular doğru kalır, orijin yerinde kalır (B03 2:39, B03 2:43). Bkz. [[lineer-donusum]].
- Pratik düşünüş: ızgara çizgileri paralel ve eşit aralıklı kalır (B03 3:16). Bkz. [[lineer-donusum]].
- Dönüşümü belirlemek için yalnız i-hat ve j-hat'in indiği yer yeter; gerisi bundan çıkar (B03 3:48). Bkz. [[lineer-donusum]], [[baz]].
- Vektör, i-hat ve j-hat'in belli bir lineer kombinasyonuydu; dönüşümden sonra inen yerlerin aynı lineer kombinasyonu olur (B03 4:25). Bkz. [[lineer-kombinasyon]].
- 2B lineer dönüşüm yalnız dört sayıyla tam tanımlanır (B03 6:04). Bkz. [[matris]].
- Matris sütunları, i-hat ve j-hat'in indiği yerlerdir; matris-vektör çarpımı sütunların vektörün koordinatlarıyla ölçeklenip toplanmasıdır (B03 6:18, B03 6:30). Bkz. [[matris-vektor-carpimi]].
- Her matris uzayın belli bir dönüşümü olarak yorumlanabilir; sonraki konuların çoğu bu bakışla kolaylaşır (B03 10:15, B03 10:27). Bkz. [[matris]].

## Akış
**Visualizing transformations.** Video, lineer dönüşüm ve matrislerle ilişkisini işler; amaç ezbere dayanmayan bir matris-vektör çarpımı bakışı kazandırmaktır (B03 0:22, B03 0:35). Dönüşüm girdi alıp her biri için çıktı veren şeydir; "dönüşüm" sözcüğü hareketle görselleştirmeyi çağrıştırır (B03 0:47, B03 1:07). Sonsuz ızgaradaki noktalar hareket eder, arkada ızgaranın bir kopyası referans olarak tutulabilir (B03 1:57, B03 2:06). Keyfi dönüşümler karmaşıktır; lineer cebir yalnız lineer dönüşümlerle uğraşır (B03 2:25, B03 2:30).

**Linearity properties.** Doğrular eğrilirse dönüşüm lineer değildir; doğrular düz kalsa da orijin kayıyorsa lineer değildir; yalnız yatay ve dikey ızgara çizgilerine bakmak yanıltabilir, çapraz çizgi eğriliyorsa lineer değildir (B03 2:50, B03 2:56, B03 3:02, B03 3:09). Dönüşümlerden bazıları sözle anlatması kolaydır (orijin etrafında döndürme), bazıları zordur (B03 3:23, B03 3:28).

**Basis vectors and matrices.** Bir vektörün koordinatları verilince nereye indiğini veren formül aranır; cevap: yalnız i-hat ve j-hat'in indiği yeri kaydet (B03 3:35, B03 3:48). $\vec{v}=(-1,2)$ örneğiyle yürütülür (B03 3:57). Genel $(x, y)$ için formül çıkarılır (B03 5:38). Dört sayı 2x2 bir ızgaraya, yani matrise paketlenir (B03 6:04, B03 6:18).

**Matrix multiplication.** 2x2 matris ve vektör verilince, vektörün koordinatlarını matrisin ilgili sütunlarıyla çarpıp toplamak dönüşümün sonucunu verir (B03 6:30). Genel matris $a, b, c, d$ ile gösterilir (B03 6:54). Matris-vektör çarpımı matrisi vektörün soluna yazmak olarak tanımlanabilir; ama sütunları dönüşmüş baz vektörleri olarak görmek daha sezgiseldir (B03 7:33, B03 7:48).

**Example transformations.** 90 derece saat yönünün tersine dönüş, kayma (shear) ve matristen dönüşümü çıkarma örnekleri işlenir (B03 8:04, B03 8:31, B03 8:55). i-hat ile j-hat'in indiği vektörler lineer bağımlıysa dönüşüm bütün 2B uzayı onların bulunduğu çizgiye ezer (B03 9:21).

**Conclusion and summary.** Dönüşümler yalnız bir avuç sayıyla anlatılır; matrisler bu dili sağlar (B03 9:54, B03 10:02). Sonraki bölümlerde matris çarpımı, determinant, baz değişimi, özdeğerler bu bakışla kolaylaşır (B03 10:27).

## Formüller ve örnekler
**(-1, 2) vektörünün inişi** (B03 3:57, B03 4:45, B03 4:55, B03 5:07):
- $\vec{v} = -1\,\hat{i} + 2\,\hat{j}$ (B03 3:57).
- Dönüşümde i-hat $(1, -2)$ noktasına iner, j-hat x ekseni üzerinde $(3, 0)$ noktasına iner (B03 4:45).
- $\vec{v}$ iner: $-1 \cdot (1, -2) + 2 \cdot (3, 0)$ (B03 4:55).
- Adım adım: $-1 \cdot (1,-2) = (-1, 2)$ ve $2 \cdot (3, 0) = (6, 0)$; toplam $(-1+6,\; 2+0) = (5, 2)$ (B03 5:07). Ara çarpımlar videoda söylenmez, toplam (5, 2) söylenir [kaynak dışı: ara adımlar].

**Genel (x, y) formülü** (B03 5:38, B03 5:51):
$$x \begin{bmatrix} 1 \\ -2 \end{bmatrix} + y \begin{bmatrix} 3 \\ 0 \end{bmatrix} = \begin{bmatrix} 1x + 3y \\ -2x + 0y \end{bmatrix}$$

**Matris biçimi** (B03 6:18): bu dönüşümün matrisi, sütunları $(1,-2)$ ve $(3,0)$ olan
$$\begin{bmatrix} 1 & 3 \\ -2 & 0 \end{bmatrix}$$
Satır yazımı videodaki sütun tanımından türetilmiştir [kaynak dışı: yazım].

**Genel matris-vektör çarpımı** (B03 6:54, B03 7:06, B03 7:22, B03 7:28):
$$\begin{bmatrix} a & b \\ c & d \end{bmatrix} \begin{bmatrix} x \\ y \end{bmatrix} = x \begin{bmatrix} a \\ c \end{bmatrix} + y \begin{bmatrix} b \\ d \end{bmatrix} = \begin{bmatrix} ax + by \\ cx + dy \end{bmatrix}$$
İlk sütun $(a, c)$ birinci baz vektörünün, ikinci sütun $(b, d)$ ikinci baz vektörünün indiği yerdir (B03 7:06).

**90 derece saat yönünün tersine dönüş** (B03 8:04, B03 8:13, B03 8:17): i-hat $(0, 1)$'e, j-hat $(-1, 0)$'a iner; matris sütunları $(0,1)$ ve $(-1,0)$:
$$\begin{bmatrix} 0 & -1 \\ 1 & 0 \end{bmatrix}$$

**Kayma (shear)** (B03 8:31, B03 8:35, B03 8:39): i-hat sabit, ilk sütun $(1, 0)$; j-hat $(1, 1)$'e gider, ikinci sütun $(1,1)$:
$$\begin{bmatrix} 1 & 1 \\ 0 & 1 \end{bmatrix}$$

**Matristen dönüşümü çıkarma** (B03 8:55, B03 9:04, B03 9:08): sütunları $(1,2)$ ve $(3,1)$ olan matris için önce i-hat $(1,2)$'ye, sonra j-hat $(3,1)$'e gönderilir; uzayın geri kalanı ızgara çizgileri paralel ve eşit aralıklı kalacak biçimde taşınır (B03 9:15). Videoda bu matrisin bağımsız olup olmadığı söylenmez; bağımlılık yalnız genel kural olarak verilir (B03 9:21).

## Videonun uyardığı yanılgılar
- Doğruları düz tutmak tek başına yetmez; orijin de sabit kalmalı (B03 2:56).
- Orijini sabit tutmak da tek başına yetmez; yalnız yatay ve dikey çizgilere bakıp "doğrular düz" demek yanıltır, çapraz çizgi de düz kalmalı (B03 3:02, B03 3:09).
- Matris-vektör çarpımını formül olarak ezberlemek, sezgiyi gösteren kısmı atlar (B03 7:41).
- Her zaman hatırla: ilk sütun birinci baz vektörünün indiği yer, ikinci sütun ikincinin (B03 7:06).

## Açık sorular / sonraki bölüme köprü
- Sonraki bölümde iki matrisin çarpılması anlatılacak (B03 10:41). Bkz. [[04-matrix-multiplication-as-composition]].
- Determinant, baz değişimi ve özdeğerler "ilerideki konular" olarak anılır; özdeğer bu bilgi tabanının ad listesinde yoktur [?] (B03 10:27). Bkz. [[06-the-determinant]], [[13-change-of-basis]].
- Bağımlı sütunlu matrisler uzayı çizgiye ezer (B03 9:21); bu fikir sonra ele alınır [?]. Bkz. [[rank]].

## Kavramlar
[[lineer-donusum]] · [[matris]] · [[matris-vektor-carpimi]] · [[baz]] · [[lineer-kombinasyon]]
