"""Çıkmış soru filmi yardımcıları (MAT 471E, 2026-11-26). Her soru dosyası `from yardim import *` ile başlar.

Soru sınıfı: adım adım çözüm kalıbı. adim(nesne, cümle1, cümle2, ...) nesneyi ilk cümleyle birlikte getirir,
kalan cümleleri sırayla alt banda yazar. sutun(...) satırları sola hizalı alt alta dizer ve alana sığdırır.
"""
from decimal import Decimal, ROUND_HALF_UP

from stil import *


def kisa(x):
    """Sayıyı en çok iki basamakla, gereksiz sıfırsız, virgüllü LaTeX metnine çevirir."""
    return ("%.2f" % x).rstrip("0").rstrip(".").replace(".", "{,}")


def yuv(x, basamak=2):
    """Yarım-yukarı yuvarlama (0,375 -> 0,38; -0,125 -> -0,13), virgüllü LaTeX metni."""
    q = Decimal(1).scaleb(-basamak)
    return str(Decimal(repr(round(float(x), 10))).quantize(q, rounding=ROUND_HALF_UP)).replace(".", "{,}")


def sar(s, sinir=70):
    """Uzun anlatım cümlesini ortaya en yakın boşluktan iki satıra böler."""
    if "\n" in s or len(s) <= sinir:
        return s
    orta = len(s) // 2
    sol = s.rfind(" ", 0, orta + 1)
    sag = s.find(" ", orta)
    if sol == -1 and sag == -1:
        return s
    if sag == -1 or (sol != -1 and orta - sol <= sag - orta):
        k = sol
    else:
        k = sag
    return s[:k] + "\n" + s[k + 1:]


def sigdir(m, gen=None, yuk=None):
    if gen and m.width > gen:
        m.scale_to_fit_width(gen)
    if yuk and m.height > yuk:
        m.scale_to_fit_height(yuk)
    return m


def sutun(*m, sol=-6.3, ust=2.7, aralik=0.32, gen=12.6, yuk=5.0):
    """Satırları alt alta, sola hizalı dizer; sol-üst köşesi (sol, ust). Alanı aşarsa küçültür."""
    for x in m:
        sigdir(x, gen)
    g = VGroup(*m).arrange(DOWN, buff=aralik, aligned_edge=LEFT)
    sigdir(g, gen, yuk)
    g.move_to([sol, ust, 0], aligned_edge=UL)
    return g


def yf(etiket, tex, renk=INK, boy=34, yboy=24, yrenk=None):
    """Türkçe etiket + formül, yan yana."""
    return VGroup(yazi(etiket, yboy, yrenk or renk), formul(tex, boy=boy, renk=renk)).arrange(RIGHT, buff=0.22)


def fy(tex, aciklama, renk=INK, boy=34, yboy=21):
    """Formül + sağında soluk Türkçe not."""
    return VGroup(formul(tex, boy=boy, renk=renk), yazi(aciklama, yboy, DIM)).arrange(RIGHT, buff=0.32)


class Soru(Bolum):
    def anlat(self, metin, bekle=None, renk=INK, boy=25):
        return super().anlat(sar(metin), bekle, renk, boy)

    def adim(self, m, *cumle, sure=1.0, ek=()):
        """m ekrana gelirken ilk cümle alt bantta; sonra kalan cümleler sırayla."""
        if cumle:
            self.anlat(cumle[0], bekle=0)
        anims = list(ek)
        if m is not None:
            anims.insert(0, Write(m) if isinstance(m, MathTex) else FadeIn(m, shift=UP * 0.12))
        if anims:
            self.play(*anims, run_time=sure)
        if cumle:
            self.wait(max(1.1, len(cumle[0]) / 17.0 - (sure * 0.6 if anims else 0)))
        for c in cumle[1:]:
            self.anlat(c)

    def soyle(self, *cumle):
        for c in cumle:
            self.anlat(c)

    def sil(self, *m, sure=0.5):
        m = [x for x in m if x is not None]
        if m:
            self.play(*[FadeOut(x) for x in m], run_time=sure)

    def cerceve(self, m, renk=TURUNCU, sure=0.6):
        k = kutu(m, renk)
        self.play(Create(k), run_time=sure)
        return k
