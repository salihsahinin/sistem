# Tutor notu · sayfa 7-8 (Jarvis hazırladı, 2026-12-02; kaynak: sayfa üretim raporu)

Bu dosya tutor içindir; Salih'e gösterilmez. Kontrol sorularının cevapları burada **yok**; onlar tutorun işi değil.

## Alt beceriler (haritaya bu adlarla eklenir)

- 7a · Monte Carlo kestirimi: (1) değer = getirilerin ortalaması, model gerekmez · (2) tek koşu neden yetmez (gürültü) · (3) hata 1/√n ile küçülür
- 7b · zamansal fark: (1) hedef R + γV(s′) ve zamansal fark hatası · (2) öğrenme oranı α'nın işi · (3) tahmine yaslanan güncelleme neden doğruya gider (gerçek R + γ < 1)
- 8a · eylem değeri Q: (1) Q(s, a) ile V(s) farkı · (2) Q varken karar için neden model gerekmez
- 8b · Q-öğrenme: (1) güncellemedeki max'ın anlamı (politika dışı öğrenme) · (2) keşif ile sömürü, ε · (3) tablonun başlangıç değeri keşfi nasıl etkiler

## Sayfadaki dayanak sayılar (sim.py koşumu, sade benzetim, deneysel)

- 7a: 500 koşunun ortalaması −0,84; getirilerin standart sapması 0,14; gürültüsüz tek koşu −0,74; bir koşu örneği G = −0,79.
- 7b: α = 0,1; zincir: eski değer −0,665 → hedef −0,915 → fark −0,250 → yeni değer −0,690.
- 8a: Q(s, +8) = −0,60; beş torkluk satır −1,45 … −0,60.
- 8b: ε = 0,1; 20 000 bölüm; 175/192 karede Sayfa 6b ile aynı tork; bir güncelleme sonucu −0,418.

## Beklenen yanlış anlamalar (bunları yoklayan soru sor)

- 7a'daki −0,84 ile Sayfa 6 süpürmesinin −0,84'ü aynı çıkıyor; bu kısmen tesadüf (gürültü ve ızgara değeri benzer miktarda düşürüyor). "Aynı sayı = aynı şey ölçüldü" çıkarımı yanlış.
- "Zamansal fark bir sonraki ödüle bakar" (yalnız R sanmak; γV(s′) kısmını atlamak).
- "Q-öğrenme izlediği politikanın değerini öğrenir" (max yüzünden en iyi politikanın değerini öğrenir).
- "Keşif olmadan öğrenme olmaz": bu benzetimde ε = 0 ile de çalıştı, çünkü tablo 0'dan başlıyor ve bütün ödüller eksi (denenmemiş hücre hep daha iyi görünüyor). Tablo −5'ten başlayınca bozuluyor.

## Salih hakkında (önceki derslerden)

- Eşleştirmeyi doğru yapar, "neden" kısmı çoğu kez eksik kalır: neden sorularına ağırlık ver.
- Bir sayının nereden geldiğini zincir olarak görmek ister (durum → tork → yeni durum → ödül → güncelleme).
