# rl-kisa: klip üreten işçi için ortak kılavuz

Amaç: Salih pekiştirmeli öğrenmeyi sıfırdan öğreniyor (bitirme tezi: iki eklemli robot kolda modelleme ve yörünge takibi; sinir ağı, model tabanlı kontrol, pekiştirmeli öğrenme). Her ders sayfası iki kısa klip (20-45 sn) + Lavish sayfasında yazılı ek anlatım + bir kontrol sorusudur. Örnek her klipte aynıdır: iki eklemli düzlemsel kol.

## Dosyalar (hepsi bu dizinde, yollar mutlak)

- `C:\sistem\sistem\jarvis\cc\film\rl-kisa\stil.py`: palet (küçük harfli adlar: ink, dim, mavi, yesil, sari, kirmizi, turuncu, cizgi), `yazi()`, `virgullu()`, taban sınıf `Kisa` (alt bant `self.anlat(metin, bekle=..., renk=...)`). Değiştirme.
- `sim.py`: kol benzetimi. `kos(ajan, bas=None)`, `oransal_ajan(kp, kd)` (dengeli = 14, 7; aceleci = 45, 2), `rastgele_ajan()`, `ilerlet()`, `iskontolu(kosu, gama, k)`, `ara_aci()`, `hedef`, `hedef_aci`. Yeni fonksiyon eklenebilir; var olanların davranışı değişmez (eski klipler ona bağlı).
- `bolum_01.py` … `bolum_04.py`: örnek sahneler. Yeni sayfa = `bolum_NN.py`, sınıflar `BolumNN` (parca alanı), `BolumNNa`, `BolumNNb`.
- İşleme: `bash isle.sh NN a m` ve `bash isle.sh NN b m` (720p, 30 kare/sn; klip başına birkaç dakika). Çıktı `media_bNNa/videos/bolum_NN/720p30/bolum_NNa.mp4`.
- Sayfa: `C:\sistem\sistem\jarvis\.lavish\rl-ders-2.html` (sayfa 5-8). Kalıp olarak `C:\sistem\sistem\jarvis\.lavish\rl-ders.html` dosyasının baş kısmını, gezinti betiğini ve bir `<section class="parca">` örneğini kopyala. Klipler `C:\sistem\sistem\jarvis\.lavish\rl-ders-2\NNa.mp4` yoluna kopyalanır; sayfada `src="rl-ders-2/NNa.mp4"`.

## Klip kuralları

1. Bir klip = tek fikir. 20-45 saniye. Alt banttaki cümleler kısa, sade Türkçe; sadeden ayrıntıya akar. Her simge ilk geçtiği yerde tanımlanır.
2. Ekrandaki her sayı `sim.py` hesabından gelir; elle sayı yazılmaz. Cümle ile hesap çelişmemeli: cümleyi yazmadan önce sayıyı koştur ve bak.
3. Elle yazılmış ajan "öğrenmiyor" ise bunu söyle. Benzetim sadedir (eklemler bağımsız, yerçekimi yok); abartılı genelleme yapma.
4. Matris ya da denklem özelliği hücre hesabıyla değil, resimde ne olduğu üzerinden gösterilir (Salih'in tercihi: geometrik yorum).
5. Güvenli alan x [-6.6, 6.6], y [-2.45, 2.75]; başlık ve alt bant alanına nesne koyma. Renk anlamı sabit: mavi durum, yeşil eylem, sarı ödül/değer, kırmızı uzaklık/hata, turuncu vurgu.
6. Teknik tuzaklar: `always_redraw` nesnesine `FadeIn` verme (boş grup hata verir), `self.add` kullan. Türkçe sözcük `MathTex` içine yazılmaz, `yazi()` ile yazılır. Sıfır uzunluklu `DashedLine` üretme. Tamamı büyük harfli sözcük kullanma (ne klipte ne sayfada); kısaltma gerekiyorsa küçük harfle ya da açık yazımıyla ver.
7. İşledikten sonra her klipten 2-3 kare çıkar (`ffmpeg -ss T -i dosya -frames:v 1 kare/ad.png`) ve gözle denetle: taşma, üst üste binme, yanlış sayı var mı. Kusur varsa düzelt ve yeniden işle.

## Sayfa kuralları (her parça için)

- Solda video, sağda anlatım kartı. Kart sırası: "Klibin söylediği tek şey" → terim/tanım kutusu (`class="terim pl-3"`) → klibin göstermediği 3-5 ayrıntı paragrafı (gerekçe, tezle bağ, fiziksel kolda karşılığı) → kontrol sorusu (`alert alert-soft alert-info`) → son parçada "Sıradaki sayfa" cümlesi.
- Sayılar kaynaklı: "sim.py koşumundan, tarih, sade benzetim, deneysel". Model hafızasından gelen genel bilgi `[?]` ile işaretlenir.
- Kontrol sorusunun cevabı sayfada yazılmaz. Cevapları ayrıca rapora yaz.
- Salih'e yazılan metinde uzun tire kullanılmaz.

## Git

Commit, push, dal işlemi yapma. Yalnız bu dizine ve `.lavish/rl-ders-2*` yollarına yaz.
