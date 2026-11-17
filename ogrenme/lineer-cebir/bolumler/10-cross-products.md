---
tip: bolum
bolum: 10
baslik: "Cross products | Chapter 10, Essence of linear algebra"
kaynak: "https://www.youtube.com/watch?v=eu6i7WJeinw&list=PLZHQObOWTQDPD3MizzM2xVFitgF8hE_ab&index=10"
ham: "ogrenme/kaynaklar/3b1b-essence-of-linear-algebra/Cross products _ Chapter 10, Essence of linear algebra.md"
yayin: 2016-09-01
izlendi: 2026-11-17
---
# B10 · Çapraz çarpım (Cross products)

## Tek cümle
2 boyutta çapraz çarpım, iki vektörün gerdiği paralelkenarın işaretli alanıdır ve determinantla hesaplanır; 3 boyutta ise uzunluğu bu alana eşit, iki vektöre de dik, yönü sağ el kuralına uyan bir vektördür (B10 1:02, 5:30).

## Ana fikirler
- 2 boyutta $\vec v \times \vec w$, $\vec v$ ve $\vec w$'nin gerdiği paralelkenarın alanıdır; yön de hesaba girer (B10 1:02, 1:11, 1:13). Paralelkenar: $\vec v$'nin bir kopyasının kuyruğu $\vec w$'nin ucuna, $\vec w$'nin bir kopyasının kuyruğu $\vec v$'nin ucuna taşınır (B10 0:47). Bkz. [[capraz-carpim]].
- İşaret: $\vec v$, $\vec w$'nin sağındaysa çarpım pozitif ve alana eşit; solundaysa alanın negatifi (B10 1:14, 1:21).
- Sıra önemlidir: $\vec w \times \vec v$ ters işaretlidir (B10 1:28, 1:31). Hatırlama yolu: $\hat\imath \times \hat\jmath$ pozitif olmalıdır; baz vektörlerinin sırası yönelimi belirler; $\hat\imath$, $\hat\jmath$'nın sağında olduğundan $\vec v$, $\vec w$'nin sağındaysa çarpım pozitiftir (B10 1:39, 1:48, 1:52). Bkz. [[yonelim]].
- Hesap: $\vec v$'nin koordinatları matrisin ilk sütunu, $\vec w$'nin koordinatları ikinci sütun yapılır, determinant alınır (B10 2:37). Bkz. [[determinant]].
- Neden determinant: sütunları $\vec v$ ve $\vec w$ olan matris, $\hat\imath$ ve $\hat\jmath$'yı $\vec v$ ve $\vec w$'ye götüren dönüşümdür; birim kare paralelkenara gider; determinant alan çarpanıdır; başlangıç alanı 1 olduğundan sonuç paralelkenarın alanıdır (B10 2:51, 3:06, 3:22). Bkz. [[determinant]].
- Yönelim terslenmişse (sol-sağ) determinant negatiftir; bu, $\vec v$'nin $\vec w$'nin solunda olmasıyla aynı şeydir (B10 3:32).
- Vektörlerden biri ölçeklenince alan aynı çarpanla ölçeklenir: $3\vec v \times \vec w = 3(\vec v \times \vec w)$ (B10 4:37, 4:49).
- Dik ya da dike yakın vektörlerin çapraz çarpımının büyüklüğü, birbirine çok benzer yönleri gösterenlerinkinden büyüktür; çünkü alan, kenarlar dike yaklaştıkça büyür (B10 4:19).
- 3 boyutta gerçek çapraz çarpım iki vektörü alır, bir vektör döndürür; uzunluğu paralelkenar alanı, yönü paralelkenara diktir ve sağ el kuralıyla seçilir (B10 5:05, 5:30, 5:50). Bkz. [[capraz-carpim]].
- Genel hesap için ezberlenebilecek bir formül vardır, ama 3 boyutlu determinantı içeren bir süreci hatırlamak daha yaygın ve kolaydır (B10 6:49, 6:52).
- 3 boyutlu hesap hilesi: ilk sütuna $\hat\imath, \hat\jmath, \hat k$ yazılır, ikinci ve üçüncü sütuna $\vec v$ ve $\vec w$ konur, determinant alınır; sonuç $\vec v$ ve $\vec w$'ye dik, uzunluğu alan olan vektördür. Bu bir yazım hilesidir; asıl gerekçe dualitedir (B10 6:55 ile 8:06). Bkz. [[dualite]].

## Akış
- **2D cross products.** Paralelkenar, alan ve işaret kuralı; örnek alan 7 ve sonuç $-7$ (B10 0:41 ile 2:15).
- **Connecting to determinants.** Determinantla hesap; $\vec v=(-3,1)$, $\vec w=(2,1)$ örneği, ardından dik vektörlerde büyük alan ve ölçekleme sezgisi (B10 2:20 ile 4:56).
- **3D cross product geometry.** Çapraz çarpımın vektör olması, uzunluk ve yön, sağ el kuralı; alan 2.5 örneği ve $-4\hat\imath$ örneği (B10 4:58 ile 6:45).
- **3D computation trick.** Baz vektörlü determinant hilesi; gerekçenin sonraki videoya bırakılması. Anlatıcıya göre dualite biraz ağırdır ve tartışmalı biçimde doğrusal cebirin özünün dışındadır; önemli olan çarpım vektörünün geometrik olarak neyi temsil ettiğini bilmektir, isteyen sonraki videoyu atlayabilir (B10 6:55 ile 8:40).

## Formüller ve örnekler
**Alan örneği (B10 2:01 ile 2:15).** Ekrandaki $\vec v$ ve $\vec w$ için paralelkenar alanı 7'dir (vektörlerin koordinatları transkriptte verilmez). $\vec v$, $\vec w$'nin solunda olduğundan $\vec v \times \vec w = -7$.

**2D determinant örneği (B10 3:43 ile 4:11).** $\vec v = (-3, 1)$, $\vec w = (2, 1)$.
$$\det\begin{bmatrix}-3 & 2\\ 1 & 1\end{bmatrix} = (-3)(1) - (2)(1) = -5.$$
Paralelkenarın alanı 5; $\vec v$, $\vec w$'nin solunda olduğundan işaret negatiftir (B10 3:50, 4:01).

**3D uzunluk örneği (B10 5:22 ile 5:42).** Ekrandaki iki vektörün gerdiği paralelkenarın alanı 2.5'tir; çapraz çarpım uzunluğu 2.5 olan, paralelkenara dik bir vektördür. Uzunluğu 2.5 ve düzleme dik iki olası vektör vardır; sağ el kuralı hangisinin seçileceğini söyler (B10 5:42, 5:50).

**3D sağ el kuralı örneği (B10 6:08 ile 6:36).**
1. $\vec v$: uzunluğu 2, tam z yönünde yukarı.
2. $\vec w$: uzunluğu 2, yalnız y yönünde.
3. Dik ve eşit uzunlukta oldukları için paralelkenar karedir; alanı $2\cdot 2 = 4$ (B10 6:17).
4. Çarpımın uzunluğu 4 olmalıdır (B10 6:26).
5. Sağ el kuralıyla yön negatif x yönündedir (B10 6:29).
6. Sonuç: $\vec v \times \vec w = -4\hat\imath$ (B10 6:36).

**Sağ el kuralı (B10 5:53 ile 5:59).** Sağ elin işaret parmağı $\vec v$ yönüne, orta parmak $\vec w$ yönüne; açılan baş parmak çarpımın yönüdür.

**3D determinant hilesi (B10 6:59 ile 7:51).** İlk sütun $\hat\imath, \hat\jmath, \hat k$; ikinci ve üçüncü sütun $\vec v$ ve $\vec w$ koordinatları. $\hat\imath, \hat\jmath, \hat k$ sayıymış gibi determinant hesaplanırsa baz vektörlerinin doğrusal bileşimi çıkar; bu vektör $\vec v$ ve $\vec w$'ye diktir, uzunluğu paralelkenar alanıdır, yönü sağ el kuralına uyar (B10 7:25, 7:35). Videoda bu hesabın sayısal bir örneği yoktur.

## Videonun uyardığı yanılgılar
- Kaynak açıklamasındaki not: bütün hesaplarda vektör koordinatları matrisin sütunlarına yazılır; birçok ders kitabı satırlara yazar. Determinant transpoze edilince değişmediğinden sonuç farklı olmaz (kaynak açıklaması, klip üst bilgisi; transkript dışı).
- "2 boyutlu çapraz çarpım gerçek çapraz çarpımdır" yanılgısı: video kendisi bunun tam çapraz çarpım olmadığını söyler; gerçeği iki 3 boyutlu vektörü alıp bir 3 boyutlu vektör verir (B10 4:58, 5:05).
- Baz vektörlerinin matris içinde durması "gerçek bir işlem" değildir, yazım hilesidir (B10 7:17, 7:51).
- Videonun numaralaması bu tabandan farklıdır: video determinantı "beşinci fasıl" diye anar (B10 2:25). Bu tabanda karşılığı [[06-the-determinant]].
- Teyit: İngilizce altyazı (3b1b/captions deposu), 2026-11-17.

## Açık sorular / sonraki bölüme köprü
- Hesabın geometriyle neden uyuştuğu bu videoda cevaplanmaz; dualite fikrine bırakılır ve ayrı videoda anlatılır (B10 8:06, 8:12, 8:15). Sonraki video, bu hesap ile altta yatan geometri arasındaki bağı merak edenler için zarif bir matematik parçası olarak sunulur (B10 8:33, 8:40). Bkz. [[11-cross-products-as-linear-transformations]].
- Bu bölüm [[09-dot-products-and-duality]] bölümündeki dualite fikrine dayanır (B10 8:06).

## Kavramlar
[[capraz-carpim]] · [[determinant]] · [[yonelim]] · [[dualite]] · [[nokta-carpimi]] · [[lineer-donusum]]
