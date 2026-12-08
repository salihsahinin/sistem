"""İki eklemli düzlemsel kolun sade benzetimi (pekiştirmeli öğrenme kısa filmleri için).

Model bilerek sadedir: her eklem kendi başına, birim eylemsizlikli ve sönümlü bir çift tümlevleyicidir
(açısal ivme = tork - sonum * açısal hız). Eklemler arası bağlaşım ve yerçekimi yoktur; gerçek dinamik
denklem (kitap bölüm 5.4) ileride ayrı filmde ele alınır. Buradaki amaç döngüyü göstermektir.

Ekrandaki her sayı bu dosyadaki fonksiyonlardan gelir.
"""
import math
import random

uzunluk = 1.2                      # iki uzvun boyu (sahne birimi)
hedef = (1.0, 1.75)                # hedef nokta, kol tabanına göre
adim_sayisi = 30
adim_suresi = 0.12                 # bir karar adımının benzetim süresi (sn)
alt_adim = 10
sonum = 1.0
tork_siniri = 8.0
baslangic = (math.radians(10), math.radians(20))
sinir1 = (0.0, math.radians(170))
sinir2 = (math.radians(-150), math.radians(150))


def dirsek(t1):
    return (uzunluk * math.cos(t1), uzunluk * math.sin(t1))


def uc(t1, t2):
    dx, dy = dirsek(t1)
    return (dx + uzunluk * math.cos(t1 + t2), dy + uzunluk * math.sin(t1 + t2))


def uzaklik(t1, t2):
    x, y = uc(t1, t2)
    return math.hypot(x - hedef[0], y - hedef[1])


def ters_kinematik(x, y):
    """Hedef noktaya ulaşan eklem açıları (dirsek açısı pozitif olan çözüm)."""
    c2 = (x * x + y * y - 2 * uzunluk ** 2) / (2 * uzunluk ** 2)
    t2 = math.acos(max(-1.0, min(1.0, c2)))
    t1 = math.atan2(y, x) - math.atan2(uzunluk * math.sin(t2), uzunluk + uzunluk * math.cos(t2))
    return t1, t2


hedef_aci = ters_kinematik(*hedef)


def kirp(v, sinir=tork_siniri):
    return max(-sinir, min(sinir, v))


def rastgele_ajan(tohum=4):
    r = random.Random(tohum)

    def sec(k, aci, hiz):
        return (r.uniform(-6, 6), r.uniform(-6, 6))
    return sec


def oransal_ajan(kp, kd):
    """Hedef açıya doğru iten ajan: tork = kp * (hedef açı - açı) - kd * hız."""
    def sec(k, aci, hiz):
        return tuple(kirp(kp * (hedef_aci[i] - aci[i]) - kd * hiz[i]) for i in range(2))
    return sec


def kos(ajan, bas=None):
    """Döngüyü adim_sayisi kez çalıştırır.

    Dönen sözlük: aci[k] (k = 0..N), hiz[k], tork[k] (k = 0..N-1; k'dan k+1'e geçerken uygulanan),
    odul[k] (k = 1..N; odul[0] kullanılmaz), ara[k] (her adımın alt adım açıları; akıcı çizim için).
    """
    aci = [bas if bas is not None else baslangic]
    hiz = [(0.0, 0.0)]
    tork, odul, ara = [], [None], []
    h = adim_suresi / alt_adim
    sinirlar = (sinir1, sinir2)
    for k in range(adim_sayisi):
        m = ajan(k, aci[-1], hiz[-1])
        a = list(aci[-1])
        w = list(hiz[-1])
        iz = [tuple(a)]
        for _ in range(alt_adim):
            for i in range(2):
                w[i] += (m[i] - sonum * w[i]) * h
                a[i] += w[i] * h
                if a[i] < sinirlar[i][0]:
                    a[i], w[i] = sinirlar[i][0], 0.0
                if a[i] > sinirlar[i][1]:
                    a[i], w[i] = sinirlar[i][1], 0.0
            iz.append(tuple(a))
        tork.append(m)
        aci.append(tuple(a))
        hiz.append(tuple(w))
        odul.append(-uzaklik(*a))
        ara.append(iz)
    return {"aci": aci, "hiz": hiz, "tork": tork, "odul": odul, "ara": ara}


def toplam(kosu, k=None):
    k = adim_sayisi if k is None else k
    return sum(kosu["odul"][1:k + 1])


def ara_aci(kosu, t):
    """Kesirli adım t için açılar (alt adımlar arasında doğrusal)."""
    t = max(0.0, min(float(adim_sayisi), t))
    k = min(int(t), adim_sayisi - 1)
    u = (t - k) * alt_adim
    j = min(int(u), alt_adim - 1)
    f = u - j
    p, q = kosu["ara"][k][j], kosu["ara"][k][j + 1]
    return (p[0] + (q[0] - p[0]) * f, p[1] + (q[1] - p[1]) * f)


if __name__ == "__main__":
    for ad, ajan in (("rastgele", rastgele_ajan()), ("aceleci", oransal_ajan(45, 2)), ("dengeli", oransal_ajan(14, 7))):
        k = kos(ajan)
        print(ad, "toplam %.2f" % toplam(k), "ilk5 %s" % ["%.2f" % x for x in k["odul"][1:6]],
              "son3 %s" % ["%.2f" % x for x in k["odul"][-3:]], "enkotu %.2f" % min(k["odul"][1:]))


def ilerlet(aci, hiz, tork, adim=1):
    """Verilen durumdan (açılar, hızlar) sabit torkla adim kadar karar adımı ilerler.

    Dönen: (yeni açılar, yeni hızlar, iz); iz her alt adımın açılarını içerir (çizim için).
    """
    h = adim_suresi / alt_adim
    sinirlar = (sinir1, sinir2)
    a, w = list(aci), list(hiz)
    iz = [tuple(a)]
    for _ in range(adim * alt_adim):
        for i in range(2):
            w[i] += (tork[i] - sonum * w[i]) * h
            a[i] += w[i] * h
            if a[i] < sinirlar[i][0]:
                a[i], w[i] = sinirlar[i][0], 0.0
            if a[i] > sinirlar[i][1]:
                a[i], w[i] = sinirlar[i][1], 0.0
        iz.append(tuple(a))
    return tuple(a), tuple(w), iz


def iz_aci(iz, oran):
    """iz boyunca 0..1 arası orana karşılık gelen açılar (doğrusal ara değer)."""
    u = max(0.0, min(1.0, oran)) * (len(iz) - 1)
    j = min(int(u), len(iz) - 2)
    f = u - j
    return (iz[j][0] + (iz[j + 1][0] - iz[j][0]) * f, iz[j][1] + (iz[j + 1][1] - iz[j][1]) * f)


def iskontolu(kosu, gama, k=0):
    """k adımından sonraki iskontolu getiri: R[k+1] + gama R[k+2] + ..."""
    return sum(r * gama ** i for i, r in enumerate(kosu["odul"][k + 1:]))


# ---------- tek eklemli durum düzlemi (sayfa 5-6: Bellman denklemi, dinamik programlama) ----------
# Durum s = (e, w): e = hedef açı - açı (açı hatası, radyan), w = açısal hız. Eklem sınırı bu düzlemde yoktur.
# Ödül: varılan durumun eksi mutlak açı hatası, R = -|e'|.
iz_sut, iz_sat = 16, 12            # ızgara: yatay açı hatası, dikey hız
iz_e, iz_w = 0.4, 2.0              # ızgaranın yarı genişlikleri (radyan, radyan/sn)
tork_secenek = (-8.0, -4.0, 0.0, 4.0, 8.0)


def tek_adim(e, w, m):
    """Tek eklem, sabit m torkuyla bir karar adımı; kos() ile aynı tümlev sırası. Dönen: (e', w')."""
    h = adim_suresi / alt_adim
    for _ in range(alt_adim):
        w += (m - sonum * w) * h
        e -= w * h
    return e, w


def tek_odul(e):
    return -abs(e)


def tek_politika(kp, kd):
    """Oransal politikanın tek eklemli hâli: tork = kp * e - kd * w (kırpılmış)."""
    return lambda e, w: kirp(kp * e - kd * w)


def tek_getiri(pol, e, w, gama, ufuk=200):
    """(e, w) durumundan pol politikasıyla ufuk adım koşup iskontolu getiriyi döner (sürekli durum, ızgarasız)."""
    g, c = 0.0, 1.0
    for _ in range(ufuk):
        e, w = tek_adim(e, w, pol(e, w))
        g += c * tek_odul(e)
        c *= gama
    return g


def iz_merkez(i, j):
    """(i, j) karesinin merkez durumu."""
    return (-iz_e + (i + 0.5) * 2 * iz_e / iz_sut, -iz_w + (j + 0.5) * 2 * iz_w / iz_sat)


def iz_kare(e, w):
    """Durumun düştüğü kare (ızgara dışı en yakın kenar karesine kırpılır)."""
    i = int((e + iz_e) / (2 * iz_e) * iz_sut)
    j = int((w + iz_w) / (2 * iz_w) * iz_sat)
    return (max(0, min(iz_sut - 1, i)), max(0, min(iz_sat - 1, j)))


def iz_ara(v, e, w):
    """Izgara değerlerinden (v[i][j], kare merkezlerinde) çift doğrusal ara değer; ızgara dışı kenara kırpılır."""
    x = (e + iz_e) / (2 * iz_e) * iz_sut - 0.5
    y = (w + iz_w) / (2 * iz_w) * iz_sat - 0.5
    x = max(0.0, min(iz_sut - 1.0, x))
    y = max(0.0, min(iz_sat - 1.0, y))
    i, j = min(int(x), iz_sut - 2), min(int(y), iz_sat - 2)
    fx, fy = x - i, y - j
    return ((1 - fx) * (1 - fy) * v[i][j] + fx * (1 - fy) * v[i + 1][j]
            + (1 - fx) * fy * v[i][j + 1] + fx * fy * v[i + 1][j + 1])


def iz_gecis(pol):
    """Her kare merkezinden pol ile bir adım: g[i][j] = (ödül, e', w')."""
    g = []
    for i in range(iz_sut):
        sira = []
        for j in range(iz_sat):
            e, w = iz_merkez(i, j)
            e2, w2 = tek_adim(e, w, pol(e, w))
            sira.append((tek_odul(e2), e2, w2))
        g.append(sira)
    return g


def iz_supur(v, gecis, gama):
    """Bir Bellman süpürmesi (eşzamanlı): yeni v[i][j] = ödül + gama * v(varılan durum)."""
    return [[gecis[i][j][0] + gama * iz_ara(v, gecis[i][j][1], gecis[i][j][2]) for j in range(iz_sat)]
            for i in range(iz_sut)]


def iz_degerlendir(pol, gama, supurme=80):
    """Sıfırdan başlayıp süpürmeleri uygular; dönen liste[k] = k süpürme sonraki ızgara (k = 0..supurme)."""
    gecis = iz_gecis(pol)
    v = [[0.0] * iz_sat for _ in range(iz_sut)]
    hepsi = [v]
    for _ in range(supurme):
        v = iz_supur(v, gecis, gama)
        hepsi.append(v)
    return hepsi


def iz_acgozlu(v, gama, secenek=tork_secenek):
    """Her karede ödül + gama * v(varılan) değerini en büyük yapan torku seçer; eşitlikte küçük torku tutar."""
    p = []
    for i in range(iz_sut):
        sira = []
        for j in range(iz_sat):
            e, w = iz_merkez(i, j)
            en, sec = None, 0.0
            for m in sorted(secenek, key=abs):
                e2, w2 = tek_adim(e, w, m)
                q = tek_odul(e2) + gama * iz_ara(v, e2, w2)
                if en is None or q > en + 1e-12:
                    en, sec = q, m
            sira.append(sec)
        p.append(sira)
    return p


def iz_politika(p):
    """Kare kare tork tablosunu politikaya çevirir: durumun düştüğü karenin torku."""
    def pol(e, w):
        i, j = iz_kare(e, w)
        return p[i][j]
    return pol


# ---------- sayfa 7-8: modelsiz öğrenme (Monte Carlo, zamansal fark, Q-öğrenme) ----------
# Aynı tek eklemli düzlem. Fark: ajan tek_adim'i (modeli) görmez, yalnız yaşadığı (s, a, R, s') dörtlüsünü görür.
# Geçişe motor gürültüsü eklenir: uygulanan tork = istenen tork + N(0, gurultu); bir karar adımı boyunca sabit.
gurultu = 1.5


def tek_adim_gurultu(e, w, m, r, sigma=None):
    """tek_adim + motor gürültüsü. r: random.Random. Dönen: (e', w')."""
    sigma = gurultu if sigma is None else sigma
    return tek_adim(e, w, m + r.gauss(0.0, sigma))


def mc_getiri(pol, e, w, gama, r, ufuk=200):
    """(e, w) durumundan gürültülü geçişle bir koşu; dönen: iskontolu getiri (Monte Carlo örneği)."""
    g, c = 0.0, 1.0
    for _ in range(ufuk):
        e, w = tek_adim_gurultu(e, w, pol(e, w), r)
        g += c * tek_odul(e)
        c *= gama
    return g


def rastgele_durum(r):
    """Izgaranın kapladığı bölgeden düzgün dağılımlı bir başlangıç durumu."""
    return (r.uniform(-iz_e, iz_e), r.uniform(-iz_w, iz_w))


def td_degerlendir(pol, gama, alfa, bolum, tohum=7, uzunluk=30, kayit=(), izle=(), gozcu=None):
    """Tablolu TD(0): kare başına tek sayı (durum, düştüğü kareyle temsil edilir).

    Her bölüm rastgele durumdan başlar, uzunluk adım sürer. Her adımda
    V[kare(s)] += alfa * (R + gama * V[kare(s')] - V[kare(s)]).
    Dönen: (son tablo, anlık görüntüler {bölüm sayısı: tablo kopyası}, döküm). Döküm: ilk 400 güncelleme
    ve izle listesindeki karelerin bütün güncellemeleri.
    """
    r = random.Random(tohum)
    v = [[0.0] * iz_sat for _ in range(iz_sut)]
    goruntu, dokum = {0: [s[:] for s in v]}, []
    for b in range(1, bolum + 1):
        e, w = rastgele_durum(r)
        for _ in range(uzunluk):
            m = pol(e, w)
            e2, w2 = tek_adim_gurultu(e, w, m, r)
            R = tek_odul(e2)
            i, j = iz_kare(e, w)
            i2, j2 = iz_kare(e2, w2)
            fark = R + gama * v[i2][j2] - v[i][j]
            if gozcu is not None:          # isteğe bağlı gözlemci: güncellemeden önceki tablo ve adım (sayfa 7 klibi)
                gozcu(b, {"e": e, "w": w, "m": m, "e2": e2, "w2": w2, "R": R, "k": (i, j), "k2": (i2, j2),
                          "eski": v[i][j], "v2": v[i2][j2], "fark": fark}, v)
            if len(dokum) < 400 or (i, j) in izle:
                dokum.append({"b": b, "e": e, "w": w, "m": m, "e2": e2, "w2": w2, "R": R, "k": (i, j), "k2": (i2, j2),
                              "eski": v[i][j], "v2": v[i2][j2], "fark": fark, "yeni": v[i][j] + alfa * fark})
            v[i][j] += alfa * fark
            e, w = e2, w2
        if b in kayit:
            goruntu[b] = [s[:] for s in v]
    return v, goruntu, dokum


def q_ogren(gama, alfa, eps, bolum, tohum=11, uzunluk=30, secenek=tork_secenek, kayit=(), izle=(), bas_q=0.0,
            gozcu=None):
    """Tablolu Q-öğrenme, epsilon-açgözlü keşifle. q[i][j][a]: kare (i, j), secenek[a] torku.

    Her adımda: eps olasılıkla rastgele tork, yoksa q'su en büyük tork (eşitlikte küçük mutlak tork).
    q[s][a] += alfa * (R + gama * max_a' q[s'][a'] - q[s][a]).
    Dönen: (son tablo, anlık görüntüler, döküm: ilk 400 güncelleme ve izle listesindeki karelerinkiler).
    """
    r = random.Random(tohum)
    sira = sorted(range(len(secenek)), key=lambda a: abs(secenek[a]))
    q = [[[bas_q] * len(secenek) for _ in range(iz_sat)] for _ in range(iz_sut)]   # bas_q: başlangıç değeri
    goruntu, dokum = {0: [[x[:] for x in s] for s in q]}, []

    def en_iyi(satir):
        en = sira[0]
        for a in sira:
            if satir[a] > satir[en] + 1e-12:
                en = a
        return en

    for b in range(1, bolum + 1):
        e, w = rastgele_durum(r)
        for _ in range(uzunluk):
            i, j = iz_kare(e, w)
            kesif = r.random() < eps
            a = r.randrange(len(secenek)) if kesif else en_iyi(q[i][j])
            e2, w2 = tek_adim_gurultu(e, w, secenek[a], r)
            R = tek_odul(e2)
            i2, j2 = iz_kare(e2, w2)
            hedef_q = R + gama * max(q[i2][j2])
            fark = hedef_q - q[i][j][a]
            if gozcu is not None:          # isteğe bağlı gözlemci: güncellemeden önceki tablo ve adım (sayfa 8 klibi)
                gozcu(b, {"e": e, "w": w, "a": a, "m": secenek[a], "kesif": kesif, "e2": e2, "w2": w2, "R": R,
                          "k": (i, j), "k2": (i2, j2), "eski": q[i][j][a], "maks2": max(q[i2][j2]), "fark": fark}, q)
            if len(dokum) < 400 or (i, j) in izle:
                dokum.append({"b": b, "e": e, "w": w, "a": a, "m": secenek[a], "kesif": kesif, "e2": e2, "w2": w2,
                              "R": R, "k": (i, j), "k2": (i2, j2), "eski": q[i][j][a], "maks2": max(q[i2][j2]),
                              "fark": fark, "yeni": q[i][j][a] + alfa * fark})
            q[i][j][a] += alfa * fark
            e, w = e2, w2
        if b in kayit:
            goruntu[b] = [[x[:] for x in s] for s in q]
    return q, goruntu, dokum


def q_politika(q, secenek=tork_secenek):
    """Q tablosundan açgözlü politika: durumun düştüğü karede q'su en büyük tork (eşitlikte küçük mutlak tork)."""
    sira = sorted(range(len(secenek)), key=lambda a: abs(secenek[a]))

    def pol(e, w):
        i, j = iz_kare(e, w)
        en = sira[0]
        for a in sira:
            if q[i][j][a] > q[i][j][en] + 1e-12:
                en = a
        return secenek[en]
    return pol


def mc_kosu(pol, e, w, gama, r, ufuk=200):
    """mc_getiri ile aynı koşu (aynı rastgele sayı tüketimi); ek olarak yolu da döner. Dönen: (getiri, [(e, w), ...])."""
    g, c, yol = 0.0, 1.0, [(e, w)]
    for _ in range(ufuk):
        e, w = tek_adim_gurultu(e, w, pol(e, w), r)
        yol.append((e, w))
        g += c * tek_odul(e)
        c *= gama
    return g, yol


# ---------- sayfa 9: fonksiyon yaklaşımı (doğrusal, radyal taban tümsekleri, yarı gradyan TD) ----------
# Tablo yerine V̂(s; w) = w · φ(s). φ(s): ızgara üzerine dizilmiş tümsekler (Gauss biçimli) + sabit 1 (yanlılık).
# Deneyim akışı td_degerlendir ile birebir aynıdır (aynı tohum, aynı politika): fark yalnız öğrenicidedir.

def tumsek_merkez(n_e=5, n_w=4):
    """Tümsek merkezleri: açı hatası ekseninde n_e, hız ekseninde n_w eşit aralıklı nokta (ızgaranın kenarları dahil).

    Dönen: (merkez listesi, (σe, σw)); σ iki komşu merkez arası uzaklıktır. Tek merkezli eksende σ = None.
    """
    es = [-iz_e + k * 2 * iz_e / (n_e - 1) for k in range(n_e)] if n_e > 1 else [0.0]
    ws = [-iz_w + k * 2 * iz_w / (n_w - 1) for k in range(n_w)] if n_w > 1 else [0.0]
    se = 2 * iz_e / (n_e - 1) if n_e > 1 else None
    sw = 2 * iz_w / (n_w - 1) if n_w > 1 else None
    return [(a, b) for a in es for b in ws], (se, sw)


def tumsek_ozellik(merkez, genislik, sabit=False):
    """φ(e, w) fonksiyonunu döner: [tümsek_1, ..., tümsek_K] (sabit=True ise başa 1 eklenir);
    tümsek_k = exp(-(Δe²/2σe² + Δw²/2σw²)).

    genislik = (σe, σw). σ = None olan eksen yok sayılır (tümsek o eksende sabittir).
    """
    se, sw = genislik

    def phi(e, w):
        f = [1.0] if sabit else []
        for a, b in merkez:
            u = 0.0 if se is None else (e - a) ** 2 / (2 * se * se)
            v = 0.0 if sw is None else (w - b) ** 2 / (2 * sw * sw)
            f.append(math.exp(-(u + v)))
        return f
    return phi


def lin_deger(agirlik, phi, e, w):
    return sum(a * b for a, b in zip(agirlik, phi(e, w)))


def lin_td(pol, gama, alfa, bolum, phi, tohum=7, uzunluk=30, kayit=(), gozcu=None):
    """Yarı gradyan TD(0), doğrusal V̂(s; w) = w · φ(s).

    Her adımda fark = R + gama V̂(s2) - V̂(s);  w <- w + alfa * fark * φ(s). (V̂(s2) türevlenmez: yarı gradyan.)
    Rastgele sayı tüketimi td_degerlendir ile aynı: aynı tohumda kol aynı yolları yaşar.
    Dönen: (son ağırlıklar, anlık görüntüler {bölüm: ağırlık kopyası}).
    gozcu(b, adim, agirlik): güncellemeden önce çağrılır.
    """
    r = random.Random(tohum)
    n = len(phi(0.0, 0.0))
    a = [0.0] * n
    goruntu = {0: a[:]}
    for b in range(1, bolum + 1):
        e, w = rastgele_durum(r)
        for _ in range(uzunluk):
            m = pol(e, w)
            e2, w2 = tek_adim_gurultu(e, w, m, r)
            R = tek_odul(e2)
            f, f2 = phi(e, w), phi(e2, w2)
            v, v2 = sum(x * y for x, y in zip(a, f)), sum(x * y for x, y in zip(a, f2))
            fark = R + gama * v2 - v
            if gozcu is not None:
                gozcu(b, {"e": e, "w": w, "m": m, "e2": e2, "w2": w2, "R": R, "f": f, "f2": f2, "v": v, "v2": v2,
                          "fark": fark}, a)
            for k in range(n):
                a[k] += alfa * fark * f[k]
            e, w = e2, w2
        if b in kayit:
            goruntu[b] = a[:]
    return a, goruntu


def lin_izgara(agirlik, phi):
    """Doğrusal yaklaşımın kare merkezlerindeki değerleri (v[i][j]), yüzey çizimi ve karşılaştırma için."""
    return [[lin_deger(agirlik, phi, *iz_merkez(i, j)) for j in range(iz_sat)] for i in range(iz_sut)]


def ort_mutlak_fark(v, u):
    return sum(abs(v[i][j] - u[i][j]) for i in range(iz_sut) for j in range(iz_sat)) / (iz_sut * iz_sat)


# ---------- sayfa 10: sinir ağıyla Q (numpy ile elle yazılmış küçük çok katmanlı ağ) ----------
# Giriş (e/iz_e, w/iz_w); iki gizli katman, ReLU; çıkış her tork seçeneği için bir Q sayısı.
# Kayıp: (1/2) (y - Q(s, a))^2;  y = R + gama max_a2 Q_hedef(s2, a2).  Ağırlıklar Adam ile itilir.

def _np():
    import numpy
    return numpy


class Ag:
    """Tam bağlı ağ: katman = [2, 32, 32, 5]. ReLU gizli katmanlarda, çıkış doğrusal."""

    def __init__(self, katman=(2, 32, 32, 5), tohum=0):
        np = _np()
        g = np.random.RandomState(tohum)
        self.W, self.b = [], []
        for n0, n1 in zip(katman[:-1], katman[1:]):
            self.W.append(g.randn(n0, n1) * math.sqrt(2.0 / n0) * (0.5 if n1 == katman[-1] else 1.0))
            self.b.append(np.zeros(n1))
        self.m = [np.zeros_like(x) for x in self.W + self.b]
        self.v = [np.zeros_like(x) for x in self.W + self.b]
        self.t = 0

    def kopya(self):
        y = Ag.__new__(Ag)
        y.W = [x.copy() for x in self.W]
        y.b = [x.copy() for x in self.b]
        y.m = [x.copy() for x in self.m]
        y.v = [x.copy() for x in self.v]
        y.t = self.t
        return y

    def sayi(self):
        return sum(x.size for x in self.W + self.b)

    def ileri(self, x, sakla=False):
        np = _np()
        h, ara = x, [x]
        for k, (W, b) in enumerate(zip(self.W, self.b)):
            z = h @ W + b
            h = z if k == len(self.W) - 1 else np.maximum(z, 0.0)
            ara.append(h)
        return (h, ara) if sakla else h

    def gradyan(self, ara, dq):
        """dq: kaybın çıkışa göre türevi (satır başına). Dönen: (dW listesi, db listesi)."""
        dW, db = [None] * len(self.W), [None] * len(self.W)
        d = dq
        for k in range(len(self.W) - 1, -1, -1):
            dW[k] = ara[k].T @ d
            db[k] = d.sum(axis=0)
            if k > 0:
                d = (d @ self.W[k].T) * (ara[k] > 0)
        return dW, db

    def adam(self, dW, db, oran=1e-3, b1=0.9, b2=0.999, eps=1e-8):
        np = _np()
        self.t += 1
        params, grads = self.W + self.b, dW + db
        for k, (p, g) in enumerate(zip(params, grads)):
            self.m[k] = b1 * self.m[k] + (1 - b1) * g
            self.v[k] = b2 * self.v[k] + (1 - b2) * g * g
            mh = self.m[k] / (1 - b1 ** self.t)
            vh = self.v[k] / (1 - b2 ** self.t)
            p -= oran * mh / (np.sqrt(vh) + eps)

    def sgd(self, dW, db, oran):
        for p, g in zip(self.W + self.b, dW + db):
            p -= oran * g


def ag_giris(e, w):
    return [e / iz_e, w / iz_w]


def ag_q(ag, e, w):
    np = _np()
    return ag.ileri(np.array([ag_giris(e, w)]))[0]


def ag_izgara(ag):
    """Ağın kare merkezlerindeki Q satırları: q[i][j] = 5 sayılık liste."""
    np = _np()
    x = np.array([ag_giris(*iz_merkez(i, j)) for i in range(iz_sut) for j in range(iz_sat)])
    q = ag.ileri(x)
    return [[[float(t) for t in q[i * iz_sat + j]] for j in range(iz_sat)] for i in range(iz_sut)]


def ag_politika(ag, secenek=tork_secenek):
    """Ağdan açgözlü politika (sürekli durum; ızgara yok). Eşitlikte küçük mutlak tork."""
    sira = sorted(range(len(secenek)), key=lambda a: abs(secenek[a]))

    def pol(e, w):
        q = ag_q(ag, e, w)
        en = sira[0]
        for a in sira:
            if q[a] > q[en] + 1e-12:
                en = a
        return secenek[en]
    return pol


def dqn_ogren(gama, bolum, tohum=3, uzunluk=30, eps=0.1, tekrar=True, hedef_ag=True, yigin=32, bellek=20000,
              hedef_aralik=500, oran=1e-3, katman=(2, 32, 32, 5), secenek=tork_secenek, kayit=(), olcer=None,
              gozcu=None):
    """Sinir ağıyla Q-öğrenme. Her adımda bir yığın (yigin geçiş) üzerinde bir Adam adımı.

    tekrar=True: yığın, son `bellek` geçişlik deneyim belleğinden rastgele seçilir (deneyim tekrarı).
    tekrar=False: yığın, son `yigin` ardışık geçiştir (birbirine bağımlı adımlar).
    hedef_ag=True: y'deki max, hedef_aralik adımda bir kopyalanan dondurulmuş ağdan okunur.
    hedef_ag=False: y, güncellenen ağın kendisinden okunur.
    olcer(b, ag): kayit listesindeki bölümlerin sonunda çağrılır, dönüşü sonuçlara yazılır.
    gozcu(b, adim, ag, hedef, yigin verisi): güncellemeden önce çağrılır.
    Dönen: (ağ, {bölüm: olcer sonucu}, {bölüm: ağ kopyası}).
    """
    np = _np()
    r = random.Random(tohum)
    g = np.random.RandomState(tohum + 1000)
    ag = Ag(katman, tohum)
    hedef = ag.kopya() if hedef_ag else ag
    sira = sorted(range(len(secenek)), key=lambda a: abs(secenek[a]))
    S = np.zeros((bellek, 2))
    A = np.zeros(bellek, dtype=int)
    Rr = np.zeros(bellek)
    S2 = np.zeros((bellek, 2))
    dolu, yaz, adim = 0, 0, 0
    olcum, kopyalar = {}, {}
    if 0 in kayit:
        if olcer is not None:
            olcum[0] = olcer(0, ag)
        kopyalar[0] = ag.kopya()
    for b in range(1, bolum + 1):
        e, w = rastgele_durum(r)
        for _ in range(uzunluk):
            if r.random() < eps:
                a = r.randrange(len(secenek))
            else:
                q = ag.ileri(np.array([ag_giris(e, w)]))[0]
                a = sira[0]
                for k in sira:
                    if q[k] > q[a] + 1e-12:
                        a = k
            e2, w2 = tek_adim_gurultu(e, w, secenek[a], r)
            R = tek_odul(e2)
            S[yaz] = ag_giris(e, w)
            A[yaz] = a
            Rr[yaz] = R
            S2[yaz] = ag_giris(e2, w2)
            yaz = (yaz + 1) % bellek
            dolu = min(dolu + 1, bellek)
            adim += 1
            if dolu >= yigin:
                if tekrar:
                    idx = g.randint(0, dolu, size=yigin)
                else:
                    idx = np.array([(yaz - 1 - k) % bellek for k in range(yigin)])
                qs, ara = ag.ileri(S[idx], sakla=True)
                y = Rr[idx] + gama * hedef.ileri(S2[idx]).max(axis=1)
                dq = np.zeros_like(qs)
                sec = qs[np.arange(yigin), A[idx]]
                dq[np.arange(yigin), A[idx]] = (sec - y) / yigin
                if gozcu is not None:
                    gozcu(b, adim, ag, hedef, {"e": e, "w": w, "a": a, "e2": e2, "w2": w2, "R": R})
                dW, db = ag.gradyan(ara, dq)
                ag.adam(dW, db, oran)
            if hedef_ag and adim % hedef_aralik == 0:
                hedef = ag.kopya()
            e, w = e2, w2
        if b in kayit:
            if olcer is not None:
                olcum[b] = olcer(b, ag)
            kopyalar[b] = ag.kopya()
    return ag, olcum, kopyalar
