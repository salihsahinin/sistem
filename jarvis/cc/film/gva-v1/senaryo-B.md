# Görsel veri analizi filmi v1: senaryo B (bölüm 13-22, toplam 885 sn)

Terminal B lideri, 2026-11-26. Kaynak: `hazirlik/sayfa.py` ile okunan hafta 5-6 s.28-59, 71-79, 83, 85-89 ve hafta 7 s.2-45. Kırmızı sayfalar (h56 s.37, 60-70, 80-82, 84, 85 üstü) filme girmez.

Ortak kurallar `isci-ortak.md`'de. Bu dosyada:
- **Anlatım cümleleri** tırnak içinde, sırayla; `/` satır sonu.
- **Kod** bloğu ekrana aynen gelir ve `kos()` ile koşar (çalışma dizini `veri/`). Blok başındaki `# girdi:` satırı ekrana gelmez; `kos(metin, ...)` çağrısına verilecek değişkeni söyler.
- **Elle hesap** girdileri verilir; sonuçları sen NumPy/OpenCV ile hesapla. Parantez içindeki sonuçlar liderin ön hesabıdır, denetim içindir.
- Kodun okunması için gerçek görüntü küçük kalıyorsa aynı kırpımı büyüt (ör. `img[30:230, 150:350]`); kırpım etiketle belirtilir.

---

## Bölüm 13: Filtreleme ve konvolüsyon

- Sınıf `Bolum13`, `BASLIK = "Filtreleme ve konvolüsyon"`, `HAFTA = "hafta 5-6"`
- Hedef süre: **115 sn**. Düzey 2; tepe kavram (çekirdeğin kayması ve elle hesap) düzey 3: formül + ızgarada bir pikselin elle hesabı.

### Ekran 13.1: çekirdek ızgarada kayar (mekanizma + elle hesap)
Görsel: solda 5x5 `PikselIzgara` (girdi, `MAVI` çerçeve), sağ üstte 3x3 çekirdek `K = 1/9` (`SARI`, `ton=False`, `bicim="%.2f"`), sağ altta boş 3x3 çıktı ızgarası (`YESIL`). Sarı pencere sol üstten başlar; ilk konumda dokuz sayı formüle taşınır (`TransformFromCopy`), toplam ve ortalama yazılır, sonuç çıktı ızgarasının ilk hücresine iner ve `YESIL` çerçeve alır. Sonra pencere satır satır kayar, kalan 8 çıktı hücresi hızla dolar (her biri 0,3 sn).
Formül (ana formül, boy 44): `I'(x,y) = \sum_i \sum_j K(i,j)\, I(x-i,\, y-j)`; altında elle hesap: `\frac{1}{9}(107+126+\dots+162) = \frac{1441}{9} = 160{,}1`.
Girdi: `kamera.png` satır 130-134, sütun 260-264:
```
[[107 126 180 179 152]
 [178 170 165 160 140]
 [189 164 162 172 127]
 [184 170 173 157 168]
 [191 175 189 186 185]]
```
(ön hesap: ilk pencere toplamı 1441, ortalama 160,11; `cv2.blur` uint8 sonucu 160.) Çıktı ızgarası `cv2.blur(p, (3,3))[1:4, 1:4]` ile hesaplanır.

1. "Filtreleme: bir pikselin yeni değeri, kendisi ve komşularından hesaplanır."
2. "Bunu yapan küçük ağırlık matrisine çekirdek (kernel) denir."
3. "Ortalama çekirdeğinde dokuz ağırlığın hepsi 1/9'dur."
4. "Sarı pencere görüntünün üstüne oturur; altındaki dokuz sayı ağırlıkla çarpılıp toplanır."
5. "Bu pencerede toplam 1441, ortalama 160,1; çıktıya 160 yazılır."
6. "Pencere bir piksel kayar ve aynı hesap her konumda tekrarlanır."
7. "OpenCV aslında korelasyon hesaplar; simetrik çekirdekte konvolüsyonla aynı sonucu verir."

### Ekran 13.2: ortalama ve Gaussian (kod + çıktı)
Görsel: kod solda; sağda `img` ve `blurred` kırpımı yan yana (yüz bölgesi). İkinci kod panelinde Gaussian; formül üstte küçük: `G(x,y) = \frac{1}{2\pi\sigma^2} e^{-\frac{x^2+y^2}{2\sigma^2}}`. Gaussian çekirdeğinin ağırlıklarını göstermek için `cv2.getGaussianKernel(5, 1.2)` dış çarpımından 5x5 ızgara (`ton=False`, `bicim="%.2f"`, `SARI`): merkez büyük, köşe küçük. Sınav notu: `sinav_notu("çekirdek boyutu pozitif tek sayı: (5, 5)")`.

Kod K13a:
```python
img = cv2.imread("goruntu.jpg")
blurred = cv2.blur(img, (5, 5))
```
Kod K13b:
```python
img = cv2.imread("goruntu.jpg")
gaussian = cv2.GaussianBlur(
    img,
    (5, 5),
    sigmaX=1.2
)
```
8. "cv2.blur ortalama filtresidir; (5, 5) çekirdeğin genişliği ve yüksekliğidir."
9. "Çekirdek büyüdükçe yumuşatma artar, küçük ayrıntılar kaybolur."
10. "Gaussian filtre merkeze büyük, uzağa küçük ağırlık verir."
11. "sigmaX yatay standart sapmadır; büyüdükçe çan genişler."
12. "Gaussian çoğu kenar algılama yönteminden önce gürültüyü azaltmak için kullanılır."

### Ekran 13.3: median ve bilateral (mekanizma + kod)
Görsel: üstte tuz-biber gürültülü görüntüden bir 3x3 komşuluk ızgarası; dokuz sayı tek sıraya iner, sıralanır (animasyonla yer değiştirir), ortadaki (5.) değer `YESIL` çerçeve alır; yanında ortalama da yazılır (`KIRMIZI`: 255 ortalamayı çeker). Girdi: `gurultulu.png` satır 68-70, sütun 197-199:
```
[[150 152 125]
 [ 79 255  66]
 [ 51  52  58]]
```
(ön hesap: sıralı 51 52 58 66 79 125 150 152 255; medyan 79; ortalama 109,8.)
Altta kod K13c ve sağda iki çıktı yan yana (aynı kırpım): `blurred` ile `median`. Ardından kod K13d ve çıktısı.

Kod K13c:
```python
img = cv2.imread("gurultulu.png")
blurred = cv2.blur(img, (5, 5))
median = cv2.medianBlur(img, 5)
```
Kod K13d:
```python
img = cv2.imread("goruntu.jpg")
bilateral = cv2.bilateralFilter(
    img,
    d=9,
    sigmaColor=75,
    sigmaSpace=75
)
```
13. "Median filtre komşuları sıralar ve ortadaki değeri seçer."
14. "Ortada 255 olan tuz pikseli sıralamada sona gider; medyan 79 olur."
15. "Ortalama ise 255'ten etkilenir ve 109,8'e çıkar."
16. "Bu yüzden tuz-biber gürültüsünde median, ortalamadan iyi çalışır."
17. "cv2.medianBlur'da çekirdek boyutu tek ve 1'den büyük olmalıdır."
18. "Bilateral filtre hem uzaklığa hem de yoğunluk benzerliğine bakar."
19. "d komşuluk çapı, sigmaColor yoğunluk farkı, sigmaSpace uzaklık duyarlılığıdır."
20. "Düz bölgeleri yumuşatır, kenarları korumaya çalışır; ama daha yavaştır."

### Ekran 13.4: karşılaştırma tablosu
4 satır, 3 sütun (`filtre` · `mekanizma` · `güçlü olduğu yer`): ortalama · komşuluk ortalaması · basit yumuşatma; Gaussian · ağırlıklı ortalama · rastgele gürültü; median · komşuluk medyanı · tuz-biber gürültüsü; bilateral · uzaklık ve yoğunluk ağırlığı · kenar koruyarak yumuşatma. Satırlar tek tek gelir.
21. "Filtre seçimi gürültünün türüne ve korunacak ayrıntıya bağlıdır."

### Ekran 13.5: keskinleştirme ve unsharp masking
Görsel: önce keskinleştirme çekirdeği 3x3 ızgara (`SARI`, `ton=False`; merkez 5, dört komşu -1). Kod K13e solda, sağda `img` ve `sharp` kırpımı. Sonra unsharp formülleri satır satır (boy 34): `I_{blur} = G_\sigma * I`, `D = I - I_{blur}`, `I_{sharp} = I + \alpha D`; altında kod K13f. Formülden koda bağ: `I + 0{,}5(I - I_{blur}) = 1{,}5\,I - 0{,}5\,I_{blur}` satırı belirir; 1,5 ve -0,5 koddaki sayılarla aynı renkte (`SARI`) vurgulanır. Sınav notu: `sinav_notu("addWeighted(img, 1.5, blur, -0.5, 0) ise alfa = 0,5")`.

Kod K13e:
```python
img = cv2.imread("goruntu.jpg")
kernel = np.array([
    [0, -1, 0],
    [-1, 5, -1],
    [0, -1, 0]
], dtype=np.float32)
sharp = cv2.filter2D(img, -1, kernel)
```
Kod K13f:
```python
img = cv2.imread("goruntu.jpg")
blur = cv2.GaussianBlur(img, (0, 0),
                        sigmaX=2.0)
sharp = cv2.addWeighted(
    img, 1.5,
    blur, -0.5,
    0
)
```
22. "Keskinleştirme ters işi yapar: komşular arasındaki farkı büyütür."
23. "Bu çekirdek merkezi 5 ile çarpar, dört komşuyu çıkarır."
24. "cv2.filter2D'deki -1, çıktının girdiyle aynı derinlikte olacağını söyler."
25. "Unsharp masking önce bulanık kopyayı çıkarır, kalan ayrıntıyı geri ekler."
26. "Formül açılınca 1,5 ile -0,5 katsayıları çıkar; alfa 0,5'tir."
27. "Keskinleştirme yeni ayrıntı üretmez; gürültüyü de büyütür."

---

## Bölüm 14: Kenar algılama

- Sınıf `Bolum14`, `BASLIK = "Kenar algılama"`, `HAFTA = "hafta 5-6"`
- Hedef süre: **120 sn**. Düzey 2; tepe kavram (Sobel ile bir pikselin gradyanı) düzey 3.

### Ekran 14.1: kenar = hızlı değişim
Görsel: solda gri `kamera.png`, üstünde yatay sarı çizgi (satır 374); sağda o satırın yoğunluk profili (sütun 200-360 arası, `MAVI` çizgi grafik) ve altında profilin farkı `np.diff` (`TURUNCU`); farkın tepe yaptığı yer kenar. Sonra formüller: `\nabla I = \left[\frac{\partial I}{\partial x},\ \frac{\partial I}{\partial y}\right]^T`, `G = \sqrt{G_x^2 + G_y^2}`.
1. "Kenar, yoğunluğun hızlı değiştiği yerdir."
2. "Sarı satır boyunca parlaklık bir anda düşer; türev orada tepe yapar."
3. "Gradyan, yatay ve dikey değişimi birlikte tutan vektördür."
4. "Büyüklüğü G, Gx ve Gy'nin karelerinin toplamının köküdür."
5. "Kenar haritası sınır adayı verir; nesneyi tanımaz."

### Ekran 14.2: Sobel ile bir pikselin gradyanı (elle hesap)
Görsel: solda 3x3 girdi ızgarası; sağda `K_x` ve `K_y` çekirdekleri (`SARI`, `ton=False`). Önce `K_x` girdinin üstüne biner, dokuz çarpım tek tek formüle taşınır, `G_x` sonucu; sonra `K_y` ile `G_y`; en son `G = \sqrt{G_x^2+G_y^2}` sonucu `YESIL` çerçeve.
Girdi: `kamera.png` satır 373-375, sütun 276-278:
```
[[216  85  61]
 [174  78  60]
 [127  68  60]]
```
Çekirdekler: `K_x = [[-1,0,1],[-2,0,2],[-1,0,1]]`, `K_y = [[-1,-2,-1],[0,0,0],[1,2,1]]`. (ön hesap: Gx = -450, Gy = -124, G = 466,8; `cv2.Sobel` merkez değeriyle aynı.)
6. "Sobel çekirdeği Kx sağ sütunu ekler, sol sütunu çıkarır; ortadaki satır 2 kat sayılır."
7. "Bu pencerede Gx = -450: soldan sağa parlaklık düşüyor."
8. "Ky alt satırdan üst satırı çıkarır; Gy = -124."
9. "Büyüklük kök içinde 450 kare artı 124 kare, yaklaşık 467."
10. "Negatif sonuç önemlidir: uint8'de saklanırsa kaybolur."

### Ekran 14.3: OpenCV ile Sobel (kod + çıktı)
Görsel: kod K14a solda; sağda dört küçük çıktı 2x2: `img`, `abs_gx`, `cv2.convertScaleAbs(gy)`, `display_magnitude` (etiketli). Satır vurgusu: `gx` satırı → `abs_gx` belirir; `gy` satırı → gy; `magnitude` ve `normalize` → büyüklük. Sınav notu: `sinav_notu("Sobel çıktısı float olmalı: cv2.CV_32F")`.
Kod K14a:
```python
img = cv2.imread("goruntu.jpg",
                 cv2.IMREAD_GRAYSCALE)
gx = cv2.Sobel(img, cv2.CV_32F,
               dx=1, dy=0, ksize=3)
gy = cv2.Sobel(img, cv2.CV_32F,
               dx=0, dy=1, ksize=3)
magnitude = cv2.magnitude(gx, gy)
display_magnitude = cv2.normalize(
    magnitude, None, 0, 255,
    cv2.NORM_MINMAX).astype("uint8")
abs_gx = cv2.convertScaleAbs(gx)
```
11. "dx=1, dy=0 yatay türevi; dx=0, dy=1 dikey türevi verir."
12. "cv2.CV_32F negatif ve kesirli değerleri korur."
13. "cv2.magnitude iki türevden büyüklüğü hesaplar."
14. "Ekranda göstermek için normalize ya da convertScaleAbs ile 8 bite indirilir."

### Ekran 14.4: ksize şeridi ve Scharr
Görsel: parametre şeridi: `sonuc` listesindeki üç görüntü yan yana (aynı kırpım), altlarında `ksize=3`, `ksize=5`, `ksize=7`. Sonra kod K14c tek satır gibi kısa; Sobel X ile Scharr X yan yana.
Kod K14b:
```python
img = cv2.imread("goruntu.jpg",
                 cv2.IMREAD_GRAYSCALE)
sonuc = []
for k in (3, 5, 7):
    gx = cv2.Sobel(img, cv2.CV_32F,
                   1, 0, ksize=k)
    sonuc.append(cv2.convertScaleAbs(gx))
```
Kod K14c:
```python
img = cv2.imread("goruntu.jpg",
                 cv2.IMREAD_GRAYSCALE)
sobel_x = cv2.Sobel(img, cv2.CV_32F,
                    1, 0, ksize=3)
scharr_x = cv2.Scharr(img, cv2.CV_32F,
                      1, 0)
```
15. "ksize büyüdükçe türev daha geniş komşulukta alınır; büyük her zaman iyi değildir."
16. "Scharr, 3x3 çekirdekte yön doğruluğu daha iyi bir türevdir."
17. "Sobel'de ksize=-1 vermek Scharr çekirdeğini kullanır."

### Ekran 14.5: Laplacian ve LoG
Görsel: formüller: `\nabla^2 I = \frac{\partial^2 I}{\partial x^2} + \frac{\partial^2 I}{\partial y^2}` ve `\mathrm{LoG}(I) = \nabla^2 (G_\sigma * I)`. Kod K14d; sağda `lap_display` ile `display` yan yana (aynı kırpım), etiket "Laplacian" ve "LoG".
Kod K14d:
```python
img = cv2.imread("goruntu.jpg",
                 cv2.IMREAD_GRAYSCALE)
lap = cv2.Laplacian(img, cv2.CV_32F,
                    ksize=3)
lap_display = cv2.convertScaleAbs(lap)
blur = cv2.GaussianBlur(img, (5, 5), 1.2)
log_result = cv2.Laplacian(
    blur, cv2.CV_32F, ksize=3)
display = cv2.convertScaleAbs(log_result)
```
18. "Laplacian ikinci türevdir: değişimin nasıl değiştiğini ölçer."
19. "İkinci türev gürültüye çok duyarlıdır."
20. "LoG önce Gaussian ile yumuşatır, sonra Laplacian alır."

### Ekran 14.6: Canny
Görsel: beş adımlı akış şeridi soldan sağa, adımlar sırayla yanar: Gaussian yumuşatma → gradyan büyüklüğü ve yönü → ince olmayanı bastırma → çift eşik → zayıfı güçlüye bağlama. Sonra kod K14e; sağda `edges` ile `edges2` yan yana (etiket "doğrudan", "önce blur"). Çift eşik için küçük şema: dikey eksende `threshold1=80` ve `threshold2=160` çizgileri (`MOR`); üstü "güçlü", arası "zayıf", altı "atılır".
Kod K14e:
```python
img = cv2.imread("goruntu.jpg",
                 cv2.IMREAD_GRAYSCALE)
edges = cv2.Canny(img,
                  threshold1=80,
                  threshold2=160)
blur = cv2.GaussianBlur(img, (5, 5), 1.0)
edges2 = cv2.Canny(blur,
                   threshold1=60,
                   threshold2=150)
```
21. "Canny beş adımlı bir algoritmadır, yalnız gradyan değildir."
22. "Önce yumuşatır, sonra gradyanı bulur ve kalın kenarları inceltir."
23. "threshold2 üstü güçlü kenardır; threshold1 altı atılır."
24. "Arada kalan zayıf kenar, güçlü bir kenara bağlıysa korunur."
25. "Eşikler düşükse gürültü kenar olur; yüksekse gerçek kenar kaybolur."
26. "Önce blur uygulamak gereksiz küçük kenarları azaltır."

### Ekran 14.7: karşılaştırma tablosu
4 satır, 3 sütun (`yöntem` · `türev` · `dikkat`): Sobel, Scharr · birinci türev · yön ve çekirdek boyutu; Laplacian · ikinci türev · gürültüye duyarlı; LoG · Gaussian + ikinci türev · sigma seçimi; Canny · çok aşamalı · iki eşik ve ön işleme.
27. "Sobel ve Scharr gradyan bileşenlerini verir."
28. "Canny bu bilgiyi kullanıp ince, tutarlı bir kenar haritası üretir."

---

## Bölüm 15: Eşikleme

- Sınıf `Bolum15`, `BASLIK = "Eşikleme"`, `HAFTA = "hafta 5-6"`
- Hedef süre: **90 sn**. Düzey 2; tepe kavram (beş eşik türü tek piksel satırında) düzey 3.

### Ekran 15.1: tanım + kod
Görsel: formül `I'(x,y) = \begin{cases} 255, & I(x,y) > T \\ 0, & I(x,y) \le T \end{cases}`; kod K15a solda, sağda `img` ve `binary`. Sınav notu: `sinav_notu("threshold iki değer döner: eşik ve görüntü")`.
Kod K15a:
```python
img = cv2.imread("goruntu.jpg",
                 cv2.IMREAD_GRAYSCALE)
_, binary = cv2.threshold(
    img,
    127,
    255,
    cv2.THRESH_BINARY
)
```
1. "Eşikleme (thresholding) her pikseli bir T değeriyle karşılaştırır."
2. "Binary eşiklemede T'den büyükse 255, değilse 0 olur."
3. "127 eşik, 255 eşik üstüne yazılacak en büyük değerdir."
4. "cv2.threshold iki şey döner; ilki eşik, ikincisi görüntüdür."

### Ekran 15.2: beş tür tek satırda (elle hesap, tepe)
Görsel: üstte 1x8 girdi satırı `PikselIzgara` (`MAVI`): `[30, 90, 127, 128, 160, 200, 250, 60]`, `T = 127` (`MOR` etiket); 127'yi geçen hücrelerin üstünde küçük `MOR` işaret. Altına beş çıktı satırı tek tek gelir, her satırın solunda sabit adı (`cv2.THRESH_BINARY` vb., kod yazısıyla): her satırda değişen hücreler bir an `YESIL` çerçeve alır. Değerler `cv2.threshold(satir, 127, 255, tür)` ile hesaplanır. 127 hücresi (eşik değerine eşit) `TURUNCU` vurgulanır.
(ön hesap: BINARY 0 0 0 255 255 255 255 0; BINARY_INV 255 255 255 0 0 0 0 255; TRUNC 30 90 127 127 127 127 127 60; TOZERO 0 0 0 128 160 200 250 0; TOZERO_INV 30 90 127 0 0 0 0 60.)
5. "Aynı sekiz pikseli beş eşik türünden geçirelim; T = 127."
6. "BINARY: eşik üstü 255, altı 0."
7. "BINARY_INV tersidir: eşik üstü 0, altı 255."
8. "TRUNC eşik üstünü 127'ye kırpar, altına dokunmaz; ikili maske üretmez."
9. "TOZERO eşik üstünü korur, altını sıfırlar; TOZERO_INV tersini yapar."
10. "127'ye eşit piksel eşik üstü sayılmaz: koşul büyüktür, eşit değil."

### Ekran 15.3: adaptive threshold
Görsel: `sayfa.png` (eşit olmayan aydınlatma) üstte; altta yan yana `global` ve `adaptive`. Kod K15b solda. Yerel eşik fikri: görüntü üstünde 21x21'lik sarı kare gezer, etiketi `T = yerel ortalama - C`.
Kod K15b:
```python
img = cv2.imread("sayfa.png",
                 cv2.IMREAD_GRAYSCALE)
_, global_ = cv2.threshold(
    img, 127, 255, cv2.THRESH_BINARY)
adaptive = cv2.adaptiveThreshold(
    img,
    255,
    cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
    cv2.THRESH_BINARY,
    21,
    5
)
```
11. "Aydınlatma değişiyorsa tek bir T bütün görüntüye uymaz."
12. "Adaptive threshold her piksel için eşiği yakın çevresinden hesaplar."
13. "21 komşuluk boyutudur ve tek sayı olmalıdır; 5 eşikten çıkarılan sabit C'dir."
14. "MEAN_C komşuluk ortalamasını, GAUSSIAN_C ağırlıklı ortalamayı kullanır."

### Ekran 15.4: Otsu
Görsel: kod K15c solda; sağda `blur` görüntüsünün histogramı (`MOR`), Otsu eşiği yerinde dikey `TURUNCU` çizgi ve değeri; altında `otsu` çıktısı ve `print` satırı. Formül: `\sigma_B^2(T) = \omega_0(T)\,\omega_1(T)\,[\mu_0(T) - \mu_1(T)]^2`; histogramda çizginin solu sınıf 0, sağı sınıf 1 diye hafif renklenir.
Kod K15c:
```python
img = cv2.imread("madeni.png",
                 cv2.IMREAD_GRAYSCALE)
blur = cv2.GaussianBlur(img, (5, 5), 0)
threshold_value, otsu = cv2.threshold(
    blur,
    0,
    255,
    cv2.THRESH_BINARY + cv2.THRESH_OTSU
)
print("Otsu eşiği:", threshold_value)
```
15. "Otsu eşiği histogramdan kendisi seçer."
16. "Eşik histogramı iki sınıfa ayırır; sınıflar arası varyansı en büyük yapan T seçilir."
17. "Burada eşik parametresine 0 yazılır; seçilen eşik ilk dönüş değeridir."
18. "Otsu, iki tepeli histogramda iyi çalışır; aydınlatma değişiyorsa zorlanır."

### Ekran 15.5: karşılaştırma tablosu
3 satır, 3 sütun (`yöntem` · `eşik nasıl seçilir` · `uygun örnek`): global · kullanıcı belirler · homojen aydınlatma; adaptive · yerel hesaplanır · gölgeli belge; Otsu · histogramdan otomatik · iki sınıf belirgin.
19. "Global, adaptive ve Otsu eşiği farklı yerden alır."
20. "Maske siyah-beyaz göründü diye doğru sayılmaz; nesnenin bütünlüğüne bakılır."

---

## Bölüm 16: Kontur, şekil ölçüleri, ROI, işlem hattı

- Sınıf `Bolum16`, `BASLIK = "Kontur, şekil ölçüleri, ROI"`, `HAFTA = "hafta 5-6"`
- Hedef süre: **90 sn**. Düzey 3 (formül + ızgarada elle hesap); tepe kavram (alan, çevre, dairesellik) düzey 4: + parametre şeridi + sınav notu.

### Ekran 16.1: findContours
Görsel: kod K16a solda; sağda `maske.png` ve çıktı satırı. Sınav notu: `sinav_notu("findContours ikili görüntü ister")`.
Kod K16a:
```python
img = cv2.imread("maske.png",
                 cv2.IMREAD_GRAYSCALE)
_, binary = cv2.threshold(
    img, 127, 255, cv2.THRESH_BINARY)
contours, hierarchy = cv2.findContours(
    binary,
    cv2.RETR_EXTERNAL,
    cv2.CHAIN_APPROX_SIMPLE
)
print("Kontur sayısı:", len(contours))
```
1. "Kontur (contour), bir nesnenin sınırını oluşturan noktalar dizisidir."
2. "cv2.findContours ikili görüntü ister; önce eşikleme yapılır."
3. "RETR_EXTERNAL yalnız en dış konturları, CHAIN_APPROX_SIMPLE gereksiz ara noktaları atar."
4. "İki şey döner: kontur listesi ve hiyerarşi."

### Ekran 16.2: ızgarada alan ve çevre (elle hesap)
Görsel: 6x6 ikili `PikselIzgara` (0 ve 255), ortada 4x4 beyaz kare. `findContours` (CHAIN_APPROX_SIMPLE) ile bulunan köşe noktaları piksel merkezlerinde `YESIL` nokta olarak belirir ve çizgiyle birleşir; kenarların uzunluğu 3 yazılır. Formüller: `A = 3 \cdot 3 = 9`, `P = 4 \cdot 3 = 12`, `C = \frac{4\pi A}{P^2} = \frac{36\pi}{144} \approx 0{,}79`. Yanında küçük etiket: "piksel sayısı 16". Değerler `cv2.contourArea` ve `cv2.arcLength` ile hesaplanır.
Girdi: `b = np.zeros((6, 6), np.uint8); b[1:5, 1:5] = 255`. (ön hesap: köşeler (1,1) (1,4) (4,4) (4,1); alan 9,0; çevre 12,0; dairesellik 0,785.)
5. "Küçük bir örnek: 4x4 beyaz kare, yalnız dört köşe noktası tutulur."
6. "Noktalar piksel merkezlerindedir; kenar uzunluğu 3 olur."
7. "contourArea 9 verir, piksel sayısı 16 olduğu hâlde: alan sınırın içidir."
8. "arcLength çevreyi 12 verir; dairesellik 4πA bölü P kare, 0,79."

### Ekran 16.3: gerçek şekiller (kod + çıktı, tepe)
Görsel: kod K16b solda (K16a'dan gelen `contours` girdi); sağda `maske.png` üstünde her konturun numarası, altında çıktı paneli; her `print` satırı belirince ilgili şekil `TURUNCU` çerçeveyle parlar. Ana formül (boy 44) üstte: `C = \frac{4\pi A}{P^2}`. Daireye en yakın değer `YESIL`.
Kod K16b:
```python
# girdi: contours (K16a sonucu)
import math
for i, contour in enumerate(contours):
    area = cv2.contourArea(contour)
    perimeter = cv2.arcLength(contour, True)
    circularity = 4 * math.pi * area / (
        perimeter ** 2)
    print(i, round(area), round(perimeter),
          round(circularity, 2))
```
9. "Gerçek şekillerde alan ve çevre piksel birimindedir, santimetre değil."
10. "arcLength'teki True, konturun kapalı olduğunu söyler."
11. "Daire 1'e en yakın dairesellik değerini alır; üçgen en düşüğünü."

### Ekran 16.4: eşik şeridi (parametre şeridi)
Görsel: `sekiller.png` iki kopya yan yana; solda eşik 127, sağda eşik 250 ile `THRESH_BINARY_INV` maskesi ve üstüne çizilmiş konturlar (`YESIL`); altlarında "eşik 127: 3 kontur", "eşik 250: 4 kontur" (sayılar hesaplanır). Sarı elipsin gri değeri (190) etiketle gösterilir. Kod K16c ekranda eşik değeri `SARI`.
Kod K16c:
```python
img = cv2.imread("sekiller.png")
gray = cv2.cvtColor(img,
                    cv2.COLOR_BGR2GRAY)
_, binary = cv2.threshold(
    gray, 250, 255, cv2.THRESH_BINARY_INV)
contours, _ = cv2.findContours(
    binary,
    cv2.RETR_EXTERNAL,
    cv2.CHAIN_APPROX_SIMPLE
)
```
Şeridin sol yarısı aynı kodun 250 yerine 127 ile koşulmasıdır (ikinci `kos`).
12. "Beyaz zeminde koyu şekiller var; BINARY_INV şekilleri beyaz yapar."
13. "Eşik 127 olunca gri değeri 190 olan sarı elips kaybolur."
14. "Eşikleme yanlışsa konturlar da yanlıştır."

### Ekran 16.5: sınır kutusu, döndürülmüş kutu, ağırlık merkezi
Görsel: kod K16d solda (K16c'nin `img` ve `contours` değişkenleri girdi); sağda `output` görüntüsü: yeşil eksen paralel kutular, mavi döndürülmüş kutular. Sonra kod K16f aynı panelin yerine gelir; `output` üstüne kırmızı merkez noktaları eklenir. Satır vurgusu ilerledikçe ilgili çizim görünür (ara görüntüleri üretmek için kodu parçalara bölüp koşabilirsin; ekrandaki kod aynı kalır).
Kod K16d:
```python
# girdi: img, contours (K16c sonucu)
output = img.copy()
for contour in contours:
    x, y, w, h = cv2.boundingRect(contour)
    cv2.rectangle(output, (x, y),
        (x + w, y + h), (0, 255, 0), 2)
    box = cv2.boxPoints(
        cv2.minAreaRect(contour))
    cv2.polylines(output, [box.astype(
        "int32")], True, (255, 0, 0), 2)
```
Kod K16f:
```python
# girdi: output, contours (K16d sonucu)
for contour in contours:
    M = cv2.moments(contour)
    if M["m00"] == 0:
        continue
    cx = int(M["m10"] / M["m00"])
    cy = int(M["m01"] / M["m00"])
    cv2.circle(output, (cx, cy), 5,
               (0, 0, 255), -1)
```
15. "boundingRect eksenlere paralel kutuyu x, y, w, h olarak verir."
16. "minAreaRect eğik nesneye daha sıkı oturan döndürülmüş kutuyu bulur."
17. "Momentlerden ağırlık merkezi çıkar: cx = m10 / m00, cy = m01 / m00."

### Ekran 16.6: ROI ve işlem hattı
Görsel: `goruntu.jpg` üstünde sarı dikdörtgen (x=100, y=80, w=300, h=200), yanında `roi` büyütülmüş; kod K16e. Sınav notu: `sinav_notu("ROI dilimi img[y:y+h, x:x+w]: önce satır")`. Sonra sekiz kutulu işlem hattı şeridi hızla soldan sağa yanar: oku → renk uzayı → gürültü azalt → eşikle → maskeyi temizle → kontur → ölç → kaydet.
Kod K16e:
```python
img = cv2.imread("goruntu.jpg")
x, y, w, h = 100, 80, 300, 200
roi = img[y:y+h, x:x+w]
print(roi.shape)
```
18. "ROI (region of interest), görüntünün yalnız ilgilendiğimiz bölgesidir."
19. "NumPy diliminde önce satır gelir: img[y:y+h, x:x+w]."
20. "ROI'de bulunan kontur ROI koordinatındadır; orijinale çizerken x ve y eklenir."
21. "Gerçek projede bu adımlar bir işlem hattıdır; her adımın çıktısı kontrol edilir."

---

## Bölüm 17: Öznitelik çıkarımı

- Sınıf `Bolum17`, `BASLIK = "Öznitelik çıkarımı"`, `HAFTA = "hafta 7"`
- Hedef süre: **50 sn**. Düzey 3; tepe kavram (öznitelik vektörü) düzey 4: + parametre şeridi yerine iki görüntü yan yana + sınav notu.

### Ekran 17.1: görüntüden vektöre
Görsel: akış: `tugla.png` görüntüsü → ok → "öznitelik çıkarımı" kutusu → ok → vektör `x = [\mu,\ \sigma]` → ok → "sınıflandırma" kutusu ("sağlam / kusurlu" etiketi). Akış soldan sağa kurulur.
1. "Öznitelik çıkarımı (feature extraction), görüntüyü anlamlı sayılarla temsil etmektir."
2. "Bu sayılar bir vektörde toplanır; sınıflandırıcı kararı bu vektörden verir."
3. "Öznitelik çıkarmak doğru sınıflandırmayı tek başına garanti etmez."

### Ekran 17.2: ortalama ve standart sapma (elle hesap)
Görsel: 3x3 `PikselIzgara` girdi; formüller: `\mu = \frac{1}{N}\sum I_i`, `\sigma = \sqrt{\frac{1}{N}\sum (I_i - \mu)^2}`; sayılar ızgaradan taşınır, sonuçlar `YESIL`.
Girdi: `[[100, 120, 110], [90, 130, 140], [100, 110, 90]]`. (ön hesap: μ = 110, σ = 16,33.)
4. "Ortalama μ genel parlaklığı, standart sapma σ yayılımı ölçer."
5. "Bu dokuz pikselde μ = 110, σ yaklaşık 16,3."

### Ekran 17.3: iki doku, iki vektör (kod + çıktı)
Görsel: kod K17a solda; sağda `tugla.png` ve `cim.png` yan yana, altlarında kendi vektörleri (çıktıdan). Sınav notu: `sinav_notu("ortalama ve σ şekli ya da konumu anlatmaz")`.
Kod K17a:
```python
for ad in ["tugla.png", "cim.png"]:
    gri = cv2.imread(ad,
                     cv2.IMREAD_GRAYSCALE)
    x = [gri.mean(), gri.std()]
    print(ad, np.round(x, 1))
```
6. "Her görüntü artık iki sayıyla temsil edilir."
7. "Ama bu iki sayı köşelerin yerini ya da doku yönünü söylemez."

### Ekran 17.4: yerel ve küresel
Görsel: aynı `tugla.png` iki kez: solda tüm görüntüyü saran tek çerçeve (`küresel`), sağda küçük sarı pencereler (`yerel`). Altında öznitelik türleri altı küçük etiket olarak sırayla: yoğunluk · geometrik · kenar · köşe · doku · yerel tanımlayıcı.
8. "Küresel öznitelik bütün görüntüyü özetler; ortalama yoğunluk gibi."
9. "Yerel öznitelik küçük bir bölgeyi anlatır; köşe noktaları ve LBP gibi."
10. "Yerel öznitelikler nesnenin bir kısmı görünse bile işe yarar."
11. "Öznitelik türleri: yoğunluk, geometri, kenar, köşe, doku ve yerel tanımlayıcılar."
12. "Çok öznitelik her zaman daha iyi değildir; yanlış seçilen öznitelik ayırt etmez."

---

## Bölüm 18: Köşe tespiti: Harris

- Sınıf `Bolum18`, `BASLIK = "Köşe tespiti: Harris"`, `HAFTA = "hafta 7"`
- Hedef süre: **115 sn**. Düzey 3; tepe kavram (yapı tensörü M ve R) düzey 4: + parametre şeridi + sınav notu.

### Ekran 18.1: üç pencere (mekanizma)
Görsel: 9x9 `PikselIzgara` (0 ve 1; sağ alt 5x5 blok 1 = beyaz): `I = np.zeros((9,9)); I[4:, 4:] = 1`. Üç sarı 3x3 pencere sırayla gelir: düz (sol üst, satır 0-2, sütun 0-2), kenar (satır 6-8, sütun 3-5), köşe (satır 3-5, sütun 3-5). Her pencere dört yöne küçük kaydırılır (oklar); altındaki içerik değişiyorsa ok `TURUNCU`, değişmiyorsa `DIM`. Etiketler: "düz: değişim yok", "kenar: bir yönde", "köşe: iki yönde".
1. "Köşe, yoğunluğun iki farklı yönde birden değiştiği yerdir."
2. "Küçük bir pencereyi her yöne kaydıralım."
3. "Düz bölgede hiçbir yönde değişim olmaz."
4. "Kenarda yalnız kenara dik yönde değişim olur."
5. "Köşede her yönde değişim olur; köşe ayırt edicidir."

### Ekran 18.2: gradyanlardan yapı tensörü (elle hesap)
Görsel: aynı 9x9 görüntünün `Ix` ve `Iy` ızgaraları (`cv2.Sobel(I, cv2.CV_32F, 1, 0, ksize=3)` ve `0, 1`), yan yana, `ton=False`. Köşe penceresi (satır 3-5, sütun 3-5) iki ızgarada sarı çerçeve. Formül (ana, boy 44): `M = \begin{bmatrix} \sum I_x^2 & \sum I_x I_y \\ \sum I_x I_y & \sum I_y^2 \end{bmatrix}`. Pencere içindeki dokuz `Ix` değerinin karesi toplanır (sayılar `TransformFromCopy` ile taşınır), sonuç M'nin sol üst hücresine iner; diğer üç eleman hızla dolar.
(ön hesap, köşe penceresi: Ix = [[1,1,0],[3,3,0],[4,4,0]], Iy = [[1,3,4],[1,3,4],[0,0,0]]; M = [[52, 16], [16, 52]].)
6. "Önce her pikselin yatay ve dikey türevi alınır: Ix ve Iy."
7. "Pencere içindeki türev çarpımları toplanır; bu 2x2 matrise yapı tensörü denir."
8. "Köşe penceresinde Ix kareler toplamı 52, Iy kareler toplamı 52, çapraz toplam 16."
9. "M'nin iki özdeğeri, iki ana yöndeki değişimin büyüklüğüdür."

### Ekran 18.3: özdeğer ve R (tablo + formül)
Görsel: formül `R = \det(M) - k\,[\mathrm{trace}(M)]^2`; köşe için açılım: `52 \cdot 52 - 16^2 - 0{,}04 \cdot 104^2 = 2015{,}4` (hesaplanır). Altında üç satırlı tablo (`pencere` · `λ1, λ2` · `R`): düz · 0, 0 · 0; kenar · 0, 96 · -368,6; köşe · 36, 68 · 2015,4 (değerler `np.linalg.eigvalsh` ve R formülüyle hesaplanır, k = 0,04). Sağda λ1-λ2 düzlemi: küçük kare "düz" (iki küçük), iki şerit "kenar" (biri büyük), köşegen üstü "köşe" (ikisi büyük); üç pencere bu düzlemde nokta olarak belirir.
(ön hesap: kenar penceresi M = [[96, 0], [0, 0]], R = -368,64; düz M = 0, R = 0.)
10. "Harris özdeğerleri tek tek hesaplamaz; R = det(M) - k·iz(M)² kullanır."
11. "det(M) iki özdeğerin çarpımı, iz(M) toplamıdır."
12. "Köşe penceresinde R = 2015: büyük pozitif, güçlü köşe."
13. "Kenar penceresinde bir özdeğer sıfır, R negatif: -368,6."
14. "Düz pencerede iki özdeğer de sıfır, R sıfır."
15. "Kural: büyük pozitif R köşe, negatif R kenar, sıfıra yakın R düz bölge."

### Ekran 18.4: OpenCV ile Harris (kod + çıktı)
Görsel: kod K18a solda; sağda üstte `R` haritası (`goruntu(R)`), altta `sonuc` (kırmızı köşeler). Satır vurgusu: `np.float32` satırında sınav notu belirir: `sinav_notu("cornerHarris float32 ister")`.
Kod K18a:
```python
goruntu = cv2.imread("satranc.png")
gri = cv2.cvtColor(goruntu,
                   cv2.COLOR_BGR2GRAY)
gri_float = np.float32(gri)
R = cv2.cornerHarris(
    gri_float,
    blockSize=2,
    ksize=3,
    k=0.04
)
sonuc = goruntu.copy()
sonuc[R > 0.01 * R.max()] = [0, 0, 255]
```
16. "cv2.cornerHarris tek kanallı float32 görüntü ister; np.float32 bunu yapar."
17. "blockSize komşuluk boyutu, ksize Sobel çekirdeği, k Harris sabitidir."
18. "k genellikle 0,04 ile 0,06 arasında seçilir."
19. "Sonuç her piksel için bir R değeridir; parlak noktalar köşedir."
20. "R, en büyük yanıtın yüzde 1'inden büyükse piksel kırmızıya boyanır."

### Ekran 18.5: eşik şeridi (parametre şeridi)
Görsel: `goruntu.jpg` gri sürümünde Harris (aynı parametreler), üç eşik katsayısı yan yana: `0.001`, `0.01`, `0.1`; her birinde köşe pikselleri kırmızı, altında aday piksel sayısı (`(R > c * R.max()).sum()` ile hesaplanır). Sınav notu: `sinav_notu("0,01 evrensel değil, deneysel seçim")`.
Kod K18b:
```python
goruntu = cv2.imread("goruntu.jpg")
gri = cv2.cvtColor(goruntu,
                   cv2.COLOR_BGR2GRAY)
R = cv2.cornerHarris(np.float32(gri),
                     2, 3, 0.04)
for c in (0.001, 0.01, 0.1):
    print(c, (R > c * R.max()).sum())
```
21. "Eşik katsayısı küçülürse aday sayısı artar, yanlış köşe de artar."
22. "Katsayı büyürse zayıf köşeler kaçar."
23. "R'nin büyüklüğü kontrasta bağlıdır; tek eşik her görüntüye uymaz."
24. "blockSize büyürse yakın köşeler birbirinden zor ayrılır."
25. "ksize pozitif tek sayıdır: 3, 5 ya da 7."
26. "Harris, gürültü ve ölçek değişiminden etkilenir."
27. "Sınavda R'nin işaretinden bölge türünü okumak sorulabilir."

---

## Bölüm 19: Shi-Tomasi ve köşe karşılaştırması

- Sınıf `Bolum19`, `BASLIK = "Shi-Tomasi ve karşılaştırma"`, `HAFTA = "hafta 7"`
- Hedef süre: **55 sn**. Düzey 3; tepe kavram (R = min(λ1, λ2)) düzey 4.

### Ekran 19.1: küçük özdeğer
Görsel: ana formül `R_{ST} = \min(\lambda_1, \lambda_2)` (boy 44). Bölüm 18'in üç penceresi tablo olarak geri gelir (`pencere` · `λ1, λ2` · `min`): düz · 0, 0 · 0; kenar · 0, 96 · 0; köşe · 36, 68 · 36 (hesaplanır: 9x9 görüntü, Sobel ksize=3, 3x3 pencere, aynı pencere konumları: düz satır 0-2 sütun 0-2, kenar satır 6-8 sütun 3-5, köşe satır 3-5 sütun 3-5). Köşe satırının `min` hücresi `YESIL`.
1. "Shi-Tomasi iki özdeğerden küçüğüne bakar."
2. "Küçük özdeğer bile büyükse nokta iki yönde de ayırt edicidir."
3. "Kenarda küçük özdeğer sıfırdır; köşede 36."

### Ekran 19.2: goodFeaturesToTrack (kod + çıktı + şerit)
Görsel: kod K19a solda, çıktı satırı altında; sonra K19a'nın yerine K19b gelir, sağda `sonuc` (kırmızı daireler). Sonra parametre şeridi: K19a aynı kodla `maxCorners` = 10, 50, 100 koşar (değer `SARI`), K19b ile çizilir; üç sonuç yan yana, altlarında bulunan köşe sayısı (`len(koseler)`). Sınav notu: `sinav_notu("maxCorners en fazla sayıdır, garanti değil")`.
Kod K19a:
```python
goruntu = cv2.imread("goruntu.jpg")
gri = cv2.cvtColor(goruntu,
                   cv2.COLOR_BGR2GRAY)
koseler = cv2.goodFeaturesToTrack(
    gri,
    maxCorners=100,
    qualityLevel=0.01,
    minDistance=10)
print(koseler.shape)
```
Kod K19b:
```python
# girdi: gri, koseler (K19a sonucu)
sonuc = cv2.cvtColor(gri,
                     cv2.COLOR_GRAY2BGR)
if koseler is not None:
    for nokta in koseler:
        x, y = nokta.ravel()
        cv2.circle(sonuc, (int(x), int(y)),
                   4, (0, 0, 255), -1)
```
4. "cv2.goodFeaturesToTrack Shi-Tomasi köşelerini seçer."
5. "maxCorners en fazla köşe sayısıdır; 100 yazınca 100 bulunacağı garanti değil."
6. "qualityLevel en iyi köşeye göre göreli eşiktir; 0,01 yüzde 1 demek."
7. "minDistance iki köşe arasındaki en küçük piksel uzaklığıdır."
8. "useHarrisDetector=True verilirse aynı fonksiyon Harris kullanır."
9. "Her nokta ravel ile x, y'ye açılır ve daire olarak çizilir."

### Ekran 19.3: karşılaştırma tablosu
3 satır, 3 sütun (`ölçüt` · `Harris` · `Shi-Tomasi`): yanıt · det - k·iz² · min(λ1, λ2); kullanım · yanıt haritasını incelemek · güçlü köşe seçip izlemek; ortak zayıflık · gürültü, ölçek · gürültü, ölçek.
10. "Harris yanıt haritası verir; Shi-Tomasi doğrudan en güçlü noktaları seçer."
11. "İkisinde de adaylar bir eşikle seçilir."
12. "İkisi de gürültüden ve ölçek değişiminden etkilenir."
13. "Köşe noktaları eşleştirme, takip ve kamera kalibrasyonunda kullanılır."

---

## Bölüm 20: Doku ve GLCM

- Sınıf `Bolum20`, `BASLIK = "Doku ve GLCM"`, `HAFTA = "hafta 7"`
- Hedef süre: **125 sn**. Düzey 4 (formül + elle hesap + parametre şeridi + sınav notu); tepe kavram (4x4 görüntüden elle GLCM) düzey 5: + `Turetme` + ızgaranın tamamında elle hesap + kodun satır satır okunması.

### Ekran 20.1: doku nedir
Görsel: `tugla.png` ve `cim.png` yan yana (her biri yükseklik en az 3,2). Sonra istatistiksel formüller tek satır: `H = -\sum_i p(i) \log_2 p(i)`. Ardından iki 4x4 ızgara (`ton=True`, `vmax=3`): A = `[[0,0,1,1],[0,0,1,1],[0,2,2,2],[2,2,3,3]]`, B = `[[0,1,0,1],[1,0,1,0],[2,2,3,2],[0,2,3,2]]`; altlarında histogramları (`np.bincount`, 4 kutu, `MOR`): aynı çıkar.
1. "Doku (texture), yoğunlukların uzayda nasıl dağıldığı ve tekrar ettiğidir."
2. "Tek pikselden değil, komşu pikseller arasındaki ilişkiden anlaşılır."
3. "Ortalama, varyans ve entropi histogramdan hesaplanır."
4. "Bu iki görüntünün histogramı aynı, dokusu farklı."
5. "Histogram konumu bilmez; komşuluğu sayan bir araç gerekir."

### Ekran 20.2: GLCM'yi elle kurmak (mekanizma + tam ızgara elle hesap, tepe)
Görsel: solda A ızgarası (4x4, `MAVI`), sağda boş 4x4 GLCM tablosu (`ton=False`), satır başlıkları i = 0..3, sütun başlıkları j = 0..3. `d = 1`, `θ = 0` (sağdaki komşu) etiketi `SARI`. Her satırdaki üç komşu çift sırayla: iki hücre sarı çerçeve alır, ok soldan sağa, GLCM'de (i, j) hücresi 1 artar (sayı değişir). İlk satırın üç çifti yavaş (her biri 0,8 sn), kalan 9 çift hızlı (her biri 0,25 sn). Sonuç GLCM `graycomatrix(A, [1], [0], levels=4)` ile hesaplanır.
(ön hesap: `[[2,2,1,0],[0,2,0,0],[0,0,3,1],[0,0,0,1]]`, toplam 12.)
Sonra `Turetme` bloğu (boy 34): satır 1 `P_{sym} = P + P^T` (simetrik matris yanda ızgara olarak belirir: `[[4,2,1,0],[2,4,0,0],[1,0,6,1],[0,0,1,2]]`, toplam 24); satır 2 `P_{norm}(i,j) = P_{sym}(i,j) / 24`; satır 3 `\sum_i \sum_j P(i,j) = 1`.
6. "GLCM (gray-level co-occurrence matrix), piksel çiftlerini sayar."
7. "d = 1 ve θ = 0: her pikseli hemen sağındaki komşusuyla eşleştiriyoruz."
8. "Sol üstte 0'ın sağında 0 var: (0, 0) hücresi bir artar."
9. "Sonra 0 ile 1: (0, 1) hücresi; sonra 1 ile 1: (1, 1) hücresi."
10. "On iki çiftin hepsi sayılınca GLCM tamamlanır; toplam 12."
11. "symmetric=True, çifti ters sırada da sayar: matrise transpozu eklenir."
12. "normed=True, her hücreyi toplama böler; hücreler olasılık gibi okunur."

### Ekran 20.3: kontrast ve homojenlik (formül + türetme + elle hesap)
Görsel: normalize simetrik GLCM ızgarası (`bicim="%.2f"`). Yanında ağırlık ızgarası `(i - j)^2` (`SARI`, köşegen 0, köşeler 9). `Turetme(baslik="nereden geliyor?")`: satır 1 `\text{contrast} = \sum_{i,j} P(i,j)\,(i-j)^2`; satır 2 yazi: "köşegenden uzak çift = büyük sıçrama"; satır 3 `\text{homogeneity} = \sum_{i,j} \frac{P(i,j)}{1+(i-j)^2}`; satır 4 yazi: "köşegene yakın çift = benzer komşu". Elle hesap: köşegen dışı sıfır olmayan hücreler tek tek çarpılır: `\frac{2\cdot 1 + 2\cdot 1 + 1\cdot 4 + 1\cdot 4 + 1\cdot 1 + 1\cdot 1}{24} = \frac{14}{24} = 0{,}58`; homojenlik `0{,}81`. Değerler `graycoprops` ile denetlenir. Sonra enerji: `\text{ASM} = \sum P^2`, `\text{energy} = \sqrt{\text{ASM}}` ve korelasyon tek etiket.
(ön hesap: contrast 0,5833; homogeneity 0,8083; ASM 0,1458; energy 0,3819; correlation 0,7195. B görüntüsü için contrast ve homojenlik de hesaplanıp A'nın yanına küçük yazılır.)
13. "Kontrast, her hücreyi köşegene uzaklığının karesiyle tartar."
14. "Komşular çok farklıysa çift köşegenden uzağa düşer; kontrast büyür."
15. "Bu görüntüde köşegen dışı hücrelerden kontrast 14 bölü 24, yani 0,58."
16. "Homojenlik tersini yapar: köşegene yakın çiftleri ödüllendirir; burada 0,81."
17. "ASM olasılıkların kareler toplamıdır; energy onun kareköküdür."
18. "Korelasyon satır ve sütun yoğunlukları arasındaki ilişkiyi ölçer."
19. "Histogramı aynı olan B görüntüsünde kontrast farklı çıkar; GLCM komşuluğu görür."

### Ekran 20.4: graycomatrix kodu satır satır (kod + çıktı)
Görsel: kod K20a solda; satır vurgusu satır satır iner, her satırda sağda kısa etiket: `distances=[1]` → "1 piksel uzaklık"; `angles` → dört yön okları (0°, 45°, 90°, 135°) küçük ızgarada; `levels=256` → "8 bit"; `symmetric`, `normed` → önceki ekranın iki adımı. Sonra kod K20b ve çıktı paneli; aynı iki kod `cim.png` ile de koşar, iki çıktı alt alta (etiket `tugla` ve `cim`).
Kod K20a:
```python
from skimage.feature import (
    graycomatrix, graycoprops)
gri = cv2.imread("tugla.png",
                 cv2.IMREAD_GRAYSCALE)
glcm = graycomatrix(
    gri,
    distances=[1],
    angles=[0, np.pi / 4,
            np.pi / 2, 3 * np.pi / 4],
    levels=256,
    symmetric=True,
    normed=True)
```
Kod K20b:
```python
# girdi: glcm, graycoprops (K20a sonucu)
for ozellik in ["contrast", "homogeneity",
                "energy", "correlation"]:
    degerler = graycoprops(glcm, ozellik)
    print(ozellik, degerler.round(2))
```
20. "graycomatrix GLCM'yi kurar; ilk parametre gri görüntüdür."
21. "distances=[1] bir piksel uzaklıktaki çiftleri sayar."
22. "angles dört yön verir ve radyan cinsindendir: 0, π/4, π/2, 3π/4."
23. "levels=256 sekiz bitlik görüntü içindir."
24. "symmetric ve normed az önce elle yaptığımız iki adımdır."
25. "graycoprops her uzaklık ve açı için ayrı değer döner: burada dört sayı."
26. "Tuğla ile çimin değerleri farklıdır; doku bu sayılarla ayrılır."

### Ekran 20.5: sınav notları
Görsel: üç `sinav_notu` alt alta, her biri en az 3 sn: "energy = kök ASM, ASM ile aynı değil"; "açılar radyan: np.pi / 4"; "karşılaştırırken aynı d ve θ kullan".
27. "Enerji ile ASM'yi karıştırmayın: enerji ASM'nin köküdür."
28. "Açı derece değil radyan yazılır."
29. "İki görüntü yalnız aynı uzaklık ve açıyla karşılaştırılır."
30. "Yüksek kontrast tek başına kusur kanıtı değildir; ışık da etkiler."

---

## Bölüm 21: LBP

- Sınıf `Bolum21`, `BASLIK = "Yerel ikili örüntü: LBP"`, `HAFTA = "hafta 7"`
- Hedef süre: **80 sn**. Düzey 4; tepe kavram (3x3 komşulukta elle LBP kodu) düzey 5: + `Turetme` + ızgaranın tamamında elle hesap + kodun satır satır okunması.

### Ekran 21.1: 3x3 komşulukta LBP kodu (mekanizma + elle hesap, tepe)
Görsel: solda 3x3 girdi ızgarası `[[6, 5, 2], [7, 6, 1], [9, 8, 7]]` (`ton=False`, merkez `TURUNCU` çerçeve). Komşular sırayla merkezle karşılaştırılır; her karşılaştırmada komşu hücre bir an sarı, sağdaki 3x3 bit ızgarasında o konuma 1 (`YESIL`) ya da 0 (`DIM`) yazılır. Sıra: p = 0 sağ komşudan başlar, saat yönünün tersine döner (sağ, sağ üst, üst, sol üst, sol, sol alt, alt, sağ alt); her bitin yanında ağırlığı `2^p` küçük `SARI` yazı. Sonra `Turetme`: satır 1 `s(g_p - g_c) = 1 \text{ if } g_p \ge g_c,\ 0 \text{ else}`; satır 2 `\text{LBP}_{P,R} = \sum_{p=0}^{P-1} s(g_p - g_c)\, 2^p`; satır 3 bitler ve çarpımlar açılımı; satır 4 sonuç (hesaplanır). Sonuç `YESIL` kutu.
(ön hesap: komşular sırayla 1, 2, 5, 6, 7, 9, 8, 7; bitler 0 0 0 1 1 1 1 1; kod 8 + 16 + 32 + 64 + 128 = 248.)
Sınav notu: `sinav_notu("başlangıç komşusu ve yön tanıma bağlı: soruda verileni kullan")`.
1. "LBP (local binary pattern), her komşuyu merkez pikselle karşılaştırır."
2. "Komşu merkezden büyük ya da eşitse 1, küçükse 0 yazılır."
3. "Merkez 6: sağdaki 1 küçük, 0; sol üstteki 6 eşit, 1."
4. "Sekiz bit, 2'nin kuvvetleriyle tartılıp toplanır."
5. "Bu komşulukta kod 8 + 16 + 32 + 64 + 128 = 248."
6. "P = 8 olunca kod 0 ile 255 arasında bir tamsayıdır."
7. "Sınavda başlangıç komşusu ve dönüş yönü verilir; ona uyun."

### Ekran 21.2: P ve R
Görsel: merkez nokta çevresinde iki daire: R = 1 üzerinde 8 nokta (`P = 8`), R = 2 üzerinde 16 nokta (`P = 16`); noktalar sırayla belirir.
8. "P komşu sayısı, R komşuların merkeze uzaklığıdır."
9. "P = 8, R = 1 yaygın başlangıçtır; P artınca histogram da büyür."

### Ekran 21.3: local_binary_pattern kodu satır satır (kod + çıktı)
Görsel: kod K21a solda, satır satır vurgulanır; sağda `gri` (tuğla) ve `lbp` görüntüsü yan yana. Sonra kod K21b ve çıktı paneli; yanında `lbp` histogramının yalnız dolu kutuları (`MOR`, `np.unique(lbp)` sayısı kadar çubuk). Sınav notu: `sinav_notu("uniform için 256 kutu ideal değil")`.
Kod K21a:
```python
from skimage.feature import (
    local_binary_pattern)
gri = cv2.imread("tugla.png",
                 cv2.IMREAD_GRAYSCALE)
P = 8
R = 1
lbp = local_binary_pattern(
    gri,
    P=P,
    R=R,
    method="uniform"
)
```
Kod K21b:
```python
# girdi: lbp (K21a sonucu)
hist, sinirlar = np.histogram(
    lbp.ravel(),
    bins=256,
    range=(0, 256),
    density=True
)
print("Öznitelik sayısı:", len(hist))
print("Dolu kutu:", (hist > 0).sum())
```
10. "local_binary_pattern her piksele bir LBP kodu yazar."
11. "method='uniform', az bit geçişi olan örüntüleri ayrı tutar."
12. "Sonuç bir kod görüntüsüdür; doku desenini taşır."
13. "Doku tanımlayıcısı bu kodların histogramıdır."
14. "lbp.ravel diziyi düzleştirir; bins=256, range=(0, 256) kutuları kurar."
15. "density=True histogramı olasılık yoğunluğu olarak normalize eder."
16. "Uniform yöntemde kod sayısı az olduğundan kutuların çoğu boş kalır."
17. "Kutu sayısı P ve method ile uyumlu seçilmelidir."

### Ekran 21.4: GLCM ile LBP
Görsel: iki sütunlu kısa karşılaştırma (2 satır): GLCM · gri seviye çiftlerini sayar; LBP · yerel örüntüyü bit olarak kodlar.
18. "GLCM çift sayar, LBP yerel örüntüyü kodlar."
19. "İkisi de doku özniteliğidir ve birlikte kullanılabilir."

---

## Bölüm 22: Uygulamalar ve sınav özeti

- Sınıf `Bolum22`, `BASLIK = "Uygulamalar ve sınav özeti"`, `HAFTA = "hafta 7"`
- Hedef süre: **45 sn**. Özet.

### Ekran 22.1: birleşik vektör ve ölçeklendirme
Görsel: metal yüzey akışı kısa şerit: gri görüntü → köşe sayısı → GLCM kontrast, homojenlik → LBP histogramı → sınıflandırıcı. Sonra vektör `x = [\text{köşe sayısı},\ \text{contrast},\ \text{homogeneity},\ \dots]` ve altında iki sayı aralığı etiketi: "köşe sayısı: yüzler", "homojenlik: 0-1". Formül (ana): `z = \frac{x - \mu}{\sigma}`. Sınav notu: `sinav_notu("μ ve σ yalnız eğitim verisinden: yoksa veri sızıntısı")`.
1. "Köşe, GLCM ve LBP öznitelikleri tek bir vektörde birleştirilebilir."
2. "Ama aralıkları farklıdır: köşe sayısı yüzlerce, homojenlik 0 ile 1 arası."
3. "Standartlaştırma her özniteliği z = (x - μ) / σ ile aynı ölçeğe getirir."
4. "μ ve σ yalnız eğitim verisinden öğrenilir; test verisi kullanılırsa sızıntı olur."
5. "Aydınlatma kontrol edilmezse model kusuru değil ışığı öğrenir."

### Ekran 22.2: fonksiyon → ne döner (iki tablo)
Görsel: iki karşılaştırma tablosu arka arkaya, her biri 4 satır, 3 sütun (`fonksiyon` · `ne döner` · `örnek`); örnek sütunu kod K22a'nın çıktısından doldurulur (bu kod ekrana gelmez, yalnız sayıları üretir).
Tablo 1: `cv2.threshold` · (eşik, görüntü) · `t` ve `b.shape`; `cv2.findContours` · (konturlar, hiyerarşi) · `len(c)`; `cv2.Sobel` · float türev dizisi · `gx.dtype`; `cv2.Canny` · 0/255 kenar haritası · `np.unique(e)`.
Tablo 2: `cv2.cornerHarris` · R haritası, float32 · `R.dtype`; `cv2.goodFeaturesToTrack` · (N, 1, 2) nokta dizisi ya da None · `k.shape`; `graycomatrix` · 4 boyutlu dizi · `glcm.shape`; `local_binary_pattern` · kod görüntüsü · `lbp.shape`.
Kod K22a (ekrana gelmez):
```python
from skimage.feature import (
    graycomatrix, local_binary_pattern)
g = cv2.imread("goruntu.jpg", 0)
t, b = cv2.threshold(g, 127, 255, 0)
c, h = cv2.findContours(b, 0, 2)
gx = cv2.Sobel(g, cv2.CV_32F, 1, 0)
e = cv2.Canny(g, 80, 160)
R = cv2.cornerHarris(np.float32(g), 2, 3,
                     0.04)
k = cv2.goodFeaturesToTrack(g, 100,
                            0.01, 10)
glcm = graycomatrix(g, [1], [0, np.pi / 2],
                    levels=256)
lbp = local_binary_pattern(g, 8, 1)
print(t, b.shape, len(c), gx.dtype,
      np.unique(e), R.dtype, k.shape,
      glcm.shape, lbp.shape)
```
6. "Sınavda en çok sorulan şey: fonksiyon ne alır, ne döner."
7. "threshold ve findContours ikişer değer döner."
8. "Sobel float, Canny yalnız 0 ve 255 içeren görüntü döner."
9. "cornerHarris float32 R haritası, goodFeaturesToTrack nokta dizisi döner."
10. "graycomatrix dört boyutludur: seviye, seviye, uzaklık, açı."
11. "İyi analiz algoritmayı koşmak değil, parametreyi gerekçelendirmektir."
