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
