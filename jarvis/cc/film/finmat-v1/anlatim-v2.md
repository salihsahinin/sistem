# Finansal matematik filmi: anlatım v2 (2026-11-26, Salih eleştirisi sonrası)

Eleştiri: animasyon başına düşen yazılı açıklama fazla sıkışık. İstenen: daha hızlı metin akışı; sade fikirden başlayıp ayrıntıyla zenginleşen anlatım; toplam süre aynı.

Yapı: her bölümde numara, `senaryo.md` içindeki eski anlatım cümlesinin sırasıdır (1 = birinci `self.anlat`). O eski cümlenin yerine altındaki satırlar sırayla gelir. Her satır ayrı bir `self.anlat` çağrısıdır. Görsel tarif, sayılar ve formüller `senaryo.md` ile aynıdır; yalnız anlatım değişir.

**Türetme bloğu (T):** bazı bölümlerde `T.` ile başlayan maddeler vardır. Bunlar yeni görseldir: formülün nereden geldiğini gösteren ara adımlar. `stil.Turetme` sınıfıyla kurulur (solda turuncu çubuk, üstte "nereden geliyor?" etiketi). Her T maddesinde `Ekran:` satırları sırayla bloğun satırlarıdır (LaTeX; Türkçe sözcük gerekiyorsa `yazi` ile), tırnak içindeki satırlar anlatımdır. Anlatım satırları ile ekran satırları aynı sırada eşleşir: anlatım satırı verilir, sonra ilgili ekran satırı gelir; anlatım satırı ekran satırından fazlaysa fazlası son ekran satırı dururken okunur.

---

## Bölüm 1 · süre 48 sn

1. "Yarın bir hissenin fiyatı ne olacak? Kimse bilmiyor."
   "Olası yollar bir yelpaze gibi açılır."
   "Bu filmin tek sorusu: belirsiz geleceğe bugün nasıl fiyat biçilir?"
2. "Piyasada alınıp satılan şeylere menkul kıymet (security) denir."
   "İki türü var."
3. "Birincisi risksiz: yarınki değeri bugünden bellidir."
   "Örnek: banka mevduatı, tahvil (bond). Fiyatını A ile göstereceğiz."
4. "İkincisi riskli: yarınki değeri belli değildir."
   "Örnek: hisse senedi (stock), döviz, altın, emtia. Fiyatı S."
5. "Gerçek piyasa karmaşık."
   "Model kurmak için altı sadeleştirme kabul ederiz."
   "Fiyat rastgeledir ama hep pozitiftir."
   "İstediğin kadar alıp satabilirsin, kesirli bile; açığa satış serbest."
   "Kimse iflas etmez; fiyatlar küçük birimlerle değişir."
6. "Altıncısı dersin belkemiği."
   "Sıfır sermayeyle, hiç zarar riski olmadan kâr edilemez."
   "Buna arbitraj yok ilkesi (no-arbitrage) denir."
   "Bundan sonraki her fiyat bu ilkeden çıkacak."

## Bölüm 2 · süre 61 sn

1. "En basit modelle başlayalım: tek adım, bugün ve yarın."
   "Hisse bugün 100 dolar. Yarın ya 120 olur ya 104."
   "Yukarı fiyata S üst u, aşağı fiyata S üst d diyoruz; olasılıklar p ve 1-p."
2. "Tahvil ise tek yoldan gider."
   "A(0) bugünkü fiyatı, A(1) yarınki fiyatı; ikisi de bellidir."
3. "Soru: A(1) herhangi bir sayı olabilir mi?"
   "Hayır. Bugünkü fiyatlar eşitse A(1), iki hisse fiyatının arasında olmalı."
   "Yani 104 ile 120 arasında."
4. "Neden? Aksini deneyelim: A(1) = 103 olsun."
   "Bankadan 100 dolar borç al, hisseyi al. Cebinden para çıkmadı."
   "Yarın borcun 103. Hisse 120 olursa 17 dolar kalır."
5. "Hisse düşse bile 104 eder; borcu öder, 1 dolar kalır."
   "Sermaye sıfır, zarar imkânsız, kâr kesin: bu arbitrajdır."
6. "Tersini deneyelim: A(1) = 125 olsun."
   "Bu kez hisseyi açığa sat, 100 doları tahvile yatır."
   "Yarın elinde 125 var; hisseyi en kötü 120'ye geri alırsın."
   "Yine kesin kâr: 5 ya da 21 dolar."
7. "İki durumda da bedava para var; piyasa buna izin vermez."
   "Sonuç: arbitraj yoksa risksiz getiri, aşağı ile yukarının arasındadır."

## Bölüm 3 · süre 57 sn

1. "Elinde birkaç hisse ve birkaç tahvil olsun. Buna portföy denir."
   "x adet hisse, y adet tahvil. Toplam değerine V diyoruz."
2. "Örnek: 40 hisse, her biri 70 dolar. 42 tahvil, her biri 100 dolar."
   "Bugünkü değer: 2800 + 4200 = 7000 dolar."
3. "Yarın tahvil kesin 115 olacak."
   "Hisse yüzde 65 olasılıkla 95, yüzde 35 olasılıkla 60."
   "Demek ki portföyün de iki olası değeri var: 8630 ya da 7230."
4. "Ne kadar kazandık? Bunu getiri (return) ölçer."
   "Getiri: kazancın, başlangıç değerine oranı."
   "İyi durumda yüzde 23, kötü durumda yüzde 3."
5. "Ortalamada ne beklemeliyiz?"
   "İki getiriyi olasılıklarıyla tart ve topla: beklenen getiri."
   "Sonuç yaklaşık yüzde 16."
6. "Ama ortalama her şeyi söylemez."
   "Gerçekleşen getiri ortalamadan ne kadar uzağa düşebilir?"
   "Bu saçılmanın ölçüsü standart sapmadır; finansta adı risk."
7. "Her sapmanın karesini al, olasılıkla tart, karekök al."
   "Bu portföyün riski yaklaşık yüzde 9,5."
8. "Tamamı tahvil olsaydı: getiri kesin yüzde 15, risk sıfır."
   "Daha yüksek beklenen getiri için risk üstlenmek gerekir."

## Bölüm 4 · süre 69 sn

1. "İki kişi bugün anlaşıyor: alışveriş ileride yapılacak."
   "Ama fiyat bugünden sabit. Bu fiyata F diyelim."
   "Bu anlaşmaya forward sözleşmesi (forward contract) denir."
2. "Almayı kabul eden taraf uzun pozisyondadır (long forward)."
   "Satmayı kabul eden taraf kısa pozisyondadır (short forward)."
   "Sözleşmeye girerken kimse kimseye para ödemez."
3. "Teslim günü hisse F'den pahalıysa uzun taraf kazanır: S(1) - F."
   "Ucuzsa kısa taraf kazanır: F - S(1)."
4. "Peki F'yi kim belirler? Rastgele seçilebilir mi?"
   "Deneyelim: hisse 35 dolar, faiz yüzde 8, forward fiyatı 39,20."
5. "Bugün 35 dolar borç al ve hisseyi al."
   "Aynı anda kısa forward sözleşmesine gir: hisseyi 39,20'ye satacaksın."
   "Cebinden hiç para çıkmadı."
6. "Teslim günü hisseyi ver, 39,20 doları al."
   "Borç faiziyle 35 çarpı 1,08 = 37,80 oldu; onu öde."
7. "Elinde 1,40 dolar kaldı. Risk yok, sermaye yok."
   "Bu arbitrajdır; demek ki 39,20 piyasada yaşayamaz."
8. "Kârı sıfırlayan tek fiyat: borcun büyüdüğü değer."
   "Arbitrajsız forward fiyatı: F = S(0)(1 + r) = 37,80."
T. (madde 8'den sonra; önceki hesap satırları söner, sonuç formülü üstte kalır)
   Ekran: `F > S(0)(1+r)` + yazi "borçla hisse al, kısa forward" + `\Rightarrow\; F - S(0)(1+r) > 0`
   Ekran: `F < S(0)(1+r)` + yazi "açığa sat, faize yatır, uzun forward" + `\Rightarrow\; S(0)(1+r) - F > 0`
   Ekran: `\Rightarrow\; F = S(0)\,(1+r)` (kutulu)
   "Nereden geliyor? F fazla yüksekse az önceki strateji kâr bırakır."
   "F fazla düşükse strateji ters döner: açığa sat, faize yatır, uzun forward al."
   "İki yönde de kâr kalmaması için tek seçenek eşitliktir."

## Bölüm 5 · süre 69 sn

1. "Forward bir zorunluluktu. Şimdi bir hak tanımlayalım."
   "Alım opsiyonu (call option): hisseyi ileride X fiyatından alma hakkı."
   "X'e kullanım fiyatı (strike price) denir. Burada X = 100."
2. "Yarın hisse 130 olursa: 100'e alır, 130'a satarsın. Kazanç 30."
   "Hisse 90 olursa hakkı kullanmazsın. Kazanç 0."
   "Opsiyonun yarınki değeri 30 ya da 0: buna getiri tablosu (payoff) denir."
3. "Soru: bu hakka bugün kaç dolar ödenir?"
   "İlginç olan şu: yukarı çıkma olasılığını bile bilmiyoruz."
4. "Fikir: opsiyonu taklit eden bir portföy kur."
   "x hisse ve y tahvil; yarın her iki durumda da opsiyon kadar etsin."
   "Buna replikasyon (replicating portfolio) denir."
5. "Yukarı durumda: 130x + 108y = 30."
   "Aşağı durumda: 90x + 108y = 0."
   "İki denklem, iki bilinmeyen."
6. "Taraf tarafa çıkar: 40x = 30, yani x = 0,75."
   "İkinci denklemden y = -0,625. Eksi işareti borç demek."
7. "Yani 0,75 hisse al, 62,5 dolar borçlan."
   "Sağlama: bu portföy yarın tam 30 ya da tam 0 ediyor."
8. "Yarın her durumda aynı değerdeler."
   "O hâlde bugün de aynı fiyatta olmalılar; yoksa arbitraj doğar."
   "Portföyün bugünkü maliyeti: 75 - 62,5 = 12,50."
9. "Opsiyonun fiyatı 12,50 dolar."
   "Dikkat: olasılık p hesaba hiç girmedi."

## Bölüm 6 · süre 72 sn

1. "Şimdi çok adımlı dünyaya geçelim: fiyat her gün değişiyor."
   "n anından m anına getiri: fiyat farkı bölü başlangıç fiyatı."
   "Bunu K(n,m) ile gösteriyoruz."
2. "Tek adımlık getiriye kısaca K(n) denir."
   "Fiyat her adımda (1 + K) ile çarpılır."
3. "Örnek: 100 dolar, önce yüzde 10 artıyor: 110."
   "Sonra yüzde 10 düşüyor: 99. Başladığımız yere dönmedik."
   "Toplam getiri sıfır değil, eksi yüzde 1."
4. "Çünkü getiriler toplanmaz, çarpılır."
   "1 + toplam getiri, tek adımlık (1 + K) çarpanlarının çarpımıdır."
5. "İspat tek satır: her çarpan, ardışık iki fiyatın oranıdır."
   "Her kesrin paydası bir öncekinin payını götürür."
   "Geriye yalnız son fiyat bölü ilk fiyat kalır."
6. "Çarpımı toplama çeviren araç logaritmadır."
   "Logaritmik getiri (logarithmic return): k = ln(S(m) / S(n))."
   "İki getiri arasındaki köprü: 1 + K = e üzeri k."
7. "Artık adımlar düz toplanır."
   "Sayılarla: 0,0953 - 0,1054 = -0,0101. Bu da ln 0,99."
T. (madde 7'nin içinde: "Artık adımlar düz toplanır." satırından hemen sonra, sayısal örnekten önce; blok bitince toplam formülü kutulanır)
   Ekran: `k(n,m) = \ln\dfrac{S(m)}{S(n)} = \ln\Big(\dfrac{S(n+1)}{S(n)}\cdots\dfrac{S(m)}{S(m-1)}\Big)`
   Ekran: `= \ln\dfrac{S(n+1)}{S(n)} + \cdots + \ln\dfrac{S(m)}{S(m-1)}`
   Ekran: `= k(n+1) + \cdots + k(m)`
   "Nereden geliyor? Toplam oran, tek adımlık oranların çarpımıydı."
   "Logaritma çarpımı toplama çevirir: ln(ab) = ln a + ln b."
   "Her terim, bir adımın logaritmik getirisidir."
8. "Hisse temettü (dividend) öderse, o da kazancın parçasıdır."
   "Logaritmik getiride paya eklenir."
9. "Son bir özellik: tek adımlık getiriler bağımsız olsun."
   "O zaman beklenen değer de çarpanlara ayrılır."
   "Logaritmik getirilerin beklenen değeri ise düz toplanır."

## Bölüm 7 · süre 77 sn

1. "Tek adımı gördük. Şimdi adımları art arda dizelim."
   "Ortaya çıkan yapı: binom ağacı modeli (binomial tree model)."
   "İki koşulla tanımlanır."
2. "Bir: her adımda hisse ya u kadar yükselir ya d kadar düşer."
   "Yükselme olasılığı p, düşme olasılığı 1-p; her adımda aynı."
   "Adımlar bağımsızdır: dünkü hareket bugünü etkilemez."
3. "İki: risksiz getiri r de her adımda aynıdır."
   "Arbitraj olmasın diye d < r < u. Bölüm 2'de gördük."
4. "Örnek: hisse 100 dolar, u yüzde 10, d eksi yüzde 5."
   "Bir adım sonra: 110 ya da 95."
5. "İkinci adımda dört yol var."
   "Ama yukarı-aşağı ile aşağı-yukarı aynı fiyata varır: 104,5."
   "Bu yüzden üç farklı fiyat var; ortadakine iki yol çıkar."
6. "Üçüncü adımda sekiz yol, ama yalnız dört fiyat."
   "Fiyatı yolun sırası değil, kaç kez yukarı gidildiği belirler."
7. "Genel kural: n adımda i kez yukarı, n-i kez aşağı."
   "Fiyat: S(0) çarpı (1+u) üzeri i çarpı (1+d) üzeri n-i."
8. "Bu fiyata kaç yol çıkar? n adımdan i tanesini seçme sayısı kadar."
   "Her yolun olasılığı p üzeri i çarpı (1-p) üzeri n-i."
   "İkisini çarp: fiyatın olasılığı binom dağılımıdır."
T. (madde 8'in içinde: "Bu fiyata kaç yol çıkar?" satırından hemen sonra; ağaç ve genel formül soluklaşır ya da geçici söner)
   Ekran: `n = 3,\; i = 2` ve yanında üç yol: `\uparrow\uparrow\downarrow`, `\uparrow\downarrow\uparrow`, `\downarrow\uparrow\uparrow` (yukarı ok YESIL, aşağı ok KIRMIZI)
   Ekran: her yolun olasılığı `p\cdot p\cdot(1-p) = p^{2}(1-p)`
   Ekran: `\binom{3}{2} = 3 \;\Rightarrow\; P = 3\,p^{2}(1-p)`
   "Nereden geliyor? Küçük bir örnek: üç adımda iki yukarı."
   "Üç farklı sıra var; her sıranın olasılığı aynı: p kare çarpı (1-p)."
   "Sıra sayısı 3'ün 2'lisi, yani 3. Olasılıklar toplanır: 3 p kare (1-p)."
9. "On adım sonra on bir olası fiyat var."
   "Ortadakiler olası, uçlar nadir: çan eğrisi şimdiden görünüyor."

## Bölüm 8 · süre 82 sn

1. "Ağaçta n adım ilerledik. Ortalamada fiyat nereye varır?"
   "Yani beklenen fiyat E(S(n)) nedir?"
2. "Fiyat, (1 + K) çarpanlarının çarpımıydı."
   "Getiriler bağımsız; beklenen değer çarpanlara dağılır."
   "Sonuç: S(0) çarpı (1 + E(K)) üzeri n."
3. "Aynı parayı bankaya koysaydık: S(0) çarpı (1 + r) üzeri n."
   "İki formül aynı biçimde. Fark tek sayıda: E(K) ile r."
4. "E(K) tek adımda: p·u + (1-p)·d."
   "Bu, d ile u arasında bir denge noktasıdır; ağırlığı p belirler."
5. "p büyükse nokta u'ya yaklaşır: hisse ortalamada bankayı yener."
   "p küçükse nokta d'ye kayar: banka kazanır."
6. "Arada özel bir p var: nokta tam r'nin üstüne oturur."
   "Orada hissenin beklenen getirisi faize eşittir: E(K) = r."
   "Bu olasılığa risk-nötr olasılık denir; p yıldız ile gösterilir."
7. "Bulmak kolay: p·u + (1-p)·d = r denklemini çöz."
   "p yıldız = (r - d) / (u - d). Örnekte 2/3."
T. (madde 7'nin içinde: denklem yazıldıktan sonra, kutulu sonuçtan önce; son satır kutulu p yıldız formülüne dönüşür)
   Ekran: `p_*\,u + d - p_*\,d = r`
   Ekran: `p_*\,(u - d) = r - d`
   Ekran: `p_* = \dfrac{r - d}{u - d}`
   "Nereden geliyor? Parantezi aç: p·u + d - p·d = r."
   "p'li terimleri bir araya topla: p çarpı (u - d) = r - d."
   "İki yanı (u - d)'ye böl."
8. "Dikkat: bu, hissenin gerçek yükselme olasılığı değildir."
   "Fiyatlama için kullanılan bir hesap aracıdır."
   "Bölüm 5'te p'nin kaybolmasının sebebi bu: fiyatı p yıldız belirler."
T. (madde 8'den sonra; ekran temizlenir; blok başlığı "sınama: bölüm 5'teki opsiyon")
   Ekran: `u = 0{,}30,\quad d = -0{,}10,\quad r = 0{,}08`
   Ekran: `p_* = \dfrac{0{,}08 - (-0{,}10)}{0{,}30 - (-0{,}10)} = 0{,}45`
   Ekran: `C(0) = \dfrac{p_*\cdot 30 + (1-p_*)\cdot 0}{1 + r} = \dfrac{13{,}5}{1{,}08} = 12{,}50` (sonuç kutulu)
   "Sınayalım. Bölüm 5'teki opsiyonda u yüzde 30, d eksi yüzde 10, r yüzde 8."
   "p yıldız = 0,18 bölü 0,40 = 0,45."
   "Getiri tablosunun risk-nötr ortalaması 13,5; bugüne indir: 12,50."
   "Replikasyonla bulduğumuz fiyatın aynısı. Genel kural budur."

## Bölüm 9 · süre 82 sn

1. "p yıldızı gerçek olasılığın yerine koyalım: risk-nötr dünya."
   "Orada hissenin beklenen fiyatı tam banka hesabı gibi büyür."
2. "Daha güçlüsü de doğru."
   "Bugünkü fiyatı biliyorsan, yarınki beklenen fiyat bugünkü çarpı 1 + r."
   "Buna koşullu beklenen değer (conditional expectation) denir."
3. "İspat: bugünkü fiyat x olsun."
   "Yarın ya x(1+u) ya x(1+d)."
   "Risk-nötr ortalaması x(1+r) eder; p yıldız tam bunu sağlar."
T. (madde 3'ün içinde: ortalama denklemi yazıldıktan sonra; eski "gerekçe" satırının yerine geçer)
   Ekran: `p_*\,x(1+u) + (1-p_*)\,x(1+d) = x\,\big(1 + p_*u + (1-p_*)d\big)`
   Ekran: `p_*u + (1-p_*)d = r` (TURUNCU; ilk satırdaki aynı ifade Indicate)
   Ekran: `= x\,(1 + r)`
   "Nereden geliyor? x'i paranteze al; olasılıkların toplamı 1 eder."
   "İçeride kalan toplam, p yıldızın tanımı gereği r'dir."
   "Sonuç: x çarpı (1 + r)."
4. "Sayılarla görelim: u yüzde 40, d eksi yüzde 10, r yüzde 10."
   "Risk-nötr olasılık: 0,2 bölü 0,5 = 2/5."
5. "Hisse ilk adımda 140'a çıktı diyelim."
   "Buradan ya 196'ya ya 126'ya gider."
   "Beklenen değer: 2/5 çarpı 196 artı 3/5 çarpı 126 = 154."
6. "Kısa yoldan: 140 çarpı 1,1 = 154. Aynı sonuç."
7. "Şimdi paranın zaman değerini temizleyelim."
   "n adım sonraki fiyatı (1+r) üzeri n'ye böl: iskontolu fiyat."
8. "İskontolu fiyatın beklenen değeri hiç değişmez."
   "Yarının ortalaması, bugünün kendisidir."
   "Sağlama: 154 bölü 1,21 ile 140 bölü 1,1 aynı: 127,27."
T. (madde 8'in içinde: kutulu martingale eşitliğinden sonra, sayısal sağlamadan önce; ağaç soluklaşır ya da geçici söner)
   Ekran: `E_*\big(\tilde{S}(n+1) \mid S(n)\big) = \dfrac{E_*\big(S(n+1) \mid S(n)\big)}{(1+r)^{n+1}}`
   Ekran: `= \dfrac{S(n)\,(1+r)}{(1+r)^{n+1}}`
   Ekran: `= \dfrac{S(n)}{(1+r)^{n}} = \tilde{S}(n)`
   "Nereden geliyor? Payda sabit bir sayıdır; beklentinin dışına çıkar."
   "Paydaki beklentiyi az önce bulduk: S(n) çarpı (1 + r)."
   "Bir (1 + r) sadeleşir; geriye bugünkü iskontolu fiyat kalır."
9. "Bu özelliğe martingale denir: adil oyun."
   "Ortalamada ne kazanırsın ne kaybedersin."
   "Bu yüzden p yıldızın diğer adı martingale olasılığıdır."

## Bölüm 10 · süre 88 sn

1. "Ağaçta zaman adım adım ilerliyordu."
   "Gerçek piyasada fiyat günde binlerce kez değişir."
   "O hâlde adımı küçültelim: bir birim zamanı N parçaya böl."
   "Her adımın süresi tau = 1/N. Sonra N'yi sonsuza göndereceğiz."
2. "Logaritmik getiriyle çalışacağız, çünkü adımlar toplanıyor."
   "Her adımda yarı yarıya iki değerden birini alsın."
3. "Bir birim zamandaki toplam getirinin ortalamasına m diyelim."
   "Varyansına da sigma kare."
   "Toplam N bağımsız adımdan oluşur; ortalama ve varyans N katına çıkar."
4. "Tersinden: tek adımın ortalaması m·tau."
   "Tek adımın standart sapması sigma·kök tau."
   "Yani her adım: m·tau artı ya da eksi sigma·kök tau."
T. (madde 4'ün içinde: oklarla inen iki sonucun yerine geçer; m ve sigma kare formülleri üstte kalır; blok bitince kutulu k(n) satırı gelir)
   Ekran: `m = N\,E(k(n)) \;\Rightarrow\; E(k(n)) = \dfrac{m}{N} = m\tau`
   Ekran: `\sigma^{2} = N\,\mathrm{Var}(k(n)) \;\Rightarrow\; \mathrm{Var}(k(n)) = \dfrac{\sigma^{2}}{N} = \sigma^{2}\tau`
   Ekran: `\sqrt{\mathrm{Var}(k(n))} = \sigma\sqrt{\tau}`
   "Nereden geliyor? İki yanı N'ye böl; 1/N zaten tau."
   "Varyans için de aynısı: sigma kare çarpı tau."
   "Standart sapma varyansın kareköküdür: sigma çarpı kök tau."
   "Yarı yarıya iki değer alan değişken, ortalamadan tam bir standart sapma uzaktadır."
5. "Kesin kısmı ve rastgele kısmı ayıralım."
   "ksi(n): yarı yarıya artı ya da eksi kök tau. Yazı tura gibi."
   "m·tau kısmına sürüklenme (drift) denir."
6. "Yazı turaları art arda topla: w(n)."
   "Her adımda bir yukarı ya da bir aşağı."
   "Buna simetrik rastgele yürüyüş (symmetric random walk) denir."
7. "Logaritmik getiriler toplandığı için fiyat kapalı biçimde yazılır."
   "S(t) = S(0) çarpı e üzeri (m·t + sigma·w(t))."
T. (madde 7'nin içinde: ilk anlatım satırından sonra, kutulu formülden önce; yürüyüş grafiği küçülüp üstte kalır ya da soluklaşır; blok bitince kutulu S(t) gelir)
   Ekran: `\ln\dfrac{S(t)}{S(0)} = k(1) + k(2) + \cdots + k(n)`
   Ekran: `= n\,m\tau + \sigma\,\big(\xi(1) + \cdots + \xi(n)\big)`
   Ekran: `= m\,t + \sigma\,w(t)`
   "Nereden geliyor? Toplam logaritmik getiri, adımların toplamıdır."
   "Her adım m·tau + sigma·ksi. n tane m·tau, m·t eder; çünkü t = n·tau."
   "ksi'lerin toplamı yürüyüşün kendisidir: w(t)."
   "İki yanın üstelini al: fiyat formülü çıkar."
8. "Şimdi N'yi büyütelim: 4, 16, 64, 256."
   "Adımlar küçülür ve sıklaşır."
   "Yol, borsa grafiğine benzeyen tanıdık bir şekle yakınsar."

## Bölüm 11 · süre 84 sn

1. "Rastgele yürüyüşün t anındaki değeri bir toplamdır."
   "Çok sayıda, küçük, bağımsız adımın toplamı."
2. "Böyle toplamlar için güçlü bir teorem var:"
   "merkezi limit teoremi (central limit theorem)."
   "Bağımsız, aynı dağılımlı çok sayıda değişkenin toplamı normale yaklaşır."
   "Bizim adımlar ölçeklenince artı-eksi 1: ortalama 0, varyans 1."
3. "Görelim: t = 1 anında yürüyüş nerelerde olabilir?"
   "N = 4 için beş olası değer; yükseklik olasılığı gösterir."
4. "N = 16: çubuklar sıklaşıyor."
   "N = 64: şekil artık çan eğrisi."
   "Turuncu eğri standart normal yoğunluk; çubuklar tam üstüne oturuyor."
5. "N sonsuza giderken yürüyüş bir limit sürece yakınsar."
   "Adı Wiener süreci (Wiener process), ya da Brown hareketi."
   "t anındaki değeri: W(t) = kök t çarpı standart normal X."
T. (madde 5'in içinde: limit satırı ve etiketi göründükten sonra; limit satırı üste çekilir, blok altında kurulur)
   Ekran: `w_N(t) = \dfrac{x(1) + \cdots + x(Nt)}{\sqrt{N}}`
   Ekran: `= \sqrt{t}\,\cdot\,\dfrac{x(1) + \cdots + x(Nt)}{\sqrt{Nt}}`
   Ekran: `\longrightarrow\; \sqrt{t}\,X`
   "Kök t nereden geliyor? t anına kadar N·t adım atıldı; her biri artı-eksi 1 bölü kök N."
   "Paydayı kök (N·t) yapmak için dışarı kök t çıkar."
   "Kalan kesir, merkezi limit teoremindeki kesrin aynısıdır: normale gider."
6. "Wiener sürecinin beş özelliği var."
   "Sıfırdan başlar; ortalaması sıfır; varyansı t."
   "Artışları bağımsızdır; değeri normal dağılır."
T. (madde 6'nın içinde: tablo tamamlandıktan sonra; tablo soluklaşır, tek satırlık blok ortada; sonra blok söner, tablo geri gelir; blok başlığı "varyans neden t?")
   Ekran: `\mathrm{Var}(w_N(t)) = Nt \cdot \dfrac{1}{N} = t` (Nt'nin altında yazi "adım sayısı", 1/N'nin altında yazi "bir adımın varyansı")
   "Varyans neden t? N·t bağımsız adım var; her birinin varyansı 1/N."
   "Bağımsız adımların varyansları toplanır: N·t çarpı 1/N = t."
7. "İlk dördünü rastgele yürüyüş de taşır."
   "Fark: W(t) her an tanımlıdır ve tam normaldir."
8. "Fiyata dönelim: üste artık W(t) yazıyoruz."
   "ln S(t) normal dağılır; S(t)'nin dağılımına lognormal denir."
   "Sigma'ya oynaklık (volatility) denir: fiyat ne kadar sallanıyor?"

## Bölüm 12 · süre 55 sn

1. "Son adım: fiyatın küçük bir sürede ne kadar değiştiğini yazalım."
   "Bir adımda fiyat e üzeri k ile çarpılır; k = m·tau + sigma·ksi."
2. "k çok küçük. Küçük x için e üzeri x'i açabiliriz."
   "Yaklaşık 1 + x + x kare bölü 2."
3. "Kare terimini açalım: üç parça çıkar."
   "Kilit nokta sonuncuda: ksi artı ya da eksi kök tau'ydu."
   "Karesi her zaman tam tau'dur. Rastgelelik kayboldu."
4. "İlk iki parça tau'dan çok daha hızlı küçülür; atarız."
   "Geriye sigma kare tau kalır."
5. "Yerine koy. Klasik analizde kare terimi hep atılırdı."
   "Burada atılamıyor: fazladan yarım sigma kare doğuyor."
6. "Oranı fiyat farkına çevir: iki yanı S(t) ile çarp."
   "ksi, yürüyüşün bir adımlık artışıdır."
7. "Şimdi limite geç: tau, dt olur."
   "Yürüyüşün artışı, Wiener sürecinin artışı dW olur."
   "Elde edilen: stokastik diferansiyel denklem."
8. "Birinci terim sürüklenme: fiyatın kesin eğilimi."
   "İkinci terim rastgele sarsıntı; büyüklüğünü sigma belirler."
   "Çözümünü zaten biliyoruz: bölüm 11'deki formül."
9. "Bu denklem Black-Scholes modelinin başlangıç noktasıdır."
   "Dersin ikinci yarısı buradan devam eder."

## Bölüm 13 · süre 67 sn

1. "Şimdi çıkmış sorular. İlki 2021 vizesinden."
   "Üç adımlı binom ağacı: S(0) = 110, u = 0,2, d = -0,1."
   "Faiz r = 0,1; gerçek yükselme olasılığı p = 0,4. Üç şık var."
2. "a şıkkı: ağacı çiz."
   "Yukarı gidince fiyat 1,2 ile, aşağı gidince 0,9 ile çarpılır."
   "110'dan 132 ve 99. Sonra 158,4; 118,8; 89,1."
3. "Üçüncü adımda dört fiyat: 190,08; 142,56; 106,92; 80,19."
4. "b şıkkı: S(3)'ün 110'dan büyük olma olasılığı."
   "110'u geçen yalnız ilk iki fiyat."
5. "190,08'e tek yol çıkar: üç kez yukarı. Olasılık p küp = 0,064."
   "142,56 için iki yukarı, bir aşağı gerekir."
   "Bunun üç farklı sırası var: 3 çarpı p kare çarpı (1-p) = 0,288."
6. "Topla: 0,064 + 0,288 = 0,352."
   "İki basamakla cevap 0,35."
7. "c şıkkı: yıldıza dikkat. Risk-nötr beklenen değer soruluyor."
   "S(2) = 89,1 verilmiş. Martingale özelliği: bugünkü fiyat çarpı 1 + r."
   "89,1 çarpı 1,1 = 98,01."
8. "Sağlama, uzun yoldan: p yıldız = 0,2 bölü 0,3 = 2/3."
   "2/3 çarpı 106,92 artı 1/3 çarpı 80,19: yine 98,01."
   "Tuzak: yıldızlı beklentide gerçek olasılık 0,4 kullanılmaz."

## Bölüm 14 · süre 67 sn

1. "İkinci soru, yine 2021 vizesinden."
   "Tahvil 100, 110, 121. Hisse dört senaryodan birini izliyor."
   "Bu ağaç birleşmiyor: her düğümün kendi iki dalı var."
2. "a şıkkı: her senaryonun risk-nötr olasılığını bul."
   "b şıkkı: bu piyasada arbitraj var mı?"
3. "Önce faiz: tahvil her adımda 1,1 ile çarpılıyor, r = 0,1."
   "Kural: her düğümde beklenen fiyat, fiyat çarpı 1,1 olmalı."
4. "Kökten başla: 120p + 80(1-p) = 110."
   "Buradan p = 0,75. Sıfır ile bir arasında; sorun yok."
5. "120 düğümü: beklenen fiyat 120 çarpı 1,1 = 132 olmalı."
   "130q + 90(1-q) = 132. Çöz: q = 1,05."
   "Olasılık 1'den büyük olamaz. Bir şeyler ters."
6. "80 düğümü: beklenen fiyat 88 olmalı."
   "82s + 70(1-s) = 88. Çöz: s = 1,5. Daha da kötü."
7. "Senaryo olasılığı, yol üstündeki dalların çarpımıdır."
   "Dördünden ikisi negatif çıkıyor."
   "Cevap a: geçerli bir risk-nötr olasılık yoktur."
8. "Sebebi ağaçta görünüyor: 120'den sonra hisse 130 ya da 90."
   "İkisi de 132'nin altında. Hisse en iyi durumda bile bankaya yeniliyor."
   "Bölüm 2'deki koşul bozuldu: A(1), iki fiyatın arasında değil."
9. "Cevap b: arbitraj var."
   "1 anında hisseyi 120'ye açığa sat, parayı tahvile yatır: 132 olur."
   "Hisseyi en kötü 130'a geri alırsın; en az 2 dolar kalır."

## Bölüm 15 · süre 59 sn

1. "Üçüncü soru bir ödevden."
   "Çeyreklik getiriler bağımsız ve aynı dağılımlı."
   "Üç çeyreğin beklenen getirisi yüzde 33,1. Çeyreklik ve yıllık kaç?"
2. "Bölüm 6'yı hatırla: bağımsızlıkta beklenen değer çarpanlara ayrılır."
   "Üç çeyrek, üç eşit çarpan."
3. "1,331 = (1 + E(K)) üzeri 3."
   "Küp kök al: 1,1. Çeyreklik beklenen getiri yüzde 10."
4. "Yıl dört çeyrek: 1,1 üzeri 4 = 1,4641."
   "Yıllık beklenen getiri yüzde 46,41. Yüzde 40 değil: getiriler çarpılır."
5. "Son soru sözel: Wiener süreci ile rastgele yürüyüş."
   "İki benzerlik yazın."
6. "Bölüm 11'deki tablodan: ikisi de sıfırdan başlar."
   "İkisinin de ortalaması sıfır, varyansı t."
   "İkisinde de artışlar bağımsız. Herhangi ikisi yeter."
7. "Toparlayalım. Her şey tek ilkeden çıktı: arbitraj yok."
   "Replikasyon bize fiyatı verdi; p yıldız hesabı kısalttı."
   "Martingale: iskontolu fiyat, risk-nötr dünyada adil oyundur."
   "Yani fiyat, risk-nötr beklenen değerin bugüne indirgenmişidir."
8. "Adımları küçülttük: ağaç, sürekli bir sürece dönüştü."
   "Aynı fikir, daha küçük adımlar. Devamı: Black-Scholes."
