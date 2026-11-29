# Sistem özeti (Salih için) · AS-OF 2026-11-30 · üretici `durum ozet` (Karar 122; kaynak `ortak/durum-olay.jsonl` + seans kayıtları)

Bu dosya her seans kapanışında yeniden üretilir. Elle düzenlenmez. Görsel: `ortak/graf/akis-<alan>.svg`.

## jarvis

**Konum:** seans `2026-11-29-jarvis-robotik` (kapandı 2026-11-29). Hedef: Robotics (Mihelj, 2. baskı) kitabının 1-5. bölümlerini Salih'e sıfırdan anlat (Salih beyanı 2026-11-29).. Hedef tutmadı.

**Son seansta ne değişti**
- Robotik ders: bölüm 1-3.1 sekiz sayfada anlatıldı; dört etkileşimli çizim sohbette üretildi (serbestlik derecesi, iki kol tipi, dönme matrisi sütunları, blok zinciri, SCARA canlı matris).
- Salih bitirme tezi konusunu beyan etti: üç boyutlu uzayda iki eklemli robot kolunda modelleme ve yörünge takibi (sinir ağı, model tabanlı kontrol, pekiştirmeli öğrenme); sunum fiziksel kit ile, yaklaşık 2027-01 ortası.
- Pekiştirmeli öğrenme dersi yeni biçimle başladı: parça başına kısa Manim klibi ve Lavish sayfasında ek anlatım ile kontrol sorusu. Kaynak cc/film/rl-kisa/.
- Sayfa 1-4 için sekiz klip üretildi ve Salih hepsini çalıştı; sekiz kontrol sorusunu cevapladı. Sayfa cc/film/rl-kisa/sayfa/rl-ders.html.
- Sayfa 5-6 için dört klip işçi ajanla üretildi; Salih henüz izlemedi, Jarvis baştan sona denetlemedi. Sayfa cc/film/rl-kisa/sayfa/rl-ders-2.html.
- Salih klip üretimini durdurdu; Sayfa 7-8 işçisi dosya yazmadan sonlandırıldı.
- Harness hafızasına üç kayıt girdi: tez konusu, lineer cebirde geometrik yorum, kısa klip ve Lavish ders biçimi.

**Hangi karar verildi**
- Ders biçimi: kısa klip + Lavish: Öğretimde parça başına 20-45 saniyelik klip, Lavish sayfasında solda klip sağda ek anlatım, sohbet Lavish panelinde.
- Lavish oturum eşiği: Bir Lavish oturumu en çok dört sayfa taşır; klip üretimi ana sohbet dışında işçi ajanla yapılır.

**Senin kararını bekleyen**
- PR #29 (Karar 130 B11 + D28) 'birleştir #29' beyanını bekliyor.

**Sapma:** Robotik anlatım Sayfa 8'de (bölüm 3.1) durdu; Salih seans içinde pekiştirmeli öğrenmeye geçti. Bölüm 4 ve 5 anlatılmadı.

Kayıt: `jarvis/raporlar/seans/seans-teslim-2026-11-30-robotik-rl-ders.json`

**Sırada (girdileri tamam)**
- #20 Python araçlarının Rust'a taşınması (Karar 117 EK-3, 5b): 59 araç, 7 parti. Sonraki adım: parti 1 omp'de (worktree omp-rust-p1); sonra parti 2-7 sırayla.
- #21 Karar 118 M1: atlas kodla pilot (emir şeması + Workflow + Rust V26/done + JSON teslim). Sonraki adım: sonraki gerçek araştırma görevinde koş.
- #31 Karar 103 M6: hakem şablonu v0 core/'a alınır (canlı test + başarı ölçüsü kapısı kalktı). Sonraki adım: sablonlar/ajan-iskelet/claude-ayar/agents/hakem.md.tmpl + .claude/agents/hakem.md → core/ şablon satırı; defter M6 notu güncelle.
- #32 Karar 102/103 (2): belirsiz perspektifler (doküman · ölçüm · hakem-kurma · antitez · planlama · öğretim) iç ölçüm beklemeden hükme bağlanır. Sonraki adım: varsayılan: alan ajanının alt-ajanı, hakem ayrı; Kanon/AlanAjani.lean + AGENTS satırı.
- #34 Karar 114 M5: core/ kural dosyalarının (kalan ~13, 224 KB) Lean modülüne taşınması; sıklık ölçümü yok, sırayla. Sonraki adım: envanter: lean/Kanon/*.lean.md karşılığı olmayan core/ dosyaları; parti başına PR.
- #36 Karar 119 EK-1: 'kullan' 4 araç çıktı eşitliği ölçülmeden arşive; '?' 11 araç yeniden tarama kararı. Sonraki adım: raporlar/2026-10-17-hazir-karsilik-denetimi.md listesinden 4+11 kalem; arşiv PR'ı (#22 ile birlikte).
- #37 m.29 eşik kalibrasyonları masa beklemeden sabitlenir: 128K bağlam seyri (KB-52) · skill-eşik n>=10 medyan 2x (Karar 51) · bayat-çekim 90 gün (Karar 69). Sonraki adım: Kanon/Butce.lean + Sabitler.lean sabitleri; 'Salih masasında' notları kapanır.
- #38 Karar 86 D8 / K-020 eval deseni (2 ucuz ön-ölçüm koşulu): koşul kalkar; desen ya uygulanır ya emekli. Sonraki adım: ilk V39 koşumu yoksa emekli kaydı; varsa M2 harness genellemesi doğrudan.
- #39 defterdeki ölçüm şartlı geri-açma cümleleri (Karar 103/104 M1-M2, 112, 113, 114 M5, 115) Karar 123'e göre sadeleştirilir. Sonraki adım: her cümle: 'arıza görülürse' biçimine; tek [damıtma] commit.
- #45 akış grafı HTML tasarımı optimizasyonu (Salih: istediğim tam olmadı, ileride optimize edeceğim; şimdilik açıklama yüzeyi değil). Sonraki adım: Salih tasarım kararını verir; başlangıç Karar 125 kaydı + tools/akis-graf-html.py.
- #48 Öğrenme kutusu: ispat-arama algoritmaları (best-first/A*, MCTS+policy/value, HTPS, expert iteration, PRM+test-time compute, FunSearch/AlphaEvolve) ve search-then-distill döngüsü; kaynak Lex #503 dk 10-30 (Moitra 14:20, 18:54). Sonraki adım: Salih istediğinde ogren şeridinde kutu kutu; önce canlı doğrulama (AS-OF).
- #71 jarvis-oda v0.4: oda_gorev_ver ajan alanı (rol ajanı işçi, yapan≠ölçen odada görünür); yan oturum yazdı, commit 7e78afb. Sonraki adım: ana oturum yeniden başlatılınca hakem turunu ajan:hakem ile odada koş; canlı doğrulama.
- #83 Ders: depo dosya mimarisi, 8 kutu, düzeltme üzerinde öğretim (brif kuyruk/ders-dosya-mimarisi-2026-10-31.md). Sonraki adım: fork oturumunda 'seans başı, dosya-mimarisi' → ogren; kutu 4/5/8 kanon satırları Salih imzasıyla ana oturumda.
- #84 Ders: ontolojik encode, 8 kutu, düzeltme üzerinde öğretim (brif kuyruk/ders-ontolojik-encode-2026-11-01.md). Sonraki adım: fork oturumunda 'seans başı, ontolojik-encode' → ogren; Katman-1 kalemler (Lean üst tip, sözlük tanımları) Salih imzasıyla ana oturumda.
- #85 Bitirme tezi dersi: iki eklemli kol, 12 kutu (Mihelj Robotics B5/9/10 + NN/MPC/RL); kutu 1-8 kavramsal tamam, HTML sayfalar Mustafata2/robot_arm_control salih dalında. Sonraki adım: kutu 9 (Neural Network Dynamics Learning) alt adımlı; sonra 10-12; pratik: formülleri Python'da kurmak (Salih eli).
- #86 Müzik projeleri (şarkı yönlendirme melez + sembolik üretim + kalite bariyeri): 3 atlas + en olabilir sürüm brifi raporlar/2026-11/muzik-projeleri-en-olabilir-surum-2026-11-05.md. Sonraki adım: Salih başlama beyanı; ilk adım müzik kodlama şeması, sonra yerel analiz hattı (200-500 parça).
- #87 jarvis-oda v0.6 + jarvis-graf v0.2 canlı test ve ikinci iterasyon turu. Sonraki adım: Salih yeni oturumda /oda ve /graf dener (görev sınıfı, işçiye tıklama, sohbet kaydırma, düğüm detayı, HTML aç, oda_katil) ve fark listesi verir; Jarvis dis.ts-araclar.ts döngüsünü durum.ts'ye indirir; ortak/oda/ commit kararı Salih'te.
- #88 müzik projeleri ön-bilgi dersi: 13 kutu, kutu 1 sorusunda. Sonraki adım: Salih: kutu 1 sorusunu cevaplar, kutu 2den devam; kayıt jarvis/kuyruk/ders-muzik-on-bilgi-2026-11-05.md.
- #128 Karar 130 kalanları: A3 anahtarı (Salih debug denetimi) · C16 (Salih eli) · C17 dev-mods (yazma teli kesti) · D28 hafıza indeksi · E31 no-mistakes · B11 izolasyon hükmünün Lean ve kilit eşlemesi · alan ajanı SessionStart hook'u (Ö2) · K51 ogrenme yol satırları. Sonraki adım: D28 sınıflandırma tablosu Salih'e; Izolasyon.lean + okuma kilidi B11 cümlesine eşlenir; Salih 'A3'ü aç' derse kök settings env JARVIS_DISPATCH_DENY=1.
- #129 Oda modu 0.9 canlı deneme: yeni pano ve ajan etiketleri Salih gözüyle; felsefe alt-odası için ikinci karakter (Salih seçer) + ilk münazara. Sonraki adım: mod yeniden yüklenir; Salih panoyu okur, fark listesi verir; ikinci karakter karakter-ajani şablonu + ajan kaydıyla kurulur; oda_altoda_ac ile ilk soru.
- #130 Sokrates birikim ayrımı canlı sınanmadı: örnek konuşmalar artık her oturumda yüklenmiyor. Sonraki adım: Salih Sokrates'le konuşur; üslup zayıfsa iki örnek çekirdeğe geri alınır (162 kelime yer var).
- #162 Durak 2: Salih geri bildirimi blok evrene uygulanır. Sonraki adım: Salih'in fark listesini bekle.
- #163 Durak 3: rampalar blok diline çevrilir (şimdi pürüzsüz pastel prizma, evrenle uyumsuz). Sonraki adım: rampa yüzüne blok malzemesi + basamaklı siluet dene.
- #164 Durak 4: fotoğraflardaki yapıların model eliyle yazımı (heykel, MED cephesi, lamba, baba) veri/blok-yapilar.json. Sonraki adım: fotoğraf konumu yok; yerleşimi Salih söyler ya da OSM adlı binaya bağlanır.
- #166 Durak 1c: sınırlı evren (yol çevresi 45 m, 0,5 m blok, basamaklı arazi, fotoğraf ayrıntıları); Salih beyanı: dinamik haritada yüksek doğruluk olmuyor, sınırlı evrende detay artır. Sonraki adım: Salih oynar, geri bildirim verir; sonraki detay turu o listeyle.
- #208 Finansal matematik filmi v2: Salih izleme hükmü ve süre kararı (18 dk kalsın ya da türetme bloklarını 11'den 5'e indirip 15,5 dk). Sonraki adım: Salih filmi izler; bölüm numaralı fark listesi gelirse yalnız o bölümler yeniden işlenir, film yeniden birleştirilir (cc/film/finmat-v1, son-isle2.sh).
- #212 Oda modunu çekirdek ve yüz olarak böl: mantık (oda aç, görev ver, işçi başlat, rapor, öneri) bağımsız MCP sunucusuna ve dosya durumuna taşınır; masaüstü modu yalnız pano olur (Salih harness-agnostic isteği 2026-11-26). Sonraki adım: Salih başla deyince: jarvis/mods oda modunun araç kayıtlarını envanterle, MCP sunucusu iskeletini kur; en zor parça işçi başlatma (claude -p ya da Agent SDK).
- #213 Robotik ders (Mihelj Robotics 2. baski b.1-5): Sayfa 1-8 anlatildi; Sayfa 9 ve bolum 4-5 kaldi. Sonraki adım: Sayfa 9'dan (dort adimlik tarif, uzayda iki eklemli kol) surdur; bolum 5 tezin model kismi.
- #214 Pekistirmeli ogrenme dersi (kisa klip + Lavish): Sayfa 1-4 calisildi; Sayfa 5-6 hazir, izlenmedi; Sayfa 7-12 uretilmedi. Sonraki adım: Salih 'rl devam' deyince .lavish/rl-ders-2.html oturumunu ac (5a'dan); klip uretimi yalniz Salih istegiyle.

**Bekler (girdisi açık)**
- #35 Karar 118 M1: atlas-kosum doğrudan kodlu akışa geçer (pilot şartı kalktı): emir şeması JSON/Lean + Workflow + Rust V26/done + JSON teslim bekler: #21.

Görsel: `ortak/graf/akis-jarvis.svg` · kaynak `ortak/graf/akis-jarvis.d2`

## span

**Sırada (girdileri tamam)**
- #16 claude-mods öğrenme şeridi. Sonraki adım: ogren ile şerit aç: Claude Code modları (status line, pane, slash komutu, hook, toast); sistemde mod fikir yapısı; uygulanacak mod → Jarvis devri.

Görsel: `ortak/graf/akis-span.svg` · kaynak `ortak/graf/akis-span.d2`

## sage

**Konum:** seans `2026-10-30-sage` (açık). Hedef: Aksiyom ve postülat kavramlarını açıklamak (Salih sorusu).

Görsel: `ortak/graf/akis-sage.svg` · kaynak `ortak/graf/akis-sage.d2`

