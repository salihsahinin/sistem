# Finansal matematik filmi v1: senaryo (MAT 471E, hafta 1-5 + çıkmış sorular)

Kaynak: ders notları 1-5 (el yazısı taramalar, depo dışı `C:\sistem\ders-veri\mat471e`), 2021 vize soruları 1, 2b, 4 ve 2021 ödev 1 soru 1. Toplam hedef süre yaklaşık 15 dakika.

## Ortak

Gösterim film boyunca sabittir:

- `A(n)`: risksiz varlığın (tahvil, banka mevduatı) n anındaki fiyatı. Renk `SARI`.
- `S(n)`: riskli varlığın (hisse senedi) n anındaki fiyatı. Renk `MAVI`.
- `r`: bir adımlık risksiz getiri; `A(1) = A(0)(1 + r)`. Renk `SARI`.
- `K(n)`: hissenin n. adımdaki getirisi; iki değer alır: `u` (yukarı, `YESIL`) ve `d` (aşağı, `KIRMIZI`).
- `p`: yukarı hareketin gerçek olasılığı; `p_*`: risk-nötr olasılık. Renk `MOR`.
- `E(.)`: beklenen değer; `E_*(.)`: risk-nötr olasılıkla beklenen değer.
- Portföy: `x` adet hisse, `y` adet tahvil; değeri `V(n) = x S(n) + y A(n)`.

Anlatım cümleleri tırnak içindedir; `/` işareti satır sonudur. "Görsel" satırları ne gösterileceğini söyler. Her bölümün başındaki "Girdi" satırındaki sayılar dışındaki tüm sayılar Python ile hesaplanır; senaryoda yazan sonuçlar denetim içindir.

---

## Bölüm 1 · Piyasa ve model varsayımları · hafta 1 · hedef 50 sn

Sınıf `Bolum1`, `BASLIK = "Piyasa ve model"`, `HAFTA = "hafta 1"`.

1. "Bu filmde tek bir soruyu izleyeceğiz: belirsiz bir geleceğe bugün nasıl fiyat biçilir?"
   Görsel: ortada tek bir mavi fiyat noktası `100`; sağa doğru birkaç soluk, titrek olası yol yelpaze gibi açılır (sabit tohumlu rastgele yürüyüş, 5-6 yol).
2. "Piyasada iki tür menkul kıymet (security) vardır."
   Görsel: yelpaze söner; üstte `yazi("menkul kıymet (security)")`, altında ikiye ayrılan iki ok.
3. "Risksiz olanın yarınki değeri bugünden bellidir: banka mevduatı, tahvil (bond)."
   Görsel: sol dal sarı: etiket "risksiz (risk-free)", altında `A(0) \to A(1)` düz, tek ok; küçük etiketler "mevduat", "tahvil".
4. "Riskli olanın yarınki değeri belli değildir: hisse senedi (stock), döviz, altın, emtia."
   Görsel: sağ dal mavi: etiket "riskli (risky)", altında `S(0)` noktasından iki yöne ayrılan çatal; küçük etiketler "hisse", "döviz", "altın", "emtia".
5. "Gerçek dünya karmaşık. Matematik modeli kurmak için altı sadeleştirme kabul ederiz."
   Görsel: ekran temizlenir; altı kısa madde `LaggedStart` ile iki sütunda belirir, her biri numaralı:
   1 rastgelelik (randomness) · 2 fiyatlar pozitif (positivity) · 3 bölünebilirlik, likidite, açığa satış (divisibility, liquidity, short selling) · 4 ödeme gücü (solvency) · 5 kesikli fiyat birimi (discrete unit prices) · 6 arbitraj yok (no-arbitrage)
6. "Altıncısı dersin belkemiği: sıfır sermayeyle, risksiz kâr yoktur. Buna arbitraj yok ilkesi denir."
   Görsel: altıncı madde `TURUNCU` kutuyla çerçevelenir, diğerleri solar.

---

## Bölüm 2 · Tek adımlı binom modeli · hafta 1 · hedef 60 sn

Sınıf `Bolum2`, `BASLIK = "Tek adımlı binom modeli"`, `HAFTA = "hafta 1"`.
Girdi: `S(0) = A(0) = 100`, `S^u = 120`, `S^d = 104`.

1. "En basit model: tek adım, iki olasılık. Hisse ya yukarı gider ya aşağı."
   Görsel: solda `Agac([[100],[120,104]])` mavi; dallarda `p` ve `1-p`. Üst düğümün yanında yeşil `S^u`, alt düğümün yanında kırmızı `S^d` etiketi.
2. "Tahvil ise tek yoldan gider: A(0) bugünkü, A(1) yarınki fiyatı."
   Görsel: ağacın altında (ya da sağında) sarı düz ok: `100 \to A(1)`.
3. "Önerme: bugünkü fiyatlar eşitse, A(1) iki hisse fiyatının arasında olmak zorundadır."
   Görsel: sağda formül `S(0) = A(0) \;\Rightarrow\; S^d < A(1) < S^u`, renkli. Altında düşey bir sayı ekseni (100 ile 125 arası): 104 kırmızı çentik, 120 yeşil çentik, aradaki bölge soluk sarı bant.
4. "Neden? A(1) = 103 olsaydı: 100 dolar borç al, hisseyi al."
   Görsel: eksende sarı bir nokta 103'e (bandın altına) iner. Yanda iki satır hesap belirir: `120 - 103 = +17`, `104 - 103 = +1` (ikisi de yeşil).
5. "Hisse düşse bile borcu öder, üstüne para kalır. Sermaye sıfır, kayıp imkânsız: bu arbitrajdır."
   Görsel: iki sonuç `Indicate`; yanlarına `yazi("arbitraj")` kırmızı etiket.
6. "A(1) = 125 olsaydı tersi: hisseyi açığa sat, parayı tahvile yatır."
   Görsel: sarı nokta 125'e (bandın üstüne) çıkar; hesap satırları `125 - 120 = +5`, `125 - 104 = +21` olarak dönüşür.
7. "Arbitraj yoksa, risksiz getiri her zaman aşağı ile yukarı arasındadır."
   Görsel: nokta bandın içine (ör. 110) döner, hesap satırları söner; önerme formülü `kutu()` ile çerçevelenir.

Denetim sayıları: 17, 1, 5, 21.

---

## Bölüm 3 · Portföy, getiri ve risk · hafta 1 · hedef 60 sn

Sınıf `Bolum3`, `BASLIK = "Portföy, getiri, risk"`, `HAFTA = "hafta 1"`.
Girdi: `A(0) = 100`, `A(1) = 115`, `S(0) = 70`, `S(1) = 95` (olasılık 0,65) ya da `60` (olasılık 0,35); `x = 40`, `y = 42`.

1. "Portföy: x adet hisse ve y adet tahvil. Değeri V ile gösterilir."
   Görsel: `V(n) = x\,S(n) + y\,A(n)` (x, S mavi; y, A sarı). Altında tanım etiketi "portföy (portfolio)".
2. "Örnek: 40 hisse, 42 tahvil. Bugünkü değer 7000 dolar."
   Görsel: `V(0) = 40 \cdot 70 + 42 \cdot 100 = 7000`.
3. "Yarın iki olasılık var; portföyün de iki değeri olur."
   Görsel: solda küçük `Agac([[7000],[8630,7230]])`, dallarda `0{,}65` ve `0{,}35`. Düğümlerin yanında küçük açılım: `40 \cdot 95 + 42 \cdot 115`, `40 \cdot 60 + 42 \cdot 115`.
4. "Getiri (return): kazancın başlangıç değerine oranı."
   Görsel: `K_V = \dfrac{V(1) - V(0)}{V(0)}`; ağacın uç düğümlerinin yanına iki değer: `0{,}23` (yeşil) ve `0{,}03`.
5. "Beklenen getiri: iki değerin olasılıklarla tartılmış ortalaması."
   Görsel: `E(K_V) = 0{,}65 \cdot 0{,}2329 + 0{,}35 \cdot 0{,}0329 = 0{,}1629`; sonuç `\approx \%16` olarak kutulanır.
6. "Risk: getirinin standart sapması. Getiri ortalamadan ne kadar saçılıyor?"
   Görsel: yatay sayı doğrusu (0 ile 0,30): iki nokta 0,03 ve 0,23, olasılıkla orantılı büyüklükte; ortada mor çentik `E(K_V)`; noktalardan ortalamaya iki yönlü oklar.
7. "Bu portföyde risk yaklaşık yüzde 9,5."
   Görsel: `\sigma_V = \sqrt{0{,}65\,(0{,}2329 - 0{,}1629)^2 + 0{,}35\,(0{,}0329 - 0{,}1629)^2} \approx 0{,}095`; kutu.
8. "Tamamı tahvil olsaydı risk sıfır, getiri yüzde 15 olurdu. Risk, getirinin bedelidir."
   Görsel: sayı doğrusunda iki nokta tek noktaya (0,15) çöker, oklar kaybolur; yanında `\sigma = 0`.

Denetim sayıları: 8630, 7230, 0,2329, 0,0329, 0,1629, 0,0954. Not: ders notunda risk 0,05 yazıyor; doğru hesap 0,0954. Filmde hesaplanan değer kullanılır.

---

## Bölüm 4 · Forward sözleşmesi · hafta 2 · hedef 60 sn

Sınıf `Bolum4`, `BASLIK = "Forward sözleşmesi"`, `HAFTA = "hafta 2"`.
Girdi: `A(0) = 100`, `A(1) = 108`, `S(0) = 35`, forward fiyatı `F = 39{,}20`.

1. "Forward sözleşmesi: riskli bir varlığı ileride, bugün sabitlenen F fiyatından alma ya da satma anlaşması."
   Görsel: yatay zaman çizgisi, iki nokta: `0` (etiket "bugün: F sabitlenir") ve `1` (etiket "teslim tarihi (delivery date)"). Üstte tanım etiketi "forward sözleşmesi (forward contract)".
2. "Almayı kabul eden uzun pozisyondadır (long forward); satmayı kabul eden kısa pozisyonda (short forward)."
   Görsel: zaman çizgisinin altında iki kart: "uzun (long): F öder, hisseyi alır" · "kısa (short): hisseyi verir, F alır".
3. "Uzun taraf S(1) > F ise kazanır; kısa taraf S(1) < F ise."
   Görsel: kartların altında `S(1) - F` (yeşil, uzun) ve `F - S(1)` (kısa). Küçük grafik gerekmez.
4. "Peki F rastgele seçilebilir mi? Hisse 35 dolar, faiz yüzde 8, forward fiyatı 39,20 olsun."
   Görsel: ekran temizlenir; üstte veriler: `S(0) = 35`, `r = 8\%`, `F = 39{,}20`. Altında boş zaman çizgisi 0 ve 1.
5. "Bugün: 35 dolar borç al, hisseyi al, kısa forward sözleşmesine gir. Cebinden para çıkmaz."
   Görsel: 0 noktasının altında üç satır sırayla: `+35` (borç, sarı), `-35` (hisse alımı, mavi), "kısa forward" ; altında toplam `0`.
6. "Teslim günü: hisseyi 39,20'ye teslim et, borcu faiziyle 37,80 olarak öde."
   Görsel: 1 noktasının altında: `+39{,}20`, `-35 \cdot 1{,}08 = -37{,}80`.
7. "Kalan 1,40 dolar risksiz kârdır. Demek ki bu F fiyatı piyasada yaşayamaz."
   Görsel: `39{,}20 - 37{,}80 = 1{,}40` yeşil, kutu; yanında kırmızı "arbitraj".
8. "Arbitrajsız forward fiyatı, bugünkü fiyatın faizle büyümüş hâlidir."
   Görsel: `F = S(0)\,(1 + r) = 35 \cdot 1{,}08 = 37{,}80`; kutu.

Denetim sayıları: 37,80 ve 1,40.

---

## Bölüm 5 · Alım opsiyonu ve replikasyon · hafta 2 · hedef 70 sn

Sınıf `Bolum5`, `BASLIK = "Opsiyon fiyatlama: replikasyon"`, `HAFTA = "hafta 2"`.
Girdi: `A(0) = 100`, `A(1) = 108`, `S(0) = 100`, `S(1) = 130` ya da `90`, kullanım fiyatı `X = 100`.

1. "Alım opsiyonu (call option): hisseyi ileride X fiyatından alma hakkı. Hak, zorunluluk değil."
   Görsel: tanım etiketi "alım opsiyonu (call option)"; altında `X = 100` ve etiket "kullanım fiyatı (strike price)".
2. "Hisse 130 olursa hakkı kullanır, 30 kazanırsın. 90 olursa kullanmazsın: sıfır."
   Görsel: solda mavi `Agac([[100],[130,90]])`; sağında aynı hizada turuncu ağaç `Agac([["C(0)=?"],[30,0]])`. Üstlerinde küçük etiketler "hisse S", "opsiyon C". 130'dan 30'a `130 - 100` oku.
3. "Bu getiri tablosuna (payoff) bugün kaç dolar ödenir? Olasılığı bile bilmiyoruz."
   Görsel: `C(0)=?` düğümü `Indicate`.
4. "Fikir: aynı getiriyi hisse ve tahville taklit et. x hisse, y tahvil."
   Görsel: ağaçlar küçülüp yukarı çekilir; altta `x\,S(1) + y\,A(1) = C(1)`; tanım etiketi "replikasyon (replicating portfolio)".
5. "İki durum, iki denklem, iki bilinmeyen."
   Görsel: iki satır: `130\,x + 108\,y = 30` ve `90\,x + 108\,y = 0`.
6. "Taraf tarafa çıkar: 40x = 30. Yani x = 0,75; ikinci denklemden y = -0,625."
   Görsel: denklemler `40\,x = 30` satırına dönüşür; sonra `x = 0{,}75` (mavi) ve `y = -0{,}625` (sarı).
7. "Yani 0,75 hisse al, 62,5 dolar borçlan. Bu portföy yarın tam opsiyon kadar eder."
   Görsel: turuncu ağacın uç düğümlerinin yanında doğrulama: `0{,}75 \cdot 130 - 0{,}625 \cdot 108 = 30`, `0{,}75 \cdot 90 - 0{,}625 \cdot 108 = 0`; yeşil onay işareti (küçük `Text("✓")` yerine yeşil nokta ya da `Indicate` kullan).
8. "Yarın aynı değerdeyse, bugün de aynı fiyatta olmalı. Yoksa arbitraj doğar."
   Görsel: `C(0) = x\,S(0) + y\,A(0) = 0{,}75 \cdot 100 - 0{,}625 \cdot 100 = 12{,}50`.
9. "Opsiyonun fiyatı 12,50 dolar. Dikkat: olasılık p hiç kullanılmadı."
   Görsel: turuncu ağacın kökü `C(0)=?` yerine `12{,}5` olur; kutu.

Denetim sayıları: x = 0,75, y = -0,625, C(0) = 12,50.

---

## Bölüm 6 · Getiri ve logaritmik getiri · hafta 2-3 · hedef 65 sn

Sınıf `Bolum6`, `BASLIK = "Getiri ve logaritmik getiri"`, `HAFTA = "hafta 2-3"`.
Girdi: fiyat dizisi `S(0) = 100`, `S(1) = 110`, `S(2) = 99`.

1. "Çok adımlı dünyaya geçelim. Hissenin n anından m anına getirisi K(n,m) ile gösterilir."
   Görsel: yatay zaman ekseninde üç mavi nokta: 100, 110, 99 (yükseklik fiyatla orantılı), aralarında çizgi. Üstte `K(n,m) = \dfrac{S(m) - S(n)}{S(n)}`; etiket "getiri (rate of return)".
2. "Tek adımlık getiri K(n) ile yazılır. Fiyat her adımda 1 + K ile çarpılır."
   Görsel: `S(n) = S(n-1)\,(1 + K(n))`. Grafikte iki adımın üstüne `\times 1{,}10` (yeşil) ve `\times 0{,}90` (kırmızı).
3. "Yüzde 10 artış, sonra yüzde 10 düşüş: toplam getiri sıfır değil, eksi yüzde 1."
   Görsel: `1{,}10 \cdot 0{,}90 = 0{,}99`; `K(0,2) = -0{,}01`. 100 ile 99 arasına kesikli yatay çizgi.
4. "Getiriler toplanmaz, çarpılır."
   Görsel: önerme: `1 + K(n,m) = (1 + K(n+1))(1 + K(n+2)) \cdots (1 + K(m))`; kutu.
5. "İspat tek satır: her kesrin paydası bir öncekinin payını götürür."
   Görsel: `\dfrac{S(n+1)}{S(n)} \cdot \dfrac{S(n+2)}{S(n+1)} \cdots \dfrac{S(m)}{S(m-1)} = \dfrac{S(m)}{S(n)}`; sadeleşen terimlerin üstü kırmızı çizgiyle çizilir (sırayla).
6. "Çarpımı toplama çeviren araç logaritmadır. Logaritmik getiri k(n,m):"
   Görsel: ekran temizlenir (grafik kalabilir); `k(n,m) = \ln \dfrac{S(m)}{S(n)}`; etiket "logaritmik getiri (logarithmic return)". Yanında köprü: `1 + K(n,m) = e^{k(n,m)}`.
7. "Temettü yoksa logaritmik getiriler düz toplanır."
   Görsel: `k(n,m) = k(n+1) + k(n+2) + \cdots + k(m)`; kutu. Altında sayısal örnek: `\ln 1{,}10 + \ln 0{,}90 = \ln 0{,}99` yani `0{,}0953 - 0{,}1054 = -0{,}0101`.
8. "Temettü (dividend) ödenirse, paya eklenir: k(n) = ln((S(n) + div(n)) / S(n-1))."
   Görsel: `k(n) = \ln \dfrac{S(n) + \mathrm{div}(n)}{S(n-1)}` küçük not olarak.
9. "Tek adımlık getiriler bağımsızsa, beklenen değer de çarpım olarak ayrılır."
   Görsel: `1 + E(K(n,m)) = (1 + E(K(n+1))) \cdots (1 + E(K(m)))`; altında `E(k(n,m)) = E(k(n+1)) + \cdots + E(k(m))`.

Denetim sayıları: 0,99; -0,01; 0,0953; -0,1054; -0,0101.

---

## Bölüm 7 · Binom ağacı modeli · hafta 3 · hedef 70 sn

Sınıf `Bolum7`, `BASLIK = "Binom ağacı modeli"`, `HAFTA = "hafta 3"`.
Girdi: örnek ağaç `S(0) = 100`, `u = 0{,}10`, `d = -0{,}05`; dağılım örneği `n = 10`, `p = 0{,}5`, `S(0) = 1`, `u = 0{,}1`, `d = -0{,}1`.

1. "Binom ağacı modeli iki koşulla tanımlanır."
   Görsel: etiket "binom ağacı modeli (binomial tree model)".
2. "Bir: tek adımlık getiriler bağımsız ve aynı dağılımlıdır. Her adımda p olasılıkla u, 1-p olasılıkla d."
   Görsel: `K(n) = \begin{cases} u & p \\ d & 1-p \end{cases}` (u yeşil, d kırmızı, p mor); altında `-1 < d < u`, `0 < p < 1`.
3. "İki: risksiz getiri r her adımda aynıdır ve d < r < u."
   Görsel: `d < r < u` (r sarı); yanında küçük not: "bölüm 2'deki önerme".
4. "Örnek: 100 dolarlık hisse, u yüzde 10, d eksi yüzde 5."
   Görsel: ekran temizlenir; `Agac(binom_agac_seviyeleri(100, 0.10, -0.05, 1))`: 100 → 110, 95. Dallarda `p`, `1-p`.
5. "İkinci adımda dört yol var ama üç farklı fiyat: yukarı-aşağı ile aşağı-yukarı aynı yere varır."
   Görsel: ağaç ikinci düzeye büyür (121; 104,5; 90,25). Ortadaki düğüme gelen iki dal sırayla parlar (önce üstten gelen yol, sonra alttan gelen yol). Düğümlerin sağında olasılıklar: `p^2`, `2p(1-p)`, `(1-p)^2`.
6. "Üçüncü adımda dört fiyat. Fiyatı yolun sırası değil, kaç kez yukarı gidildiği belirler."
   Görsel: ağaç üçüncü düzeye büyür (133,1; 114,95; 99,28; 85,74). Ağaç gerekirse küçültülür.
7. "Genel kural: n adımda i kez yukarı çıkan her yol aynı fiyata varır."
   Görsel: ağaç sola küçülür; sağda `S(n) = S(0)\,(1+u)^{i}\,(1+d)^{n-i}`.
8. "Böyle C(n,i) yol vardır; her birinin olasılığı p üzeri i çarpı (1-p) üzeri n-i."
   Görsel: altına `P = \binom{n}{i}\,p^{i}\,(1-p)^{n-i}, \quad i = 0, 1, \dots, n`; iki formül birlikte kutulanır.
9. "On adım sonra fiyatın dağılımı: binom dağılımı. Çan eğrisi şimdiden görünüyor."
   Görsel: ekran temizlenir; `Axes` üzerinde 11 dikey çubuk: x = `binom_degerler(1, 0.1, -0.1, 10)`, yükseklik = `binom_olasiliklar(0.5, 10)`. Çubuklar soldan sağa büyüyerek çıkar. Yatay eksen etiketi `S(10)`, dikey eksende 0,25 çentiği. En yüksek çubuğun üstünde `0{,}246`.

Denetim sayıları: 110; 95; 121; 104,5; 90,25; 133,1; 114,95; 99,275; 85,7375; en yüksek olasılık 252/1024 = 0,246.

---

## Bölüm 8 · Beklenen fiyat ve risk-nötr olasılık · hafta 3 · hedef 60 sn

Sınıf `Bolum8`, `BASLIK = "Risk-nötr olasılık"`, `HAFTA = "hafta 3"`.
Girdi: `u = 0{,}10`, `d = -0{,}05`, `r = 0{,}05`.

1. "Hissenin n adım sonraki beklenen fiyatı nedir?"
   Görsel: `E(S(n)) = \;?`
2. "Fiyat, 1 + K çarpanlarının çarpımıdır; getiriler bağımsız olduğu için beklenen değer çarpanlara dağılır."
   Görsel: `E(S(n)) = E\big(S(0)(1+K(1))(1+K(2))\cdots(1+K(n))\big)` → `= S(0)\,(1 + E(K(1)))^{n}`; sonuç kutu.
3. "Aynı parayı bankaya koysaydık: S(0) çarpı (1+r) üzeri n. Demek ki kıyaslanacak iki sayı var: E(K) ve r."
   Görsel: altına sarı `S(0)\,(1+r)^{n}`; iki formülde `E(K(1))` ve `r` aynı anda `Indicate`.
4. "E(K) tek adımda p·u + (1-p)·d. Yani d ile u arasında, p ağırlıklı bir denge noktası."
   Görsel: ekran temizlenir; üstte `E(K(1)) = p\,u + (1-p)\,d`. Ortada yatay sayı doğrusu (-0,05 ile 0,10): sol uç kırmızı `d`, sağ uç yeşil `u`, 0,05'te sarı çentik `r`. Doğrunun üstünde mor bir nokta `E(K)`; `ValueTracker` ile p değişir, nokta d'den u'ya kayar. Yanında `DecimalNumber` ile `p = ...`.
5. "p büyükse hisse ortalamada bankayı yener; p küçükse banka kazanır."
   Görsel: p önce 0,9'a gider (nokta r'nin sağında, yanında yeşil `E(K) > r`), sonra 0,3'e (nokta solda, kırmızı `E(K) < r`).
6. "Tam ortadaki sınır durumda E(K) = r olur. Bu olasılığa risk-nötr olasılık denir, p yıldız ile gösterilir."
   Görsel: p, `p_*` değerine gider; nokta sarı çentiğin üstüne oturur ve parlar. Etiket "risk-nötr olasılık (risk-neutral probability)".
7. "Denklemi çöz: p yıldız = (r - d) / (u - d)."
   Görsel: `p_*\,u + (1 - p_*)\,d = r` → `p_* = \dfrac{r - d}{u - d}`; kutu. Altında sayısal: `\dfrac{0{,}05 - (-0{,}05)}{0{,}10 - (-0{,}05)} = \dfrac{2}{3}`.
8. "Bu gerçek olasılık değildir; fiyatlama için kullanılan bir hesap aracıdır. Bölüm 5'te p'nin kaybolmasının sebebi budur."
   Görsel: `p_*` kutusu kalır; yanında soluk `p` (gerçek) ile `p_*` (fiyatlama) iki küçük etiket.

Denetim sayıları: p yıldız = 2/3 ≈ 0,67.

---

## Bölüm 9 · Martingale özelliği · hafta 4 · hedef 65 sn

Sınıf `Bolum9`, `BASLIK = "Martingale özelliği"`, `HAFTA = "hafta 4"`.
Girdi: `S(0) = 100`, `u = 0{,}4`, `d = -0{,}1`, `r = 0{,}1`, iki adım.

1. "Risk-nötr dünyada hissenin beklenen fiyatı tam banka hesabı gibi büyür."
   Görsel: `E_*(S(n)) = S(0)\,(1 + r)^{n}` (yıldız mor, r sarı).
2. "Daha güçlüsü de doğru: bugünkü fiyat biliniyorsa, yarınki beklenen fiyat bugünkü çarpı 1 + r."
   Görsel: `E_*\big(S(n+1) \mid S(n)\big) = S(n)\,(1 + r)`; etiket "koşullu beklenen değer (conditional expectation)".
3. "İspat: fiyat x ise yarın ya x(1+u) ya x(1+d). Risk-nötr ortalaması x(1+r)."
   Görsel: küçük çatal `x \to x(1+u),\; x(1+d)` dallarda `p_*`, `1-p_*`; yanında `p_*\,x(1+u) + (1-p_*)\,x(1+d) = x\,(1 + r)`; altında gerekçe `p_*\,u + (1-p_*)\,d = r`.
4. "Sayılarla: u yüzde 40, d eksi yüzde 10, r yüzde 10. Risk-nötr olasılık 2/5."
   Görsel: ekran temizlenir; solda mavi `Agac(binom_agac_seviyeleri(100, 0.4, -0.1, 2))` (100; 140, 90; 196, 126, 81); bütün dallarda `\tfrac{2}{5}` (yukarı) ve `\tfrac{3}{5}` (aşağı). Sağ üstte `p_* = \dfrac{0{,}1 - (-0{,}1)}{0{,}4 - (-0{,}1)} = \dfrac{2}{5}`.
5. "Hisse 140'a çıktı diyelim. Bir sonraki adımın beklenen değeri: 2/5 çarpı 196 artı 3/5 çarpı 126."
   Görsel: 140 düğümü ve ondan çıkan iki dal parlar, ağacın geri kalanı solar. Sağda `\tfrac{2}{5} \cdot 196 + \tfrac{3}{5} \cdot 126 = 154` (196 ve 126 ağaçtan `TransformFromCopy` ile gelir).
6. "Aynı sonuç kısa yoldan: 140 çarpı 1,1 = 154."
   Görsel: altına `140 \cdot 1{,}1 = 154`; iki 154 birlikte `Indicate`.
7. "Şimdi her fiyatı bugüne indirgeyelim: n adım sonraki fiyatı (1+r) üzeri n'ye böl."
   Görsel: ağaç yeniden tam parlak; sağ taraf temizlenir; `\tilde{S}(n) = \dfrac{S(n)}{(1 + r)^{n}}`; etiket "iskontolu fiyat (discounted price)".
8. "İskontolu fiyatın beklenen değeri hiç değişmez: yarının ortalaması bugünün kendisidir."
   Görsel: `E_*\big(\tilde{S}(n+1) \mid S(n)\big) = \tilde{S}(n)`; kutu. Altında sayısal doğrulama: `\dfrac{154}{1{,}1^{2}} = \dfrac{140}{1{,}1} = 127{,}27`.
9. "Bu özelliğe martingale denir: adil oyun. p yıldızın diğer adı martingale olasılığıdır."
   Görsel: etiket "martingale: iskontolu fiyat ortalamada yerinde sayar"; `p_*` yanında "martingale olasılığı (martingale probability)".

Denetim sayıları: 140; 90; 196; 126; 81; 154; 127,27.

---

## Bölüm 10 · Sürekli zamana doğru: rastgele yürüyüş · hafta 4 · hedef 65 sn

Sınıf `Bolum10`, `BASLIK = "Sürekli zaman limiti"`, `HAFTA = "hafta 4"`.
Girdi: yürüyüş örneği artış dizisi `+1, +1, -1, +1, -1, -1, -1, +1, +1, +1, +1` (ders notundaki örnek); grafik için `N = 4, 16, 64, 256`, sabit tohum (`np.random.seed(7)`).

1. "Gerçek piyasada fiyat günde binlerce kez değişir. Adımı küçültelim: bir birim zamanı N parçaya böl."
   Görsel: [0, 1] aralığı yatay doğru; önce 4, sonra 8, sonra 16 eşit parçaya bölünür. Üstünde `\tau = \dfrac{1}{N}`, sonra `N \to \infty`.
2. "Logaritmik getiriyle çalışacağız, çünkü toplanıyor. Her adımda yarı yarıya iki değer alsın."
   Görsel: `k(n) = \ln(1 + K(n)) = \begin{cases} \ln(1+u) & \tfrac{1}{2} \\ \ln(1+d) & \tfrac{1}{2} \end{cases}`
3. "Bir birim zamandaki toplam getirinin ortalamasına m, varyansına sigma kare diyelim."
   Görsel: `m = E\big(k(1) + \cdots + k(N)\big) = N\,E(k(n))` ve `\sigma^{2} = N\,\mathrm{Var}(k(n))`.
4. "O zaman tek adımın ortalaması m·tau, standart sapması sigma·kök tau olmalı."
   Görsel: iki formülden oklarla: `E(k(n)) = m\tau`, `\sqrt{\mathrm{Var}(k(n))} = \sigma\sqrt{\tau}`. Sonra `k(n) = m\tau \pm \sigma\sqrt{\tau}` kutu.
5. "Rastgeleliği ayıralım: ksi(n) yarı yarıya artı ya da eksi kök tau."
   Görsel: ekran temizlenir; `\xi(n) = \pm\sqrt{\tau}` ve `k(n) = m\tau + \sigma\,\xi(n)` (m·tau kısmının altında etiket "sürüklenme (drift)", sigma·ksi kısmının altında "rastgele kısım").
6. "Bu artışları toplarsak simetrik rastgele yürüyüş (symmetric random walk) çıkar."
   Görsel: `w(n) = \xi(1) + \xi(2) + \cdots + \xi(n), \quad w(0) = 0`. Altında küçük eksenlerde girdideki 11 artışla adım adım çizilen yol (adım boyu 1 birim alınarak): değerler 0, 1, 2, 1, 2, 1, 0, -1, 0, 1, 2, 3. Nokta her adımda ilerler.
7. "Logaritmik getiriler toplandığı için fiyat kapalı biçimde yazılır."
   Görsel: yürüyüş küçülür; `S(t) = S(0)\,e^{\,mt + \sigma w(t)}, \quad t = n\tau`; kutu.
8. "N büyüdükçe adımlar küçülür ve sıklaşır. Yol, tanıdık bir şekle yakınsar."
   Görsel: ekran temizlenir; `Axes` (t: 0-1, w: -2 ile 2). Sırayla N = 4, 16, 64, 256 için rastgele yürüyüş yolu çizilir (adım `\pm 1/\sqrt{N}`); her yeni yol öncekinin yerine geçer (`ReplacementTransform`). Köşede `N = 4` sayacı güncellenir. Son yol mavi kalır.

Denetim: yürüyüş değerleri 0, 1, 2, 1, 2, 1, 0, -1, 0, 1, 2, 3.

---

## Bölüm 11 · Merkezi limit teoremi ve Wiener süreci · hafta 5 · hedef 65 sn

Sınıf `Bolum11`, `BASLIK = "Wiener süreci"`, `HAFTA = "hafta 5"`.
Girdi: histogramlar için `N = 4, 16, 64`; `t = 1`.

1. "Rastgele yürüyüşün t anındaki değeri, çok sayıda küçük bağımsız adımın toplamıdır."
   Görsel: `w_N(t) = \xi(1) + \xi(2) + \cdots + \xi(Nt)`; altında not `\xi(n) = \pm \tfrac{1}{\sqrt{N}}`.
2. "Merkezi limit teoremi (central limit theorem): bağımsız, aynı dağılımlı çok sayıda değişkenin toplamı normale yaklaşır."
   Görsel: `\dfrac{x(1) + x(2) + \cdots + x(n)}{\sqrt{n}} \;\longrightarrow\; X \sim N(0, 1)`; altında `x(n) = \dfrac{k(n) - m\tau}{\sigma\sqrt{\tau}} = \pm 1` ve not "ortalama 0, varyans 1".
3. "Görelim: t = 1 anında yürüyüşün olası değerleri ve olasılıkları."
   Görsel: ekran temizlenir; `Axes` (x: -3 ile 3, y: 0 ile 0,45). N = 4 için çubuklar: konum `(2j - N)/\sqrt{N}`, yükseklik yoğunluk olarak `\binom{N}{j} 2^{-N} \cdot \sqrt{N}/2`. Köşede `N = 4`.
4. "N büyüdükçe çubuklar sıklaşır ve çan eğrisine oturur."
   Görsel: çubuklar N = 16, sonra N = 64 için yenilenir; sonra üstüne standart normal yoğunluk eğrisi `\tfrac{1}{\sqrt{2\pi}} e^{-x^2/2}` turuncu çizilir.
5. "Limitteki sürece Wiener süreci denir: W(t) = kök t çarpı X."
   Görsel: `w_N(t) \;\xrightarrow{\;N \to \infty\;}\; W(t) = \sqrt{t}\,X`; etiket "Wiener süreci (Wiener process), Brown hareketi".
6. "Wiener sürecinin beş özelliği; rastgele yürüyüş de aynılarını taşır."
   Görsel: ekran temizlenir; iki sütunlu tablo, başlıklar `W(t)` ve `w_N(t)`. Satırlar sırayla belirir:
   `W(0) = 0` · `w_N(0) = 0`
   `E(W(t)) = 0` · `E(w_N(t)) = 0`
   `\mathrm{Var}(W(t)) = t` · `\mathrm{Var}(w_N(t)) = t`
   "artışlar bağımsız" · "artışlar bağımsız"
   "normal dağılım: N(0, t)" · "normal değil, limitte normal"
   son satır: "her t ≥ 0 için tanımlı" · "yalnız t = n/N anlarında"
7. "İlk dört özellik ortaktır. Fark: W(t) süreklidir ve tam normaldir."
   Görsel: ilk dört satır yeşil vurgulanır, son iki satır turuncu.
8. "Fiyata dönersek: ln S(t) normal dağılır; S(t) lognormal dağılır. Sigma'ya oynaklık (volatility) denir."
   Görsel: tablo küçülür ya da söner; `S(t) = S(0)\,e^{\,mt + \sigma W(t)}` kutu; altında `\ln S(t) \sim N(\ln S(0) + mt,\; \sigma^{2} t)`; etiketler "lognormal dağılım", "σ: oynaklık (volatility)".

---

## Bölüm 12 · Stokastik diferansiyel denklem · hafta 5 · hedef 55 sn

Sınıf `Bolum12`, `BASLIK = "Stokastik diferansiyel denklem"`, `HAFTA = "hafta 5"`.

1. "Son adım: fiyatın küçük bir zaman adımındaki değişimini yazalım."
   Görsel: `\dfrac{S(t + \tau)}{S(t)} = e^{k}, \qquad k = m\tau + \sigma\,\xi`.
2. "Küçük x için e üzeri x yaklaşık 1 + x + x kare bölü 2."
   Görsel: `e^{x} \approx 1 + x + \tfrac{1}{2}x^{2}` (ayrı satır, soluk çerçeve). Sonra `e^{k} \approx 1 + k + \tfrac{1}{2}k^{2}`.
3. "Kare terimine bakalım. Kilit nokta: ksi kare her zaman tam tau'dur, rastgele değildir."
   Görsel: `k^{2} = (m\tau + \sigma\xi)^{2} = m^{2}\tau^{2} + 2m\sigma\,\tau\,\xi + \sigma^{2}\xi^{2}`; son terimin altında `\xi^{2} = \tau` (turuncu, `Indicate`).
4. "Tau'dan hızlı küçülen terimleri atarız; geriye sigma kare tau kalır."
   Görsel: ilk iki terim solar ve üstleri çizilir (altlarında `\tau^{2}`, `\tau^{3/2}` notu); kalan `k^{2} \approx \sigma^{2}\tau`.
5. "Yerine koy: klasik analizde olmayan fazladan bir terim doğar: yarım sigma kare."
   Görsel: `\dfrac{S(t+\tau)}{S(t)} \approx 1 + m\tau + \sigma\xi + \tfrac{1}{2}\sigma^{2}\tau` → `= 1 + \big(m + \tfrac{1}{2}\sigma^{2}\big)\tau + \sigma\,\xi`; `\tfrac{1}{2}\sigma^{2}` turuncu.
6. "Fiyat farkı olarak yaz; ksi, yürüyüşün artışıdır."
   Görsel: `S(t+\tau) - S(t) \approx \big(m + \tfrac{1}{2}\sigma^{2}\big)\,S(t)\,\tau + \sigma\,S(t)\,\big(w(t+\tau) - w(t)\big)`.
7. "Limitte tau dt olur, yürüyüşün artışı dW olur."
   Görsel: önceki satır şuna dönüşür (`TransformMatchingTex` ya da `ReplacementTransform`): `dS(t) = \big(m + \tfrac{1}{2}\sigma^{2}\big)\,S(t)\,dt + \sigma\,S(t)\,dW(t)`; kutu. Etiket "stokastik diferansiyel denklem (stochastic differential equation)".
8. "Birinci terim sürüklenme, ikinci terim rastgele sarsıntı. Çözümü zaten biliyoruz."
   Görsel: denklemin iki teriminin altında `Brace` + "sürüklenme (drift)" ve "oynaklık × rastgele artış". Altında `S(t) = S(0)\,e^{\,mt + \sigma W(t)}`.
9. "Bu denklem, dersin ikinci yarısındaki Black-Scholes modelinin başlangıç noktasıdır."
   Görsel: denklem ve çözüm birlikte parlar.

---

## Bölüm 13 · Çıkmış soru: üç adımlı binom ağacı · vize 2021 soru 4 · hedef 70 sn

Sınıf `Bolum13`, `BASLIK = "Çıkmış soru 1: üç adımlı ağaç"`, `HAFTA = "çıkmış soru"`.
Girdi: `S(0) = 110`, `u = 0{,}2`, `d = -0{,}1`, `r = 0{,}1`, `p = 0{,}4`.

1. "Vize sorusu: üç adımlı binom ağacı. S(0) = 110, u = 0,2, d = -0,1, r = 0,1, p = 0,4."
   Görsel: üstte soru kartı (ince çerçeve): `S(0) = \$110,\; u = 0{,}2,\; d = -0{,}1,\; r = 0{,}1,\; p = 0{,}4`. Altında üç şık kısa etiketle: "a) ağacı çiz", "b) `P(S(3) > 110)`", "c) `E_*(S(3) \mid S(2) = 89{,}1)`".
2. "a şıkkı. Her adımda yukarı çarpan 1,2; aşağı çarpan 0,9."
   Görsel: soru kartı küçülüp üste çekilir; solda ağaç düzey düzey kurulur: `Agac(binom_agac_seviyeleri(110, 0.2, -0.1, 3), boy=26)`. Üstte `\times 1{,}2` yeşil, `\times 0{,}9` kırmızı.
3. "Üç adım sonunda dört fiyat: 190,08; 142,56; 106,92; 80,19."
   Görsel: son düzey düğümleri sırayla `Indicate`.
4. "b şıkkı. 110'dan büyük olan fiyatlar hangileri? Yalnız ilk ikisi."
   Görsel: 190,08 ve 142,56 yeşil olur; 106,92 ve 80,19 solar. Ağacın yanında kesikli yatay çizgi ve `110` etiketi gerekmez; renk yeter.
5. "190,08 için üç yukarı gerekir: p küp. 142,56 için iki yukarı bir aşağı: 3 yol, her biri p kare çarpı (1-p)."
   Görsel: sağda `P(S(3) = 190{,}08) = p^{3} = 0{,}4^{3} = 0{,}064` ve `P(S(3) = 142{,}56) = \binom{3}{2}p^{2}(1-p) = 3 \cdot 0{,}16 \cdot 0{,}6 = 0{,}288`.
6. "Topla: olasılık 0,352; iki basamakla 0,35."
   Görsel: `P(S(3) > 110) = 0{,}064 + 0{,}288 = 0{,}352 \approx 0{,}35`; kutu.
7. "c şıkkı. Yıldız işareti risk-nötr beklenen değer demek. Martingale özelliği: bugünkü fiyat çarpı 1 + r."
   Görsel: sağ taraf temizlenir; ağaçta 89,1 düğümü ve ondan çıkan iki dal parlar. `E_*\big(S(3) \mid S(2) = 89{,}1\big) = 89{,}1 \cdot (1 + 0{,}1) = 98{,}01`; kutu.
8. "Sağlama: p yıldız = 2/3 ile uzun yoldan da 98,01 çıkar. Gerçek olasılık 0,4 burada kullanılmaz."
   Görsel: altına `p_* = \dfrac{0{,}1 + 0{,}1}{0{,}2 + 0{,}1} = \dfrac{2}{3}` ve `\tfrac{2}{3} \cdot 106{,}92 + \tfrac{1}{3} \cdot 80{,}19 = 98{,}01`.

Denetim sayıları: 132; 99; 158,4; 118,8; 89,1; 190,08; 142,56; 106,92; 80,19; 0,064; 0,288; 0,352; 98,01.

---

## Bölüm 14 · Çıkmış soru: risk-nötr olasılık var mı · vize 2021 soru 1 · hedef 70 sn

Sınıf `Bolum14`, `BASLIK = "Çıkmış soru 2: arbitraj avı"`, `HAFTA = "çıkmış soru"`.
Girdi: `A(0) = 100`, `A(1) = 110`, `A(2) = 121`; senaryolar `(S(0), S(1), S(2))`: ω1 (100, 120, 130), ω2 (100, 120, 90), ω3 (100, 80, 82), ω4 (100, 80, 70).

1. "Vize sorusu: tahvil 100, 110, 121. Hisse dört senaryodan birini izliyor."
   Görsel: solda senaryo ağacı `Agac([[100],[120,80],[130,90,82,70]], birlesen=False, dx=2.2, dy=0.85)` mavi; uç düğümlerin sağında `\omega_1 \dots \omega_4`. Sağ üstte sarı `A:\; 100 \to 110 \to 121`.
2. "a şıkkı: her senaryonun risk-nötr olasılığını bul. b şıkkı: arbitraj var mı?"
   Görsel: iki kısa etiket "a) risk-nötr olasılıklar" ve "b) arbitraj var mı?".
3. "Tahvil her adımda 1,1 ile çarpılıyor: r = 0,1. Her düğümde risk-nötr koşulu yazarız: beklenen fiyat = fiyat çarpı 1,1."
   Görsel: `r = \dfrac{110}{100} - 1 = 0{,}1`; altında kural `E_*(\text{next}) = S \cdot 1{,}1`.
4. "Kök düğüm: 120p + 80(1-p) = 110. Buradan p = 0,75. Sorun yok."
   Görsel: kök ve iki dalı parlar; `120\,p + 80\,(1-p) = 110 \;\Rightarrow\; p_* = 0{,}75`; kök dallarına `0{,}75` ve `0{,}25` yazılır.
5. "120 düğümü: 130q + 90(1-q) = 132. Buradan q = 1,05. Olasılık 1'den büyük olamaz."
   Görsel: 120 düğümü ve dalları parlar; `130\,q + 90\,(1-q) = 120 \cdot 1{,}1 = 132 \;\Rightarrow\; q_* = 1{,}05`; `1{,}05` kırmızı, `Indicate`.
6. "80 düğümü daha da kötü: 82s + 70(1-s) = 88, s = 1,5."
   Görsel: 80 düğümü ve dalları parlar; `82\,s + 70\,(1-s) = 80 \cdot 1{,}1 = 88 \;\Rightarrow\; s_* = 1{,}5`; kırmızı.
7. "Senaryo olasılıkları dal olasılıklarının çarpımıdır; ikisi negatif çıkıyor. Cevap a: risk-nötr olasılık yoktur."
   Görsel: denklemler küçülür ya da söner; uç düğümlerin yanına dört sayı: `0{,}75 \cdot 1{,}05 = 0{,}79`, `0{,}75 \cdot (-0{,}05) = -0{,}04`, `0{,}25 \cdot 1{,}5 = 0{,}38`, `0{,}25 \cdot (-0{,}5) = -0{,}13` (negatifler kırmızı). Altında `yazi("risk-nötr olasılık yok")` kırmızı.
8. "Sebep: 120'den sonraki iki fiyat da 132'nin altında. Hisse en iyi durumda bile bankaya yeniliyor."
   Görsel: 120 düğümünün yanında düşey mini eksen: 90 ve 130 mavi çentik, 132 sarı çentik en üstte. Bölüm 2'deki koşul hatırlatılır: `S^d < A(1) < S^u` üstü çizili.
9. "Cevap b: arbitraj var. 1 anında hisseyi açığa sat, parayı tahvile yatır; 2 anında en az 2 dolar kalır."
   Görsel: `120 \cdot 1{,}1 - 130 = +2` ve `120 \cdot 1{,}1 - 90 = +42` yeşil; kutu. Altında küçük not: `80` düğümünde `88 - 82 = +6`, `88 - 70 = +18`.

Denetim sayıları: 0,75; 1,05; 1,5; 0,7875 ≈ 0,79; -0,0375 ≈ -0,04; 0,375 ≈ 0,38; -0,125 ≈ -0,13; 132; 88; +2; +42; +6; +18. Yuvarlama iki basamak, yarım yukarı (0,375 → 0,38; -0,125 → -0,13); Python `round` banker yuvarlaması yaptığı için `sayi()` çıktısını denetle, gerekirse `decimal` ile `ROUND_HALF_UP` kullan.

---

## Bölüm 15 · Çıkmış sorular: beklenen getiri, Wiener; özet · ödev 2021 soru 1, vize 2021 soru 2b · hedef 60 sn

Sınıf `Bolum15`, `BASLIK = "Çıkmış soru 3 ve özet"`, `HAFTA = "çıkmış soru"`.
Girdi: üç çeyreklik beklenen getiri `0{,}331`.

1. "Ödev sorusu: çeyreklik getiriler bağımsız ve aynı dağılımlı. Üç çeyreğin beklenen getirisi yüzde 33,1."
   Görsel: soru kartı: `E(K(0,3)) = 33{,}1\%`; altında "çeyreklik beklenen getiri = ?", "yıllık beklenen getiri = ?".
2. "Bağımsızlık varsa beklenen değer çarpanlara ayrılır (bölüm 6). Üç çeyrek, üç eşit çarpan."
   Görsel: `1 + E(K(0,3)) = \big(1 + E(K(1))\big)^{3}`.
3. "1,331'in küp kökü 1,1. Çeyreklik beklenen getiri yüzde 10."
   Görsel: `1{,}331 = (1 + E(K(1)))^{3} \;\Rightarrow\; E(K(1)) = \sqrt[3]{1{,}331} - 1 = 0{,}10`; kutu.
4. "Yıl dört çeyrek: 1,1 üzeri 4 eksi 1. Yıllık beklenen getiri yüzde 46,41."
   Görsel: `E(K(0,4)) = 1{,}1^{4} - 1 = 0{,}4641`; kutu.
5. "Vize sorusu: Wiener süreci ile rastgele yürüyüş arasında iki benzerlik yazın."
   Görsel: ekran temizlenir; soru kartı: "Wiener süreci ve rastgele yürüyüş: iki benzerlik".
6. "Bölüm 11'deki tablodan: ikisi de sıfırdan başlar, ortalaması sıfır, varyansı t; artışları bağımsızdır."
   Görsel: dört kısa satır sırayla: `W(0) = w_N(0) = 0` · `E(W(t)) = E(w_N(t)) = 0` · `\mathrm{Var}(W(t)) = \mathrm{Var}(w_N(t)) = t` · "ikisinde de artışlar bağımsız". İlk ikisinin yanında küçük not "herhangi ikisi yeter".
7. "Toparlayalım. Beş haftanın tek cümlesi: arbitraj yoksa fiyat, risk-nötr beklenen değerin bugüne indirgenmişidir."
   Görsel: ekran temizlenir; soldan sağa beş küçük durak, oklarla bağlı (her biri kısa etiket + mini simge ya da formül):
   "arbitraj yok" → "replikasyon" → `p_* = \tfrac{r-d}{u-d}` → "martingale" → `dS = (m + \tfrac{1}{2}\sigma^2)S\,dt + \sigma S\,dW`
8. "Kesikli ağaçtan sürekli sürece: aynı fikir, daha küçük adımlar."
   Görsel: durakların altında solda küçük üç adımlı binom ağacı silueti, sağda pürüzlü tek bir yol (sabit tohumlu, 256 adım); ağaçtan yola ok.
