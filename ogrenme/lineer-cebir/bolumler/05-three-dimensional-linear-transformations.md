---
tip: bolum
bolum: 5
baslik: "Three-dimensional linear transformations | Chapter 5, Essence of linear algebra"
kaynak: "https://www.youtube.com/watch?v=rHLEWRxRGiM&list=PLZHQObOWTQDPD3MizzM2xVFitgF8hE_ab&index=5"
ham: "ogrenme/kaynaklar/3b1b-essence-of-linear-algebra/Three-dimensional linear transformations _ Chapter 5, Essence of linear algebra.md"
yayin: 2016-08-10
izlendi: 2026-11-17
---
# B05 · Üç boyutlu lineer dönüşümler (Three-dimensional linear transformations)

## Tek cümle
İki boyutta öğrenilen lineer dönüşüm ve matris fikirleri, baz vektörü sayısı üçe çıkarak ve matris 3x3 olarak üç boyuta aynen taşınır (B05 0:36).

## Ana fikirler
- Seri ağırlıklı olarak iki boyutta ilerler, çünkü ekranda görmek kolaydır; ana fikirler yüksek boyuta sorunsuz taşınır (B05 0:28, B05 0:36). Bkz. [[lineer-donusum]].
- Üç boyutlu bir lineer dönüşüm, ızgara çizgilerini paralel ve eşit aralıklı tutan, orijini sabitleyen bir uzay büzme-eğme işlemidir (B05 1:00). Bkz. [[lineer-donusum]].
- Dönüşüm tamamen baz vektörlerinin nereye gittiğiyle belirlenir; artık üç standart baz vektörü vardır: $\hat{i}$, $\hat{j}$ ve yeni $\hat{k}$ (B05 1:27, B05 1:38). Bkz. [[baz]], [[vektor]].
- Üç baz vektörünün iniş koordinatları 3x3 matrisin sütunları olur; dönüşüm yalnızca dokuz sayıyla tarif edilir (B05 2:05, B05 2:11). Bkz. [[matris]].
- $(x, y, z)$ vektörünün inişi: koordinatlar sütunları ölçekler, üç sonuç toplanır; bu ölçekle-ve-topla işlemi dönüşümden önce de sonra da geçerlidir (B05 2:56, B05 3:06, B05 3:16). Bkz. [[matris-vektor-carpimi]], [[lineer-kombinasyon]].
- İki 3x3 matrisin çarpımında önce sağdaki, sonra soldaki matrisin dönüşümü uygulanır (B05 3:32). Bkz. [[matris-carpimi]].
- Üç boyutlu matris çarpımı bilgisayar grafiği ve robotikte önemlidir; 3B dönüşler tek tek tarif edilmesi zor olduğundan daha kolay dönüşlerin bileşkesine ayrılır (B05 3:44).

## Akış
- **Introduction to 3D:** Bölüm iki ders arasında "dipnot" olarak sunulur; önceki iki videoda yalnız 2B vektörleri 2B vektörlere götüren dönüşümler gösterilmişti (B05 0:00, B05 0:19).
- **3D transformations:** Girdi ve çıktısı 3B vektör olan dönüşüm uzaydaki noktaların büzülmesi olarak görselleştirilir; her nokta ucu orada olan bir vektörün temsilcisidir; takip edilmesi kolay olan şey yalnız baz vektörleridir (B05 0:52, B05 1:13, B05 1:47).
- **Matrix representations:** Baz vektörlerinin iniş koordinatları sütun olarak yazılır; örnek olarak y ekseni etrafında 90 derece dönüş verilir (B05 2:05, B05 2:17).
- **Composition and applications:** Matris çarpımı sırası ve uygulama alanları; sayısal çarpımın 2B durumdakine benzer olduğu belirtilir ve önceki videoyu sınamak için çarpımı kendin akıl yürütmen önerilir (B05 3:29, B05 4:04, B05 4:10).

## Formüller ve örnekler
**Örnek: y ekseni etrafında 90 derece dönüş** (B05 2:17).
1. $\hat{i}$ koordinatları $(0, 0, -1)$ olan noktaya, yani z ekseni üzerine gider (B05 2:24).
2. $\hat{j}$ yerinde kalır: $(0, 1, 0)$ (B05 2:30).
3. $\hat{k}$ x eksenine, $(1, 0, 0)$ noktasına gider (B05 2:34).
4. Bu üç koordinat kümesi sütun olarak yazılır (B05 2:40):

$$\begin{bmatrix} 0 & 0 & 1 \\ 0 & 1 & 0 \\ -1 & 0 & 0 \end{bmatrix}$$

(Sütunların matris olarak dizilişi, "koordinatlar sütun olur" kuralının uygulamasıdır; videoda matris bu biçimde yazılı olarak okunmaz, sözle verilir.)

**Vektörün inişi:** $(x, y, z)$ için, koordinatlar karşılık gelen sütunlarla çarpılır ve üç sonuç toplanır (B05 3:16).

**Bileşke:** $M_{sol} M_{sag}$ çarpımı, önce sağ matrisin, sonra sol matrisin dönüşümüdür (B05 3:32). Videoda sayısal bir 3x3 çarpım gösterilmez [?].

## Videonun uyardığı yanılgılar
yok

## Açık sorular / sonraki bölüme köprü
- Video, 3x3 çarpımın sayısal biçiminin ne olması gerektiğini izleyiciye bırakır (B05 4:10).
- Sonraki bölüm determinanta girer (B05 4:32): [[06-the-determinant]].

## Kavramlar
[[vektor]] · [[baz]] · [[lineer-donusum]] · [[matris]] · [[matris-vektor-carpimi]] · [[matris-carpimi]] · [[lineer-kombinasyon]]
