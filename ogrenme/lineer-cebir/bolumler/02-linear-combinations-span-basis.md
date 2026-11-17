---
tip: bolum
bolum: 2
baslik: "Linear combinations, span, and basis vectors | Chapter 2, Essence of linear algebra"
kaynak: "https://www.youtube.com/watch?v=k7RM-ot2NWY&list=PLZHQObOWTQDPD3MizzM2xVFitgF8hE_ab&index=2"
ham: "ogrenme/kaynaklar/3b1b-essence-of-linear-algebra/Linear combinations, span, and basis vectors _ Chapter 2, Essence of linear algebra.md"
yayin: 2016-08-07
izlendi: 2026-11-17
---
# B02 · Lineer Bileşimler, Span ve Baz Vektörleri (Linear Combinations, Span, and Basis Vectors)

## Tek cümle
Koordinatlar baz vektörlerini ölçekleyen skalerlerdir; iki ölçeklenmiş vektörün toplamı lineer kombinasyondur, ulaşılabilen bütün kombinasyonların kümesi span'dır, gereksiz vektör varsa vektörler lineer bağımlıdır (B02 0:32, B02 3:02, B02 4:02, B02 8:30).

## Ana fikirler
- (3, -2) gibi bir çiftte her koordinat bir skaler olarak düşünülür: x koordinatı i-hat'i, y koordinatı j-hat'i ölçekler (B02 0:32, B02 1:02). Bkz. [[baz]], [[lineer-kombinasyon]].
- Vektör, iki ölçeklenmiş vektörün toplamıdır; "ölçeklenmiş iki vektörü toplama" fikri şaşırtıcı biçimde önemlidir (B02 1:14, B02 1:20). Bkz. [[lineer-kombinasyon]].
- i-hat ve j-hat birlikte koordinat sisteminin bazıdır; skaler olarak düşünülen koordinatların ölçeklediği şeyler baz vektörleridir (B02 1:30, B02 1:34). Bkz. [[baz]].
- Başka baz vektörleri seçilebilir ve yine makul bir koordinat sistemi çıkar; sayısal her tanım örtük bir baz seçimine dayanır (B02 1:54, B02 2:46). Bkz. [[baz]].
- İki ölçeklenmiş vektörün toplamına lineer kombinasyon denir; bir skaler sabit tutulup öbürü serbest bırakılırsa uç düz bir çizgi çizer (B02 3:02, B02 3:14). Bkz. [[lineer-kombinasyon]].
- Span, verilen vektörlerin lineer kombinasyonlarıyla ulaşılabilen bütün vektörlerin kümesidir (B02 4:02). Bkz. [[span]].
- İki 2B vektörün span'ı çoğu zaman bütün düzlemdir; hizalıysa orijinden geçen bir çizgidir; ikisi de sıfırsa yalnız orijindir (B02 3:36, B02 3:43, B02 3:56). Bkz. [[span]].
- Biri diğerlerinin span'ındaysa, çıkarılınca span küçülmeyen vektör vardır ve vektörler lineer bağımlıdır; aksi halde bağımsızdır (B02 8:30, B02 8:52). Bkz. [[lineer-bagimlilik]].
- Bir uzayın bazının teknik tanımı: o uzayı geren lineer bağımsız vektörler kümesi (B02 9:12). Bkz. [[baz]].

## Akış
**Basis vectors and scalars.** Önceki bölümdeki koordinatlara yeni bir bakış: (3, -2) çiftinde her koordinat bir skalerdir (B02 0:32). i-hat uzunluğu 1 olan sağa bakan birim vektör, j-hat uzunluğu 1 olan yukarı bakan birim vektördür (B02 0:45). 3 koordinatı i-hat'i 3 kat uzatır, -2 koordinatı j-hat'i çevirip 2 kat uzatır (B02 1:02).

**Linear combinations.** i-hat ve j-hat'e birlikte bazı denir (B02 1:30). Başka bir vektör çifti seçilebilir; o halde skaler çiftlerinin eriştiği vektörleri sormak anlamlıdır (B02 2:01, B02 2:07). Cevap: her 2B vektöre ulaşılır (B02 2:24). Ölçekleyip toplamanın adı lineer kombinasyondur (B02 3:02).

**Understanding span.** "Lineer" adı: bir skaler sabit, öbürü serbest olunca uç doğru çizer (B02 3:14). Her iki skaler serbestse çoğu çift için bütün düzleme ulaşılır; hizalıysa yalnız orijinden geçen bir çizgiye; iki vektör de sıfırsa orijine takılınır (B02 3:36, B02 3:43, B02 3:56). Ulaşılabilen vektörlerin kümesi span'dır (B02 4:02). Span, toplama ve skalerle çarpma kullanılarak ulaşılabilen her şeyi sormanın yoludur (B02 4:31).

**Vectors as points.** Vektör koleksiyonları kalabalık olmasın diye her vektör ucundaki bir nokta olarak düşünülür; tek vektör ok, vektör koleksiyonu nokta kümesi (B02 4:47, B02 5:36). Çoğu çiftin span'ı sonsuz düz levha olan 2B uzayın kendisidir (B02 5:45).

**Span in 3D.** 3B'de aynı yönde olmayan iki vektörün span'ı orijinden geçen düz bir levhadır; iki skaleri iki düğme gibi çevirip ucu izlemek mümkündür (B02 6:13, B02 6:25, B02 6:36). Üç vektörün lineer kombinasyonu üç skalerle benzer tanımlanır (B02 7:00). Üçüncü vektör ilk ikisinin span'ındaysa span değişmez; değilse bütün 3B uzaya erişim açılır (B02 7:26, B02 7:42, B02 7:48).

**Linear dependence.** Çıkarılınca span küçülmeyen vektör varsa vektörler lineer bağımlıdır; bu, bir vektörün diğerlerinin lineer kombinasyonu olması demektir (B02 8:30, B02 8:40). Her vektör span'a yeni bir boyut ekliyorsa lineer bağımsızdır (B02 8:52).

**Basis definition quiz.** Baz tanımı bir bilmece olarak bırakılır: bu tanımın neden mantıklı olduğunu düşünün (B02 9:12, B02 9:22).

## Formüller ve örnekler
**Koordinatlar skaler olarak** (B02 0:32, B02 1:02): vektör $\begin{bmatrix} 3 \\ -2 \end{bmatrix}$ için
$$\begin{bmatrix} 3 \\ -2 \end{bmatrix} = 3\,\hat{i} + (-2)\,\hat{j}$$
Burada 3, i-hat'i 3 kat uzatır; -2, j-hat'i çevirir ve 2 kat uzatır (B02 1:02).

**Başka baz örneği** (B02 2:01): yukarı-sağa bakan bir vektör ve aşağı-sağa bakan bir vektör seçilince her 2B vektöre ulaşılır; videoda sayı verilmez, gerekçesi okuyucuya bırakılır (B02 2:24) [kaynak dışı: sayısal örnek yok].

**Span sınıflaması (2B)** (B02 3:36, B02 3:43, B02 3:56):
- Çoğu çift: bütün düzlem.
- Hizalı çift: orijinden geçen tek çizgi.
- İkisi de sıfır: yalnız orijin.

**Lineer kombinasyon biçimi** (B02 3:02, B02 7:05): $a\vec{v} + b\vec{w}$; üç vektörde $a\vec{u} + b\vec{v} + c\vec{w}$. Harfli yazım videodaki sözlü tanımın gösterimidir [kaynak dışı].

## Videonun uyardığı yanılgılar
- Sayısal tanımlar tek bir doğru yoktur; hepsi örtük baz seçimine bağlıdır (B02 2:46).
- "Çoğu çift düzlemi gerer" ifadesi her çift için doğru değildir; hizalı çift yalnız çizgiyi, sıfır çifti yalnız orijini gerer (B02 3:43, B02 3:56).
- Rastgele seçilen üçüncü vektör "neredeyse kesinlikle" ilk ikinin span'ında değildir; yani bağımlılık özel durumdur (B02 7:42).

## Açık sorular / sonraki bölüme köprü
- Farklı koordinat sistemleri arasındaki kesin ilişki daha sonra ele alınacaktır (B02 2:46). Bkz. [[13-change-of-basis]].
- Baz tanımının neden mantıklı olduğu videoda soru olarak bırakılır, cevap verilmez (B02 9:22).
- Sonraki bölüm: matrisler ve uzayın dönüşümü (B02 9:33). Bkz. [[03-linear-transformations-and-matrices]].

## Kavramlar
[[lineer-kombinasyon]] · [[span]] · [[lineer-bagimlilik]] · [[baz]] · [[vektor]]
