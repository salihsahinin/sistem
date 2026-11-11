// pano.tsx: oda panosunun çizimi (v0.9 sade): üstte tek satır özet, altında satır başına bir çalışan tablosu
// (tür · ad · model · durum · görev · tek cümle sonuç; alt-odalar girintili), sonra bekleyen öneriler.
// Sohbet, canlı akış, olaylar, görev ayrıntısı ve oturumlar "ayrıntı" düğmesinin arkasındadır.
// Durumu okur, yazmaz: her düğme araclar.ts eylemini çağırır.
import type { EngineInterface, RenderElement } from 'claude-code'

import type { Oda, OdaGorev, OdaHareket, OdaListe, OdaBolum, OdaPano, OdaTur, AjanDurum } from '../../types'
import { odaGoruntu, ajanlariOku, hareketleriOku, panoOku, PENCERE_BOY, sinifi, satirAnahtari } from './durum'
import { gorevEtiketi, panoSatirlari, ozetSatiri, type PanoSatiri } from './metin'
import { kisa, saat, pencere } from './ortak'
import { calisanRengi } from './ajanlar'
import {
  sohbetGonder,
  sinirAyarla,
  oneriKarar,
  bolumAcKapa,
  pencereKaydir,
  genisAcKapa,
  isciyiIzle,
  anaSohbeteDon,
  grafdaGoster,
  ayrintiAcKapa,
} from './araclar'

// Motorun eleman tablosu; masaüstü tablosu en geniş olanıdır, diğer yüzeyler alt kümesi.
type Tablo = ReturnType<EngineInterface['ui']['resolve']>
type El = { Box: (p: any) => RenderElement; Text: (p: any) => RenderElement; Button: (p: any) => RenderElement; Markdown?: (p: any) => RenderElement }

type Baglam = {
  T: El
  oda: Oda
  pano: OdaPano
  izlenen?: string
  gorev: (id?: number) => OdaGorev | undefined
}

const DURUM_IMI: Record<string, string> = { kosuyor: '●', bitti: '✓', hata: '✗', bekliyor: '○' }
const DURUM_RENGI: Record<string, string | undefined> = { kosuyor: 'yellow', bitti: 'green', hata: 'red' }
const OTURUM_RENGI = '#5b7fa6' // dış oturumlar: gri-mavi sabit (C1)
const BOLUM_ADI: Record<OdaBolum, string> = { gorevler: 'Görev ayrıntısı', oturumlar: 'Oturumlar (kalıcı)', oneriler: 'Karar bekleyen öneriler', sohbet: 'Ortak sohbet (Salih · Jarvis · işçiler)', akis: 'Canlı akış (tüm işçiler)', olaylar: 'Son olaylar' }

/** Bölüm başlığı: ▾/▸ düğmesi (A3). */
function Baslik($: EngineInterface, b: Baglam, bolum: OdaBolum, sayi: string, renk?: string): RenderElement {
  const { Button, Text } = b.T
  const acik = b.pano.acik.includes(bolum)
  return (
    <Button key={'bolum-' + bolum} plain onPress={() => void bolumAcKapa($, bolum)}>
      <Text bold color={renk} dimColor={!renk}>
        {acik ? '▾ ' : '▸ '}
        {BOLUM_ADI[bolum]} <Text dimColor>({sayi})</Text>
      </Text>
    </Button>
  )
}

/** Pencere gezinti satırı (A2): ◀ önceki · sonraki ▶ · en son, ve konum. */
function Gezinti($: EngineInterface, b: Baglam, liste: OdaListe, n: number): RenderElement | null {
  const { Box, Text, Button } = b.T
  const boy = PENCERE_BOY[liste]
  if (n <= boy) return null
  const p = pencere(n, boy, b.pano.ofset[liste])
  return (
    <Box key={'gez-' + liste} flexDirection="row" gap={1} flexWrap="wrap">
      <Button key={'gez-' + liste + '-geri'} plain dimColor={p.bas === 0} onPress={() => void pencereKaydir($, liste, n, -1)}>
        ◀ önceki {boy}
      </Button>
      <Text dimColor>
        {p.bas + 1}–{p.son} / {n}
      </Text>
      <Button key={'gez-' + liste + '-ileri'} plain dimColor={p.enSonda} onPress={() => void pencereKaydir($, liste, n, 1)}>
        sonraki {boy} ▶
      </Button>
      {!p.enSonda && (
        <Button key={'gez-' + liste + '-son'} plain onPress={() => void pencereKaydir($, liste, n, 0)}>
          en son ⇥
        </Button>
      )}
    </Box>
  )
}

/** Çalışan düğmesi (A1): renk ajan kaydından (işçi renksiz); basınca ana transkript o çalışana geçer. */
function IsciDugmesi($: EngineInterface, b: Baglam, g: OdaGorev | undefined, yazi: string, anahtar: string): RenderElement {
  const { Button, Text } = b.T
  if (!g) return <Text key={anahtar} bold>{yazi}</Text>
  const izleniyor = b.izlenen && b.izlenen === g.agentId
  return (
    <Button key={anahtar} plain onPress={() => void isciyiIzle($, g.agentId)}>
      <Text bold color={calisanRengi(g)} underline={Boolean(izleniyor)}>
        {izleniyor ? '▶ ' : ''}
        {yazi}
      </Text>
    </Button>
  )
}

const SUTUN = { tur: 9, ad: 16, model: 8, durum: 11, gorev: 34 } as const
const SATIR_DURUM_RENGI: Record<string, string | undefined> = { koşuyor: 'yellow', bitti: 'green', hata: 'red' }

/** Tablo başlığı: tür · ad · model · durum · görev · sonuç. */
function TabloBasligi(b: Baglam): RenderElement {
  const { Box, Text } = b.T
  return (
    <Box key="tablo-baslik" flexDirection="row">
      <Box width={SUTUN.tur}><Text bold dimColor>tür</Text></Box>
      <Box width={SUTUN.ad}><Text bold dimColor>ad</Text></Box>
      <Box width={SUTUN.model}><Text bold dimColor>model</Text></Box>
      <Box width={SUTUN.durum}><Text bold dimColor>durum</Text></Box>
      <Box width={SUTUN.gorev}><Text bold dimColor>görev</Text></Box>
      <Box flexGrow={1}><Text bold dimColor>sonuç</Text></Box>
    </Box>
  )
}

/** Tablo satırı: satır başına bir çalışan; ad düğmesi çalışanın transkriptini açar (A1). */
function TabloSatiri($: EngineInterface, b: Baglam, r: PanoSatiri): RenderElement {
  const { Box, Text } = b.T
  const g = b.gorev(r.gorevId)
  const on = r.girinti ? '  ↳ ' : ''
  return (
    <Box key={'satir-' + r.anahtar} flexDirection="row">
      <Box width={SUTUN.tur}><Text bold={r.tur === 'alt-oda'} color={r.renk}>{on}{r.tur}</Text></Box>
      <Box width={SUTUN.ad}>{g ? IsciDugmesi($, b, g, r.ad, 'izle-' + g.id) : <Text bold>{r.ad}</Text>}</Box>
      <Box width={SUTUN.model}><Text dimColor>{r.model}</Text></Box>
      <Box width={SUTUN.durum}><Text color={SATIR_DURUM_RENGI[r.durum]}>{r.durum}</Text></Box>
      <Box width={SUTUN.gorev}><Text>{kisa(r.gorev, SUTUN.gorev - 2)}</Text></Box>
      <Box flexGrow={1} flexShrink={1}><Text dimColor>{r.sonuc}</Text></Box>
    </Box>
  )
}

function GorevSatiri($: EngineInterface, b: Baglam, g: OdaGorev, a: AjanDurum | undefined, hareketler: OdaHareket[]): RenderElement {
  const { Box, Text, Button } = b.T
  const model = g.ajan && !g.modelAcik ? 'ajan tanımı' : g.model
  const durumYazi = g.durum === 'bekliyor' ? 'kuyrukta' : a ? a.status : g.durum
  const asim = g.butce && (g.cagri ?? 0) >= g.butce
  return (
    <Box key={'gorev-' + g.id} flexDirection="column">
      <Box flexDirection="row" gap={1} flexWrap="wrap" alignItems="center">
        <Text color={DURUM_RENGI[g.durum]}>{DURUM_IMI[g.durum] ?? '○'}</Text>
        {IsciDugmesi($, b, g, gorevEtiketi(g, 48), 'detay-' + g.id)}
        <Text dimColor>[{sinifi(g)}]</Text>
        <Text dimColor>
          {g.zorluk}→{model} · {durumYazi}
        </Text>
        {g.butce ? <Text color={asim ? 'red' : undefined} dimColor={!asim}>çağrı {g.cagri ?? 0}/{g.butce}</Text> : null}
        {g.isId ? (
          <Button key={'is-' + g.id} plain onPress={() => void grafdaGoster($, g.isId!)}>
            <Text color="cyan">iş #{g.isId} ↗</Text>
          </Button>
        ) : null}
      </Box>
      {g.done && (
        <Text dimColor>
          {'   done: '}
          {kisa(g.done, 140)}
        </Text>
      )}
      {g.dosyalar?.length ? (
        <Text dimColor>
          {'   dosyalar: '}
          {g.dosyalar.map(d => d.split('/').pop()).join(', ')}
        </Text>
      ) : null}
      {g.sonuc && RaporGovdesi($, b, { ts: g.kapanis ?? g.acilis, kim: 'sonuc#' + g.id, metin: g.sonuc }, 110, '   ')}
      {g.durum === 'kosuyor' &&
        hareketler
          .filter(x => x.gorevId === g.id)
          .slice(-2)
          .map((hr, i) => (
            <Text key={'gh-' + g.id + '-' + i} dimColor>
              {'   '}
              <Text color={hr.tur === 'arac' ? 'blue' : undefined}>{hr.tur === 'arac' ? '⚙' : '…'}</Text> {kisa(hr.ozet, 100)}
            </Text>
          ))}
    </Box>
  )
}

/** Uzun metin: kısa hâli + ▸ tam düğmesi; açıkken Markdown ile tam metin (A7). */
function RaporGovdesi($: EngineInterface, b: Baglam, t: { ts: string; kim: string; metin: string }, n: number, girinti = ''): RenderElement {
  const { Box, Text, Button } = b.T
  const anahtar = satirAnahtari(t)
  const acik = b.pano.genis.includes(anahtar)
  const uzun = t.metin.replace(/\s+/g, ' ').trim().length > n
  if (!uzun) return <Text key={'rg-' + anahtar} dimColor>{girinti}{t.metin}</Text>
  return (
    <Box key={'rg-' + anahtar} flexDirection="column">
      <Box flexDirection="row" gap={1}>
        {girinti ? <Text>{girinti}</Text> : null}
        <Button key={'genis-' + anahtar} plain onPress={() => void genisAcKapa($, anahtar)}>
          <Text color="cyan">{acik ? '▾ kapat' : '▸ tam'}</Text>
        </Button>
        {!acik && <Text dimColor>{kisa(t.metin, n)}</Text>}
      </Box>
      {acik && (b.T.Markdown ? <b.T.Markdown key={'md-' + anahtar} text={t.metin} /> : <Text>{t.metin}</Text>)}
    </Box>
  )
}

/** Sohbet satırı (A1 + A7): saat · kim düğmesi · [#N · başlık · sınıf] · metin. */
function SohbetSatiri($: EngineInterface, b: Baglam, t: OdaTur, i: number): RenderElement {
  const { Box, Text } = b.T
  const g = b.gorev(t.gorevId)
  const kimNo = /^işçi #(\d+)$/.exec(t.kim)?.[1]
  const kimGorev = kimNo ? b.gorev(Number(kimNo)) : undefined
  const kimEl =
    t.kim === 'salih' ? (
      <Text key={'kim-' + i} bold color="cyan">salih</Text>
    ) : t.kim === 'jarvis' ? (
      <Text key={'kim-' + i} bold color="magenta">jarvis</Text>
    ) : t.kim.startsWith('oturum ') ? (
      <Text key={'kim-' + i} bold color={OTURUM_RENGI}>◆ {t.kim}</Text>
    ) : (
      IsciDugmesi($, b, kimGorev, t.kim, 'kim-' + i)
    )
  const etiketGorev = kimGorev ?? g
  return (
    <Box key={'sohbet-' + i} flexDirection="column">
      <Box flexDirection="row" gap={1} flexWrap="wrap">
        <Text dimColor>{saat(t.ts, false)}</Text>
        {kimEl}
        {etiketGorev ? <Text color={calisanRengi(etiketGorev)} dimColor>[{gorevEtiketi(etiketGorev)}]</Text> : null}
        {t.tur === 'rapor' ? <Text dimColor>[rapor]</Text> : null}
      </Box>
      {RaporGovdesi($, b, t, t.tur === 'rapor' ? 120 : 240, '  ')}
    </Box>
  )
}

function AkisSatiri($: EngineInterface, b: Baglam, hr: OdaHareket, i: number): RenderElement {
  const { Box, Text } = b.T
  const g = b.gorev(hr.gorevId)
  return (
    <Box key={'akis-' + i} flexDirection="row" gap={1} flexWrap="wrap">
      <Text dimColor>{saat(hr.ts)}</Text>
      {IsciDugmesi($, b, g, `#${hr.gorevId}`, 'akis-isci-' + i)}
      {g ? <Text color={calisanRengi(g)} dimColor>[{gorevEtiketi(g)}]</Text> : null}
      <Text color={hr.tur === 'arac' ? 'blue' : undefined}>{hr.tur === 'arac' ? '⚙' : '…'}</Text>
      <Text>{kisa(hr.ozet, 140)}</Text>
    </Box>
  )
}

export async function panoCiz($: EngineInterface, e: { surface: string; props?: unknown }): Promise<RenderElement> {
  const T = $.ui.resolve(e as Parameters<EngineInterface['ui']['resolve']>[0]) as unknown as El & Tablo
  const { Box, Text, Button } = T
  const oda = await odaGoruntu($)
  if (!oda) {
    return (
      <Box flexDirection="column" padding={1}>
        <Text bold>Oda yok.</Text>
        <Text dimColor>Jarvis'e "oda aç: &lt;başlık&gt;" de; oda_ac aracı açar.</Text>
      </Box>
    )
  }
  const ajanlar = await ajanlariOku($)
  const hareketler = await hareketleriOku($)
  const pano = await panoOku($)
  const izlenen = (e.props as { view?: { agentId?: string } } | undefined)?.view?.agentId
  const harita = new Map(oda.gorevler.map(g => [g.id, g]))
  const b: Baglam = { T, oda, pano, izlenen, gorev: id => (id === undefined ? undefined : harita.get(id)) }
  const acik = (x: OdaBolum) => pano.acik.includes(x)
  const izlenenGorev = izlenen ? oda.gorevler.find(g => g.agentId === izlenen) : undefined

  const bekleyen = oda.oneriler.filter(o => o.durum === 'bekliyor')
  const satirlar = panoSatirlari(oda)
  const sohbet = oda.turlar.filter(t => t.tur === 'sohbet' || t.tur === 'rapor')
  const olaylar = oda.turlar.filter(t => t.tur !== 'sohbet' && t.tur !== 'rapor')
  const pSohbet = pencere(sohbet.length, PENCERE_BOY.sohbet, pano.ofset.sohbet)
  const pAkis = pencere(hareketler.length, PENCERE_BOY.akis, pano.ofset.akis)
  const pOlay = pencere(olaylar.length, PENCERE_BOY.olaylar, pano.ofset.olaylar)

  const sohbetGirisi =
    e.surface === 'mobile' ? (
      <Text key="sohbet-mobil" dimColor>(mobilde giriş alanı yok; sohbet için Jarvis'e yaz)</Text>
    ) : (
      (() => {
        const { Input } = T as unknown as { Input: (p: any) => RenderElement }
        return <Input key="sohbet-giris" placeholder="herkese yaz; tek işçi için '#2 …'" submitLabel="gönder" onSubmit={(value: string) => void sohbetGonder($, 'salih', value)} />
      })()
    )

  return (
    <Box flexDirection="column" padding={1} gap={1}>
      <Box key="ozet" flexDirection="row" gap={1} flexWrap="wrap" alignItems="center">
        <Text bold>Oda · {ozetSatiri(oda)}</Text>
        <Button key="sinir-az" plain onPress={() => void sinirAyarla($, 'salih', x => x - 1)}>
          −
        </Button>
        <Button key="sinir-cok" plain onPress={() => void sinirAyarla($, 'salih', x => x + 1)}>
          +
        </Button>
        <Button key="ayrinti" plain onPress={() => void ayrintiAcKapa($)}>
          <Text color="cyan">{pano.ayrinti ? '▾ ayrıntı' : '▸ ayrıntı'}</Text>
        </Button>
        <Button key="yenile" plain onPress={() => $.ui.invalidate('ui.render')}>
          ⟳
        </Button>
      </Box>
      {izlenen && (
        <Box key="izleme-bandi" flexDirection="row" gap={1} flexWrap="wrap" borderStyle="round" paddingX={1}>
          <Button key="ana-sohbet" variant="primary" onPress={() => void anaSohbeteDon($)}>
            ◀ ana sohbete dön
          </Button>
          <Text>
            izlenen: <Text bold color={izlenenGorev ? calisanRengi(izlenenGorev) : undefined}>{izlenenGorev ? gorevEtiketi(izlenenGorev, 40) : izlenen}</Text>
          </Text>
        </Box>
      )}
      <Box key="tablo" flexDirection="column">
        {TabloBasligi(b)}
        {satirlar.length === 0 ? <Text dimColor>Henüz çalışan yok.</Text> : satirlar.map(r => TabloSatiri($, b, r))}
      </Box>

      {bekleyen.length > 0 && (
        <Box key="b-oneriler" flexDirection="column">
          <Text bold color="yellow">Öneriler ({bekleyen.length} bekliyor)</Text>
          {bekleyen.map(o => (
              <Box key={'oneri-' + o.id} flexDirection="column">
                <Text>
                  Ö{o.id} <Text dimColor>{o.kim}:</Text> {kisa(o.metin, 160)}
                </Text>
                <Text dimColor>
                  {'   gerekçe: '}
                  {kisa(o.gerekce, 140)}
                </Text>
                <Box flexDirection="row" gap={1}>
                  <Button key={'kabul-' + o.id} variant="primary" onPress={() => void oneriKarar($, 'salih', o.id, 'kabul')}>
                    Kabul
                  </Button>
                  <Button key={'ret-' + o.id} onPress={() => void oneriKarar($, 'salih', o.id, 'ret')}>
                    Ret
                  </Button>
                </Box>
              </Box>
            ))}
        </Box>
      )}

      {pano.ayrinti && (
        <Box key="ayrinti-govde" flexDirection="column" gap={1}>
      <Box key="b-gorevler" flexDirection="column">
        {Baslik($, b, 'gorevler', String(oda.gorevler.length))}
        {acik('gorevler') && oda.gorevler.length === 0 && <Text dimColor>Henüz görev yok.</Text>}
        {acik('gorevler') && oda.gorevler.map(g => GorevSatiri($, b, g, ajanlar.find(x => x.gorevId === g.id), hareketler))}
      </Box>

      {(oda.oturumlar?.length ?? 0) > 0 && (
        <Box key="b-oturumlar" flexDirection="column">
          {Baslik($, b, 'oturumlar', `${oda.oturumlar!.filter(o => o.durum === 'katildi').length} katılmış`)}
          {acik('oturumlar') &&
            oda.oturumlar!.map(o => (
              <Box key={'oturum-' + o.oturum} flexDirection="row" gap={1} flexWrap="wrap">
                <Text color={o.durum === 'katildi' ? OTURUM_RENGI : 'gray'}>◆</Text>
                <Text bold color={o.durum === 'katildi' ? OTURUM_RENGI : 'gray'}>oturum {o.oturum}</Text>
                <Text dimColor>[{o.durum === 'katildi' ? 'katıldı' : 'ayrıldı'}]</Text>
                {o.rol ? <Text dimColor>· {kisa(o.rol, 60)}</Text> : null}
                {o.dosyalar.length ? <Text dimColor>· {o.dosyalar.map(d => d.replace(/\\/g, '/').split('/').pop()).join(', ')}</Text> : null}
                {o.son ? <Text dimColor>· son {saat(o.son, false)}</Text> : null}
              </Box>
            ))}
        </Box>
      )}

      <Box key="b-sohbet" flexDirection="column">
        {Baslik($, b, 'sohbet', String(sohbet.length))}
        {acik('sohbet') && Gezinti($, b, 'sohbet', sohbet.length)}
        {acik('sohbet') && sohbet.length === 0 && <Text dimColor>Henüz mesaj yok.</Text>}
        {acik('sohbet') && sohbet.slice(pSohbet.bas, pSohbet.son).map((t, i) => SohbetSatiri($, b, t, pSohbet.bas + i))}
        {acik('sohbet') && sohbetGirisi}
      </Box>

      <Box key="b-akis" flexDirection="column">
        {Baslik($, b, 'akis', String(hareketler.length))}
        {acik('akis') && Gezinti($, b, 'akis', hareketler.length)}
        {acik('akis') && hareketler.length === 0 && <Text dimColor>Henüz hareket yok.</Text>}
        {acik('akis') && hareketler.slice(pAkis.bas, pAkis.son).map((hr, i) => AkisSatiri($, b, hr, pAkis.bas + i))}
      </Box>

      <Box key="b-olaylar" flexDirection="column">
        {Baslik($, b, 'olaylar', String(olaylar.length))}
        {acik('olaylar') && Gezinti($, b, 'olaylar', olaylar.length)}
        {acik('olaylar') &&
          olaylar.slice(pOlay.bas, pOlay.son).map((t, i) => (
            <Text key={'olay-' + (pOlay.bas + i)} dimColor>
              {saat(t.ts, false)} {t.kim} [{t.tur}] {kisa(t.metin, 120)}
            </Text>
          ))}
      </Box>
        </Box>
      )}
    </Box>
  )
}
