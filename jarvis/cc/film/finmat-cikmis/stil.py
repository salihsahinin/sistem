"""Ortak stil ve yardımcılar (MAT 471E finansal matematik filmi v1, hafta 1-5).

Her bölüm dosyası `from stil import *` ile başlar; renk, yazı tipi, ağaç çizimi ve anlatım
yardımcılarını buradan alır, yeniden tanımlamaz.

Çerçeve: 1280x720, 30 kare/sn; sahne alanı x [-7.1, 7.1], y [-4, 4].
Güvenli alan: x [-6.5, 6.5], y [-2.45, 2.75]. Üst satır (y = 3.45) başlığa, alt bant (y = -3.05)
anlatım cümlesine, en alt satır (y = -3.75) damgaya ayrılmıştır; oralara başka nesne koyma.
"""
import math
import os
from math import comb, exp, log, sqrt

import numpy as np
from manim import *

KOK = os.path.dirname(os.path.abspath(__file__))
BOLUM_SAYISI = 4

# ---------- palet (film boyunca anlam sabittir) ----------
BG = "#101418"        # arka plan
INK = "#ECE6D8"       # gövde metni ve formül
DIM = "#8E99A6"       # ikincil metin
MAVI = "#58C4DD"      # hisse senedi S (riskli varlık)
SARI = "#F4D35E"      # tahvil A, faiz r (risksiz varlık)
YESIL = "#83C167"     # yukarı hareket u, kazanç
KIRMIZI = "#FC6255"   # aşağı hareket d, kayıp, hata
MOR = "#C59BF0"       # olasılık p, p*
TURUNCU = "#FF9F5A"   # vurgu, sonuç kutusu
CIZGI = "#66788A"     # ince çizgi, ağaç dalı


def yazi(s, boy=24, renk=INK, kalin=False, egik=False):
    """Türkçe düz metin. Türkçe sözcük MathTex içine yazılmaz; bunu kullan."""
    return Text(s, font="Segoe UI", font_size=boy, color=renk,
                weight=BOLD if kalin else NORMAL, slant=ITALIC if egik else NORMAL)


def formul(*s, boy=38, renk=INK, **kw):
    """LaTeX formül. Birden çok parça verirsen parçalar ayrı indekslenir (TransformMatchingTex için)."""
    return MathTex(*s, font_size=boy, color=renk, **kw)


def sayi(x, basamak=2):
    """Sayıyı Türkçe ondalık virgülle metne çevirir (ekranda gösterim için)."""
    return ("%.*f" % (basamak, x)).replace(".", "{,}")


def sayi_d(x, basamak=2):
    """yazi() içinde kullanmak için virgüllü düz metin."""
    return ("%.*f" % (basamak, x)).replace(".", ",")


def kutu(m, renk=TURUNCU, pay=0.18):
    """Sonuç çerçevesi."""
    return SurroundingRectangle(m, color=renk, buff=pay, corner_radius=0.08, stroke_width=2.5)


def etiketli(tex_ya_da_mobj, aciklama, renk=INK, boy=20, yon=DOWN):
    """Formülün altına (ya da yanına) kısa Türkçe açıklama koyar; VGroup(formül, açıklama) döner."""
    m = formul(tex_ya_da_mobj, renk=renk) if isinstance(tex_ya_da_mobj, str) else tex_ya_da_mobj
    a = yazi(aciklama, boy, DIM).next_to(m, yon, buff=0.15)
    return VGroup(m, a)


class Agac(VGroup):
    """Binom ağacı.

    seviyeler: düzey listesi; her düzey o adımdaki düğüm etiketlerinin listesi (yukarıdan aşağı).
      birlesen=True  -> düzey n'de n+1 düğüm (yukarı-aşağı = aşağı-yukarı aynı düğüm).
      birlesen=False -> düzey n'de 2^n düğüm (tam ikili ağaç; senaryo ağacı).
    Etiket sayı ise iki basamağa kadar yazılır; str ise LaTeX olarak işlenir.

    Erişim:
      a.dugum[n][i]          -> düğüm etiketi (MathTex)
      a.dal[(n, i, "u")]     -> (n, i) düğümünden yukarı giden çizgi; "d" aşağı giden
      a.dal_etiket(n, i, "u", r"p")  -> dalın üstüne küçük etiket üretir (sahneye sen eklersin)
      a.duzey(n)             -> o düzeydeki düğümler + oraya gelen dallar (VGroup; adım adım göstermek için)
    """

    def __init__(self, seviyeler, birlesen=True, dx=2.6, dy=1.15, boy=30, renk=INK, dal_renk=CIZGI, **kw):
        super().__init__(**kw)
        self.birlesen = birlesen
        self.dugum = []
        self.dal = {}
        N = len(seviyeler) - 1
        self._konum = {}
        for n, sev in enumerate(seviyeler):
            satir = []
            for i, e in enumerate(sev):
                if birlesen:
                    y = (n / 2 - i) * dy
                else:
                    blok = dy * (2 ** (N - n))
                    y = ((2 ** n - 1) / 2 - i) * blok / 1.0
                    y = y * (1.0 if N <= 2 else 0.8)
                p = np.array([n * dx, y, 0.0])
                self._konum[(n, i)] = p
                if isinstance(e, (int, float)):
                    t = ("%.2f" % e).rstrip("0").rstrip(".").replace(".", "{,}")
                else:
                    t = e
                m = MathTex(t, font_size=boy, color=renk).move_to(p)
                satir.append(m)
            self.dugum.append(satir)
        for n in range(N):
            for i in range(len(seviyeler[n])):
                cocuk = (i, i + 1) if birlesen else (2 * i, 2 * i + 1)
                for yon, j in zip("ud", cocuk):
                    a, b = self.dugum[n][i], self.dugum[n + 1][j]
                    bas = a.get_right() + RIGHT * 0.12
                    son = b.get_left() + LEFT * 0.12
                    self.dal[(n, i, yon)] = Line(bas, son, color=dal_renk, stroke_width=2.5)
        for s in self.dugum:
            self.add(*s)
        self.add(*self.dal.values())

    def duzey(self, n):
        g = VGroup(*self.dugum[n])
        if n > 0:
            g.add(*[v for (m, i, y), v in self.dal.items() if m == n - 1])
        return g

    def dal_etiket(self, n, i, yon, tex, boy=26, renk=MOR):
        c = self.dal[(n, i, yon)]
        m = MathTex(tex, font_size=boy, color=renk)
        m.move_to(c.get_center() + (UP if yon == "u" else DOWN) * 0.3)
        return m


class Bolum(Scene):
    """Her bölüm bundan türer. NO, BASLIK, HAFTA alanlarını doldur ve govde() yaz."""
    NO = 0
    BASLIK = ""
    HAFTA = ""  # örn. "hafta 1" ya da "çıkmış soru"

    def construct(self):
        self.camera.background_color = BG
        self._alt = None
        self.ust = yazi("Soru %d · %s" % (self.NO, self.BASLIK), 24, DIM, True).move_to([0, 3.45, 0])
        damga = yazi("MAT 471E · çıkmış soru filmi · %s · soru %d / %d" % (self.HAFTA, self.NO, BOLUM_SAYISI),
                     13, "#5F6B78").move_to([0, -3.75, 0])
        self.sabit = VGroup(self.ust, damga)
        self.add(damga)
        self.play(FadeIn(self.ust, shift=DOWN * 0.2), run_time=0.6)
        self.govde()
        self.wait(1.0)

    def anlat(self, metin, bekle=None, renk=INK, boy=25):
        """Alt banttaki anlatım cümlesini değiştirir ve okuma süresi kadar bekler.

        metin en çok iki satır olabilir (satır sonu için "\\n"); her satır en çok 78 karakter.
        bekle verilmezse süre uzunluktan hesaplanır (en az 2.4 sn). bekle=0 verirsen beklemez;
        o durumda cümle ekrandayken kendi animasyonunu oynatıp sonra self.wait ile tamamla.
        """
        yeni = VGroup(*[yazi(satir, boy, renk) for satir in metin.split("\n")]).arrange(DOWN, buff=0.13)
        if yeni.width > 12.6:
            yeni.scale_to_fit_width(12.6)
        yeni.move_to([0, -3.05, 0])
        if self._alt is None:
            self.play(FadeIn(yeni, shift=UP * 0.15), run_time=0.4)
        else:
            # sırayla: eski cümle sönmeden yenisi belirmez (üst üste binen iki cümle okunmuyordu)
            self.play(FadeOut(self._alt), run_time=0.12)
            self.play(FadeIn(yeni, shift=UP * 0.08), run_time=0.22)
        self._alt = yeni
        if bekle is None:
            bekle = max(1.8, len(metin.replace("\n", " ")) / 17.0)
        if bekle > 0:
            self.wait(bekle)
        return yeni

    def temizle(self, *kalsin, sure=0.6):
        """Başlık, damga, anlatım cümlesi ve `kalsin` dışındaki her şeyi söndürür."""
        tut = set(self.sabit.family_members_with_points())
        if self._alt is not None:
            tut |= set(self._alt.family_members_with_points())
        for k in kalsin:
            tut |= set(k.family_members_with_points())
        git = [m for m in self.mobjects
               if not (set(m.family_members_with_points()) & tut) and m not in (self.ust, self._alt)]
        if git:
            self.play(*[FadeOut(m) for m in git], run_time=sure)


# ---------- binom modeli hesap yardımcıları (ekrandaki her sayı bunlardan ya da doğrudan aritmetikten gelir) ----------

def binom_degerler(S0, u, d, n):
    """n. adımdaki fiyatlar, yukarıdan aşağı: i = n, n-1, ..., 0 yukarı hareket."""
    return [S0 * (1 + u) ** i * (1 + d) ** (n - i) for i in range(n, -1, -1)]


def binom_agac_seviyeleri(S0, u, d, N):
    return [binom_degerler(S0, u, d, n) for n in range(N + 1)]


def binom_olasiliklar(p, n):
    """binom_degerler ile aynı sırada olasılıklar."""
    return [comb(n, i) * p ** i * (1 - p) ** (n - i) for i in range(n, -1, -1)]


def risk_notr(u, d, r):
    return (r - d) / (u - d)


# ---------- "nereden geliyor?" türetme bloğu (anlatım v2) ----------

class Turetme(VGroup):
    """Bir formülün nereden geldiğini adım adım gösteren blok.

    Kullanım:
        t = Turetme(formul(...), formul(...), formul(...))   # satırlar yukarıdan aşağı, sola hizalı
        t.move_to([0, 0.1, 0])                                # gerekirse t.scale_to_fit_width(12)
        self.play(FadeIn(t.cubuk), FadeIn(t.etiket))
        self.play(Write(t.satir[0])); ...                     # satırları anlatımla eşleyerek tek tek getir
    Görünüm film boyunca sabittir: solda ince turuncu çubuk, üstte eğik "nereden geliyor?" etiketi.
    Satır olarak yazi(...) da verilebilir (kısa Türkçe not için).
    """

    def __init__(self, *satirlar, baslik="nereden geliyor?", aralik=0.42, **kw):
        super().__init__(**kw)
        self.satir = list(satirlar)
        govde = VGroup(*self.satir).arrange(DOWN, buff=aralik, aligned_edge=LEFT)
        self.etiket = yazi(baslik, 24, TURUNCU, egik=True)
        self.etiket.next_to(govde, UP, buff=0.32, aligned_edge=LEFT)
        ic = VGroup(self.etiket, govde)
        self.cubuk = Line(ic.get_corner(UL) + LEFT * 0.28, ic.get_corner(DL) + LEFT * 0.28,
                          color=TURUNCU, stroke_width=4)
        self.add(self.cubuk, self.etiket, govde)
