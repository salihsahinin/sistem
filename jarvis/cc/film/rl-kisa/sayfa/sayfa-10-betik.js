
  cizimKur('c10a1', [
    { tur: 'Yapı', m: '<p>Soldan sağa: <b>2 giriş</b> → 32 birimlik gizli katman → 32 birimlik gizli katman → <b>5 çıkış</b>. Her çizgi bir ağırlık; her birimin bir de yanlılığı var.</p><p>Toplam <b>1317</b> ayarlanan sayı.</p>' },
    { tur: 'Giriş', m: '<p>Durum s = (0,326; 0,931), 7b\'deki s. Ölçeklenince giriş: 0,326 / 0,4 = <b>0,816</b> ve 0,931 / 2 = <b>0,465</b>.</p>' },
    { tur: 'Açık birim', m: '<p>Birinci katmanın 22 numaralı birimi. Ağırlıkları 1,476 ve 1,441, yanlılığı 0,477:</p><p>z = 1,476 × 0,816 + 1,441 × 0,465 + 0,477 = 1,204 + 0,671 + 0,477 ≈ <b>2,35</b></p><p>z artı; ReLU onu aynen geçirir: çıkış 2,35.</p>' },
    { tur: 'Kapalı birim', m: '<p>3 numaralı birim. Ağırlıkları −1,833 ve −2,145, yanlılığı −1,046:</p><p>z = −1,494 − 0,998 − 1,046 ≈ <b>−3,54</b></p><p>z eksi; ReLU(z) = max(0, z) = <b>0</b>. Bu birim bu durum için kapalı.</p>' },
    { tur: 'Çıkış', m: '<p>Birinci katmanın 32 biriminden <b>12</b>\'si açık. Aynı hesap ikinci katmanda, sonra çıkışta tekrarlanır (çıkışta ReLU yok).</p><p>Beş Q: −0,443 · −0,404 · −0,196 · −0,244 · −0,214.</p>' },
    { tur: 'Karar', m: '<p>En büyüğü <b>−0,196</b>, torku <b>0</b>. 8a\'daki "en uzun çubuğu oku" kararının aynısı; tek fark, çubuklar tablodan değil ağdan geliyor.</p><p>Bu, eğitimin 250. bölümündeki ağ; değerler henüz doğru değil.</p>' }
  ]);

  cizimKur('c10a2', [
    { tur: 'Başlangıç', m: '<p>Ağ s = (0,326; 0,931) için beş Q verir (üst satır). Ağ, ana koşunun 250. bölümdeki kopyası.</p>' },
    { tur: 'Seçim', m: '<p>Açgözlü seçim satırın en büyüğü: <b>tork 0</b>, Q(s, 0) = −0,196.</p>' },
    { tur: 'Adım', m: '<p>Motor 0 torkunu gürültüyle uygular. Kol <b>s′ = (0,213; 0,958)</b> durumuna varır; ödül <b>R = −0,213</b>.</p><p>Hedef ağ s′ için beş Q verir (alt satır); en büyüğü <b>−0,156</b>.</p>' },
    { tur: 'Hedef', m: '<p>y = R + γ max Q⁻(s′, ·) = −0,213 + 0,9 × (−0,156) = <b>−0,353</b></p><p>8b\'deki hedefin aynısı.</p>' },
    { tur: 'Kayıp', m: '<p>δ = y − Q(s, 0) = −0,353 − (−0,196) = <b>−0,156</b> (dört basamakla −0,1563).</p><p>Kayıp L = ½ δ² = <b>0,0122</b>. Tahmin hedeften yüksek; kaybı azaltmak için Q(s, 0) inmeli.</p>' },
    { tur: 'İtme', m: '<p>w ← w − 0,01 × ∇L. Bütün 1317 ağırlık birer miktar değişti.</p><p>Q(s, 0): −0,196 → <b>−0,339</b>. Seçilmeyen dört Q da indi: −0,443 → −0,468, −0,404 → −0,432, −0,244 → −0,278, −0,214 → −0,242.</p>' },
    { tur: 'Her yerde', m: '<p>Komşu durum (0,275; 0,833): Q(·, 0) −0,145 → <b>−0,277</b>.</p><p>Uzak durum (−0,275; −0,833): Q(·, 0) −0,157 → <b>−0,261</b>.</p><p>Tabloda (8b) bu adım yalnız tek hücreyi değiştirirdi.</p>' }
  ]);

  cizimKur('c10b1', [
    { tur: 'Adım 0', m: '<p>İki sütunda aynı başlangıç: Q(s, 0) = −0,196, hedef y = −0,353. Fark −0,156.</p>' },
    { tur: 'Adım 1', m: '<p>Bir gradyan adımı, η = 0,01. İki sütunda da Q −0,339\'a indi.</p><p>Sol: hedef de aynı ağdan okunuyor; s′\'nin Q\'ları da indiği için y <b>−0,466</b>\'ya kaydı. Sağ: donuk kopya değişmedi, y yine −0,353.</p>' },
    { tur: 'Adım 2', m: '<p>Sol: Q −0,455, y −0,488; hedef yine kaçtı. Sağ: Q −0,351, hedefin hemen yanında.</p>' },
    { tur: 'Adım 5', m: '<p>Sol: Q −0,494, y −0,495; ikisi birlikte bir yere oturdu. Sağ: Q = y = −0,353.</p>' },
    { tur: 'Sonuç', m: '<p>Solda hedef <b>0,142</b> kaydı; Q, kovaladığı hedefi kendisi itti. Sağda hedef yerinde durdu.</p><p>Bu tek örnekte sol da sonunda oturdu. Eğitimde binlerce geçiş aynı ağırlıkları çeker; hedef ağ bu kaymaları 500 adımlık süre boyunca dondurur.</p>' }
  ]);

  cizimKur('c10b2', [
    { tur: 'Çaresiz', m: '<p>Son 32 ardışık adımla eğitim, hedef aynı ağdan: ortalama <b>166,4</b> kare; 5 tohum 154 ile 181 arası.</p>' },
    { tur: 'Yalnız tekrar', m: '<p>Bellekten rastgele 32 geçiş, hedef aynı ağdan: <b>180,0</b>; 178 ile 181 arası. En yüksek ve en dar.</p>' },
    { tur: 'Yalnız hedef ağ', m: '<p>Ardışık yığın, hedef donuk kopyadan: <b>165,4</b>; 146 ile 177 arası. Bu benzetimde hedef ağ tek başına yardım etmedi.</p>' },
    { tur: 'İki çare', m: '<p>İkisi birden: <b>177,2</b>; 167 ile 182 arası. Çaresizden ortalamada 11 kare yukarıda, dağılım daha dar.</p>' },
    { tur: 'Başta', m: '<p>Halkalar 250. bölümün ortalaması: çaresiz 146,2 · tekrar 131,2 · hedef ağ 148,6 · ikisi 132,0.</p><p>Başta sıralama tersine: deneyim tekrarlı düzenler daha yavaş başladı, sonra öne geçti.</p>' }
  ]);
