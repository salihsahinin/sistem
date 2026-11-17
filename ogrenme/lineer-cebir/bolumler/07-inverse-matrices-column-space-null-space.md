---
tip: bolum
bolum: 7
baslik: "Inverse matrices, column space and null space | Chapter 7, Essence of linear algebra"
kaynak: "https://www.youtube.com/watch?v=uQhTuRlWMxw&list=PLZHQObOWTQDPD3MizzM2xVFitgF8hE_ab&index=7"
ham: "ogrenme/kaynaklar/3b1b-essence-of-linear-algebra/Inverse matrices, column space and null space _ Chapter 7, Essence of linear algebra.md"
yayin: 2016-08-16
izlendi: 2026-11-17
---
# B07 · Ters matrisler, sütun uzayı ve null uzayı (Inverse matrices, column space and null space)

## Tek cümle
Bir lineer denklem sistemi $A\mathbf{x} = \mathbf{v}$, "hangi vektör dönüşümden sonra $\mathbf{v}$'ye iniyor" sorusudur; çözümün varlığını ve biçimini ters matris, sütun uzayı, rank ve null uzayı belirler (B07 2:47).

## Ana fikirler
- Lineer cebirin geniş uygulanabilirliğinin ana nedenlerinden biri belirli denklem sistemlerini çözmeyi sağlamasıdır (B07 1:01). Bkz. [[lineer-denklem-sistemi]].
- Değişkenlerin yalnızca bir sabitle ölçeklenip birbirine eklendiği sisteme lineer denklem sistemi denir; tek bir matris-vektör denklemi olarak paketlenir (B07 1:26, B07 2:04, B07 2:11). Bkz. [[lineer-denklem-sistemi]], [[matris-vektor-carpimi]].
- $A\mathbf{x} = \mathbf{v}$ çözmek, dönüşümden sonra $\mathbf{v}$'ye inen $\mathbf{x}$'i aramaktır (B07 2:47). Bkz. [[lineer-denklem-sistemi]].
- Determinant sıfırdan farklıysa $\mathbf{v}$'ye inen bir ve yalnız bir vektör vardır; dönüşümü tersine oynatarak bulunur (B07 3:58). Bkz. [[ters-matris]], [[determinant]].
- Ters matris $A^{-1}$, önce $A$ sonra $A^{-1}$ uygulanınca başa dönmeyi sağlayan tek dönüşümdür; $A^{-1}A$ hiçbir şey yapmayan özdeşlik dönüşümüdür (B07 4:44, B07 4:54, B07 5:08). Bkz. [[ters-matris]].
- Determinant sıfırsa ters yoktur: bir doğrunun düzleme açılması (unsquish) için her vektörün bir doğruya gitmesi gerekir; fonksiyon tek girdiyi tek çıktıya götürür (B07 6:43 - B07 7:08). Bkz. [[ters-matris]].
- Ters olmasa da çözüm olabilir: $\mathbf{v}$'nin çıktı doğrusu ya da düzlemi üzerinde olması gerekir (B07 7:26, B07 7:30). Bkz. [[sutun-uzayi]].
- Rank, dönüşüm çıktısının boyut sayısıdır; sütun uzayının boyutu olarak da tanımlanır (B07 8:22, B07 9:23). Bkz. [[rank]].
- Sütun uzayı, tüm olası çıktıların kümesi, yani matrisin sütunlarının span'idir (B07 8:54, B07 9:16). Bkz. [[sutun-uzayi]], [[span]].
- Null uzayı (çekirdek, kernel), orijine inen vektörler kümesidir; $\mathbf{v}$ sıfır vektörse sistemin tüm çözümlerini verir (B07 10:32, B07 10:45). Bkz. [[null-uzayi]].

## Akış
- **Introduction to Linear Systems:** Konu sezgidir; hesap yöntemleri (Gauss eliminasyonu, satır basamak formu) kapsam dışıdır (B07 0:19 - B07 0:46).
- **Geometric Interpretation:** Denklem sistemi tanımı ve değişkenleri sola, sabitleri sağa yazma düzeni (B07 1:11 - B07 2:43).
- **Matrix and Vector Equations:** $A\mathbf{x} = \mathbf{v}$ geometrik yorumu; iki denklem, iki bilinmeyenli durum, determinant sıfır olan ve olmayan diye ayrım (B07 2:47 - B07 3:51).
- **Inverse Matrices:** Determinant sıfırdan farklı durumda tersin kullanımı, örnekler, özdeşlik (B07 3:58 - B07 5:53).
- **Zero Determinant Cases:** Tersin olmadığı durumlar ve yine de çözüm olabileceği (B07 5:59 - B07 7:30).
- **Rank and Column Space:** Rank ve sütun uzayı tanımları, tam rank (B07 7:43 - B07 9:38).
- **Null Space:** Orijine inen vektörler; boyut örnekleri (B07 9:38 - B07 10:39).
- **Summary of Linear Systems:** Özet ve kapsam sınırları (B07 10:56 - B07 11:34).

## Formüller ve örnekler
**Matris-vektör biçimi:** $A$ sabit katsayılar matrisi, $\mathbf{x}$ değişkenlerin vektörü, $\mathbf{v}$ sağ taraftaki sabit vektör (B07 2:28, B07 2:38):

$$A\mathbf{x} = \mathbf{v}$$

**Çözüm (det $\ne 0$):** $\mathbf{x} = A^{-1}\mathbf{v}$; geometrik olarak dönüşümü tersine oynatıp $\mathbf{v}$'yi izlemektir (B07 5:19, B07 5:29).

**Ters örnekleri:**
1. $A$ saat yönünün tersine 90 derece dönüş ise $A^{-1}$ saat yönünde 90 derece dönüştür (B07 4:25).
2. $A$ $\hat{j}$'yi bir birim sağa iten sağa kaymaysa $A^{-1}$ $\hat{j}$'yi bir birim sola iten sola kaymadır (B07 4:34).

**Özdeşlik matrisi:** $A^{-1}A$ hiçbir şey yapmayan dönüşümdür; $\hat{i}$ ve $\hat{j}$ yerinde kalır, sütunları $(1, 0)$ ve $(0, 1)$ (B07 5:08, B07 5:11).

**Rank örnekleri (3x3):** Çıktı doğruysa rank 1, düzlemse rank 2, determinantı sıfırdan farklı ve çıktısı tüm 3B uzay ise rank 3 (B07 8:06 - B07 8:47). 2x2'de en iyi rank 2'dir (B07 8:28).

**Null uzayı boyutları:**
- 2B dönüşüm uzayı doğruya sıkıştırırsa, orijine inen vektörlerin ayrı yönde bir doğrusu vardır (B07 10:01).
- 3B dönüşüm düzleme sıkıştırırsa orijine inen vektörlerin bir doğrusu vardır (B07 10:11).
- 3B dönüşüm doğruya sıkıştırırsa orijine inen vektörlerin bir düzlemi vardır (B07 10:20).

Videoda sayısal matrisle çözülen bir denklem sistemi gösterilmez [?].

## Videonun uyardığı yanılgılar
- Determinantı sıfır olan her durum eşit kısıtlayıcı değildir: 3x3'te doğruya sıkıştırma, düzleme sıkıştırmadan çok daha zor çözüm bırakır; bu yüzden yalnız "determinant sıfır" demek yetmez, rank ayrımı gerekir (B07 7:43, B07 7:48, B07 8:02).
- Ters yok demek çözüm yok demek değildir (B07 7:26, B07 7:30).
- Kapsam sınırı: video yalnız denklem sayısı bilinmeyen sayısına eşit olan örnekleri ele alır (B07 11:29).

## Açık sorular / sonraki bölüme köprü
- Bu şeylerin nasıl hesaplandığı videoda yoktur (B07 11:24).
- Sonraki video kare olmayan matrisler hakkındadır (B07 11:47): [[08-nonsquare-matrices]]; ardından nokta çarpımı: [[09-dot-products-and-duality]].

## Kavramlar
[[lineer-denklem-sistemi]] · [[ters-matris]] · [[rank]] · [[sutun-uzayi]] · [[null-uzayi]] · [[determinant]] · [[span]] · [[matris-vektor-carpimi]]
