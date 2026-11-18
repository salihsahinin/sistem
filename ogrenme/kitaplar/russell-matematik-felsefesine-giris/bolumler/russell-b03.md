---
tip: bolum
kitap: "Introduction to Mathematical Philosophy"
bolum: 3
ham: "ogrenme/kaynaklar/kitaplar/russell-matematik-felsefesine-giris/bolum-03.txt"
ceviri: "özgün İngilizce metin, Project Gutenberg #41654"
---
# 3 · Sonluluk ve matematiksel tümevarım (Finitude and Mathematical Induction)

## Tek cümle
Matematiksel tümevarım bir ilke değil bir tanımdır: doğal sayılar, 0'ın ardıl ilişkisine göre soyudur ve Peano'nun üç ilkel kavramı ile beş önermesi mantıksal terimlerle tanımlanıp kanıtlanır.

## Ana fikirler
- "0" ve "ardıl" biliniyorsa tüm doğal sayılar tanımlanabilir; sorun "ve böyle devam eder" ifadesini "sonlu" kavramına başvurmadan açmaktır (B03).
- Anahtar tümevarımdır; Bölüm 1'de ilke idi, burada tanım olur (B03). Bkz. [[matematiksel-tumevarim]].
- Kalıtsal (hereditary), tümevarımsal (inductive), soy (posterity) tanımları kurulur (B03). Bkz. [[kalitsal-ozellik]].
- Doğal sayılar, 0'ın "hemen önceki" ilişkisine göre soyudur (B03).
- Bu tanımla Peano'nun iki önermesi (0 sayıdır; tümevarım) gereksiz kalır (B03).
- Mantıksal tanımlar: 0, boş sınıfı üye olarak içeren tek-üyeli sınıftır; ardıl, sınıfa dışarıdan bir terim eklemekle elde edilir (B03). Bkz. [[sayinin-tanimi]].
- Üçüncü aksiyom ("iki sayının aynı ardılı olamaz") evrendeki birey sayısı sonlu ise çöker; sonsuzluk varsayımı gerekir (B03). Bkz. [[sonsuzluk-aksiyomu]].
- Tümevarım genellenebilir: $R$-kalıtsal, $R$-ata, $R$-soy; Frege'nin 1879 Begriffsschrift'inden (B03).
- Eski görüşlerin hepsi yanlıştır: "mathematical induction is a definition, not a principle" (B03).
- Tümevarım sonlu ile sonsuzu ayıran temel özelliktir (B03).

## Akış
1. **Hedef.** Yalnız "0" ve "ardıl" ile tüm doğal sayıları tanımlamak; tek tek örneğe (30.000) deneyle ulaşılır ama genel önerme deneyle kanıtlanamaz (B03).
2. **Kalıtsallık.** Bir özellik $n$'de varsa $n+1$'de de varsa kalıtsaldır; kalıtsal ve 0'da bulunan özellik tümevarımsaldır (B03).
3. **Soy.** Belirli bir sayının soyu, o sayının ait olduğu her kalıtsal sınıfa ait terimlerdir. 0'ın soyu, her tümevarımsal sınıfa ait terimlerdir (B03).
4. **Tanım.** Doğal sayılar = 0'ın soyu ("immediate predecessor" ilişkisine göre) (B03).
5. **0 ve ardılın mantıksal tanımı.** Boş sınıf ve tek-üyeli sınıf ayrımı (B03).
6. **Aksiyomların kanıtı.** Beş aksiyom mantıkla kanıtlanır; sorun üçüncüdedir (B03).
7. **Genelleme.** Her ilişki $R$ için ata ve soy; "ata" ve "ebeveyn" örneği (B03).
8. **Felsefi sonuç.** Tümevarım gizemli bir sezgi değil sözel önermedir (B03).

## Argümanlar ve örnekler
**Boş sınıf tanımı.** "0 is the class whose only member is the null-class". Bu, boş sınıfın kendisi değildir: boş sınıfın üyesi yok, tek-üyeli sınıfın üyesi boş sınıftır. Tek üyeli bir sınıf, o tek üyesine hiçbir zaman özdeş değildir (B03).

**Ardıl.** $\alpha$ sınıfında $n$ üye olsun ve $x$ onun üyesi olmasın. $\alpha$ ile $x$'in birleşiminde $n+1$ üye vardır; ardıl budur (B03).

**Üçüncü aksiyomun sorunu.** Evrende toplam 10 birey olsaydı 11 üyeli sınıf olmazdı; 11 sayısı boş sınıf olurdu, 12 de boş sınıf olurdu. Böylece $11 = 12$ çıkar: 10'un ardılı ile 11'in ardılı aynı, ama $10 \ne 11$ (B03).

**Ata tanımı.** Çocuk-ebeveyn ilişkisi için "A, Z'nin atasıdır, çünkü aralarında bir dizi kişi vardır" demek sonlu sayı kavramını varsayar. Örnek dizi: $1, -\tfrac12, -\tfrac14, \dots, \tfrac14, \tfrac12, 1$. Burada $-\tfrac18$, ara terim sayısı sonsuz olduğu için $\tfrac18$'in atası sayılmamalıdır; ama ham tanım öyle sayar. Bu yüzden sonluluk tümevarımla tanımlanır ve genel tanım baştan kurulur (B03).

**Eski görüşler.** Tümevarım bir tür mantıksal tümevarım sanılırdı; Poincaré onu sonsuz kıyası tek argümanda toplayan ilke sayardı. Russell hepsini yanlış bulur: sayılar tümevarımın uygulandığı terimler olarak tanımlandığından, kanıtın geçerliliği "bir sözel önerme"dir. Benzetme: dört bacaklı hayvana "dört ayaklı" demek (B03).

**Yük treni benzetmesi.** Tren kalkarken her vagonun bir sonrakini sarsması gibi "next to next" çıkarım sonlu zincirde sondaki vagona ulaşır. Sonsuz uzun trende hareket hiç tamamlanmaz (B03). Bkz. [[matematiksel-tumevarim]].

## İtirazlar ve açık bırakılanlar
- Tek tek sayılara deneyle ulaşılabilir, genel önerme için başka yol gerekir (B03).
- Üçüncü aksiyomun doğruluğu, evrendeki bireylerin sayısına bağlıdır; sonraya (Bölüm 13) ertelenir (B03).
- Tanımın mükemmel olması için "bazı incelikler" gerekir; ayrıntı Principia Mathematica'ya bırakılır (B03).

## Önceki ve sonraki bölümle bağ
[[russell-b01]]'deki Peano aksiyomları ve [[russell-b02]]'deki sayı tanımı birleşir: Peano'nun üç ilkel kavramı mantığa indirgenir. [[russell-b04]] sıra (order) kavramına geçer.

## Kavramlar
[[matematiksel-tumevarim]] · [[kalitsal-ozellik]] · [[peano-aksiyomlari]] · [[sayinin-tanimi]] · [[sonsuzluk-aksiyomu]]
