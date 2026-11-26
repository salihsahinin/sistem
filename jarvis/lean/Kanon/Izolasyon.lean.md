/-
Kanon.Izolasyon — ajan okuma/yazma yetki matrisi (kök AGENTS md.1, 14, 15; Karar 91/101/103 M3/105 M6; alt-ajan kilidi İB-83;
`ogrenme/` hükmü Karar 130 B11), Lean 4 kod tabanı. Karar 114 geçiş turu parti 1, 2026-10-16; B11 eşlemesi 2026-11-26 (iş #128).
Uygulayan kod: alan ajanlarında `.claude/hooks/okuma-izin.sh` (tek kaynak friday kopyası; gövde `kod/hook/src/okuma_izin.rs`),
Jarvis'te `kod/hook/src/altajan_okuma.rs` + `core_tel.rs`; kök giriş `bin/hook-dispatch.sh`.
Türkçe özet (geri-çeviri): okuma: ajan kendi dizinini, depo kökünün doğrudan altındaki kanon dosyalarını (AGENTS.md, CLAUDE.md,
README.md), kök `sablonlar/`, geçici dizinleri ve `.claude/okuma-izin-ek`'te listelenen ortak kaynakları okur; başka ajanın dizini
okunmaz. Jarvis kanon bakıcısı olarak `ogrenme/` dışında her yeri okur. Alt-ajan (işçi) ayrıca başka oturum transkriptini, Jarvis
sıcak hafızasını, olay kütüklerini, `cc/gelen/` emirlerini ve `ogrenme/`'yi okuyamaz. Yazma: her dosyanın yazarı dizin sahibi
ajandır (tek-yazar); istisna: Jarvis kök kanonu ve `<ajan>/AGENTS.md`'yi Salih imzasıyla yazar; başka ajana iş `cc/gelen/` devir
dosyasıyla gider. `sablonlar/` ajan yazımına kapalı (Jarvis şablonu Salih imzasıyla).
`ogrenme/` (B11): Salih'indir; matris bu yeri hiçbir ajana açmaz. Erişimi yalnız istek açar: Salih'in o an konuştuğu oturum,
Salih'in o konuşmadaki isteğiyle okur ve yazar; ajanın kendi kararı ve başka ajanın emri açmaz. Yöntem (skill, kutu, kitap) ve
oturum türü (ana oturum, fork, alan ajanı) hükümde geçmez. Kilit isteği sınayamaz; yalnız `agent_id` taşıyan koşucuyu (alt-ajan,
oda işçisi) keser; ana oturumda "Salih istedi mi" yargıda kalır. `okuma-izin-ek` kökleri (ör. `ogrenme/kaynaklar`) ayrı yerdir
(`ekIzinli`), salt-okur açık kalır.
-/
namespace Kanon.Izolasyon

inductive Ajan | jarvis | friday | alan (ad : String)
  deriving Repr, DecidableEq

/-- Hedef yolun sınıfı (yol → sınıf eşlemesi hook'ta; burada hüküm). -/
inductive Yer
  | kendiDizini
  | baskaAjanDizini
  | kokKanonDosyasi      -- depo kökünün doğrudan altındaki dosya (AGENTS.md, CLAUDE.md, README.md)
  | sablonlar
  | ogrenme              -- kök `ogrenme/` (ek-izinli kökler hariç); matris açmaz, yalnız `ogrenmeErisir` açar (B11)
  | ekIzinli             -- .claude/okuma-izin-ek'te listeli ortak kaynak
  | gecici               -- /tmp, harness araç çıktısı
  | baskaAjanAgentsMd    -- <başka ajan>/AGENTS.md (kanon dosyası)
  deriving Repr, DecidableEq

/-- Alt-ajanın ek yasakları (agent_id varken). -/
inductive AltajanYasak | transkript | sicakHafiza | olayKutugu | gelenEmir | ogrenme | yok
  deriving Repr, DecidableEq

def okuyabilir (a : Ajan) (y : Yer) : Bool :=
  match a, y with
  | _, .ogrenme                => false   -- B11: isteksiz erişim yok, Jarvis dahil
  | .jarvis, _                 => true
  | _, .kendiDizini            => true
  | _, .kokKanonDosyasi        => true
  | _, .sablonlar              => true
  | _, .ekIzinli               => true
  | _, .gecici                 => true
  | _, _                       => false

/-- Alt-ajan: ana kural ∧ ek yasak yok. -/
def altajanOkuyabilir (a : Ajan) (y : Yer) (ek : AltajanYasak) : Bool := okuyabilir a y && ek == .yok

def yazabilir (a : Ajan) (y : Yer) (salihImzasi : Bool) : Bool :=
  match a, y with
  | _, .kendiDizini              => true
  | _, .gecici                   => true
  | .jarvis, .kokKanonDosyasi    => salihImzasi
  | .jarvis, .baskaAjanAgentsMd  => salihImzasi
  | .jarvis, .sablonlar          => salihImzasi
  | _, _                         => false

theorem baska_ajan_okunmaz (ad : String) : okuyabilir (.alan ad) .baskaAjanDizini = false := rfl
theorem ogrenme_ajana_kapali (ad : String) : okuyabilir (.alan ad) .ogrenme = false := rfl

/-- B11: matris `ogrenme/`'yi hiçbir ajana açmaz (okuma ve yazma, Jarvis dahil, imza olsa da). -/
theorem ogrenme_matriste_kapali (a : Ajan) (s : Bool) : okuyabilir a .ogrenme = false ∧ yazabilir a .ogrenme s = false := by
  cases a <;> simp [okuyabilir, yazabilir]
theorem friday_jarvisi_okumaz : okuyabilir .friday .baskaAjanDizini = false := rfl

/-- Tek-yazar: Jarvis dışında hiçbir ajan kendi dizini ve geçici dışına yazamaz. -/
theorem tek_yazar (a : Ajan) (y : Yer) (s : Bool) (ha : a ≠ .jarvis) (h : yazabilir a y s = true) :
    y = .kendiDizini ∨ y = .gecici := by
  cases a <;> cases y <;> simp_all [yazabilir]

/-- Jarvis'in kanon yazımı Salih imzasına bağlı. -/
theorem jarvis_kanon_imzali : yazabilir .jarvis .kokKanonDosyasi false = false := rfl

/-! ## `ogrenme/` hükmü (Karar 130 B11; kök AGENTS md.1)

Hüküm ajan adına, yönteme ve oturum türüne bakmaz; bu yüzden `Ajan` parametresi yoktur. İki soru vardır: çağrıyı yapan bağlam
Salih'in o an konuştuğu oturum mu, ve iş Salih'in o konuşmadaki isteği mi. Okuma ve yazma aynı koşula bağlıdır. -/

/-- Çağrıyı yapan bağlam penceresi. Kilit yalnız bunu görür: hook girdisinde `agent_id` alt-ajanda ve oda işçisinde doludur
(oda işçisi yerleşik general-purpose alt-ajanı olarak koşar, `mods/jarvis-oda`). Fork Salih'in konuştuğu oturumdur. -/
inductive Kosucu | salihleKonusanOturum | altAjan | odaIscisi
  deriving Repr, DecidableEq

/-- İşin kaynağı. Makine sınayamaz; yargıdır. -/
inductive Istek | salihBuKonusmada | ajanKendiKarari | baskaAjanEmri
  deriving Repr, DecidableEq

def salihleKonusur : Kosucu → Bool
  | .salihleKonusanOturum => true
  | .altAjan              => false
  | .odaIscisi            => false

/-- Hüküm: `ogrenme/` okuma ve yazma := Salih'in konuştuğu oturum ∧ Salih'in o konuşmadaki isteği. -/
def ogrenmeErisir (k : Kosucu) (i : Istek) : Bool := salihleKonusur k && i == .salihBuKonusmada

/-- Kilit (hook): `agent_id` doluysa keser. Uygulayan: `altajan_okuma.rs` (Jarvis; Read · Grep · Glob · Bash · Edit · Write ·
NotebookEdit) ve `okuma_izin.rs` alt-ajan dalı (alan ajanları). -/
def ogrenmeKilidiKeser (k : Kosucu) : Bool := !salihleKonusur k

theorem ogrenme_yalniz_salih_istegi (k : Kosucu) (i : Istek) :
    ogrenmeErisir k i = true ↔ k = .salihleKonusanOturum ∧ i = .salihBuKonusmada := by
  cases k <;> cases i <;> simp [ogrenmeErisir, salihleKonusur]

/-- Hiçbir koşucu kendi kararıyla ya da başka ajanın emriyle erişmez. -/
theorem ogrenme_kendi_karari_acmaz (k : Kosucu) : ogrenmeErisir k .ajanKendiKarari = false := by
  cases k <;> rfl
theorem ogrenme_ajan_emri_acmaz (k : Kosucu) : ogrenmeErisir k .baskaAjanEmri = false := by
  cases k <;> rfl

/-- Kilit sağlam: kestiği her çağrı hükümce de yasaktır (yanlış kesme yok). -/
theorem ogrenme_kilidi_saglam (k : Kosucu) (i : Istek) (h : ogrenmeKilidiKeser k = true) : ogrenmeErisir k i = false := by
  cases k <;> cases i <;> simp_all [ogrenmeKilidiKeser, ogrenmeErisir, salihleKonusur]

/-- Hükmün izin verdiği çağrıyı kilit kesmez. -/
theorem ogrenme_izinliyi_kesmez (k : Kosucu) (i : Istek) (h : ogrenmeErisir k i = true) : ogrenmeKilidiKeser k = false := by
  cases k <;> cases i <;> simp_all [ogrenmeKilidiKeser, ogrenmeErisir, salihleKonusur]

/-- Kilit eksik: ana oturumun kendi kararıyla erişimi hükümce yasaktır ama kilitten geçer; bu kalan yargıdadır. -/
theorem ogrenme_kilidi_eksik : ∃ k i, ogrenmeKilidiKeser k = false ∧ ogrenmeErisir k i = false :=
  ⟨.salihleKonusanOturum, .ajanKendiKarari, rfl, rfl⟩

/-- Alt-ajan `ogrenme/`'yi ek yasak olarak da okuyamaz (matris zaten kapalı; kilit satırının karşılığı). -/
theorem altajan_ogrenme_okumaz (a : Ajan) (y : Yer) : altajanOkuyabilir a y .ogrenme = false := by
  simp [altajanOkuyabilir]

end Kanon.Izolasyon
