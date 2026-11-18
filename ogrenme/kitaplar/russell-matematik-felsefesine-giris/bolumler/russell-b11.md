---
tip: bolum
kitap: "Introduction to Mathematical Philosophy"
bolum: 11
ham: "ogrenme/kaynaklar/kitaplar/russell-matematik-felsefesine-giris/bolum-11.txt"
ceviri: "özgün İngilizce metin, Project Gutenberg #41654"
---
# 11 · Fonksiyonların limitleri ve sürekliliği (Limits and Continuity of Functions)

## Tek cümle
Bir fonksiyonun limiti ve sürekliliği sonsuz küçük gerektirmez ve sayıya da bağlı değildir; "sonlu aralıklar sınır tanımadan küçülür" ifadesiyle tanımlanır ve herhangi iki seri arasındaki bir bire-çok bağıntıya genelleştirilebilir (B11).

## Ana fikirler
- Leibniz'den beri analizin sonsuz küçük nicelik gerektirdiği sanılmıştır; Weierstrass bunun hata olduğunu göstermiştir, ama filozoflar (Hegel örneği) bu hatayı sürdürmüştür (B11). Bkz. [[limit-ve-sureklilik]].
- Süreklilik kabaca "küçük farklar küçük farklara karşılık gelsin" demektir; $x^2$, $\log x$, $\sin x$ süreklidir, ama süreksiz fonksiyonlar sürekliler olandan sonsuz kat çoktur (B11).
- **Süreklilik tanımı** $\epsilon$-$\delta$ biçimindedir (aşağıda; ham metinde simgeler karışık basılmıştır).
- Genel kural bir fonksiyonun **salınmasıdır**; limiti olan fonksiyon "tame" (evcil) istisnadır (B11).
- Alttan yaklaşımda **nihai kesit**, **nihai üst kesit** ve **nihai salınım** tanımlanır; salınım boşsa ya da tek terimliyse limit vardır (B11).
- Genel durumda dört limit vardır (alttan/üstten, alt/üst sınır); limit yalnız dördü eşitse vardır; fonksiyonun o noktadaki değeri de bu ortak değerse süreklidir (B11).
- Süreklilik, "yakınsama" (converges into) kavramıyla da dört koşula ayrılarak tanımlanabilir (B11).
- Tanım, iki **herhangi seri** $\mathrm P$ ve $\mathrm Q$ arasındaki bire-çok bağıntı $\mathrm R$ için genelleştirilir; sayı gerekmez (B11). Bkz. [[sira-bagintisi]].
- Sonsuz küçüklere ulaşılmaz: bir inçlik çizgiyi $n$ kez ikiye bölünce parça $1/2^n$ inçtir, her $n$ için sonludur (B11).

## Akış
1. **Amaç.** Felsefi hatayı sökmek; ders kitabı tanımlarıyla başlayıp genellemeye gitmek (B11).
2. **Sayısal sürekli fonksiyon.** Bir değerli $fx$; süreksiz örnekler: "en genç yaşayan kişinin doğum yeri" fonksiyonu, "$x$'in altındaki tamsayı", $\sin 1/x$ (B11).
3. **Komşuluk ve tanım.** $x$ civarında $\pm\epsilon$ komşuluğu; süreklilik tanımı (B11).
4. **Limit ve salınım.** Alttan yaklaşım için nihai kesitler; dört limit; limitin doğrudan tanımı (B11).
5. **Yakınsama yoluyla tanım.** Dört koşul (B11).
6. **Genelleme.** Wells'in polis öyküsü, serilerde tanım, hareket örneği (B11).
7. **Sonuç.** Hiçbir yerde sayı ya da sonsuz küçük gerekmez (B11).

## Argümanlar ve örnekler
- **Komşuluk.** $x$ sayısının komşuluğu $x-\epsilon$ ile $x+\epsilon$ arasındaki bütün sayılardır (B11).
- **Tanım (süreklilik, $a$ noktasında).** Her $\sigma>0$ için öyle bir $\epsilon>0$ vardır ki $|\delta|<\epsilon$ olan her $\delta$ için $|f(a+\delta)-f(a)|<\sigma$ olur. Russell'ın kullandığı adlandırma budur: $\sigma$ değer komşuluğunu, $\epsilon$ argüman komşuluğunu belirler; ham metinde bu iki harf yer yer karışık basılmıştır [?] (B11).
- **Salınım.** Alttan yaklaşımda nihai kesit, her $\epsilon$ için $[a-\epsilon,a)$ aralığındaki değerlerin tanımladığı kesitlerin ortak kısmıdır; $z$ ona aittir $\iff$ $\epsilon$ ne kadar küçük olsa da bu aralıkta değeri $z$'den küçük olmayan argüman bulunur. Nihai üst kesit benzer şekilde kurulur; ikisinin kesişimi nihai salınımdır (B11).
- **Örnek $\sin 1/x$**, $x\to 0^-$: nihai kesit $1$'e kadar (1 dahil) bütün reel sayılar, nihai üst kesit $-1$'e kadar, nihai salınım $[-1,1]$'dir; limit yoktur (B11).
- **Limitin doğrudan tanımı (alttan).** Her $\sigma>0$ için yeterince küçük bir $\epsilon$ ile $a-\epsilon$ ve $a$ arasındaki (a hariç) iki argümanın değerleri $\sigma$'dan az farklıdır (B11).
- **Dört koşulla süreklilik.** (1) $f(a)$'dan küçük her sayı için, argüman $a$'ya alttan yaklaşırken fonksiyon o sayının successor'ları içine yakınsar; (2) $f(a)$'dan büyük her sayı için öncüller içine yakınsar; (3) ve (4) üstten yaklaşım için aynıdır (B11).
- **Genel tanım.** $\mathrm R$, alanı $\mathrm P$ alanında, karşıt alanı $\mathrm Q$ alanında olan bire-çok bağıntıdır; hareketli parçacıkta $\mathrm Q$ zaman serisi, $\mathrm P$ doğru üzerindeki noktalar, "$a$ anındaki konum" $\mathrm R$ ile verilir. $\mathrm R$, $a$ için süreklidir $\iff$ $\mathrm P$ serisinde $f(a)$'yı içeren her aralık için $\mathrm Q$ serisinde $a$'yı uç olmayarak içeren bir aralık vardır ve bu aralıkta değerler o aralığa düşer (B11).
- **Wells örneği.** Polisin konumu $t_0$ anına alttan yaklaşırken kahramana temas halinde, $t_0$ anındaki değeri ise "yok" olduğundan limit ile değer ayrışır (B11).

## İtirazlar ve açık bırakılanlar
- Bütün hareketlerin sürekli olduğu "yeterli kanıt olmaksızın" varsayılır (B11).
- Ham metinde tanım ifadelerinde yazım ve simge bozukluğu vardır (ε/σ karışıklığı, "horn", bir yerde $\mathrm P$ yerine $x$ ya da $\alpha$ basılmıştır); anlam bağlamdan kurulmuştur [?].

## Önceki ve sonraki bölümle bağ
Bölüm 10'daki seri limiti ve sürekliliğin türevi, daha karmaşık biçimidir; sonraki bölüm (12) seçimler ve çarpımsal aksiyomla sonsuzluğun aritmetiğini ele alır. Bkz. [[russell-b10]], [[russell-b12]].

## Kavramlar
[[limit-ve-sureklilik]] · [[sira-bagintisi]] · [[rasyonel-ve-reel-sayilar]]
