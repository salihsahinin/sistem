---
tip: bolum
kitap: "Introduction to Mathematical Philosophy"
bolum: 14
ham: "ogrenme/kaynaklar/kitaplar/russell-matematik-felsefesine-giris/bolum-14.txt"
ceviri: "özgün İngilizce metin, Project Gutenberg #41654"
---
# 14 · Uyuşmazlık ve tümdengelim teorisi (Incompatibility and the Theory of Deduction)

## Tek cümle
Matematik tümdengelimli bir bilimdir; Russell önermelerin doğruluk-fonksiyonlarını tanımlar, hepsini Sheffer'in "uyuşmazlık" ilkelinden türetir ve çıkarımın geçerliliği için gerekenin yalnızca "not-$p$ ya da $q$" olduğunu savunur (B14).

## Ana fikirler
- Matematiğin kesin tümdengelime dayanması gerekir; "sezgi" ya da sağduyuya başvuru kusurdur; Kant'ın geometri için sezgi gerektiren kuramına karşı çıkılır (B14). Bkz. [[tumdengelim-teorisi]].
- Bilinebilen şey saf mantıktan çıkarılabilendir; ötesi ampirik, a priori değil (B14).
- Tümdengelim, öncül ile sonuç arasında doğru bir ilişkidir; birden çok öncül tek önermede birleştirilir (B14).
- Beş **doğruluk-fonksiyonu**: olumsuzlama, ayrılma, bağlama, uyuşmazlık, gerektirme (B14).
- Doğruluk-fonksiyonunun anlamı, doğru ya da yanlış olduğu koşullarla tükenir (B14).
- Beşi iki ilkele indirilebilir (olumsuzlama ve ayrılma, Principia'da); Sheffer'e göre **tek ilkel** (uyuşmazlık) yeter, Nicod'a göre de formel ilke tek, gayriformel ilke iki olur (B14).
- Çıkarımın geçerliliği için gereken, "not-$p$ ya da $q$"nun doğru olmasıdır; çıkarımın pratik işe yaraması için bunun ayrıca bir biçim ilişkisiyle bilinebilmesi gerekir (B14).
- Lewis'in "sıkı gerektirme"sini (strict implication) Russell, matematik için gereksiz ve ekonomi ilkesine aykırı bulur (B14).
- Çıkarım içinde psikolojik bir unsur kaçınılmazdır: $p$'den $q$'ya fiilî geçiş mantıksal terimlere indirgenmez (B14).

## Akış
1. **Üç konu.** Tümdengelim, önerme fonksiyonları, betimlemeler; sınıf kuramına geçiş için ön koşul (B14).
2. **Matematik tümdengelimlidir.** Kant eleştirisi (B14).
3. **Çıkarımın ögeleri.** Öncül, sonuç; gerektirme, ayrılma, uyuşmazlık yoluyla çıkarım (B14).
4. **Doğruluk-fonksiyonları.** Beş tanım ve indirgeme (B14).
5. **Sheffer çubuğu.** Tek ilkelden hepsi (B14).
6. **Çıkarım ve biçimsel ilkeler.** Principia'nın beş ilkesi; ikili kullanımları (B14).
7. **Nicod indirgemesi.** (B14).
8. **Geçerlilik ve Lewis'le ayrım.** (B14).

## Argümanlar ve örnekler
- **Doğruluk değeri** (Frege'den): doğru önermenin doğruluk değeri doğruluk, yanlışınki yanlışlıktır (B14).
- **Tanımlar.** Olumsuzlama $\neg p$; ayrılma "$p$ ya da $q$" ikisi yanlışsa yanlış; bağlama ikisi doğruysa doğru; uyuşmazlık "$p$ ve $q$ birlikte doğru değil" yani $\neg p\lor\neg q$; gerektirme "$p$ gerektirir $q$" yani $\neg p\lor q$ (B14).
- **Sheffer çubuğu.** İlkel $p\,|\,q$ (uyuşmazlık). $\neg p := p\,|\,p$; $p\lor q := (p|p)\,|\,(q|q)$; $p\to q := p\,|\,(q|q)$; $p\land q := (p|q)\,|\,(p|q)$ (B14).
- **Principia'nın beş biçim ilkesi.** (1) "$p$ ya da $p$" gerektirir $p$; (2) $q$ gerektirir "$p$ ya da $q$"; (3) "$p$ ya da $q$" gerektirir "$q$ ya da $p$"; (4) $p\lor(q\lor r)$ gerektirir $q\lor(p\lor r)$; (5) $q\to r$ ise $(p\lor q)\to(p\lor r)$ (B14).
- **Örnek ispat.** $p_1:=(p\to q)$, $p_2:=(q\to r)$, $p_3:=(p\to r)$ için "$p_1$ gerektirir ki $p_2$ gerektirir $p_3$" kanıtlanır: beşinci ilkeden $A$ ($p_2\to(p_1\to p_3)$), dördüncü ilkeden $B$ ($(p_2\to(p_1\to p_3))\to(p_1\to(p_2\to p_3))$) elde edilir; ikisinden sonuç çıkar. Burada beşinci ilke madde (substantive) öncül, dördüncüsü çıkarım biçimi olarak kullanılır (B14).
- **İkame.** İlkeler tüm değişken önermeler için ileri sürüldüğünden herhangi bir ifadeyi yerine koymak yeni önermeler verir; bunun meşruluğu gayriformel bir ilkeye dayanır, Principia'da bu ilke belirtilmemiştir, Russell bunu bir eksiklik sayar (B14).
- **Nicod'un tek ilkesi.** $P:=p\,|\,(q|r)$, $\pi:=t\,|\,(t|t)$, $Q:=(s|q)\,|\,\overline{p|s}$ için ilke $P\,|\,(\pi/Q)$ olarak basılmıştır, yani "$P$, hem $\pi$'yi hem $Q$'yu gerektirir"; ek olarak tiplere ait bir gayriformel ilke ve "$p\,|\,(r/q)$ ve $p$ doğruysa $q$ doğrudur" ilkesi (B14).
- **Çıkarım ne zaman işe yarar?** $p$ yanlışsa "not-$p$ ya da $q$" doğrudur ama çıkarıma yaramaz; $q$ zaten biliniyorsa da gereksizdir. Çıkarım, ayrılmanın hangi kolunun doğru olduğunu bilmeden ayrılma bilinebildiğinde doğar, örneğin "$r$ gerektirir not-$s$" $\Rightarrow$ "$s$ gerektirir not-$r$" (B14).

## İtirazlar ve açık bırakılanlar
- **Lewis'in itirazı.** Biçimsel çıkarılabilirlik için "not-$p$ ya da $q$" yetmez, daha dar bir "sıkı gerektirme" gerekir. Russell: böyle bir ilişki varsa bile matematik ona ihtiyaç duymaz, ekonomi gereği temel kavramlar arasına alınmaz (B14).
- Ham metinde bir yerde soru işareti baskı hatası olarak basılmıştır ("There is? if I am not mistaken"); anlamı etkilemez [?].
- "Waverley" yazımı bu ve sonraki bölümlerde karışık basılmıştır (yazım).

## Önceki ve sonraki bölümle bağ
Bölüm 13'te sınıf kavramının eleştirisi zorunlu çıktı; bu bölüm onun mantıksal zeminidir. Doğruluk-fonksiyonlarının "tüm" ve "bazı" ile genişlemesi Bölüm 15'tedir. Bkz. [[russell-b13]], [[russell-b15]].

## Kavramlar
[[tumdengelim-teorisi]] · [[onerme-fonksiyonu]] · [[lojisizm]]
