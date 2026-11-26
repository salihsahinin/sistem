# Finansal matematik bilgi tabanı: şema (2026-11-26)

Bu dosya bilgi tabanının yazım kuralıdır. Model: Karpathy "LLM Wiki" (özet `jarvis/wiki/kokenler-karpathy-llm-wiki.md`). Lineer cebir tabanının kardeşidir (`ogrenme/lineer-cebir/sema.md`); tek fark `durum` alanıdır (aşağıda).

Üç katman:

1. **Ham kaynak** (değişmez, yalnız okunur):
   - Film v2 senaryosu ve anlatımı: `jarvis/cc/film/finmat-v1/senaryo.md` ve `jarvis/cc/film/finmat-v1/anlatim-v2.md` (`MAT 471E` hafta 1-5, 12 konu bölümü). Atıf kaynağı budur.
   - Çıkmış soru filmi kaynakları: `jarvis/cc/film/finmat-cikmis/bolum_1.py` ... `bolum_4.py` (dört soru; anlatım cümleleri ve formüller dosyanın içindedir).
   - Atıf yapılmayan çalışma kaynakları: Capiński ve Zastawniak, "Mathematics for Finance: An Introduction to Financial Engineering" (Salih'in çalıştığı kitap; metni depoda yok) ve ders notları (depo dışı, `C:\sistem\ders-veri\mat471e`).
2. **Wiki** (bu dizin): `bolumler/` kaynak bölümü ya da soru başına bir sayfa, `kavramlar/` kavram başına bir sayfa, `README.md` index, `log.md` yalnız-ekle kütük.
3. **Şema**: bu dosya.

## Genel kurallar

- Dil Türkçe. Her kavramın İngilizce sektör terimi ilk geçtiği yerde parantez içinde verilir: "risk-nötr olasılık (risk-neutral probability)".
- İçerik yalnız ham kaynaktan çıkar. Kaynakta olmayan bilgi eklenirse satır sonuna `[kaynak dışı]` yazılır. Emin olunmayan şey `[?]` taşır.
- Her iddia atıflıdır. Atıf biçimi: `(F05 m3)` = film v2, bölüm 5, senaryo madde 3 · `(F10 T)` = bölüm 10'daki türetme bloğu (`anlatim-v2.md` içinde `T.` maddesi) · `(S2 durum-1)` = çıkmış soru filmi, soru 2, kaynak dosyadaki `# ----------` başlıklı kısım (başlığın kısa adı).
- Formül LaTeX ile: satır içi `$...$`, blok `$$...$$` (Obsidian MathJax). Ondalık ayırıcı virgül: `$0{,}75$`.
- Sayılar kaynaktaki sayılardır; yeniden yuvarlanmaz. Kaynağın "denetim sayıları" satırı varsa sayfadaki her sayı onunla tutmalıdır.
- Bağlantı Obsidian biçiminde, dosya adıyla: `[[risk-notr-olasilik]]`, `[[08-expected-price-and-risk-neutral-probability]]`. Yalnız aşağıdaki ad listesindeki adlar kullanılır; yeni ad uydurulmaz.
- Vurgu kalın harfle. Tamamı büyük harfli sözcük, em-dash (—) ve övgü cümlesi kullanılmaz.
- Güvenlik ya da saldırı temalı örnek kullanılmaz.

## `durum` alanı (Salih beyanı, 2026-11-26)

Lineer cebir tabanından farklı olarak bu tabanda her sayfa Salih'in o konudaki çalışma durumunu taşır. Değer yalnız Salih'in beyanından gelir; Jarvis kendi hükmünü yazmaz. Üç değer:

| değer | anlam |
|---|---|
| `kitap+video` | Capiński ve Zastawniak kitabından çalışıldı, ayrıca filmde izlendi |
| `video` | yalnız filmlerden izlendi |
| `anlasilmadi-sayilir` | filmde izlendi ama anlaşılmadı sayılır; sonraki öğretim buradan başlar |

Atama `README.md` içindeki "Durum" tablosundadır; sayfa yazarı o tabloya ya da görev emrindeki eşlemeye uyar.

## Bölüm sayfası şablonu (`bolumler/<ad>.md`)

```
---
tip: bolum            (çıkmış soru sayfasında: tip: soru)
bolum: N              (soru sayfasında: soru: N)
baslik: "<filmdeki Türkçe bölüm başlığı>"
hafta: "<hafta 1 | hafta 2-3 | çıkmış soru: vize 2021 soru 4 ...>"
ham: "<ham kaynak dosya yolu ve bölüm başlığı>"
durum: <kitap+video | video | anlasilmadi-sayilir>
son_teyit: 2026-11-26
---
# FNN · <Türkçe başlık> (<English title>)        (soru sayfasında: # SN · ...)

## Tek cümle
## Ana fikirler        (5-10 madde; her madde atıflı; her fikir ilgili [[kavram]] sayfasına bağlı)
## Akış                (senaryo maddeleri sırasıyla, her maddeye 1-2 cümle)
## Formüller ve örnekler (kaynaktaki her formül ve her sayısal örnek, sayılarıyla, adım adım; türetme bloğu varsa "Nereden geliyor" alt başlığıyla)
## Tuzaklar            (kaynağın uyardığı yanılgılar; yoksa "yok")
## Sonraki bölüme köprü
## Kavramlar           ([[...]] listesi)
```

Soru sayfasında "Akış" yerine "Soru" (özgün soru metni, Türkçe özetle) ve "Çözüm adımları" (şık şık, her işlem satırı) başlıkları kullanılır; "Sınavda yazılacak cevap" başlığı eklenir.

## Kavram sayfası şablonu (`kavramlar/<ad>.md`)

```
---
tip: kavram
terim_en: "<English term>"
kaynak_bolumler: [F.., S..]
guven: orta            (kaynak Jarvis'in film senaryosu olduğu için en çok "orta")
durum: <kitap+video | video | anlasilmadi-sayilir>
son_teyit: 2026-11-26
---
# <Türkçe ad> (<English term>)

## Tanım               (1-2 cümle; önce sezgi, sonra formül)
## Sembol tablosu      (| sembol | anlam |)
## Çekirdek            (sade dil; mekanizma: neden böyle)
## Kanonik örnek       (en küçük elle işletilmiş sayısal örnek; kaynaktaki sayılarla, atıflı)
## Tuzaklar
## Bağlantılar         ([[...]]: önkoşul kavramlar · bunu kullanan kavramlar · geçtiği bölümler)
```

## Ad listesi (bağlantı hedefleri; başka ad kullanılmaz)

Bölümler (film v2, bölüm 1-12):
`01-market-and-model-assumptions` · `02-one-step-binomial-model` · `03-portfolio-return-and-risk` · `04-forward-contracts` · `05-call-option-and-replication` · `06-return-and-log-return` · `07-binomial-tree-model` · `08-expected-price-and-risk-neutral-probability` · `09-martingale-property` · `10-random-walk` · `11-central-limit-theorem-and-wiener-process` · `12-stochastic-differential-equation`

Sorular (çıkmış soru filmi, soru 1-4):
`s1-three-step-binomial-tree` · `s2-no-arbitrage-d-r-u` · `s3-scenario-tree-risk-neutral-and-arbitrage` · `s4-wiener-process-vs-random-walk`

Kavramlar:
- Piyasa ve portföy: `arbitraj` · `risksiz-varlik` · `riskli-varlik` · `portfoy` · `aciga-satis` · `beklenen-getiri-ve-risk`
- Türevler: `forward-sozlesmesi` · `alim-opsiyonu` · `replikasyon`
- Getiri ve ağaç: `getiri` · `logaritmik-getiri` · `binom-agaci` · `binom-dagilimi`
- Risk-nötr dünya: `risk-notr-olasilik` · `d-r-u-kosulu` · `kosullu-beklenen-deger` · `martingale`
- Sürekli zaman: `rastgele-yuruyus` · `merkezi-limit-teoremi` · `wiener-sureci` · `lognormal-dagilim` · `oynaklik` · `stokastik-diferansiyel-denklem`
