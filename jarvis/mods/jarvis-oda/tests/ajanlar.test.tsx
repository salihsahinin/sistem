// ajanlar.test.tsx: v0.9 kod tabanlı ajan kaydı ve sade pano testleri (claude plugin test jarvis/mods/jarvis-oda).
// Sınanan: (1) kayıt doğrulaması (zorunlu alanlar, bilinmeyen ad reddi), (2) etiket üretimi (işçi, ajan, karakter) ve spawn'a
// giden description + prompt ilk satırı, (3) karakter çekirdeğinin dosyadan okunması (yapay core dosyası) ve programatik kayıt,
// (4) pano satır modeli (tür, girinti, tek cümle sonuç) ve tablonun çizimi.
import { test, expect, mock } from 'claude-code/testing'

import { AJAN_KAYDI, kayitDogrula, ajanAdiHatasi, gorunenAd, promptEtiketi, cekirdekAyikla, ajanMd, type AjanKaydi } from '../hooks/src/ajanlar'
import { panoSatirlari, tekCumle } from '../hooks/src/metin'

const PANE = { plugin: 'jarvis-oda', surface: 'desktop', component: 'Pane', requestId: 'jarvis-oda' } as const
const PROPS = { title: 'Oda', isFocused: true, bodyColumns: 140, placement: 'dock', scroll: { offset: 0, bodyRows: 40 }, view: {} } as const
const TS = '2026-11-11T10:00:00Z'

test('kayıt: gerçek kayıt geçerli; eksik açıklama, eksik kaynak, renkli işçi, ad tekrarı ve emir kaynaklı rol reddedilir', () => {
  expect(kayitDogrula(AJAN_KAYDI)).toEqual([])
  expect(AJAN_KAYDI.map(k => k.ad)).toEqual(['isci-haiku', 'isci-sonnet', 'isci-opus', 'hakem', 'hakem-kidemli', 'atlas', 'sokrates', 'tart', 'span', 'calc', 'deci', 'vega', 'sage'])
  const bozuk = [
    { ad: 'a', tur: 'rol', aciklama: '', prompt: { tur: 'mod', yol: 'x.md' } },
    { ad: 'b', tur: 'rol', aciklama: 'b' },
    { ad: 'isci-x', tur: 'isci', aciklama: 'x', prompt: { tur: 'emir' }, model: 'haiku', renk: 'red' },
    { ad: 'a', tur: 'karakter', aciklama: 'k', prompt: { tur: 'emir' } },
  ] as unknown as AjanKaydi[]
  const h = kayitDogrula(bozuk).join(' | ')
  expect(h).toMatch(/a: aciklama zorunlu/)
  expect(h).toMatch(/b: prompt kaynağı zorunlu/)
  expect(h).toMatch(/isci-x: işçiler renksizdir/)
  expect(h).toMatch(/ad tekrarı: a/)
  expect(h).toMatch(/emir kaynağı olamaz/)
  expect(h).toMatch(/karakterin kaynağı core/)
})

test('kayıt: bilinmeyen ad ve işçi adı ajan alanında reddedilir; oda_gorev_ver kayda göre doğrular', async ($, on) => {
  expect(ajanAdiHatasi('yok-ajan')).toMatch(/oda ajan kaydında yok \(kayıtlı: hakem, hakem-kidemli, atlas, sokrates, tart, span, calc, deci, vega, sage\)/)
  expect(ajanAdiHatasi('isci-opus')).toMatch(/tek görevlik işçidir/)
  expect(ajanAdiHatasi('hakem')).toBeUndefined()
  mock.store(on)
  mock.session(on)
  await $.tool.call({ tool: 'mcp__jarvis-oda__oda_ac', baslik: 'kayit' })
  const r1 = await $.tool.call({ tool: 'mcp__jarvis-oda__oda_gorev_ver', baslik: 'x', emir: 'y', zorluk: 'orta', sinif: 'rol', done: 'd', ajan: 'yok-ajan' })
  expect(String(r1.result)).toMatch(/Görev açılmadı: "yok-ajan" oda ajan kaydında yok/)
  const r2 = await $.tool.call({ tool: 'mcp__jarvis-oda__oda_gorev_ver', baslik: 'x', emir: 'y', zorluk: 'orta', sinif: 'rol', done: 'd', ajan: 'isci-opus' })
  expect(String(r2.result)).toMatch(/tek görevlik işçidir/)
})

test('etiket: işçi, ajan ve alt-oda karakteri; spawn description ve promptun ilk satırı türü taşır', async ($, on) => {
  expect(gorunenAd({ model: 'opus', baslik: 'rapor yaz' })).toBe('işçi·opus · rapor yaz')
  expect(gorunenAd({ ajan: 'hakem', model: 'sonnet', baslik: 'tart' })).toBe('ajan·hakem · tart')
  expect(gorunenAd({ ajan: 'sokrates', model: 'sonnet', baslik: 'x', altOda: { id: 1, asama: 'tur', tur: 2 } }, 'erdem')).toBe('karakter·sokrates · erdem · tur 2')
  expect(promptEtiketi({ model: 'opus' })).toBe('[işçi·opus]')
  expect(promptEtiketi({ ajan: 'hakem', model: 'sonnet' })).toBe('[ajan·hakem]')
  expect(promptEtiketi({ ajan: 'sokrates', model: 'sonnet' })).toBe('[karakter·sokrates]')
  mock.store(on)
  mock.session(on)
  const spawnlar: { prompt: string; description?: string; subagentType?: string }[] = []
  let no = 0
  on('agent.spawn', (_: unknown, e: any) => (spawnlar.push({ prompt: e.prompt, description: e.description, subagentType: e.subagentType ?? e.subagent_type }), { agentId: 'a-' + ++no, model: 'opus' }) as any)
  await $.tool.call({ tool: 'mcp__jarvis-oda__oda_ac', baslik: 'etiket' })
  await $.tool.call({ tool: 'mcp__jarvis-oda__oda_gorev_ver', baslik: 'rapor yaz', emir: 'e', zorluk: 'zor', sinif: 'izole', done: 'd' })
  await $.tool.call({ tool: 'mcp__jarvis-oda__oda_gorev_ver', baslik: 'tart', emir: 'e', zorluk: 'orta', sinif: 'rol', done: 'd', ajan: 'hakem' })
  expect(spawnlar.length).toBe(2)
  expect(spawnlar[0]!.prompt.split('\n')[0]).toBe('[işçi·opus]')
  expect(spawnlar[1]!.prompt.split('\n')[0]).toBe('[ajan·hakem]')
  // Test motoru description'ı Agent aracı girdisi olarak iletmeyebilir; iletiyorsa etiket aynıdır.
  if (spawnlar[0]!.description) expect(spawnlar[0]!.description).toBe('işçi·opus · rapor yaz')
  if (spawnlar[1]!.description) expect(spawnlar[1]!.description).toBe('ajan·hakem · tart')
  // Kayıt kurulmadan (session.start yok) ajan md tipine düşer; işçi general-purpose.
  expect(spawnlar[0]!.subagentType).toBe('general-purpose')
  expect(spawnlar[1]!.subagentType).toBe('hakem')
})

test('karakter: çekirdek işaretler arası okunur, kod çiti atılır; kayıt jarvis-oda:<ad> tipini kurar, hafızalı ajan md tipinde kalır', async ($, on) => {
  const yapay = ['# başlık', 'önce', '<!-- cekirdek:bas -->', '```', 'Sen Deneme\'sin.', '', 'İkinci paragraf.', '```', '<!-- cekirdek:son -->', 'sonra'].join('\n')
  expect(cekirdekAyikla(yapay)).toBe("Sen Deneme'sin.\n\nİkinci paragraf.")
  expect(cekirdekAyikla('işaret yok')).toBeUndefined()
  mock.store(on)
  mock.session(on)
  mock.clock(on, { now: Date.parse(TS) })
  const dosyalar = new Map<string, string>([
    ['C:/depo/ortak/durum-olay.jsonl', ''],
    ['C:/depo/jarvis/core/sokrates-ajani.md', yapay.replace('Deneme', 'Sokrates')],
  ])
  on('session.cwd', () => ({ value: 'C:/depo/jarvis' }) as any)
  const yol = (p: string) => p.split(String.fromCharCode(92)).join('/')
  on('fs.exists', (_: unknown, e: { path: string }) => ({ value: dosyalar.has(yol(e.path)) }) as any)
  on('fs.read', (_: unknown, e: { path: string }) => {
    const p = yol(e.path)
    if (dosyalar.has(p)) return { value: dosyalar.get(p) } as any
    if (/\/ajanlar\/[\w-]+\.md$/.test(p)) return { value: 'gövde ' + p.split('/').pop() } as any
    return { deny: 'ENOENT' } as any
  })
  on('fs.write', () => ({ value: undefined }) as any)
  on('ui.toast', () => ({ value: undefined }) as any)
  on('ui.status', () => ({ value: undefined }) as any)
  on('ui.open', () => ({ value: {} }) as any)
  on('agent.list', () => ({ value: [] }) as any)
  on('command.register', (_: unknown, e: any) => ({ value: { command: e.name } }) as any)
  on('tool.register', () => ({ value: {} }) as any)
  on('session.start', (_: unknown, e: { cwd: string }) => ({ cwd: e.cwd }) as any)
  on('process.run', () => ({ value: { exitCode: 1, stdout: '', stderr: 'test' } }) as any)
  const kayitlar: { name: string; prompt: string; memory?: string; tools?: readonly string[] }[] = []
  on('agent.register', (_: unknown, e: any) => (kayitlar.push(e), { value: { agent: 'jarvis-oda:' + e.name } }) as any)
  const spawnlar: string[] = []
  let no = 0
  on('agent.spawn', (_: unknown, e: any) => (spawnlar.push(e.subagentType ?? e.subagent_type), { agentId: 'a-' + ++no, model: 'sonnet' }) as any)
  await ($ as any).session.start({ cwd: 'C:/depo/jarvis', surface: 'desktop', isInteractive: true, source: 'startup' })
  expect(kayitlar.map(k => k.name)).toEqual(['hakem', 'hakem-kidemli', 'atlas', 'sokrates'])
  const sok = kayitlar.find(k => k.name === 'sokrates')!
  expect(sok.prompt).toBe(["Sen Sokrates'sin.", '', 'İkinci paragraf.'].join(String.fromCharCode(10)))
  expect(sok.tools).toEqual(['Read'])
  expect(kayitlar.find(k => k.name === 'hakem')!.prompt).toBe('gövde hakem.md')
  expect(kayitlar.find(k => k.name === 'hakem-kidemli')!.memory).toBe('project')
  await $.tool.call({ tool: 'mcp__jarvis-oda__oda_ac', baslik: 'kayit', maksParalel: 5 })
  for (const ajan of ['sokrates', 'hakem-kidemli']) await $.tool.call({ tool: 'mcp__jarvis-oda__oda_gorev_ver', baslik: ajan, emir: 'e', zorluk: 'orta', sinif: 'rol', done: 'd', ajan })
  await $.tool.call({ tool: 'mcp__jarvis-oda__oda_gorev_ver', baslik: 'isci', emir: 'e', zorluk: 'kolay', sinif: 'izole', done: 'd' })
  expect(spawnlar).toEqual(['jarvis-oda:sokrates', 'hakem-kidemli', 'general-purpose'])
})

test('md üretimi: renk → color, hafiza → memory, maksTur → maxTurns; üretim uyarısı frontmatterın ilk satırı', () => {
  const k = AJAN_KAYDI.find(x => x.ad === 'hakem-kidemli')!
  const md = ajanMd(k, '\n# gövde\n')
  const satirlar = md.split('\n')
  expect(satirlar[0]).toBe('---')
  expect(satirlar[1]).toMatch(/^# bu dosya oda modu ajan kaydından üretilir/)
  expect(md).toMatch(/\ncolor: orange\n/)
  expect(md).toMatch(/\nmemory: project\nmaxTurns: 60\n---\n\n# gövde\n$/)
})

const odaTohum = () => {
  const gorevler = [
    { id: 1, baslik: 'kayıt yaz', emir: 'e', zorluk: 'zor', model: 'opus', sinif: 'izole', done: 'd', durum: 'bitti', acilis: TS, sonuc: '## Rapor\n- Kayıt modülü yazıldı. Testler geçti.\nAyrıntı...' },
    { id: 2, baslik: 'tart', emir: 'e', zorluk: 'orta', model: 'sonnet', sinif: 'rol', ajan: 'hakem', modelAcik: false, done: 'd', durum: 'kosuyor', agentId: 'a-2', acilis: TS },
    { id: 3, baslik: 'alt-oda #1 tur 1/2 · sokrates', emir: 'e', zorluk: 'orta', model: 'sonnet', sinif: 'rol', ajan: 'sokrates', modelAcik: false, done: 'd', durum: 'bekliyor', acilis: TS, altOda: { id: 1, asama: 'tur', tur: 1 } },
    { id: 4, baslik: 'bekleyen', emir: 'e', zorluk: 'kolay', model: 'haiku', sinif: 'izole', done: 'd', durum: 'hata', acilis: TS, sonuc: 'x'.repeat(300) },
  ]
  const alt = { id: 1, baslik: 'erdem', soru: 's', kapsam: 'k', done: 'd', ajanlar: ['sokrates', 'atlas'], hakem: 'hakem', turSayisi: 2, turlar: [], sonKonumlar: [], durum: 'tur', aktifTur: 1, gorevIds: [3], acilis: TS }
  return { id: 'oda-p', baslik: 'pano', acilis: TS, maksParalel: 3, turlar: [{ ts: TS, kim: 'jarvis', tur: 'plan', metin: 'GİZLİ PLAN' }], gorevler, oneriler: [{ id: 1, kim: 'işçi #2', gorevId: 2, metin: 'öneri metni', gerekce: 'g', durum: 'bekliyor' }], altOdalar: [alt] }
}

test('pano satır modeli: tür, ad, girinti ve tek cümle sonuç', () => {
  const satirlar = panoSatirlari(odaTohum() as any)
  expect(satirlar.map(r => [r.girinti, r.tur, r.ad, r.durum])).toEqual([
    [0, 'işçi', 'isci-opus', 'bitti'],
    [0, 'ajan', 'hakem', 'koşuyor'],
    [0, 'alt-oda', 'alt-oda #1', 'tur 1/2'],
    [1, 'karakter', 'sokrates', 'kuyrukta'],
    [0, 'işçi', 'isci-haiku', 'hata'],
  ])
  expect(satirlar[0]!.sonuc).toBe('Rapor')
  expect(tekCumle('- Kayıt modülü yazıldı. Testler geçti.')).toBe('Kayıt modülü yazıldı.')
  expect(satirlar[4]!.sonuc.length).toBe(120)
  expect(satirlar[1]!.renk).toBe('red')
  expect(satirlar[3]!.renk).toBe('purple')
  expect(satirlar[0]!.renk).toBeUndefined()
  expect(satirlar[3]!.model).toBe('sonnet')
})

test('pano: tek satır özet + tablo + öneri; plan ve sohbet yalnız ayrıntıda; oda_oku aynı tablo', async ($, on) => {
  mock.store(on, { 'oda:aktif': 'oda-p', 'oda:oda-p': odaTohum() })
  mock.session(on)
  const ui = await $.ui.mount({ ...PANE, props: PROPS })
  expect(await ui.find({ type: 'Text', text: /pano · koşan 1\/3 · kuyruk 1 · bekleyen öneri 1/ })).toBeDefined()
  expect(await ui.find({ type: 'Button', key: 'izle-1' })).toBeDefined()
  expect(await ui.find({ type: 'Text', text: /↳ karakter/ })).toBeDefined()
  expect(await ui.find({ type: 'Text', text: /öneri metni/ })).toBeDefined()
  expect(await ui.find({ type: 'Text', text: /GİZLİ PLAN/ })).toBeUndefined()
  await ui.press({ key: 'ayrinti' })
  await ui.press({ key: 'bolum-olaylar' })
  expect(await ui.find({ type: 'Text', text: /GİZLİ PLAN/ })).toBeDefined()
  await ui.unmount()
  const oku = String((await $.tool.call({ tool: 'mcp__jarvis-oda__oda_oku' })).result)
  expect(oku).toMatch(/^# Oda: pano · koşan 1\/3 · kuyruk 1 · bekleyen öneri 1/)
  expect(oku).toContain('| tür | ad | model | durum | görev | sonuç |')
  expect(oku).toContain('| işçi | isci-opus | opus | bitti | #1 kayıt yaz | Rapor |')
  expect(oku).toContain('| ↳ karakter | sokrates | sonnet | kuyrukta | #3 tur 1 |  |')
  expect(oku).not.toContain('GİZLİ PLAN')
})
