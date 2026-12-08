# Tutor notu · sayfa 9-10 (sayfa üretim işçisi hazırladı, 2026-12-02; kaynak: bolum_09.py, bolum_10.py, veri_10.json)

Bu dosya tutor içindir; Salih'e gösterilmez. Kontrol sorularının cevapları burada **yok**; onlar tutorun işi değil.

## Alt beceriler (haritaya bu adlarla eklenir)

- 9a · tablo neden yetmez: (1) boyutla kare sayısının üstel büyümesi (192 → 36 864 → 921 600 hücre) · (2) tabloda bir güncellemenin tek kareyi oynatması, dokunulmamış karenin başlangıç değerinde kalması · (3) genelleme: benzer duruma bilgi taşımak · (4) V̂(s; w) gösterimi: şapka ve ağırlık
- 9b · doğrusal yaklaşım: (1) özellik φ(s) ve tümsek (radyal taban) · (2) V̂ = w · φ(s), "ağırlıklara göre doğrusal" · (3) kural w ← w + α δ φ(s); gradyanın φ(s) olması · (4) tablonun tek-sıcak özellikli doğrusal yaklaşım olması
- 9b devam · yarış ve sınır: (1) az parametre = hızlı genelleme, sınırlı ayrıntı · (2) en küçük kareler uyumu = temsil sınırı · (3) kötü özelliği daha çok veri düzeltmez · (4) "yarı gradyan" adının nedeni (hedef türevlenmez)
- 10a · sinir ağı: (1) birim: ağırlıklı toplam + yanlılık + etkinleştirme · (2) ReLU ve kapalı birim · (3) katman, gizli katman, çıkışta beş Q · (4) son gizli katman = öğrenilen φ(s)
- 10a devam · kayıp ve itme: (1) hedef y aynı (8b), kayıp ½ (y − Q)² · (2) gradyan adımı ve η · (3) bir itmenin bütün çıkışları ve uzak durumları oynatması
- 10b · iki çare: (1) ardışık adımların bağımlılığı ve deneyim tekrarı · (2) hareketli hedef ve hedef ağ · (3) hedef ağın 9b'deki yarı gradyan fikriyle bağı
- 10b devam · sonuç: (1) dört düzenin dürüst okunuşu (fark küçük, işin çoğu deneyim tekrarında) · (2) tezle bağ: sürekli tork, iki eklem, ağ zorunlu

## Sayfadaki dayanak sayılar (sim.py ve veri_10_uret.py koşumu, 2026-12-02, sade benzetim, deneysel)

- 9a: tek eklem 192 kare; iki eklem 36 864 kare, 25 tork çiftiyle 921 600 hücre. Tabloda hiç güncellenmemiş kare: 10 bölümde 151, 100'de 64, 300'de 16, 1000'de 0. Bölüm 72'deki tek güncelleme tabloda 1, 20 ağırlıklı fonksiyonda 62 kareyi (en az onda bir oranında) oynattı. 6a yüzeyinden ortalama fark: 100 bölümde tablo 0,716 / fonksiyon 0,257; 300'de 0,632 / 0,125.
- 9b: 5 × 4 = 20 tümsek, σe = 0,10 rad, σw = 0,667 rad/sn, α = 0,1. Bölüm 72 zinciri: s = (0,337; 0,716), V̂(s) = −0,726 (tablo 0), s′ = (0,265; 0,507), R = −0,265, V̂(s′) = −0,778, hedef −0,965, δ = −0,240, en büyük özellik 0,820 (18 numara), w18 −0,537 → −0,556, yeni V̂(s) = −0,746; 6a değeri −0,835.
- 9b devam: 5000 bölümde tablo 0,058, 20 ağırlık 0,076; en küçük kareler sınırı 0,029. Kötü özellik (yalnız açı hatası): 0,289, sınırı 0,255.
- 10a: ağ 2 → 32 → 32 → 5, ReLU, 1317 ağırlık; 3000 bölüm. Ana koşu (tohum 3): 181/192 karede 6b, 170/192 karede 8b ile aynı tork; max Q yüzeyi 8b tablosundan ortalama 0,078 farklı. Çizim 10a-1: giriş (0,816; 0,465), birim 22 z ≈ 2,35, birim 3 z ≈ −3,54 → 0, 12/32 birim açık.
- 10a devam: Q(s, ·) = −0,443 · −0,404 · −0,196 · −0,244 · −0,214; R = −0,213; hedef ağ max −0,156; y = −0,353; δ = −0,156; kayıp 0,0122; η = 0,01 ile Q(s, 0) −0,196 → −0,339; uzak durumda Q(·, 0) −0,157 → −0,261.
- 10b: kovalama: çevrimiçi hedef −0,353 → −0,466 → … → −0,495 (0,142 kayma); donuk hedef −0,353'te kalır.
- 10b devam: 3000 bölüm, 5 tohum ortalaması (6b ile aynı kare): çaresiz 166,4 (154-181), yalnız tekrar 180,0 (178-181), yalnız hedef ağ 165,4 (146-177), ikisi 177,2 (167-182). 250. bölümde çaresiz 146,2, ikisi 132,0. Getiri (hata 0,30; hız 0): ikisi −0,415, çaresiz −0,458, 6b ve 8b −0,44. İki eklemli sürüm 2041 ağırlık.

## Beklenen yanlış anlamalar (bunları yoklayan soru sor)

- "Doğrusal yaklaşım düz bir yüzey verir" (doğrusallık ağırlıklara göredir; tümseklerin toplamı eğri yüzeydir).
- "Fonksiyon her zaman tablodan iyidir" (çok veride tablo öne geçti: 0,058 ile 0,076; temsil sınırı var).
- "Kötü özellik daha çok veriyle düzelir" (en küçük kareler sınırı 0,255; eksik olan özellik).
- "Sinir ağı tablodan küçüktür" (bu problemde 1317 ağırlık, tablo 960; kazanç ölçeklenmede ve genellemede).
- "Bir güncelleme yalnız seçilen eylemin Q'sunu değiştirir" (ağda beş çıkış ve uzak durumlar da değişti).
- "Hedef ağ ve deneyim tekrarı her zaman büyük fark yapar" (bu benzetimde fark küçük; çaresiz başta daha hızlıydı; hedef ağ tek başına yardım etmedi).
- "Yarı gradyan bir yaklaşıklık hatasıdır, tam gradyan hep daha iyidir" (sayfa bunu iddia etmiyor; yalnız adın nedenini ve hedefin sabit tutulma gerekçesini veriyor; tutor üstüne kesin hüküm kurmasın).

## Salih hakkında (önceki derslerden)

- Eşleştirmeyi doğru yapar, "neden" kısmı çoğu kez eksik kalır: neden sorularına ağırlık ver.
- Bir sayının nereden geldiğini zincir olarak görmek ister (durum → tork → yeni durum → ödül → güncelleme). Sayfa 10'da zincire "ağ → kayıp → itme" halkası eklendi.
- Sinir ağı terimleri (birim, ağırlık, etkinleştirme, katman) bu sayfada ilk kez tanımlandı; bilgi düzeyi varsayılmasın.
