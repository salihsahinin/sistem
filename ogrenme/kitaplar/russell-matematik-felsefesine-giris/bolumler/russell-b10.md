---
tip: bolum
kitap: "Introduction to Mathematical Philosophy"
bolum: 10
ham: "ogrenme/kaynaklar/kitaplar/russell-matematik-felsefesine-giris/bolum-10.txt"
ceviri: "özgün İngilizce metin, Project Gutenberg #41654"
---
# 10 · Limitler ve süreklilik (Limits and Continuity)

## Tek cümle
Limit niceliksel değil **sıra-bağıntısına ait** bir kavramdır; Russell onu maksimum, sınır ve kesit üzerinden tanımlar, ardından Dedekind sürekliliği ile (daha dar olan) Cantor sürekliliğini ayırır (B10).

## Ana fikirler
- Diferansiyel ve integral hesap limite dayanır; sonsuz küçükler gerekmez, Weierstrass'a göre onların yerinde alt sınırı sıfır olan bir **sonlu nicelikler kümesi** vardır (B10). Bkz. [[limit-ve-sureklilik]].
- Limit "purely ordinal notion" yani salt sıra kavramıdır; $\aleph_0$, sonlu kardinallerin limitidir çünkü onlardan hemen sonra gelir, aralarındaki sayısal fark sabit ve sonsuz olsa da (B10). Bkz. [[sonsuz-kardinal]].
- Bir $\alpha$ sınıfının bir $\mathrm P$ bağıntısına göre minimumları, sequent'leri, üst limitleri tanımlanır; $\mathrm P$ bağlantılıysa (connexity) bunların her birinden en çok bir tane vardır (B10). Bkz. [[sira-bagintisi]].
- $\mathrm P$ seri ise **sınır** (boundary) kavramı kullanılır: $\alpha$'nın tanımladığı segmentin öncülleri olan terim. Sınır $\alpha$'ya aitse maksimum, değilse üst limittir (B10).
- Sınırı olmayan sınıf, Dedekind kesitindeki irrasyonel boşluğa (gap) karşılık gelir (B10). Bkz. [[rasyonel-ve-reel-sayilar]].
- Yalnızca kompaktlık (iki terim arasında hep başka terim olması) süreklilik için yetmez, çünkü rasyoneller boşluk içerir (B10).
- **Dedekind sürekliliği**: seri Dedekind'ci (her alt sınıfın sınırı var) ve kompakttır (B10).
- **Cantor sürekliliği**: seri Dedekind'ci ve $\aleph_0$ terimli bir **medyan sınıf** içerir; bu koşul reel sayılara benzer serilerin hepsini birbirine benzer yapar (B10). Bkz. [[baginti-benzerligi]].
- Serinin sürekliliği ile fonksiyonun sürekliliği ayrı kavramlardır; ikincisi Bölüm 11'e bırakılır (B10).
- Metafizikçinin "süreklilik"i (sis gibi ayrımsızlık) matematiksel süreklilikten farklıdır; matematiksel kavram, ampirik malzemenin süreklilik sayılması için indirgenmesi gereken soyut şemadır (B10).

## Akış
1. **Limit sıra kavramıdır.** Weierstrass'ın bulgusu ve $\aleph_0$ örneği (B10).
2. **Genel tanımlar.** Minima, maxima, successors, sequents, precedents, üst ve alt limit; bağıntının seri olmadığı durumda bile geçerli biçimde (B10).
3. **Seri durumunda sadeleştirme.** Segment ve boundary üzerinden; örnekler $1-1/2^n$ kesirleri ve asal sayılar (B10).
4. **Limit noktaları ve türevler.** Bir kümenin limit noktaları birinci türevidir; limit noktalarının limit noktaları ikinci türevdir (B10).
5. **Süreklilik dereceleri.** Kompaktlık yetmez; Dedekind sürekliliği; ardından Cantor'un "mükemmel" (perfect) seri tanımı ve düzeltilmiş okuması; medyan sınıf ve Cantor sürekliliği (B10).
6. **Felsefi ek.** Metafizikteki süreklilik/akış kavramıyla ilişki; Russell kendi zaman yazısına ve *Our Knowledge of the External World*'e yollar (B10).

## Argümanlar ve örnekler
- **Tanımlar.** $\mathrm P$ altında $\alpha$'nın minimumları, $\alpha$'nın ve $\mathrm P$ alanının üyeleri olup $\alpha$ üyelerinden hiçbirinin kendisine $\mathrm P$ ilişkisiyle bağlı olmadığı terimlerdir. Maksimumlar karşıt bağıntının minimumlarıdır. $\alpha$'nın successors'ı, alan içinde $\alpha$'nın her üyesinin kendisine $\mathrm P$ ile bağlandığı terimlerdir; sequents bunların minimumlarıdır (B10).
- **Üst limit.** $\alpha$'nın maksimumu yoksa sequents üst limittir; maksimumu varsa üst limiti yoktur (B10).
- **Segment ve sınır.** Segment $=$ $\alpha$'nın en az bir üyesine $\mathrm P$ ile bağlı bütün terimler. $\alpha$ maksimum içermiyorsa $\alpha$'nın tamamı segmentin içindedir. Örnek: $1-\dfrac{1}{2^{n}}$ biçimli kesirlerin tanımladığı segment tüm öz kesirlerdir; asal sayıların (kardinaller içinde, büyüklük sırasıyla) tanımladığı segment tüm sonlu tamsayılardır (B10).
- **Tanım (üst limit, serilerde):** $x$, $\alpha$'nın üst limitidir $\iff$ $x$ hepsinden sonra gelir ve ondan önceki her terim $\alpha$'nın bir üyesinden önce gelir (B10).
- **Ordinal örneği.** $1, 2, 3,\dots,\omega,\omega+1,\dots,2\omega,\dots,\omega^2,\dots$ serisinde üst limit noktaları, hemen öncülü olmayan terimlerdir; iyi sıralı bir serinin alt limit noktası yoktur (B10). Bkz. [[ordinal-sayi]].
- **Mükemmel seri (Cantor).** Her terimin bir progresyonun ya da regresyonun limiti olması ("condensed in itself", insichdicht) ve serideki her progresyon/regresyonun seride limitinin bulunması ("closed", abgeschlossen) birlikte "perfect" tanımını verir (B10). Russell, Cantor'un "kapalı"yı tam söylediğinden başka bir şey kastettiğini, kastedilenin her alt serinin sınırı olması olduğunu, Cantor'un bunu yalnız progresyonlar için ifade ettiğini belirtir (B10).
- **Medyan sınıf:** serinin her iki terimi arasında üyesi bulunan alt sınıf; kompakt olmayan seride bulunamaz. Rasyoneller reel serinin medyan sınıfıdır (B10).
- **Tanım (Cantor sürekliliği):** seri sürekli $\iff$ (1) Dedekind'ci ve (2) $\aleph_0$ terimli bir medyan sınıf içerir (B10).

## İtirazlar ve açık bırakılanlar
- "Perfect" tanımının Cantor'un ağzından yanlış ifade edildiği ve bir terim çiftinin ardışık kaldığı seri örneği (tekrarlayan 9 ile biten ondalık kesirler) Russell tarafından işaret edilir (B10).
- Matematiksel sürekliliğin görüngüsel süreklilikle ilişkisi "zor ve karmaşık" bırakılır; "ikisi özdeştir" denmez (B10).

## Önceki ve sonraki bölümle bağ
Bölüm 7 (gerçel sayıların kesit tanımı) ve Bölüm 8-9 (sonsuz kardinaller, sonsuz seriler) ön koşuldur; fonksiyonların limiti ve sürekliliği Bölüm 11'de gelir. Bkz. [[russell-b11]], [[russell-b07]].

## Kavramlar
[[limit-ve-sureklilik]] · [[sira-bagintisi]] · [[rasyonel-ve-reel-sayilar]] · [[sonsuz-kardinal]] · [[ordinal-sayi]] · [[baginti-benzerligi]]
