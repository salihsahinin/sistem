---
tip: kavram
terim_en: "cross product"
kaynak_bolumler: [10, 11]
guven: orta
son_teyit: 2026-11-17
---
# Çapraz çarpım (cross product)

## Tanım
2 boyutta iki vektörün gerdiği paralelkenarın işaretli alanı (B10 1:02). 3 boyutta iki vektörden yeni bir vektör: uzunluğu paralelkenar alanı, yönü ikisine dik ve sağ el kuralına uygun (B10 5:30, 5:50). Dual vektör olarak: $(x,y,z)\mapsto\det[(x,y,z),\vec v,\vec w]$ dönüşümünün dual vektörü (B11 3:23).

## Sembol tablosu
| sembol | anlam |
|---|---|
| $\vec v\times\vec w$ | çapraz çarpım |
| $\hat\imath,\hat\jmath,\hat k$ | baz vektörleri; 3D hilesinde ilk sütuna yazılır (B10 7:05) |
| $\vec p$ | dönüşümün dual vektörü (B11 7:07) |

## Çekirdek
- İşaret ve sıra: $\vec v$, $\vec w$'nin sağındaysa pozitif; sıra değişince işaret değişir; $\hat\imath\times\hat\jmath$ pozitif olmalıdır (B10 1:14, 1:31, 1:39).
- 2D hesap: iki vektörü sütun yapıp determinant almak; determinant birim karenin paralelkenara dönüşmesindeki alan çarpanıdır (B10 2:37, 3:06, 3:22). Bkz. [[determinant]].
- 3D hesap: ilk sütuna $\hat\imath,\hat\jmath,\hat k$, ikinci ve üçüncü sütuna $\vec v,\vec w$; determinant alınır; baz vektörlerini sayı sanıp işlem yapmak bir yazım hilesidir (B10 6:59, 7:25, 7:51).
- Hilenin gerekçesi: $\vec p\cdot(x,y,z)=\det[(x,y,z),\vec v,\vec w]$. Hesapsal olarak determinantı $x,y,z$ katsayılarına açmak hileyle aynı sonucu verir; geometrik olarak hacim = alan çarpı dik bileşen olduğundan $\vec p$, $\vec v$ ve $\vec w$'ye dik ve uzunluğu alana eşit vektördür; iki yol aynı dönüşümün dual vektörüdür, bu yüzden aynı vektördür (B11 8:25, 10:34, 10:51, 12:39). Bkz. [[dualite]].
- Doğrusallık: ilk vektör değişken yapılınca fonksiyon doğrusaldır (B11 6:15). Ölçekleme: $3\vec v\times\vec w=3(\vec v\times\vec w)$ (B10 4:49).
- Dik ya da dike yakın vektörlerde çarpımın büyüklüğü, çok benzer yönlülerinkinden büyüktür, çünkü paralelkenar alanı büyür (B10 4:19, 4:30).
- 3D çarpım sayı değil vektördür; iki olası dik vektörden birini sağ el kuralı seçer (B10 5:27, 5:42, 5:50). Genel hesap için ezberlenebilecek bir formül vardır, ama 3D determinant süreci daha yaygındır (B10 6:49).

## Kanonik örnek
$\vec v=(-3,1)$, $\vec w=(2,1)$ için 2D: $\det\begin{bmatrix}-3&2\\1&1\end{bmatrix}=(-3)(1)-(2)(1)=-5$ (B10 3:50). 3D: uzunluğu 2 olan $\vec v$ (z yönü) ve uzunluğu 2 olan $\vec w$ (y yönü); alan 4; sağ el kuralıyla $\vec v\times\vec w=-4\hat\imath$ (B10 6:08 ile 6:36).

## Tuzaklar
- Üç vektörün 3x3 determinantı çapraz çarpım değildir; o hacimdir (B11 4:53).
- 2D çarpım gerçek çapraz çarpım değildir; gerçeği 3D'de vektör verir (B10 4:58, 5:05).
- Sağ el kuralında yön iki seçenekten birini seçer (B10 5:42).
- Matris girdisine vektör (î, ĵ, k) yazmak gerçek bir işlem değil yazım hilesidir; yine de determinantın burada çıkması rastlantı değildir (B10 7:17, 7:54, 7:58).
- Kitaplar koordinatları satıra yazabilir; sonuç aynıdır (B10, klip açıklaması).

## Bağlantılar
Önkoşul: [[determinant]] · [[yonelim]] · [[nokta-carpimi]] · [[dualite]]. Geçtiği bölümler: [[10-cross-products]] · [[11-cross-products-as-linear-transformations]].
