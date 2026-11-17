---
tip: bolum
bolum: 11
baslik: "Cross products in the light of linear transformations | Chapter 11, Essence of linear algebra"
kaynak: "https://www.youtube.com/watch?v=BaM7OCEm3G0&list=PLZHQObOWTQDPD3MizzM2xVFitgF8hE_ab&index=11"
ham: "ogrenme/kaynaklar/3b1b-essence-of-linear-algebra/Cross products in the light of linear transformations _ Chapter 11, Essence of linear algebra.md"
yayin: 2016-09-01
izlendi: 2026-11-17
---
# B11 · Doğrusal dönüşümler ışığında çapraz çarpım (Cross products in the light of linear transformations)

## Tek cümle
$\vec v \times \vec w$, "ilk sütuna $(x,y,z)$, diğer iki sütuna $\vec v$ ve $\vec w$ yazılan 3x3 matrisin determinantını veren" doğrusal dönüşümün dual vektörüdür; hem hesap hem geometri aynı dönüşümün dual vektörünü verdiği için aynı vektördür (B11 3:23, 12:39).

## Ana fikirler
- Öğrencilere genelde şu geometrik özellikler "inan" diye verilir: uzunluk paralelkenar alanıdır; yön $\vec v$ ve $\vec w$'ye diktir ve sağ el kuralına uyar (B11 1:13, 1:20, 1:25). Bkz. [[capraz-carpim]].
- Dualite hatırlatması: sayı doğrusuna giden her doğrusal dönüşümün o uzayda tek bir vektörü vardır; dönüşümü uygulamak o vektörle nokta çarpımıdır (B11 2:04). Bkz. [[dualite]].
- Sayısal neden: bu dönüşümler tek satırlı matrisle tanımlanır; matrisi vektörle çarpmak, matrisi yan yatırarak elde edilen vektörle nokta çarpımıyla hesapsal olarak aynıdır (B11 2:22, 2:35). Bkz. [[nokta-carpimi]].
- 2D'de çapraz çarpım sıradan determinanttır: iki vektörün koordinatları iki sütun; sonuç işaretli paralelkenar alanıdır (B11 3:50, 4:09). Bkz. [[determinant]].
- Üç 3D vektörün koordinatlarını sütun yapan 3x3 determinant paralelyüzlünün işaretli hacmidir, ama çapraz çarpım bu değildir; çapraz çarpım iki vektör alır, vektör verir (B11 4:19, 4:38, 4:53).
- Yakınlaştıran adım: ilk vektörü değişken $(x,y,z)$ yapıp $\vec v$ ve $\vec w$'yi sabit tutmak, 3 boyuttan sayı doğrusuna bir fonksiyon verir; bu fonksiyon işaretli hacmi döndürür ve doğrusaldır (B11 5:10, 5:22, 6:15). Bkz. [[lineer-donusum]].
- Doğrusal olduğu için 1x3 matrisle ifade edilir; dualiteyle bu matris yan yatırılıp bir vektör $\vec p$ olarak okunur: $\vec p \cdot (x,y,z)$ = determinant (B11 6:35, 6:41, 7:07). Bkz. [[matris]].
- Hesapsal yol: determinantı $x$, $y$, $z$ katsayıları cinsinden toplamak, ilk sütuna $\hat\imath, \hat\jmath, \hat k$ koymakla aynı katsayıları verir; $\hat\imath, \hat\jmath, \hat k$ yazmak, o katsayıları bir vektörün koordinatları olarak okumanın işaretidir (B11 7:35, 8:25, 8:40).
- Geometrik yol: hacim = paralelkenar alanı çarpı $(x,y,z)$'nin paralelkenara dik bileşeni; yani vektörü $\vec v$ ve $\vec w$'ye dik bir doğruya izdüşürmek ve uzunluğu alanla çarpmak; bu, uzunluğu alana eşit ve $\vec v$, $\vec w$'ye dik bir vektörle nokta çarpımıdır (B11 10:20, 10:34, 10:51).
- Yön seçimi: nokta çarpımın negatif olduğu durumlar sağ el kuralı yönelimin negatif olduğu durumlarla örtüşecek şekilde seçilir (B11 11:03).
- İki yol aynı dönüşümün dual vektörünü verdiğinden aynı vektördür (B11 12:39).

## Akış
- **Introduction.** Hilelli hesabın hatırlatması ve sonuç vektörün geometrik özellikleri (B11 0:00 ile 1:43).
- **Duality.** Önceki videodaki dualite hatırlatılır; bu videonun B05 (determinant) ve dualite bölümlerini bildiğini varsayar (B11 1:51, 2:04). Bkz. [[09-dot-products-and-duality]].
- **Crossproduct.** Tanımlanacak dönüşümün amacı: dual vektörü çapraz çarpım olacak (B11 3:06 ile 3:44).
- **Crossproduct 2D.** 2D çapraz çarpım determinanttır (B11 3:44 ile 4:19).
- **Crossproduct 3D.** Ayarlanmış 3D fonksiyon: değişken $(x,y,z)$ (B11 4:19 ile 6:26).
- **Matrix multiplication.** 1x3 matris ve dual vektör $\vec p$ (B11 6:35 ile 7:29).
- **Computing the determinant.** Katsayı toplama ile $\hat\imath, \hat\jmath, \hat k$ hilesinin ilişkisi (B11 7:29 ile 9:15).
- **Geometric interpretation.** Aynı soru geometrik cevaplanır (B11 9:21 ile 11:43).
- **Summary ve Dual vectors.** İki yolun özeti (B11 11:19, 11:52).

## Formüller ve örnekler
Videoda sayısal örnek yoktur. Kurulan tanım:

$$p \cdot \begin{bmatrix}x\\y\\z\end{bmatrix} = \det\begin{bmatrix} x & v_1 & w_1\\ y & v_2 & w_2\\ z & v_3 & w_3\end{bmatrix}$$

(B11 7:07). Sol taraf $\vec p$ ile nokta çarpımı, sağ taraf ilk sütunu $(x,y,z)$ ve diğer iki sütunu $\vec v$, $\vec w$ olan determinant; çözülecek bilinmeyen $\vec p$'dir. Sağ taraf $x$, $y$, $z$ cinsinden "bir sabit çarpı $x$ artı bir sabit çarpı $y$ artı bir sabit çarpı $z$" biçiminde düzenlenebilir; sabitler $\vec v$ ve $\vec w$ bileşenlerinin belirli birleşimleridir ve $\vec p$'nin koordinatlarıdır (B11 7:35 ile 8:03). Sabitlerin açık ifadeleri transkriptte verilmez.

Geometrik muhakeme (B11 10:20 ile 11:03):
1. Hacim $= $ ($\vec v$ ve $\vec w$'nin paralelkenar alanı) $\times$ ($(x,y,z)$'nin paralelkenara dik bileşeni).
2. Bu, $(x,y,z)$'yi $\vec v$ ve $\vec w$'ye dik doğruya izdüşürüp uzunluğu alanla çarpmaktır.
3. Bu da $(x,y,z)$ ile uzunluğu alan olan, $\vec v$ ve $\vec w$'ye dik bir vektörün nokta çarpımıdır (B11 10:51).

## Videonun uyardığı yanılgılar
- Kaynak açıklamasındaki düzeltme: videonun 1:44 noktasında matrisin üçüncü satırı "$v_1 w_2 - w_1 v_2$" olmalıdır (ham klip açıklaması, transkript dışı). Transkriptte bu satırın cebiri sözlü olarak yer almaz.
- Kaynak açıklaması ayrıca, bütün hesapların koordinatları sütunlara yazdığını, birçok kitabın satıra yazdığını ve transpoze sonucu değiştirmediğini söyler (ham klip açıklaması).
- Ham klip açıklamasında "nokta çarpımının geleneksel hesabı" ifadesi geçer; içerik çapraz çarpımla ilgilidir [?] (olasılıkla açıklama metnindeki bir yazım yanlışıdır).
- "Üç vektörün 3x3 determinantı çapraz çarpımdır" yanlıştır; o bir hacimdir (B11 4:38, 4:53).
- Videonun numaralaması bu tabandan farklıdır: video determinantı "beşinci fasıl", dualiteyi "yedinci fasıl" diye anar (B11 1:51). Bu tabanda dualite [[09-dot-products-and-duality]]'dadır.

## Açık sorular / sonraki bölüme köprü
- Video dönüşümün doğrusallığının ayrıntısını izleyiciye bırakır (B11 6:20).
- $\vec p$'nin açık koordinat ifadesi videoda yazılmaz [?].
- Sonraki video: baz değişimi (B11 12:47). Bkz. [[13-change-of-basis]].

## Kavramlar
[[capraz-carpim]] · [[dualite]] · [[nokta-carpimi]] · [[determinant]] · [[lineer-donusum]] · [[matris]] · [[yonelim]]
