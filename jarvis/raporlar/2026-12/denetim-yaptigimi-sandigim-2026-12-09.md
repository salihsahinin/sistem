# Denetim: yaptığımı sandığım, yapmadığım şeyler (2026-07-10 .. 2026-12-09)

**Bu dosya ne:** Salih'in 2026-12-09 sorusunun cevabı. Depo kurulduğundan beri kurulan her mekanizma için üç şey yazar: ne sanılıyordu, ölçüm ne gösteriyor, bir uzman bunu nasıl yapardı.

**Tek cümle hüküm:** Kurmak ile kullanmak ayrıştı. Yaklaşık 270 mekanizma kuruldu `[?]`; düzenli kullanılan çekirdek 6 parçadır. Emeğin yaklaşık yarısı sistemin kendi kurallarına ve araçlarına gitti, onda biri ürüne.

**Bu teşhis ikinci kez konuyor.** 2026-10-17'de aynı soruyu sordun. Defter kaydı: "ilke 08-17'den beri kanonda, denetlenmediği için uygulanmadı (Salih harsh-truth sorusu, 10-17)". O gün çözüm olarak yeni bir kural (Karar 119) ve yeni bir kapı kuruldu. Sorun kural eksikliği olmadığı için sürdü. Bu sefer çözüm yeni kural olmamalı; çıkarma ve tek bir sonuç ölçüsü olmalı.

---

## 0. Ölçüm nasıl yapıldı, sınırı ne

| Kaynak | İçerik | Sınır |
|---|---|---|
| Git geçmişi | 1408 commit; dört alt-ajan dört dönemi okudu, mekanizma envanteri çıkardı | Diff içeriği okunmadı; envanter commit mesajına dayanır |
| Oturum dökümleri `~/.claude/projects` | 1723 dosya, 38.661 araç çağrısı, 2.335 kullanıcı mesajı, 74 aktif gün | Yalnız bu makine. 2026-08 ve 2026-09'un çoğu Mac'te geçti; o dönem eksik (ağustos 4 gün, eylül 4 gün görünüyor) |
| Karar defteri | Karar 113, 114, 117, 118, 119, 121, 122, 123 gövdeleri ana oturumda okundu | Karar 51, 62, 69, 86 arşivde; alt-ajan okuma kilidine takıldı, ikincil kaynaktan alındı |
| Depo sayımı | Dizin, dosya, satır, tablo sayıları | AS-OF 2026-12-09 03:05, HEAD `ca87579c` |

"Koştu" ile "kullanıldı" ayrı sayıldı. Kapanış ritüelinin otomatik çalıştırdığı araç, çıktısı okunmadıysa kullanılmış sayılmadı.

## 1. Emek nereye gitti

Dosya yazımı (Edit + Write çağrısı, bu makine, 2026-07 .. 2026-12):

| Sınıf | Çağrı | Pay |
|---|---|---|
| Sistem: kural, skill, hook, Rust, Lean, Python araç, defter, emir dosyası, mod | 2158 | %45 |
| Ders ve ders üretim hattı (ogrenme, film) | 1252 | %26 |
| Raporlar | 469 | %10 |
| Ürün (portal-parkur, sorf, sokrates, oda) | 458 | %10 |
| Diğer ve geçici | 843 | geri kalan |

Commit tarafı: Temmuz 393 commit, ürün commit'i yaklaşık 0 `[?]`. Ağustos 475 commit, ürün yaklaşık 6 `[?]`. Ekim-Aralık 278 commit, ürün yaklaşık 17 `[?]`.

---

## 2. Liste: sanılan, gerçek, uzman yolu

### A. Ajan inşası

**A1. "Ajan inşa ediyorum."**
- Gerçek: Hazır bir ajanı (Claude Code) yapılandırıyorsun. Model döngüsü, araç çağrısı, durma koşulu, hata yönetimi senin kodunda yok. En yakın iş oda modudur: Claude Code işçilerini MCP araçlarıyla yöneten TypeScript kodu.
- Uzman yolu: Tek küçük ajan, kendi deposunda, Claude Agent SDK ile. Araç tanımlarını, döngüyü, onay kapısını ve eval setini kendin yazarsın.
- Durum: İş açıldı (#231 hedef, #232 döngü, #233 eval, #234 dış kullanıcı).

**A2. "Çok ajanlı bir sistemim var: Jarvis + Friday + 7 alan ajanı."**
- Gerçek: Bu makinedeki oturum sayıları: tart 1 (7 araç çağrısı), gard 1 (9), deci 1 (11), vega 1 (10), sage 2 (19), calc 0, friday 1 (3). Yalnız span çalıştı (5 oturum, 421 çağrı). Devir dosyası: friday 16 gelen 13 giden (eylül), diğerlerinin toplamı 5 gelen 1 giden. Friday 2026-11-11'de "uykuda" kaydedildi.
- Kök sebep: Ajan sınırı iş yükünden değil tasarımdan doğdu. Dokuz dizin, okuma kilitleri, doğum belgesi kuruldu; ajanlara verilecek iş yoktu.
- Uzman yolu: Yeni ajan, tek ajanın bağlamı gerçekten yetmediğinde doğar. Kanıt: aynı oturumda iki işin birbirini bozması. O güne kadar tek ajan + alt-ajan yeter.
- Durum: Karar bekler (P7).

**A3. "Yapan ile ölçen ayrı (hakem)."**
- Gerçek: `hakem` alt-ajanı bu makinede 6 kez çağrıldı. Atlas 493 kez çağrıldı; çoğu temmuzda.
- Uzman yolu: Hakem insan kararı gerektiren az sayıda işte kullanılır. Rutin doğrulama otomatik eval ile yapılır.

**A4. "Eval yapıyorum."** (Önceki cevabımdaki "eval yok" cümlesi yanlıştı; düzeltiyorum.)
- Gerçek: Üç eval var, üçü de sonuca bağlanmıyor.
  - Skill tetik eval'i: 9 skill'de `evals.json` var; puanlama dosyaları yalnız 2026-07-19 .. 07-22 tarihli. Sonra koşmadı.
  - Arama eval'i: 100 soru, her katman tazelemesinde otomatik koşuyor, 52.860 satır birikti. Bugünkü sonuç: en iyi yöntemde recall@5 = 0,49. Bu sayıya bakıp karar veren olmadı.
  - Evals öğrenme şeridi: 7 haftanın 3'ünde durdu.
- Eksik olan: Ajanın gerçek bir görevi kaç örnekte doğru yaptığını ölçen set.
- Uzman yolu: Önce 20 gerçek örnek. Her değişiklikten sonra aynı 20 örnek. Sayı düşerse değişiklik geri alınır. Kimsenin bakmadığı eval kapatılır.

**A5. "Otonomiye doğru gidiyorum (loop, routine, gece vardiyası)."**
- Gerçek: Gece senkronu hiç koşmadı, yerine açılış senkronu kondu, o da emekli oldu. Bulut Routine bir kez koştu. Zamanlı loop'lar ertelendi. Workflow 10 kez çağrıldı. Bugün insansız çalışan tek iş başvuru e-postası zamanlamasıdır.
- Uzman yolu: Tek bir tekrarlayan işi seç, onu insansız çalıştır, sonucunu sabah oku. Genel otonomi altyapısı kurma.

**A6. "Ürünlerim var."**
- Gerçek: PortRisk emekli (10-17). Portal Parkur açıldığı gün kapandı (10-26). Sokrates son push 10-29. Oda son push 11-03. Sorf son push 11-21. Beş deponun yıldız ve fork sayısı 0. Senden başka çalıştıran yok.
- Kök sebep: Her ürün ilk çalışan sürümde bırakıldı; "bitti" tanımı yok.
- Uzman yolu: Tek ürün, yazılı bitiş tanımı: kurulum yönergesi + 2 dakikalık demo kaydı + bir dış kullanıcı. O olmadan yeni ürüne geçilmez.

### B. Hafıza

**B1. "Veritabanlı kalıcı hafıza kurdum (bronz, silver, gold)."**
- Gerçek: 408 MB, 86.538 kayıt, 40 tablo, 37 görünüm. 38.661 araç çağrısının 156'sı bu veritabanına dokundu (%0,4); çoğu kurulum ve ölçüm. Hafıza sorgusu sayılabilecek olanlar: `v_guncel_kayit` 22, arama aracı `--sorgu` 2. Aynı dönemde `grep` 4.845 kez kullanıldı. (İlk cevabımdaki "1 sorgu" rakamı kesik kütükten sayılmıştı; doğrusu budur.)
- Kök sebep (defter ve raporlardan):
  1. 2026-08-16'da iki amaçla kuruldu: sistem değeri ve veri mühendisliği öğrenmek. İkinci amaç gerçekleşti; birincisi ölçülmedi.
  2. Başarı ölçütünün eşiği yazılmadı. Rapor "kullanım düşük kalırsa ince bir getirme aracı yazılır" dedi; "düşük" tanımlanmadı, araç yazılmadı.
  3. Sorgu, ajanın araç listesinde değil. Ham `sqlite3` komutu ve şema bilgisi gerekiyor. `grep` her zaman bir adım daha yakın.
  4. Arama doğruluğu yetersiz: recall@5 0,49. Yarı yarıya yanlış dönen aracı ajan da kullanmamalı.
  5. 2026-11-10 denetimi "tüketici var mı bakılsın" dedi; bakılmadı.
- Uzman yolu: Bu boyutta (1.524 dosya) bir depoda dizin kurulmaz; ajan `grep` ile arar. Claude Code'un kendisi de böyle çalışır. Dizin ancak metin aramasının yetmediği kanıtlanınca kurulur. Çalışan hafıza dört düz parçadır: `MEMORY.md`, seans kaydı, durum kütüğü, karar defteri.
- Durum: Karar bekler (P1). Veri mühendisliği öğrenme amacı için veritabanı arşivde kalabilir.

**B2. "Pointer sistemi doğru bilgiyi doğru anda getiriyor."**
- Gerçek: Mesaj başına çalışan hook 487 kez metin bastı. Bunların 178'i (%37) dondurulmuş ya da bayat kaynaktandı: kapsül 152, 2026-09-08 tarihli masa gündemi 24, pano 2. Kalan büyük kalemler alakasız tetikleniyor: "push" sözcüğü 91 kez aynı tüzük maddesini, "işçi/atlas/araştır" sözcükleri 88 kez aynı bölümü bastı (133 KB). Hook sistem bildirimlerinde de tetikleniyor.
- Uzman yolu: Sözcük eşleşmesiyle bağlama metin basılmaz. Durum bilgisi oturum başında bir kez verilir. Kural gerekiyorsa talimat dosyasında durur.
- Durum: Bayat üç satır bugün çıkarıldı ve uçtan uca denendi. Kalan gürültü satırları karar bekler (P4).

**B3. "Wiki, fikir kutusu, kılavuz bilgi tabanım."**
- Gerçek: Wiki 26 sayfa, beş ayda 90 okuma, 10 yazım. Fikir kutusu kasımda 6 kez okundu, aralıkta 0. Sözlük temmuzda donduruldu.
- Uzman yolu: Okunmayan bilgi tabanı arşive iner. Kalıcı olgu `MEMORY.md` satırı olur.

**B4. "Her seans türetilmiş kayıt üretiyor, bunlar işe yarıyor."**
- Gerçek: Her kapanış yaklaşık 30 CSV, hareket günlüğü, hafıza aynası, sağlık kütüğü commit'liyor. Beş ayda okuma: gold CSV 92, hareket günlüğü 51. Okuyanların çoğu denetim oturumları. Sen de 10-18'de "md'leri genelde okumuyorum" dedin.
- Uzman yolu: Okuyucusu olmayan çıktı üretilmez. Ham döküm zaten `~/.claude/projects` altında duruyor; bugünkü denetim oradan yapıldı.

**B5. Çalışan hafıza (adil olmak için).** `MEMORY.md` her oturuma yükleniyor ve davranışı değiştiriyor. Seans JSON kayıtları 319 kez okundu. Durum kütüğü komutu 1.124 kez çağrıldı. Bu üçü gerçek kalıcı hafızadır.

### C. Kural ve kanon

**C1. "Kurallarım makinece denetleniyor (Lean)."**
- Gerçek: 34 modül, 2.450 satır, 136 teorem. Depoda CI yok. Hiçbir hook `lake build` çalıştırmıyor. `lake` çağrısı: ekimde 117, kasımda 19, aralıkta 3. Lean dosyası okuma aracıyla 1 kez okundu. Yani kurallar yazıldıkları ay derlendi; sonra onları denetleyen bir şey kalmadı. Teoremler tanımların özelliğini ispatlıyor; ajanın o kurala uyduğunu ispatlamıyor.
- Senin gerekçen (Karar 113-114): "sistem bir md yığını olmamalı", "hedef md'den tamamen kurtulmak değil minimize etmek".
- Uzman yolu: Kural iki yerde yaşar. Model için kısa düz metin. Makine için o kuralı zorlayan çalışan kod (hook ya da test). Biçimsel ispat, yanlışı pahalı olan çekirdek algoritmaya yazılır; davranış kuralına yazılmaz. Md'yi azaltmanın yolu kuralı çevirmek değil, kuralı silmektir.

**C2. "Kararlarım sistemi yönetiyor."**
- Gerçek: 152 günde 130 karar, 47 tüzük maddesi, 305 KB kural metni. Dört dönem envanterinde yaklaşık 270 mekanizma satırı var; en az 39'unda emekli, dondu ya da arşiv kaydı var `[?]`. Kurulum hızı emeklilik hızının çok üstünde.
- Uzman yolu: Kural yalnız yaşanmış bir arızadan sonra yazılır ve arızanın adını taşır. Talimat dosyası 100 satırı geçmez. Yeni kural girerken eskisi çıkar (bunu sen de yazdın; yalnız `CLAUDE.md` için uygulanıyor).

**C3. "20 skill'lik bir hazinem var."**
- Gerçek: Skill aracıyla çağrı (bu makine): seans-acilis 64, atlas-kosum 36, seans-kapanis 29, ogren 25, karar-modeli 5 (sonuncusu 07-31), karar-masasi 2, celiski-kapisi 1. Hiç çağrılmayan 13: damitma, emekli-anahtar-cascade, gorev-emri-derleme, halusinasyon-engelleyici, karar-hatti, karar-kaydet, lojik-ceviri, pipeline-kosum, sinav-grill, skill-kapisi, sokrates, wiki-sayfa-yaz, yol-planla. (Mac dönemi eksik; bazıları dosyası okunarak uygulanmış olabilir.)
- Uzman yolu: Skill, aynı işi üçüncü kez elle yaptıktan sonra yazılır. Ayda bir kullanılmayan skill arşive iner; listesi her oturumda bağlam harcar.

**C4. "Çelişki kapısı tek frenim."** Skill 1 kez çağrıldı. Fren fiilen talimat metnindeki cümledir; ayrı mekanizma çalışmıyor.

**C5. "Ölçüm araçlarım sistemi izliyor."**
- Gerçek: skill-esik, kural-sayaci, baglam-seyir, silver-saglik, loop-dedektor, bayat-cekim her kapanışta koşuyor (yüzlerce çağrı). Çıktılarına dayanarak alınmış bir karar kaydı bulunmadı.
- Uzman yolu: Her ölçüm bir karara bağlıdır: "bu sayı X'i geçerse şunu yaparım". Karara bağlı olmayan ölçüm kapatılır.

**C6. "Seans ritüelim düzenli işliyor."**
- Gerçek: "seans başı" 80 kez, "seans bitimi" 38 kez yazıldı. Kapanış açılışın yarısından az. Bugün 3 seans açık duruyordu. Açılış skill'i 5 komut ve 3 kapı çalıştırıyor; bunların ikisi (silver tazeliği, adresli erişim) B1'deki kullanılmayan katmana hizmet ediyor.
- Uzman yolu: Açılış otomatiktir (hook brifi yeter, yazman gerekmez). Kapanış tek komuttur ve yalnız devir notunu yazar.

**C7. "Hazır olanı kullanıyorum, sıfırdan kurmuyorum (Karar 119)."**
- Gerçek: 10-17 denetimi 81 kalemden 30'unun hazır karşılığı olduğunu buldu. Takip işi (#36) hâlâ açık. Karardan sonra da sıfırdan kurulanlar oldu: paket yönlendirici, graf paneli, kendi durum kütüğü.
- Uzman yolu: Kapı kural olarak değil alışkanlık olarak çalışır: kurmadan önce 10 dakika arama, bulunanı deneme.

**C8. "Kalite kapım var."** CI yok. `cargo test` ekim-kasımda 143 kez, aralıkta 0. Kapı, o sırada o kodu yazan oturumun elle çalıştırmasıdır.

### D. Öğrenme

**D1. "Müfredatlarımı tamamlıyorum."**
- Gerçek: Evals 7 haftanın 3'ünde, güvenlik 6 haftanın 3'ünde durdu (sonra kapsam dışı bırakıldı). Karar modelleri, kantitatif finans, Stoa şeritlerinde birer oturum var. Açık ders işleri: #83, #84, #85, #88, #213, #224, #227, #230.
- Çalışan kısım: Sınav ya da tez baskısı olan dersler ilerliyor (görsel veri analizi sınavı, pekiştirmeli öğrenme sayfa 1-9).
- Uzman yolu: Aynı anda en çok iki ders. Her dersin dışarıdan bir bitiş nedeni olur (sınav, tez bölümü, ürün). Nedeni olmayan şerit açılmaz.

### E. Ölçü

**E1. "Push'lanmış commit işin kanıtıdır."**
- Gerçek: 187 push, 1408 commit. Ölçü çalışıyor ama etkinliği ölçüyor, sonucu değil. Commit'lerin büyük kısmı seans kapanışı, türetilmiş katman ve kural kaydıdır.
- Uzman yolu: Ölçü sonuç olur: ay içinde bir ürünün bir dış kullanıcıya ulaşan sürümü; ajanın eval başarı oranı.

---

## 3. Üç kök sebep

1. **Tüketici ve başarı ölçütü kurulumda tanımlanmıyor.** Envanterdeki ölçüt sütunu çoğunlukla kurulum testidir ("12/12 PASS"). "Kim, ne zaman, ne için kullanacak" yazılmıyor.
2. **Kurulan şey ajanın varsayılan yoluna bağlanmıyor.** Ajan ya bağlamına otomatik gireni ya da araç listesindekini kullanır. Bir dosyada tarif edilen betiği hatırlayıp çağırmaz.
3. **Her sorun yeni mekanizma doğuruyor.** Sorunun çözümü kural, kuralın denetimi araç, aracın bakımı iş oluyor. Açık 47 işin 12'si sistemin kendi bakımıydı.

## 4. Çalışan çekirdek (kalmalı)

`CLAUDE.md` + `MEMORY.md` · SessionStart brifi · durum kütüğü · seans JSON kaydı · karar defteri (grep ile) · dal + PR akışı · ders üretim hattı (Manim + Lavish) · oda modu (kasımda 310 görev).

## 5. 12 bakım işi için düzeltilmiş öneri (kararların gövdesi okunduktan sonra)

İlk önerim ("hepsini rafa kaldır") kararlara bakmadan yapılmıştı. Kararları okuyunca öneri değişti; çoğu iş senin kendi ilkenle kapanıyor:

| İş | Dayandığı karar ve senin cümlen | Öneri |
|---|---|---|
| #20 Python → Rust (kalan araçlar) | Karar 118: "kullanılmayacak kodlara bakım maliyeti oluşturmaya gerek yok arşive insin" | Kalan 33 Python aracının 31'i 2026-11-11'den beri doğrudan çağrılmadı; yaklaşık 14'ünü kapanıştaki katman hattı dolaylı çalıştırıyor. P1 kabul edilirse hepsi arşive iner. P1 reddedilirse yalnız hattın çağırdığı 14 araç taşınır, kalanı arşive iner |
| #34 kalan kural dosyaları → Lean | Karar 114: "hedef md'den tamamen kurtulmak değil minimize etmek" | Durur. Küçültme çevirerek değil silerek yapılır (C1) |
| #21, #35 atlas kodlu akış | Karar 118 M1: "sonraki gerçek araştırma görevinde" | Bekler; atlas kasımda 1 kez koştu. Gerçek araştırma gelince |
| #31, #32, #37, #38, #39 | Karar 123: önce ölçüm yok, "arıza görülürse" | Kapanır; her biri kanon metni düzeltmesi, arıza kaydı yok |
| #36 hazır karşılık kalanları | Karar 119 | 4 araç arşive; 11 belirsiz kalem #20 ile birlikte arşive |
| #217, #218 kırık pointer, tarayıcı | Silver katmana bağlı | P1 kabul edilirse kapanır |

## 6. Bugün yapılanlar ve kararını bekleyen paket

**Yapıldı:**
- PR #30, #31, #32 main'e birleşti.
- Hook tablosundan üç bayat satır çıkarıldı (`core/prompt-dosya-tablosu.tsv`); aynı tetik sözcükleriyle denendi, bayat metin basmıyor.
- #71 ve #87 bayat işaretlendi (yerlerini #129 aldı).
- #231-#234 açıldı (modern ajan hedefi ve üç alt işi).
- Hafızaya kural yazıldı: öneri öncesi karar gövdesi okunur.

**Karar bekleyen paket (önerilen sırayla):**

| No | Değişiklik | Geri alınır mı |
|---|---|---|
| P1 | Silver katman hafıza rolünden çıkar: açılıştaki tazelik kapısı ve adresli erişim maddesi kalkar, katman hattı kapanıştan çıkar, türetilmiş CSV commit'i durur. Veri silinmez | Evet, tek commit |
| P2 | Hiç çağrılmayan 13 skill arşive iner | Evet |
| P3 | Bölüm 5'teki tablo uygulanır | Evet (durum kütüğü ekle-yalnız) |
| P4 | Hook tablosunda kalan gürültü satırları (push, işçi/atlas, ingest) çıkar | Evet |
| P5 | Ritüel sadeleşir: açılışı hook yapar, kapanış tek komut | Evet |
| P6 | Modern ajan: aday seçimi (öneri: iş başvuru ajanı) ve başla beyanı | - |
| P7 | 7 alan ajanı dizini Friday gibi "uykuda" kaydedilir | Evet |

P1-P5 ve P7 kanon değişikliğidir; senin imzanı ister. P6 yeni iştir.

## 6b. Düzeltme (Salih itirazı, aynı gün): çözüm kaldırmak değil, niyeti gerçekleştirmek

Bölüm 6'daki paket mekanizmanın kullanılmamasını niyetin geçersizliği saydı. Bu yanlış. Niyet ile mekanizma ayrı tartılır. Temmuz tüzüğündeki niyetlerin çoğu o gün "inşası sonra" diye ertelendi (m.11: "kapsam dışı: otomasyon, canlı ajan"); bugünkü araçlarla yapılabilir.

Bu depodaki kanıt: bir yetenek ajanın araç listesine girince kullanılıyor. Oda modu MCP aracı oldu, bir ayda 310 görev aldı. Arama betiği dosyada kaldı, 2 kez çağrıldı. Demek ki eksik olan yetenek değil, bağlantıdır.

| Niyet (tüzük) | O gün neden olmadı | Bugün gerçekleştirme |
|---|---|---|
| Hafızadan adresle getirme (m.20, m.21) | Betik araç listesinde değil; doğruluk 0,49 | Arama MCP aracı olur (`hafiza_ara`); 100 soruluk mevcut eval hedef olur (0,49 → 0,80); korpus türetilmiş kopyalardan arındırılır |
| Bilginin kendiliğinden damıtılması (m.34, m.30 LLM wiki) | Elle ritüel; unutuluyor | Zamanlanmış gece görevi: seans kayıtlarını okur, kalıcı olguyu `MEMORY.md` ve wiki'ye işler, sabah tek özet bırakır |
| Jarvis kendi bakımını otomatik yapar (m.19, m.24, m.27) | Zamanlayıcı yoktu; gece tetiği hiç koşmadı | Zamanlanmış görev aracı bu oturumda var; başvuru e-postaları zaten böyle gidiyor. Kapanışı Stop hook'u yapar |
| Kalıcı, uzmanlaşan ajanlar (m.30, m.44) | Dizin kuruldu, iş verilmedi | Ajan dizin değil oda kaydında rol olur; iş geldikçe çağrılır, hafızası rol dosyasında birikir |
| Makinece denetlenen kural (Karar 113-114) | Derleyen yok | GitHub Actions: her push'ta `lake build` + `cargo test`. Lean o zaman gerçekten denetçi olur |
| Tekrarlayan işten skill doğması (m.43) | Elle madencilik | Gece görevi dökümlerde tekrar eden komut kümelerini sayar, aday listesi sunar |
| Ölçümün karara bağlanması (m.39, m.46) | Ölçüm koştu, bakan olmadı | Her ölçüme eşik + eylem; gece özeti yalnız eşiği aşanı yazar |
| Yapan ≠ ölçen (m.40b) | Elle çağrı | Workflow hattında doğrulama aşaması varsayılan olur |

Hâlâ kaldırılması önerilenler yalnız biçimdir, niyet değil: bayat kaynaktan metin basan hook satırları, okuyucusu olmayan türetilmiş CSV commit'leri, iş almamış ajan dizinleri (rol olarak yaşarlar).

## 7. Kaynaklar

- Ölçüm betikleri ve ham özet: oturum geçici dizininde (`tara.py`, `analiz.py`, `analiz2.py`, `olay.jsonl`); kalıcı olması istenirse `jarvis/tools/` altına alınır.
- Karar gövdeleri: `kuyruk/senaryo-defteri-k112.md:4,5,9,12` · `kuyruk/senaryo-defteri-k118.md:1,2,5,6,7`.
- Silver kökeni: `core/veri-muhendisligi-katmani.md:3` · `cc/rapor/2026-08/rapor-2026-08-18-1.md:360,401` · `cc/rapor/2026-11/rapor-2026-11-10-depo-denetimi-ham.md:343`.
- Arama eval'i: `veri/gorunum/v_erisim_eval.csv`.
