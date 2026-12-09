// ajanlar.ts: oda modunun tek ajan kaydı (v0.9, Salih 2026-11-11: "ajanlar kod tabanlı oluşturulsun").
// Her ajan burada tiplenir: tek görevlik işçiler (isci-haiku/sonnet/opus), kayıtlı rol ajanları (hakem, hakem-kidemli, atlas)
// ve karakterler (sokrates). Mod açılışta rol ve karakterleri motora programatik tanım olarak kaydeder ($.agent.register);
// .claude/agents/<ad>.md dosyaları bu kayıttan üretilen çıktıdır (/oda-ajan-uret), kaynak değildir.
// Prompt tek kaynaktan gelir: rol ajanlarının gövdesi modun ajanlar/<ad>.md dosyasında, karakter çekirdeği
// jarvis/core/<ad>-ajani.md içindeki cekirdek işaretleri arasında; işçinin ayrı sistem metni yoktur (prompt = görev emri).
import type { EngineInterface } from 'claude-code'

import type { OdaGorev } from '../../types'

/** isci = tek görevlik adsız işçi (general-purpose) · rol = kayıtlı ajan · karakter = alt-odada konuşan kişilik. */
export type AjanTur = 'isci' | 'rol' | 'karakter'

/** Prompt kaynağı: işçi için görev emri; rol için mod dosyası; karakter için core/ çekirdeği. */
export type PromptKaynak =
  | { tur: 'emir' }
  | { tur: 'sabit'; metin: string }
  | { tur: 'mod'; yol: string }
  | { tur: 'cekirdek'; yol: string }
  /** Alan ajanı: sistem metni ajanın kendi kanonudur (depo köküne göre yol, ör. tart/AGENTS.md); kopya tutulmaz. */
  | { tur: 'depo'; yol: string }

export type AjanKaydi = {
  ad: string
  tur: AjanTur
  aciklama: string
  prompt: PromptKaynak
  /** Araç listesi; boş dizi verilmez, verilmezse ebeveynin tüm araçları. */
  araclar?: readonly string[]
  model?: string
  effort?: 'low' | 'medium' | 'high' | 'xhigh' | 'max'
  /** Pano ve md `color`; işçiler renksiz. */
  renk?: string
  /** Kalıcı ajan hafızası (md `memory`). */
  hafiza?: 'user' | 'project' | 'local'
  maksTur?: number
  /** md frontmatter'da korunacak standart dışı alanlar (ör. atlas context7). */
  ekAlanlar?: Readonly<Record<string, string>>
}

const ISCI_ACIKLAMA = 'Tek görevlik oda işçisi: emir tek başına yeter; yerleşik general-purpose olarak koşar, ayrı sistem metni yoktur.'

export const AJAN_KAYDI: readonly AjanKaydi[] = [
  { ad: 'isci-haiku', tur: 'isci', aciklama: ISCI_ACIKLAMA, prompt: { tur: 'emir' }, model: 'haiku' },
  { ad: 'isci-sonnet', tur: 'isci', aciklama: ISCI_ACIKLAMA, prompt: { tur: 'emir' }, model: 'sonnet' },
  { ad: 'isci-opus', tur: 'isci', aciklama: ISCI_ACIKLAMA, prompt: { tur: 'emir' }, model: 'opus' },
  {
    ad: 'hakem',
    tur: 'rol',
    aciklama:
      'Hakem (maskeli, bağımsız değerlendirici) — tez/antitez raporlarını, ajan çıktılarını ya da herhangi bir iddia setini yalnız iddia + kanıt üzerinden tartar; D/K/X etiketi + üç kova (sağlam · daraldı · düştü) + hayatta-kalma oranı üretir. Hafızasız (her koşum sıfırdan), bağlam paylaşmayan, salt-okur ajan (Karar 103 M1, İB-108). Kullan; atlas-kosum aşama 3 hakemlik, pipeline sentez-sonrası bağımsız doğrulama, "hakeme ver", "bağımsız değerlendir", "yapan ≠ ölçen" gereken her ölçüm. Kullanma; tez/antitez üretmek, sentez yazmak, rapor dosyası yazmak (hakem yazmaz, döner), V26 sondaj tablosu olmayan girdide (reddeder).',
    prompt: { tur: 'mod', yol: 'ajanlar/hakem.md' },
    araclar: ['Read', 'Grep', 'Glob', 'WebFetch', 'WebSearch'],
    model: 'sonnet',
    renk: 'red',
    maksTur: 60,
  },
  {
    ad: 'hakem-kidemli',
    tur: 'rol',
    aciklama:
      'Kıdemli hakem (maskeli, bağımsız değerlendirici; hafızalı varyant) — önceki vakalardan ders biriktirir. Varsayılan ölçüm `hakem` ile yapılır; `hakem-kidemli` ikinci görüş olarak ya da Salih isteğiyle çağrılır. Tez/antitez raporlarını, ajan çıktılarını ya da herhangi bir iddia setini yalnız iddia + kanıt üzerinden tartar; D/K/X etiketi + üç kova (sağlam · daraldı · düştü) + hayatta-kalma oranı üretir. Bağlam paylaşmayan ajan; Write ve Edit yalnız kendi hafızası için (Karar 130 E32). Kullan; hakemin ikinci görüşü, "kıdemli hakeme ver", Salih\'in açık isteği. Kullanma; tez/antitez üretmek, sentez yazmak, rapor dosyası yazmak (hakem yazmaz, döner), V26 sondaj tablosu olmayan girdide (reddeder).',
    prompt: { tur: 'mod', yol: 'ajanlar/hakem-kidemli.md' },
    araclar: ['Read', 'Grep', 'Glob', 'WebFetch', 'WebSearch', 'Write', 'Edit'],
    model: 'sonnet',
    renk: 'orange',
    hafiza: 'project',
    maksTur: 60,
  },
  {
    ad: 'atlas',
    tur: 'rol',
    aciklama:
      "Atlas (eski adı research-agent) — araştırma için bu ajanı kullan. Etik, epistemolojik ve ontolojik ilkelere dayalı derin araştırma yapar. Uzmanlık: mimari araştırması, teknoloji değerlendirmesi, felsefi çözümleme. Akademik makale araştırmasını da destekler — bir makalenin slots.json dosyasındaki araştırma yuvasını doldurmak için `--paper <dizin> --slot <id>` ver; sonuçlar makalenin results/ dizinine yazılır. Örnekler: <example>Bağlam: Mimari desen seçilmesi gerekiyor. user: 'Uygulamam için en iyi mimariyi araştır' assistant: 'Mimari desenleri epistemolojik titizlikle incelemek için atlas ajanını gönderiyorum' <commentary>Felsefi temellendirme gerektiren karmaşık araştırma</commentary></example> <example>Bağlam: Akademik makale için literatür taraması gerekiyor. user: '--paper <makale-dizini> --slot S01' assistant: 'slots.json'dan S01 yuvasını okuyor, araştırıyor, sonucu results/S01.md'ye yazıyorum' <commentary>Akademik makale araştırma yuvası doldurma</commentary></example>",
    prompt: { tur: 'mod', yol: 'ajanlar/atlas.md' },
    araclar: ['Read', 'Write', 'Grep', 'Glob', 'Bash', 'WebFetch', 'WebSearch', 'Task', 'mcp__context7__resolve-library-id', 'mcp__context7__query-docs'],
    model: 'sonnet',
    renk: 'blue',
    ekAlanlar: { context7: 'true' },
  },
  {
    ad: 'sokrates',
    tur: 'karakter',
    aciklama:
      'Sokrates karakteriyle konuş; elenktik sorgulama, soru sorarak düşünmeyi derinleştirme. Kullanıcı "Sokrates ile konuş", "Sokrates gibi sorgula" dediğinde ya da bir fikri soru-cevapla sınamak istediğinde kullan.',
    prompt: { tur: 'cekirdek', yol: 'core/sokrates-ajani.md' },
    araclar: ['Read'],
    model: 'sonnet',
    renk: 'purple',
    maksTur: 40,
  },
  // Alan ajanları (2026-12-09): doğdukları günden beri 0-5 oturum açıldı; odada rol olunca oda_gorev_ver ajan alanıyla çağrılır.
  {
    ad: 'tart',
    tur: 'rol',
    aciklama: 'Alan ajanı Tart (evals: eval seti, deterministik kontrol, LLM-as-judge kalibrasyonu, trajektori, CI regresyon). Odadan görev alan icracı; sistem metni kendi kanonu tart/AGENTS.md. Kullan; görev bu alanın yöntemini gerektirdiğinde. Kullanma; alan dışı genel iş (işçi yeter), ölçüm (hakem).',
    prompt: { tur: 'depo', yol: 'tart/AGENTS.md' },
    model: 'sonnet',
    renk: 'cyan',
    maksTur: 60,
  },
  {
    ad: 'span',
    tur: 'rol',
    aciklama: 'Alan ajanı Span (bağlam mühendisliği: bağlam bütçesi, getirme, hafıza, sıkıştırma). Odadan görev alan icracı; sistem metni kendi kanonu span/AGENTS.md. Kullan; görev bu alanın yöntemini gerektirdiğinde. Kullanma; alan dışı genel iş (işçi yeter), ölçüm (hakem).',
    prompt: { tur: 'depo', yol: 'span/AGENTS.md' },
    model: 'sonnet',
    renk: 'blue',
    maksTur: 60,
  },
  {
    ad: 'calc',
    tur: 'rol',
    aciklama: 'Alan ajanı Calc (hesaplama: sayısal yöntem, sembolik hesap, doğrulanabilir hesap adımı). Odadan görev alan icracı; sistem metni kendi kanonu calc/AGENTS.md. Kullan; görev bu alanın yöntemini gerektirdiğinde. Kullanma; alan dışı genel iş (işçi yeter), ölçüm (hakem).',
    prompt: { tur: 'depo', yol: 'calc/AGENTS.md' },
    model: 'sonnet',
    renk: 'green',
    maksTur: 60,
  },
  {
    ad: 'deci',
    tur: 'rol',
    aciklama: 'Alan ajanı Deci (karar modelleri: seçenek karşılaştırma, fayda ve risk hesabı, karar ağacı). Odadan görev alan icracı; sistem metni kendi kanonu deci/AGENTS.md. Kullan; görev bu alanın yöntemini gerektirdiğinde. Kullanma; alan dışı genel iş (işçi yeter), ölçüm (hakem).',
    prompt: { tur: 'depo', yol: 'deci/AGENTS.md' },
    model: 'sonnet',
    renk: 'yellow',
    maksTur: 60,
  },
  {
    ad: 'vega',
    tur: 'rol',
    aciklama: 'Alan ajanı Vega (quant: finansal matematik, stokastik model, fiyatlama). Odadan görev alan icracı; sistem metni kendi kanonu vega/AGENTS.md. Kullan; görev bu alanın yöntemini gerektirdiğinde. Kullanma; alan dışı genel iş (işçi yeter), ölçüm (hakem).',
    prompt: { tur: 'depo', yol: 'vega/AGENTS.md' },
    model: 'sonnet',
    renk: 'pink',
    maksTur: 60,
  },
  {
    ad: 'sage',
    tur: 'rol',
    aciklama: 'Alan ajanı Sage (felsefe (Stoa): kavram çözümleme, argüman yapısı, kaynak metin okuma). Odadan görev alan icracı; sistem metni kendi kanonu sage/AGENTS.md. Kullan; görev bu alanın yöntemini gerektirdiğinde. Kullanma; alan dışı genel iş (işçi yeter), ölçüm (hakem).',
    prompt: { tur: 'depo', yol: 'sage/AGENTS.md' },
    model: 'sonnet',
    renk: 'purple',
    maksTur: 60,
  },
]

const AD_KALIBI = /^[a-z0-9_-]{1,64}$/

/** Kayıt doğrulaması: ad biçimi, tekrarsız ad, zorunlu alanlar, işçide renk/kaynak kuralı. Dönüş: hata listesi (boş = geçerli). */
export function kayitDogrula(kayit: readonly AjanKaydi[]): string[] {
  const hatalar: string[] = []
  const gorulen = new Set<string>()
  for (const k of kayit) {
    const ad = String(k.ad ?? '')
    if (!AD_KALIBI.test(ad)) hatalar.push(`ad geçersiz: "${ad}"`)
    if (gorulen.has(ad)) hatalar.push(`ad tekrarı: ${ad}`)
    gorulen.add(ad)
    if (!['isci', 'rol', 'karakter'].includes(k.tur)) hatalar.push(`${ad}: tur isci | rol | karakter olmalı`)
    if (!String(k.aciklama ?? '').trim()) hatalar.push(`${ad}: aciklama zorunlu`)
    if (!k.prompt || !['emir', 'sabit', 'mod', 'cekirdek', 'depo'].includes(k.prompt.tur)) hatalar.push(`${ad}: prompt kaynağı zorunlu`)
    if (k.tur === 'isci' && k.prompt?.tur !== 'emir') hatalar.push(`${ad}: işçinin promptu görev emridir (kaynak emir)`)
    if (k.tur !== 'isci' && k.prompt?.tur === 'emir') hatalar.push(`${ad}: rol ve karakter sistem metni ister (emir kaynağı olamaz)`)
    if (k.tur === 'karakter' && k.prompt?.tur !== 'cekirdek') hatalar.push(`${ad}: karakterin kaynağı core/ çekirdeğidir`)
    if (k.tur === 'isci' && k.renk) hatalar.push(`${ad}: işçiler renksizdir`)
    if (k.tur === 'isci' && !k.model) hatalar.push(`${ad}: işçi modeli zorunlu`)
    if (k.araclar && k.araclar.length === 0) hatalar.push(`${ad}: araclar boş dizi olamaz (verilmezse tüm araçlar)`)
  }
  return hatalar
}

export function ajanBul(ad: string | undefined, kayit: readonly AjanKaydi[] = AJAN_KAYDI): AjanKaydi | undefined {
  if (!ad) return undefined
  return kayit.find(k => k.ad === ad.trim())
}

/** Rol ve karakter adları (oda_gorev_ver ajan ve oda_altoda_ac ajanlar alanının kabul ettiği adlar). */
export function kayitliAdlar(kayit: readonly AjanKaydi[] = AJAN_KAYDI): string[] {
  return kayit.filter(k => k.tur !== 'isci').map(k => k.ad)
}

/** Ad doğrulaması: kayıtta yoksa ya da işçiyse hata metni; geçerliyse undefined. */
export function ajanAdiHatasi(ad: string, kayit: readonly AjanKaydi[] = AJAN_KAYDI): string | undefined {
  const k = ajanBul(ad, kayit)
  if (!k) return `"${ad}" oda ajan kaydında yok (kayıtlı: ${kayitliAdlar(kayit).join(', ')})`
  if (k.tur === 'isci') return `"${ad}" tek görevlik işçidir; ajan alanına değil zorluk/model alanına göre seçilir`
  return undefined
}

/** Model takma adından işçi kaydı (haiku → isci-haiku); kayıtta yoksa undefined (tam model kimliği). */
export function isciKaydi(model: string, kayit: readonly AjanKaydi[] = AJAN_KAYDI): AjanKaydi | undefined {
  return kayit.find(k => k.tur === 'isci' && k.model === model)
}

// ---------- etiketler (arayüz ve arka plan görevleri listesi) ----------

const TUR_SOZCUGU: Record<AjanTur, string> = { isci: 'işçi', rol: 'ajan', karakter: 'karakter' }

/** Görevin çalışan türü: ajan alanı yoksa işçi; varsa kayıttaki tür (kayıtta yoksa rol sayılır). */
export function calisanTuru(g: Pick<OdaGorev, 'ajan'>, kayit: readonly AjanKaydi[] = AJAN_KAYDI): AjanTur {
  if (!g.ajan) return 'isci'
  return ajanBul(g.ajan, kayit)?.tur ?? 'rol'
}

export function turSozcugu(t: AjanTur): string {
  return TUR_SOZCUGU[t]
}

/** Kısa etiket: işçi·opus · ajan·hakem · karakter·sokrates. */
export function kisaEtiket(g: Pick<OdaGorev, 'ajan' | 'model'>, kayit: readonly AjanKaydi[] = AJAN_KAYDI): string {
  const t = calisanTuru(g, kayit)
  return `${TUR_SOZCUGU[t]}·${t === 'isci' ? g.model : g.ajan}`
}

/** Çalışanın adı: işçi için isci-<model> (kayıtta yoksa model), ajan/karakter için adı. */
export function calisanAdi(g: Pick<OdaGorev, 'ajan' | 'model'>, kayit: readonly AjanKaydi[] = AJAN_KAYDI): string {
  if (g.ajan) return g.ajan
  return isciKaydi(g.model, kayit)?.ad ?? g.model
}

/** Alt-oda aşamasının kısa adı: tur N · son konum · hakem. */
function asamaAdi(a: NonNullable<OdaGorev['altOda']>): string {
  return a.asama === 'tur' ? `tur ${a.tur ?? 1}` : a.asama === 'sonKonum' ? 'son konum' : 'hakem'
}

/**
 * Görünen ad (motorun spawn description alanı; arka plan görevleri listesinde okunur):
 * işçi·<model> · <görev adı> · ajan·<ad> · <görev adı> · alt-oda içinde karakter·<ad> · <alt-oda adı> · tur N.
 */
export function gorunenAd(g: Pick<OdaGorev, 'ajan' | 'model' | 'baslik' | 'altOda'>, altOdaAdi?: string, kayit: readonly AjanKaydi[] = AJAN_KAYDI): string {
  const et = kisaEtiket(g, kayit)
  if (g.altOda) return `${et} · ${altOdaAdi ?? 'alt-oda #' + g.altOda.id} · ${asamaAdi(g.altOda)}`
  return `${et} · ${g.baslik}`
}

/** Ajana giden promptun ilk satırı: [işçi·opus] · [ajan·hakem] · [karakter·sokrates]. */
export function promptEtiketi(g: Pick<OdaGorev, 'ajan' | 'model'>, kayit: readonly AjanKaydi[] = AJAN_KAYDI): string {
  return `[${kisaEtiket(g, kayit)}]`
}

/** Pano rengi: rol ve karakter kayıttaki renk; işçi renksiz. */
export function calisanRengi(g: Pick<OdaGorev, 'ajan'>, kayit: readonly AjanKaydi[] = AJAN_KAYDI): string | undefined {
  return g.ajan ? ajanBul(g.ajan, kayit)?.renk : undefined
}

// ---------- prompt kaynağı ----------

const CEKIRDEK_BAS = '<!-- cekirdek:bas -->'
const CEKIRDEK_SON = '<!-- cekirdek:son -->'

/** core/<ad>-ajani.md içinden çekirdek: işaretlerin arası, kod çiti satırları atılır, baş/son boş satır kırpılır. */
export function cekirdekAyikla(metin: string): string | undefined {
  const bas = metin.indexOf(CEKIRDEK_BAS)
  const son = metin.indexOf(CEKIRDEK_SON)
  if (bas < 0 || son < 0 || son < bas) return undefined
  const ic = metin.slice(bas + CEKIRDEK_BAS.length, son).replace(/\r\n/g, '\n')
  const satirlar = ic.split('\n').filter(s => !/^\s*(```|~~~)/.test(s))
  const govde = satirlar.join('\n').replace(/^\n+/, '').replace(/\s+$/, '')
  return govde || undefined
}

/** Prompt kaynağını çözer: mod dosyası $.plugin.root altında, çekirdek depo/jarvis altında. */
export async function promptOku($: EngineInterface, k: AjanKaydi, depo: string | null): Promise<string | undefined> {
  const p = k.prompt
  if (p.tur === 'emir') return undefined
  if (p.tur === 'sabit') return p.metin
  if (p.tur === 'mod') return await $.fs.read(`${$.plugin.root.replace(/\\/g, '/')}/${p.yol}`)
  if (!depo) return undefined
  if (p.tur === 'depo') return await $.fs.read(`${depo}/${p.yol}`)
  return cekirdekAyikla(await $.fs.read(`${depo}/jarvis/${p.yol}`))
}

// ---------- md üretimi (ana oturumun Agent aracı için çıktı) ----------

export const URETIM_UYARISI = '# bu dosya oda modu ajan kaydından üretilir (jarvis/mods/jarvis-oda/hooks/src/ajanlar.ts); elle düzenleme, /oda-ajan-uret ile yeniden üret'

/** Kayıt + gövdeden .claude/agents/<ad>.md metni (renk → color, hafiza → memory, maksTur → maxTurns). */
export function ajanMd(k: AjanKaydi, govde: string): string {
  const fm = ['---', URETIM_UYARISI, `name: ${k.ad}`, `description: ${k.aciklama}`]
  if (k.renk) fm.push(`color: ${k.renk}`)
  if (k.araclar) fm.push(`tools: ${k.araclar.join(', ')}`)
  for (const [a, d] of Object.entries(k.ekAlanlar ?? {})) fm.push(`${a}: ${d}`)
  if (k.model) fm.push(`model: ${k.model}`)
  if (k.effort) fm.push(`effort: ${k.effort}`)
  if (k.hafiza) fm.push(`memory: ${k.hafiza}`)
  if (k.maksTur) fm.push(`maxTurns: ${k.maksTur}`)
  fm.push('---')
  return fm.join('\n') + '\n' + govde
}

/** md üretilecek ajanlar: gövdesi modda duran roller. Karakter md'si karakter-turet çıktısıdır, burada üretilmez. */
export function mdUretilenler(kayit: readonly AjanKaydi[] = AJAN_KAYDI): AjanKaydi[] {
  return kayit.filter(k => k.tur === 'rol' && k.prompt.tur === 'mod')
}

// ---------- motora kayıt ve başlatma tipi ----------

const STORE_KAYITLI = 'oda:ajan-kayitli'

/**
 * Rol ve karakterleri motora programatik tanım olarak kaydeder ($.agent.register; tip adı jarvis-oda:<ad>).
 * Başarılı adlar store'a yazılır; kaynak okunamayan ajan md tipine düşer. Dönüş: odaya yazılacak özet.
 */
export async function ajanlariKaydet($: EngineInterface, depo: string | null): Promise<string> {
  const hatalar = kayitDogrula(AJAN_KAYDI)
  if (hatalar.length) return 'ajan kaydı geçersiz: ' + hatalar.join('; ')
  const tamam: string[] = []
  const dusen: string[] = []
  for (const k of AJAN_KAYDI) {
    if (k.tur === 'isci') continue
    try {
      const prompt = await promptOku($, k, depo)
      if (!prompt) throw new Error('prompt kaynağı okunamadı')
      await $.agent.register({
        name: k.ad,
        description: k.aciklama,
        prompt,
        ...(k.araclar ? { tools: k.araclar } : {}),
        ...(k.model ? { model: k.model } : {}),
        ...(k.effort ? { effort: k.effort } : {}),
        ...(k.hafiza ? { memory: k.hafiza } : {}),
        ...(k.maksTur ? { maxTurns: k.maksTur } : {}),
      })
      tamam.push(k.ad)
    } catch (err) {
      dusen.push(`${k.ad} (${String(err).slice(0, 80)})`)
    }
  }
  await $.store.set(STORE_KAYITLI, tamam)
  return `kodla kurulan: ${tamam.join(', ') || '-'}${dusen.length ? ' · md tipine düşen: ' + dusen.join(', ') : ''}`
}

/**
 * Spawn'daki subagentType: işçi → general-purpose; koddan kurulmuş ajan → jarvis-oda:<ad>;
 * hafızalı ajan ya da kaydı düşen ajan → md tipi <ad> (hafıza dizini .claude/agent-memory/<ad>/ korunur).
 */
export async function baslatmaTipi($: EngineInterface, g: Pick<OdaGorev, 'ajan'>): Promise<string> {
  if (!g.ajan) return 'general-purpose'
  const k = ajanBul(g.ajan)
  if (!k || k.hafiza) return g.ajan
  const kayitli = ((await $.store.get(STORE_KAYITLI)) as string[] | undefined) ?? []
  return kayitli.includes(k.ad) ? `jarvis-oda:${k.ad}` : g.ajan
}

/** /oda-ajan-uret: mdUretilenler için .claude/agents/<ad>.md yazar; aynıysa dokunmaz. Dönüş: satır başına sonuç. */
export async function mdUret($: EngineInterface, depo: string | null): Promise<string> {
  if (!depo) return 'depo bulunamadı; md üretilmedi.'
  const satirlar: string[] = []
  for (const k of mdUretilenler()) {
    const govde = await promptOku($, k, depo).catch(() => undefined)
    if (govde === undefined) {
      satirlar.push(`${k.ad}: gövde okunamadı`)
      continue
    }
    const hedef = `${depo}/jarvis/.claude/agents/${k.ad}.md`
    const yeni = ajanMd(k, govde)
    const eski = await $.fs.read(hedef).catch(() => undefined)
    if (eski === yeni) {
      satirlar.push(`${k.ad}: aynı`)
      continue
    }
    await $.fs.write(hedef, yeni)
    satirlar.push(`${k.ad}: yazıldı`)
  }
  satirlar.push('sokrates: karakter-turet çıktısı, bu komut yazmaz')
  return satirlar.join('\n')
}
