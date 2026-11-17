---
tip: bolum
bolum: 1
baslik: "Vectors | Chapter 1, Essence of linear algebra"
kaynak: "https://www.youtube.com/watch?v=fNk_zzaMoSs&list=PLZHQObOWTQDPD3MizzM2xVFitgF8hE_ab&index=1"
ham: "ogrenme/kaynaklar/3b1b-essence-of-linear-algebra/Vectors _ Chapter 1, Essence of linear algebra.md"
yayin: 2016-08-06
izlendi: 2026-11-17
---
# B01 · Vektörler (Vectors)

## Tek cümle
Vektör, lineer cebirin temel yapı taşıdır; ok olarak da sayı listesi olarak da düşünülür ve bütün konu iki işlem etrafında döner: vektör toplama ve sayıyla çarpma (B01 0:00, B01 4:40).

## Ana fikirler
- Vektör için üç bakış vardır: fizikçi (uzayda ok), bilgisayar bilimci (sıralı sayı listesi), matematikçi (toplama ve sayıyla çarpma işlemi anlamlıysa her şey vektördür) (B01 0:20). Bkz. [[vektor]].
- Fizikçi bakışında vektörü uzunluğu ve yönü tanımlar; bu ikisi aynı kaldıkça vektör uzayda taşınabilir (B01 0:34). Bkz. [[vektor]].
- Bilgisayar bilimci bakışında sıra önemlidir; iki boyutlu demek listenin uzunluğunun iki olması demektir (B01 1:09, B01 1:12). Bkz. [[vektor]].
- Seride varsayılan düşünce: vektör, koordinat sisteminde kuyruğu orijinde duran bir oktur; lineer cebirde vektör neredeyse her zaman orijine köklenir (B01 2:04, B01 2:25). Bkz. [[vektor]].
- Koordinatlar, orijindeki kuyruktan uca nasıl gidileceğinin talimatıdır; her sayı çifti tek bir vektöre, her vektör tek bir sayı çiftine karşılık gelir (B01 3:22, B01 3:56). Bkz. [[vektor]].
- Vektör toplama uç uca eklemedir; sayısal olarak karşılıklı bileşenlerin toplanmasıdır (B01 4:53, B01 6:45). Bkz. [[vektor-toplama-ve-skalerle-carpma]].
- Skalerle çarpma vektörü uzatır, kısaltır ya da ters çevirir; sayısal olarak her bileşen skalerle çarpılır (B01 7:01, B01 8:00). Bkz. [[vektor-toplama-ve-skalerle-carpma]].
- Lineer cebirin faydası iki bakış arasında gidip gelebilmekten gelir, birinden biri tek başına değil (B01 8:42). Bkz. [[vektor]].

## Akış
**Three perspectives on vectors.** Üç bakış tanıtılır; matematikçi tanımı soyut olduğu için serinin son bölümüne kadar ertelenmesi önerilir ve geometrik, somut ortamda kalınır (B01 0:20, B01 1:39). Toplama ve çarpmanın önemi bu yüzden vurgulanır (B01 1:48).

**Coordinates and space.** Yatay x ekseni, dikey y ekseni, kesişimleri orijin; bir uzunluk "bir" seçilir ve eksenlere işaret konur (B01 2:52, B01 3:06). Koordinat çifti dikey yazılır ve köşeli parantez içine alınır; nokta ile karışmaması için (B01 3:48). Üç boyutta eksenlere birine ve diğer ikisine dik z ekseni eklenir; her vektör sıralı üçlüyle eşleşir (B01 4:06, B01 4:28).

**Vector addition.** İkinci vektörün kuyruğu birincinin ucuna taşınır, birincinin kuyruğundan ikincinin ucuna çizilen yeni vektör toplamdır (B01 4:53, B01 5:00). Bu tanım, vektörlerin orijinden ayrılmasına izin verilen neredeyse tek yerdir (B01 5:12). Gerekçe: her vektör bir adımdır (uzaklık ve yön); önce birinci adım, sonra ikinci adım, toplam vektör boyunca tek adım atmakla aynı etkiyi verir (B01 5:25, B01 5:33). Sayı doğrusundaki toplamın uzantısıdır (B01 5:45).

**Scalar multiplication.** 2 ile çarpmak vektörü iki kat uzatır, 1/3 ile çarpmak üçte bire sıkıştırır, negatif sayı önce ters çevirir sonra uzatır (B01 7:01, B01 7:17). Bu işlem ölçekleme (scaling) adını alır; ölçekleyen sayıya skaler (scalar) denir; skaler ile sayı neredeyse eş anlamlı kullanılır (B01 7:27, B01 7:41).

**Connecting the perspectives.** Vektörün özünde ok mu yoksa liste mi olduğu önemli değildir; veri analisti sayı listelerini görsel kavrayabilir, fizikçi ve bilgisayar grafiği programcısı uzayı sayılarla anlatabilir (B01 8:29, B01 8:50, B01 9:00).

## Formüller ve örnekler
**Vektör toplama örneği** (B01 6:06):
- Birinci vektör $\begin{bmatrix} 1 \\ 2 \end{bmatrix}$, ikinci vektör $\begin{bmatrix} 3 \\ -1 \end{bmatrix}$ (B01 6:06).
- Uç uca yol dört adımdır: 1 sağa, 2 yukarı, 3 sağa, 1 aşağı (B01 6:21).
- Adımlar yeniden düzenlenir: önce bütün yatay hareket (1 + 3 sağa), sonra bütün dikey hareket (2 - 1 yukarı) (B01 6:26).
- Yeni vektörün koordinatları $1+3$ ve $2+(-1)$ (B01 6:40).

$$\begin{bmatrix} 1 \\ 2 \end{bmatrix} + \begin{bmatrix} 3 \\ -1 \end{bmatrix} = \begin{bmatrix} 1+3 \\ 2+(-1) \end{bmatrix} = \begin{bmatrix} 4 \\ 1 \end{bmatrix}$$

Toplam sonucu 4 ve 1 atıfla verilen "1 + 3" ve "2 + negatif 1" ifadelerinin hesaplanmış halidir; videoda 4, 1 sayıları söylenmez [kaynak dışı].

**Sayı doğrusu benzetmesi** (B01 5:50): 2 + 5 için iki adım sağa, sonra beş adım sağa; etki yedi adım sağa ile aynıdır (B01 5:57).

**Skaler örnekleri** (B01 7:01): çarpanlar 2, 1/3 ve -1,8; ilkinde uzunluk iki katına çıkar, ikincisinde üçte bire iner, üçüncüsünde ters çevrilip 1,8 katına uzatılır (B01 7:01, B01 7:10, B01 7:17).

**Genel kural** (B01 6:45, B01 8:00):
$$c \begin{bmatrix} x \\ y \end{bmatrix} = \begin{bmatrix} cx \\ cy \end{bmatrix}, \qquad \begin{bmatrix} a \\ b \end{bmatrix} + \begin{bmatrix} c \\ d \end{bmatrix} = \begin{bmatrix} a+c \\ b+d \end{bmatrix}$$
Bu yazım videodaki sözlü kuralın harfli biçimidir [kaynak dışı].

**Ev fiyatı örneği** (B01 0:55): yalnız metrekare (square footage) ve fiyat önemseniyorsa her ev bir sayı çiftidir; ilk sayı metrekare, ikincisi fiyat; sıra önemlidir (B01 1:03, B01 1:09).

## Videonun uyardığı yanılgılar
- Vektör "bir yerde sabit duran ok" değildir; fizikçi bakışında serbestçe taşınır, ama lineer cebirde kuyruk orijinde tutulur (B01 2:19, B01 2:25).
- Sayı çifti ile nokta karıştırılmamalı; vektör dikey ve köşeli parantezle yazılır (B01 3:48).
- Matematikçi bakışı soyuttur; ilk aşamada yok sayılması sağlıklıdır (B01 1:39).

## Açık sorular / sonraki bölüme köprü
- Matematikçi tanımının ayrıntısı serinin son bölümüne ertelenir (B01 8:19). Hangi bölümde olduğu transkriptte "last video" diye geçer; numarası verilmez [?].
- Sonraki bölüm: span, baz ve lineer bağımlılık (B01 9:27). Bkz. [[02-linear-combinations-span-basis]].

## Kavramlar
[[vektor]] · [[vektor-toplama-ve-skalerle-carpma]]
