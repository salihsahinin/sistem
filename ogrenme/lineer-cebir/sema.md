# Lineer cebir bilgi tabanı: şema (2026-11-17)

Bu dosya bilgi tabanının yazım kuralıdır. Model: Karpathy "LLM Wiki" (özet `jarvis/wiki/kokenler-karpathy-llm-wiki.md`). Üç katman:

1. **Ham kaynak** (değişmez, yalnız okunur): `ogrenme/kaynaklar/3b1b-essence-of-linear-algebra/` (Obsidian Web Clipper klipleri; transkript dahil).
2. **Wiki** (bu dizin): `bolumler/` kaynak başına bir özet sayfası, `kavramlar/` kavram başına bir sayfa, `README.md` index, `log.md` yalnız-ekle kütük.
3. **Şema**: bu dosya.

## Genel kurallar

- Dil Türkçe. Her kavramın İngilizce sektör terimi ilk geçtiği yerde parantez içinde verilir: "doğrusal bileşim (linear combination)".
- İçerik yalnız kaynaktan çıkar. Kaynakta olmayan bilgi eklenirse satır sonuna `[kaynak dışı]` yazılır. Emin olunmayan şey `[?]` taşır.
- Her iddia zaman damgalı atıf taşır: `(B03 4:12)` = Chapter 3, dakika 4:12.
- Formül LaTeX ile: satır içi `$...$`, blok `$$...$$` (Obsidian MathJax). Matris `\begin{bmatrix} a & b \\ c & d \end{bmatrix}`.
- Bağlantı Obsidian biçiminde, dosya adıyla: `[[determinant]]`, `[[06-the-determinant]]`. Yalnız aşağıdaki listede olan adlar kullanılır; yeni ad uydurulmaz.
- Vurgu kalın harfle. Tamamı büyük harfli sözcük, em-dash (—) ve övgü cümlesi kullanılmaz.
- Videodaki reklam, teşekkür, altyazı, Patreon bölümleri alınmaz.
- Salih'in bu kavramı bilip bilmediği hakkında hüküm yazılmaz; sayfalar kaynağın ne dediğini kaydeder.

## Bölüm sayfası şablonu (`bolumler/NN-ad.md`)

```
---
tip: bolum
bolum: N
baslik: "<videonun özgün başlığı>"
kaynak: "<YouTube URL, klibin source alanından>"
ham: "ogrenme/kaynaklar/3b1b-essence-of-linear-algebra/<klip dosya adı>"
yayin: <published>
izlendi: 2026-11-17
---
# B0N · <Türkçe başlık> (<English title>)

## Tek cümle
## Ana fikirler        (5-10 madde; her madde atıflı; her fikir ilgili [[kavram]] sayfasına bağlı)
## Akış                (videonun bölüm başlıkları sırasıyla, her başlığa 1-3 cümle)
## Formüller ve örnekler (videoda geçen her sayısal örnek, sayılarıyla, adım adım)
## Videonun uyardığı yanılgılar (yoksa "yok")
## Açık sorular / sonraki bölüme köprü
## Kavramlar           ([[...]] listesi)
```

## Kavram sayfası şablonu (`kavramlar/<ad>.md`)

```
---
tip: kavram
terim_en: "<English term>"
kaynak_bolumler: [N, ...]
guven: orta            (tek kaynak olduğu için en çok "orta")
son_teyit: 2026-11-17
---
# <Türkçe ad> (<English term>)

## Tanım               (1-2 cümle; önce geometrik sezgi, sonra sayısal tanım)
## Sembol tablosu      (| sembol | anlam |)
## Çekirdek            (sade dil; mekanizma: neden böyle)
## Kanonik örnek       (en küçük elle işletilmiş sayısal örnek; tercihen videodaki sayılarla, atıflı)
## Tuzaklar            (videonun uyardığı yanılgılar)
## Bağlantılar         ([[...]]: önkoşul kavramlar · bunu kullanan kavramlar · geçtiği bölümler)
```

## Ad listesi (bağlantı hedefleri; başka ad kullanılmaz)

Bölümler: `01-vectors` · `02-linear-combinations-span-basis` · `03-linear-transformations-and-matrices` · `04-matrix-multiplication-as-composition` · `05-three-dimensional-linear-transformations` · `06-the-determinant` · `07-inverse-matrices-column-space-null-space` · `08-nonsquare-matrices` · `09-dot-products-and-duality` · `10-cross-products` · `11-cross-products-as-linear-transformations` · `12-cramers-rule` · `13-change-of-basis` · `14-eigenvectors-and-eigenvalues`

Kavramlar:
- B01-B04: `vektor` · `vektor-toplama-ve-skalerle-carpma` · `lineer-kombinasyon` · `span` · `lineer-bagimlilik` · `baz` · `lineer-donusum` · `matris` · `matris-vektor-carpimi` · `matris-carpimi`
- B05-B08: `determinant` · `yonelim` · `lineer-denklem-sistemi` · `ters-matris` · `rank` · `sutun-uzayi` · `null-uzayi` · `kare-olmayan-matris`
- B09-B13: `nokta-carpimi` · `dualite` · `capraz-carpim` · `cramer-kurali` · `baz-degisimi`
- B14: `ozvektor` · `ozdeger` · `ozbaz-ve-kosegenlestirme`
