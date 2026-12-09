# rl-kisa: klip üreten işçi için ortak kılavuz (v2, 2026-12-02; Salih'in akış güncellemesi)

Amaç: Salih pekiştirmeli öğrenmeyi sıfırdan öğreniyor (bitirme tezi: iki eklemli robot kolda modelleme ve yörünge takibi; sinir ağı, model tabanlı kontrol, pekiştirmeli öğrenme). Örnek her klipte aynıdır: iki eklemli düzlemsel kol.

## Öğrenme akışı (her parça bu sırayla tüketilir)

1. **Klip** (solda üstte). Tek başına yeter: izleyen, fikrin mantıksal, görsel ve geometrik anlamını ilk kez burada kavrar. Klibe geri dönmek isteğe bağlıdır; sayfa bunu şart koşmaz.
2. **Anlatım metni** (sağda). Gerekçe, tanım, türetme, sayılar.
3. **Adım adım çizim** (solda, klibin altında). Metin sırası gelince "soldaki çizime bak" diye gönderir; Salih çizimi inceler, metinde kaldığı yerden sürdürür.
4. **Kontrol sorusu**, sonra sohbet paneli.

Her dört sayfada bir **defter özeti** parçası gelir (aşağıda).

## Dosyalar (hepsi bu dizinde, yollar mutlak)

- `C:\sistem\sistem\jarvis\cc\film\rl-kisa\stil.py`: palet (küçük harfli adlar: ink, dim, mavi, yesil, sari, kirmizi, turuncu, cizgi), `yazi()`, `virgullu()`, taban sınıf `Kisa` (alt bant `self.anlat(metin, bekle=..., renk=...)`). Var olan davranışı değiştirme; üç boyutlu sahne için yeni taban sınıf eklenebilir.
- `sim.py`: kol benzetimi ve tek eklemli ızgara örneği (`tek_*`, `iz_*`, `mc_*`, `td_degerlendir`, `q_ogren`). Yeni fonksiyon eklenebilir; var olanların davranışı değişmez (eski klipler ona bağlı).
- `bolum_01.py` … `bolum_08.py`: örnek sahneler. Yeni sayfa = `bolum_NN.py`, sınıflar `BolumNN` (parca alanı), `BolumNNa`, `BolumNNb`.
- İşleme: `bash isle.sh NN a m` ve `bash isle.sh NN b m` (720p, 30 kare/sn). Çıktı `media_bNNa/videos/bolum_NN/720p30/bolum_NNa.mp4`.
- Sayfa: `C:\sistem\sistem\jarvis\.lavish\rl-ders-2.html` (sayfa 5-8), sonraki dörtlük `rl-ders-3.html` (sayfa 9-12). Klipler `.lavish\rl-ders-N\NNa.mp4` yoluna kopyalanır; sayfada `src="rl-ders-N/NNa.mp4"`.

## Klip kuralları

1. **Klip görsel tasvirdir, işlem değil.** Klibin işi, yazının ve adım adım çizimin verimli anlatamadığı şeyi göstermektir: hareket, biçim, geometri, bir şeyin zamanla nasıl değiştiği. Sayı sayı hesap, tablo doldurma, denklem açma klibe konmaz; onlar metnin ve adım adım çizimin işidir. Ekranda denklem yalnız resimdeki bir şeye etiket olarak durur. Ölçüt: gün sonunda her şey okuyarak da öğrenilebilir; ama görsel ve geometrik bir tasviri metinle izah etmeye çalışmaktansa doğrudan göstermek daha iyidir. Klip o "gösterilmesi daha iyi" kısmı taşır; metinle rahatça anlatılan kısım metinde kalır.
2. **Klip tek başına yeter.** Metni okumamış biri klibi izleyince fikrin ne olduğunu ve neden öyle olduğunu söyleyebilmeli. Alt bant cümleleri kısa, sade Türkçe; sadeden ayrıntıya akar. Her simge ilk geçtiği yerde tanımlanır.
3. Bir klip = tek fikir. 20-45 saniye.
4. **Üç boyut gerektiğinde kullanılır.** İki değişkenli bir büyüklük (değer haritası V(hata, hız), Q yüzeyi, maliyet yüzeyi, kolun çalışma uzayı) yüzey olarak, kamera hareketiyle gösterilir. Üç boyut süs değildir: düz resim aynı şeyi gösteriyorsa düz resim kalır.
5. **Araç seçimi (işçinin kararı; ölçüt anlaşılırlık):**
   - Manim iki boyut: varsayılan. Düzlemde hareket, ok, harita, eğri.
   - Manim `ThreeDScene`: yüzey, kamera dönüşü, üç boyutlu kol.
   - matplotlib (3B dahil) + ffmpeg: veri yoğun grafik, çok sayıda eğri, ısı haritası dizisi. Kurulu: `C:\tools\manim-venv` (manim 0.20.1, matplotlib 3.11.2).
   - Sayfa içi etkileşimli çizim (SVG + betik, ya da CDN'den three.js / Plotly): Salih'in kendi eliyle çevirmesi, kaydırması, bir düğmeyi oynatması anlamayı artırıyorsa. Klibin yerine geçmez, yanına gelir.
   - Fizik motoru (MuJoCo, PyBullet), Blender ya da başka bir araç: daha iyi çıktı vereceğine inanıyorsan sormadan kur ve kullan (Salih 2026-12-02). Python paketleri `C:	ools\manim-venv` içine; ne kurduğunu raporda yaz.
6. Ekrandaki her sayı `sim.py` hesabından gelir; elle sayı yazılmaz. Cümle ile hesap çelişmemeli: cümleyi yazmadan önce sayıyı koştur ve bak.
7. Elle yazılmış ajan "öğrenmiyor" ise bunu söyle. Benzetim sadedir (eklemler bağımsız, yerçekimi yok); abartılı genelleme yapma.
8. Güvenli alan x [-6.6, 6.6], y [-2.45, 2.75]; başlık ve alt bant alanına nesne koyma. Renk anlamı sabit: mavi durum, yeşil eylem, sarı ödül/değer, kırmızı uzaklık/hata, turuncu vurgu.
9. Teknik tuzaklar: `always_redraw` nesnesine `FadeIn` verme (boş grup hata verir), `self.add` kullan. Türkçe sözcük `MathTex` içine yazılmaz, `yazi()` ile yazılır. Sıfır uzunluklu `DashedLine` üretme. Tamamı büyük harfli sözcük kullanma (ne klipte ne sayfada).
10. İşledikten sonra her klipten 2-3 kare çıkar (`ffmpeg -ss T -i dosya -frames:v 1 kare/ad.png`) ve gözle denetle: taşma, üst üste binme, yanlış sayı var mı. Kusur varsa düzelt ve yeniden işle.

## Adım adım çizim kuralları (klibin altı, sol sütun)

- Kalıp: `rl-ders-2.html` içindeki `id="sup-kutu"` kartı ("Tek karede süpürme, adım adım"): bir SVG + Geri / İleri düğmeleri + adım sayacı + adım etiketi + her adımın kısa açıklaması. Her adımda çizimde tek şey değişir.
- Ne zaman: metinde bir sayının nereden geldiği zincir olarak anlatılıyorsa (durum → tork → yeni durum → ödül → güncelleme), ya da bir fikir "önce şu, sonra şu" diye ilerliyorsa. Her ana parçada en az bir tane; sol sütunda yer varsa ikinci de konabilir.
- Metinle bağ: çizimin bir başlığı ve numarası olur ("Çizim 7a-1"). Metin tam sırası gelen paragrafta `<p class="cizim-bag">` ile gönderir: "Şimdi soldaki Çizim 7a-1'i adım adım incele, sonra buradan sürdür." Çizimin başlığı altında da hangi paragrafa ait olduğu yazar.
- Çizimdeki bütün sayılar `sim.py` koşumundan; her çizimin `id` öneki ayrı olsun (çakışma olmasın).

## Sayfa kuralları (her parça için)

- Solda klip, altında adım adım çizim(ler). Sağda anlatım kartı. Kart sırası: "Klibin gösterdiği" (bir cümle) → terim/tanım kutusu (`class="terim pl-3"`) → klibin göstermediği ayrıntı paragrafları (gerekçe, türetme, sayılar, tezle bağ, fiziksel kolda karşılığı) → kontrol sorusu (`alert alert-soft alert-info`) → son parçada "Sıradaki sayfa" cümlesi.
- Metin sıkıştırılmaz: paragraf başına tek fikir. Kart üç-dört alt başlıktan fazlasını taşıyacaksa "NNa devam · ..." parçasına bölünür.
- Sayfa üstündeki akış şeridi: "Klibi izle" → "Anlatımı oku; sırası gelince soldaki çizime bak" → "Kontrol sorusunu panelden cevapla" → "'devam' yaz". "Klibi bir kez daha izle" adımı yoktur.
- Sayılar kaynaklı: "sim.py koşumundan, tarih, sade benzetim, deneysel". Model hafızasından gelen genel bilgi `[?]` ile işaretlenir.
- Kontrol sorusunun cevabı sayfada yazılmaz. Cevapları ayrıca rapora yaz. Soru "neden" kısmını açıkça sorar.
- Salih'e yazılan metinde uzun tire kullanılmaz.

## Defter özeti (her dört sayfada bir; sayfa 4, 8, 12'den sonra)

- Amaç akılda kalıcılık: Salih bu özeti **olduğu gibi, kalemle deftere yazacak**.
- **Kitaptaki bölüm sonu özeti gibi: dört sayfanın tek, bütün özeti.** Sayfa sayfa ya da parça parça başlıklara bölünmez (Salih 2026-12-02: sayfa sayfa biçim reddedildi). Fikirler birbirine bağlanarak akar: önceki cümle sonrakinin gerekçesidir.
- Biçim: sayfanın son parçası, `data-ad="defter özeti · sayfa A-B"`, klipsiz, tek kart; başlık "Özet · sayfa A-B: <dört sayfanın ortak konusu>". Kalıp: `rl-ders.html` içindeki özet parçası.
- İçerik: 6-9 kısa paragraf (her biri 2-4 cümle) + aralarında ayrı satırda en çok 3-4 temel denklem; denklemin hemen ardından okunuşu ve simgeleri bir cümleyle. Sonda tek satırlık "Zincir:" (kavramların ok ile sıralanışı).
- El yazısına uygunluk: tablo yok, madde listesi yok, renk ya da kalın yazıya dayanan anlam yok, yalnız elle yazılabilen simgeler (γ, π, α, ε, ←, Σ, max). Toplam uzunluk bir defter sayfasını (yaklaşık 35-45 satır el yazısı) aşmaz.
- Yeni bilgi eklenmez; yalnız o dört sayfada geçen tanım, denklem ve "neden" cümleleri.

## Tutor notu (her sayfa üretiminde)

Sayfayı üreten işçi, Sokratik tutor için `cc/film/rl-kisa/sokrates/notlar/sayfa-NN-MM.md` dosyasını da yazar (kalıp: `sayfa-07-08.md`): parça başına 2-4 alt beceri, sayfadaki dayanak sayılar, beklenen yanlış anlamalar. Kontrol sorularının cevapları bu dosyaya yazılmaz.

## Git

Commit, push, dal işlemi yapma. Yalnız bu dizine ve `.lavish/rl-ders*` yollarına yaz.

## Yazım kuralı: ASD-STE100 uyarlaması (Salih 2026-12-08; anlatım, çizim açıklaması, kontrol sorusu ve defter özeti dahil)

Gerekçe: Salih geriye dönük kısaltma içeren ifadeleri anlamıyor; devrik ve sıkışık cümle anlama verimini düşürüyor. Bağlam için metin gerekirse uzar.

1. Bir cümle tek fikir taşır; en çok 20 sözcük. Paragraf tek konu, en çok 6 cümle.
2. Etken çatı, düz sözdizimi: özne başta, yüklem sonda. Devrik ya da eksiltili cümle yok.
3. "Bu", "o", "öbürü" tek başına özne ya da nesne olmaz; ad yinelenir.
4. Parça ya da sayfa numarasıyla geri atıf yok. Gereken kavramın adı ve bir cümlelik tanımı yerinde yeniden yazılır.
5. Her simge geçtiği her parçada ilk kullanımda yeniden tanımlanır: ad, okunuş, ne olduğu, varsa değeri.
6. Bir kavram için tek sözcük. İngilizce terim ilk geçişte parantez içinde.
7. Parantez içi yan bilgi ayrı cümle olur. " · " ile dizilmiş sayılar madde listesi olur; her sayının neyi ölçtüğü yazılır.
8. Hesap satırında her sayının adı yazılır (hedef = ödül + γ × yeni satırın en büyüğü = ...).
9. Defter özeti de bu kuralla yazılır: fikir başına bir paragraf, paragraf başında kalın fikir adı; sayfa ya da parça başlığına bölünmez.

## Etkileşimli deney (Salih 2026-12-08)

Sol sütunda adım adım çizimin altına, Salih'in kendi eliyle değiştirdiği canlı bir deney kartı konur ("Deney NNx"). Benzetim tarayıcıda koşar ve `sim.py` denklemlerini kullanır. Kart sırası: ne gösterir, "Ne yaparsın", görsel ve denetimler, "Neye bakarsın" listesi, kaynak satırı. Metin sırası gelince `cizim-bag` kutusuyla deneye gönderir. Kalıp: `sayfa/rl-etkilesim-8.js` ve `rl-ders-2.html` içindeki `d8a-kutu`, `d8b-kutu`, `d8c-kutu`.
