# Sistem özeti (Salih için) · AS-OF 2026-12-02 · üretici `durum ozet` (Karar 122; kaynak `ortak/durum-olay.jsonl` + seans kayıtları)

Bu dosya her seans kapanışında yeniden üretilir. Elle düzenlenmez. Görsel: `ortak/graf/akis-<alan>.svg`.

## jarvis

**Konum:** seans `2026-12-01-jarvis` (kapandı 2026-12-02). Hedef: Hedef beyan edilmedi (seans hedefsiz açıldı). Fiilî iş: pekiştirmeli öğrenme dersine kaldığı yerden devam (Salih beyanı 2026-12-01).. Hedef tutuldu.

**Son seansta ne değişti**
- Ders iş akışı değişti: klip, sonra metin, metnin gönderdiği yerde klibin altındaki adım adım çizim, sonra kontrol sorusu. Klibe geri dönüş isteğe bağlı. Kılavuz cc/film/rl-kisa/isci-ortak.md v2.
- Sayfa 7-8 üretildi: dört klip (7a 36,5 sn, 7b 43,4 sn, 8a 43,5 sn, 8b 44,9 sn; ffprobe ölçümü), sekiz adım adım çizim, yedi parça metin. Kaynak cc/film/rl-kisa/bolum_07.py ve bolum_08.py.
- 7b ve 8a klipleri üç boyutlu sahne kullanır. stil.py dosyasına Kisa3B sınıfı girdi.
- sim.py dosyasına Monte Carlo, zamansal fark ve Q-öğrenme işlevleri girdi. Sayfadaki sayılar bu koşumlardan gelir (sade benzetim, deneysel).
- İki defter özeti yazıldı: Sayfa 1-4 ve Sayfa 5-8. Biçim kitap bölüm sonu özeti: tek bütün metin, sayfa başlığı yok.
- Sokratik tutor paneli kuruldu. Panel ders sayfasının sağında ayrı bir sohbettir. Mesajlar yerel aktarıcıdan (127.0.0.1:4391) ayrı bir Claude oturumuna gider; Jarvis bu trafiği okumaz. Kural cc/film/rl-kisa/sokrates-kural.md.
- Tutor oturumu Jarvis oturumundan ayrıldı (Salih: 'ayır'). Tutorun tabanı kurulu socratic-tutor skill'i oldu.
- Sayfa 7-8 için tutor notu yazıldı: cc/film/rl-kisa/sokrates/notlar/sayfa-07-08.md.
- Kliplere 'Büyüt' ve 'Yeni sekmede aç' düğmeleri eklendi. Tutor panelinde Enter mesajı gönderir. Ortak betik cc/film/rl-kisa/sayfa/rl-ortak.js.
- Lavish'in kendi sohbet paneli sürüklenerek genişletilip daraltılabilir oldu. Yama betiği cc/film/rl-kisa/lavish-yama.py; kurulu lavish-axi paketine uygulandı, paket güncellenince yeniden koşulur.
- İş #220 kapandı; kalan Sayfa 9-12 için iş #223 açıldı. İş #221 (klip kusurları) ve iş #222 (tutor eksikleri) açıldı.
- Harness hafızasında ders biçimi kaydı güncellendi (feedback-kisa-film-lavish-ders).

**Hangi karar verildi**
- Ders akışı: klip, metin, adım adım çizim, kontrol sorusu: Klip tek başına yeter. Klibe geri dönüş adımı kalktı. Adım adım çizimler klibin altına dizilir ve metne bağlanır.
- Klip görsel tasvirdir, işlem değil: Okuyarak öğrenilebilecek şey klipte vurgulanmaz. Gerekirse üç boyut. Araç seçimi Jarvis'in; gereken program sorulmadan kurulur.
- Revizyon Sayfa 7'den başlar: Sayfa 1-6 klipleri yeniden üretilmez.
- Her dört sayfada defter özeti, kitap biçiminde: Özet dört sayfanın tek bütün özetidir. Sayfa sayfa başlıklı biçim reddedildi.
- Sokratik tutor ayrı oturum, ayrı bağlam: Tutor parça bazlıdır, kontrol sorusunu sormaz, isteğe bağlıdır. Jarvis tutor mesajlarını ne cevaplar ne yönlendirir.

**Senin kararını bekleyen**
- Sayfa 9-12 başlık listesi onayı (iş #223).
- PR #30 (2026-11-30 kapanışı) açık; bu seansın dalı o dalın üstünde.
- Sayfa 1-4 Lavish oturumu bağlı değil: açık kalsın mı, sonlansın mı.

**Sapma:** Salih Sayfa 7'ye başlamadan ders iş akışını değiştirdi. Seansın büyük bölümü Sayfa 7-8 üretimine, yeni akışa göre yeniden işlenmesine ve Sokratik tutor panelinin kurulmasına gitti. Salih 7a parçasına geldi; Sayfa 7-8 henüz çalışılmadı.

Kayıt: `jarvis/raporlar/seans/seans-teslim-2026-12-02-rl-sayfa-7-8.json`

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
- #212 Oda modunu çekirdek ve yüz olarak böl: mantık (oda aç, görev ver, işçi başlat, rapor, öneri) bağımsız MCP sunucusuna ve dosya durumuna taşınır; masaüstü modu yalnız pano olur (Salih harness-agnostic isteği 2026-11-26). Sonraki adım: Salih başla deyince: jarvis/mods oda modunun araç kayıtlarını envanterle, MCP sunucusu iskeletini kur; en zor parça işçi başlatma (claude -p ya da Agent SDK).
- #213 Robotik ders (Mihelj Robotics 2. baski b.1-5): Sayfa 1-8 anlatildi; Sayfa 9 ve bolum 4-5 kaldi. Sonraki adım: Sayfa 9'dan (dort adimlik tarif, uzayda iki eklemli kol) surdur; bolum 5 tezin model kismi.
- #215 Salih'in depo kuruluşundan beri öğrendiği her şeyin tek dosyada düzenli toplu dökümü (dersler, bilgi tabanları, tez dersleri; staj döneminde öğrenilen konular yalnız genel kavram olarak: softmax, CatBoost; işyeri verisi girmez, md.49). Sonraki adım: Salih başla deyince: kaynak envanteri (ogrenme/, alan ajanı ders kayıtları, cc/film, seans kayıtları, staj tarafı için Salih'in sözlü konu listesi) → konu ağacı → tek dosya; hedef yer Salih kararı (ogrenme/ Karar 130).
- #216 Depo için üç boyutlu gezilebilir pointer grafı (world model): dosyalar düğüm, pointer'lar kenar, Salih uzayda hareket eder (Obsidian graf görünümünün üç boyutlu, oyun gibi karşılığı). Sonraki adım: Salih başla deyince: ölçek kararı (dosya düzeyi ~3 bin düğüm / ~6 bin+ kenar; ölçüm 2026-11-30 silver referans tablosu, yalnız jarvis/), hazır karşılık taraması (3d-force-graph vb.), veri silver'dan üretilir, elle tasarım yok.
- #217 core/ ve wiki/ içindeki kırık dosya pointer'larının listesi (88 atıf; ölçüm 2026-11-30 silver referans tablosu). Sonraki adım: Listeyi çıkar (kaynak dosya, satır, kırık yol, önerilen doğru yol); wiki/ Katman-2 düzeltilir, core/ listesi Salih imzasına sunulur.
- #218 Silver tarayıcının pointer kör noktaları: dış proje yolu, yer tutucu ve depo kökü/diğer ajan dizinleri ayırt edilmiyor; kırık sayısı (2102 tekil) şişik; tarama yalnız jarvis/. Sonraki adım: referans çıkarımında hedef_var hesabını depo köküne göre de dene; yer tutucu ve dış repo yolunu ayrı ref_turu yap; taramayı bütün depoya genişletme kararı (iş #216 girdisi).
- #221 Sayfa 7-8 kliplerinde bilinen kusurlar: 7a etiketi histogram tepesine değiyor, 8a eksen etiketleri ızgara çizgileriyle çakışıyor, 7b çekme adımı görselde çok küçük, 8b süre sınırında (44,9 sn). Sonraki adım: Salih isterse bolum_07.py ve bolum_08.py düzeltilir, klipler yeniden işlenir.
- #222 Sokratik tutor paneli: Sayfa 1-6 için tutor notu yok; tutor oturumunun socratic-tutor skill'ini yüklediği doğrulanmadı. Sonraki adım: Salih isterse cc/film/rl-kisa/sokrates/notlar/ altına sayfa-01-06 notu yazılır; skill yüklemesi tutor oturumunda Salih'in ilk sorgusunda gözlenir.
- #223 Pekiştirmeli öğrenme dersi: Sayfa 9-12 (klip, metin, adım adım çizim, tutor notu, Sayfa 9-12 defter özeti). Sonraki adım: Salih başlık listesini onaylayınca (öneri: 9 fonksiyon yaklaşımı ve derin Q ağı, 10 politika gradyanı, 11 aktör-eleştirmen, 12 sürekli torklu yöntemler ve tez bağı) işçi ajanla üret; kılavuz cc/film/rl-kisa/isci-ortak.md v2.

**Bekler (girdisi açık)**
- #35 Karar 118 M1: atlas-kosum doğrudan kodlu akışa geçer (pilot şartı kalktı): emir şeması JSON/Lean + Workflow + Rust V26/done + JSON teslim bekler: #21.
- #219 İş #215 kapsam eki (Salih 2026-11-30): yapay zekâyla konuşarak ve onun hazırladığı HTML'leri inceleyerek öğrenilen içerik de bilgi tabanına girer (CatBoost böyle öğrenildi; pekiştirmeli öğrenme klip + Lavish iş akışıyla); tüketilen içerik = bilgi tabanı girdisi bekler: #215.

Görsel: `ortak/graf/akis-jarvis.svg` · kaynak `ortak/graf/akis-jarvis.d2`

## span

**Sırada (girdileri tamam)**
- #16 claude-mods öğrenme şeridi. Sonraki adım: ogren ile şerit aç: Claude Code modları (status line, pane, slash komutu, hook, toast); sistemde mod fikir yapısı; uygulanacak mod → Jarvis devri.

Görsel: `ortak/graf/akis-span.svg` · kaynak `ortak/graf/akis-span.d2`

## sage

**Konum:** seans `2026-10-30-sage` (açık). Hedef: Aksiyom ve postülat kavramlarını açıklamak (Salih sorusu).

Görsel: `ortak/graf/akis-sage.svg` · kaynak `ortak/graf/akis-sage.d2`

