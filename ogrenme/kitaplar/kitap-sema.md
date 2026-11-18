# Kitap bilgi tabanı: şema (2026-11-18)

Salih'in okuduğu kitaplardan özütlenen bilgi tabanı. Model: Karpathy "LLM Wiki" (ham kaynak, wiki, şema). Lineer cebir tabanının kardeşidir (`ogrenme/lineer-cebir/sema.md`).

- **Ham kaynak** (değişmez, yalnız okunur): `ogrenme/kaynaklar/kitaplar/<kitap>/` altında bölüm bölüm düz metin. Kaynak kamu malı İngilizce çeviridir ya da özgün metindir (Project Gutenberg); Salih'in okuduğu Türkçe baskı değildir, sayfa numarası ve ifade o baskıyla birebir örtüşmez.
- **Wiki**: `ogrenme/kitaplar/<kitap>/` altında `bolumler/` (kaynak bölümü başına bir sayfa), `kavramlar/` (kavram başına bir sayfa), `README.md` (index), `log.md` (yalnız-ekle kütük).

## Genel kurallar

- Dil Türkçe. Terimin İngilizce (varsa Yunanca ya da Fransızca) karşılığı ilk geçtiği yerde parantez içinde verilir.
- İçerik yalnız ham kaynaktan çıkar. Kaynakta olmayan bilgi `[kaynak dışı]`, emin olunmayan şey `[?]` taşır. Yorum katılmaz, yazarın ne dediği kaydedilir.
- Her iddia atıflıdır. Atıf biçimi kitaba göre: Devlet `(K04)` = Kitap 4, gerekirse konuşan kişi; Kendime Düşünceler `(5.16)` = kitap.paragraf; Russell `(B03)` = bölüm 3; Montaigne `(K1.B25)` = kitap 1, deneme 25. Ana iddialarda atıfın yanına kaynaktan en çok 12 sözcüklük özgün alıntı tırnak içinde eklenir (metinde aramayla bulunabilsin diye).
- Formül ve mantık gösterimi LaTeX ile (`$...$`).
- Bağlantı Obsidian biçiminde, dosya adıyla: `[[magara-benzetmesi]]`. Yalnız görev emrinde verilen ad listesi kullanılır; yeni ad uydurulmaz.
- Vurgu kalın harfle. Tamamı büyük harfli sözcük, em-dash (—) ve övgü cümlesi kullanılmaz.
- Salih'in bu konuyu bilip bilmediği hakkında hüküm yazılmaz.

## Bölüm sayfası şablonu (`bolumler/<ad>.md`)

```
---
tip: bolum
kitap: "<eser adı>"
bolum: <no>
ham: "<ham dosya yolu>"
ceviri: "<çevirmen, kaynak>"
---
# <no> · <Türkçe başlık> (<özgün başlık>)

## Tek cümle
## Ana fikirler          (5-12 madde; atıflı; ilgili [[kavram]] bağlantılı)
## Akış                  (bölümün argüman ya da konu sırası; her adıma 1-3 cümle; diyalogda kim neyi savunuyor)
## Argümanlar ve örnekler (yazarın kurduğu argüman adım adım; benzetme, örnek, tanım, formül)
## İtirazlar ve açık bırakılanlar (metinde dile gelen karşı görüşler; yoksa "yok")
## Önceki ve sonraki bölümle bağ
## Kavramlar             ([[...]] listesi)
```

## Kavram sayfası şablonu (`kavramlar/<ad>.md`)

```
---
tip: kavram
kitap: "<eser adı>"
terim: "<özgün terim>"
kaynak_bolumler: [..]
guven: orta
son_teyit: 2026-11-18
---
# <Türkçe ad> (<özgün terim>)

## Tanım                 (1-3 cümle; yazarın kendi tanımı)
## Çekirdek              (mekanizma: yazar bunu neden ve nasıl savunuyor)
## Kanonik örnek         (metindeki en açık örnek, benzetme ya da pasaj; atıflı)
## Tuzaklar              (yazarın uyardığı yanlış anlamalar; metindeki itirazlar)
## Bağlantılar           ([[...]]: önkoşul kavramlar · bunu kullanan kavramlar · geçtiği bölümler)
```
