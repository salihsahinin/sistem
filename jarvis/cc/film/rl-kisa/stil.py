"""Ortak stil (pekiştirmeli öğrenme kısa filmleri; her sayfa anlatımına eşlik eden 1-2 dakikalık parça).

Her bölüm dosyası `from stil import *` ile başlar.
Çerçeve 1280x720, 30 kare/sn; sahne alanı x [-7.1, 7.1], y [-4, 4].
Güvenli alan x [-6.6, 6.6], y [-2.45, 2.75]. Üst satır (y = 3.45) başlık, alt bant (y = -3.05) anlatım
cümlesi, en alt satır (y = -3.75) damga; oralara başka nesne konmaz.
"""
import math

import numpy as np
from manim import *

# palet (film boyunca anlam sabittir)
zemin_rengi = "#101418"
ink = "#ECE6D8"       # gövde metni, kol
dim = "#8E99A6"       # ikincil metin
mavi = "#58C4DD"      # durum
yesil = "#83C167"     # eylem
sari = "#F4D35E"      # ödül, hedef
kirmizi = "#FC6255"   # uzaklık, hata
turuncu = "#FF9F5A"   # vurgu, sonuç
cizgi = "#66788A"     # ince çizgi, kutu kenarı


def yazi(s, boy=24, renk=ink, kalin=False):
    """Türkçe düz metin."""
    return Text(s, font="Segoe UI", font_size=boy, color=renk, weight=BOLD if kalin else NORMAL)


def virgullu(x, basamak=2, isaret=False):
    """Sayıyı Türkçe ondalık virgül ve gerçek eksi işaretiyle metne çevirir."""
    if round(x, basamak) == 0:
        x = 0.0
    s = ("%+.*f" if isaret else "%.*f") % (basamak, x)
    return s.replace("-", "−").replace(".", ",")


def sar(s, sinir=72):
    """Uzun anlatım cümlesini ortaya en yakın boşluktan iki satıra böler."""
    if "\n" in s or len(s) <= sinir:
        return s
    orta = len(s) // 2
    sol = s.rfind(" ", 0, orta + 1)
    sag = s.find(" ", orta)
    if sol == -1 and sag == -1:
        return s
    k = sol if (sag == -1 or (sol != -1 and orta - sol <= sag - orta)) else sag
    return s[:k] + "\n" + s[k + 1:]


class Kisa(Scene):
    """Her kısa film bundan türer. no, baslik alanlarını doldur ve govde() yaz."""
    no = 0
    baslik = ""
    dizi = "Pekiştirmeli öğrenme"

    def construct(self):
        self.camera.background_color = zemin_rengi
        self._alt = None
        ust = yazi("%s · sayfa %d · %s" % (self.dizi, self.no, self.baslik), 24, dim, True).move_to([0, 3.45, 0])
        damga = yazi("kısa film · iki eklemli kol üzerinde · sade benzetim", 13, "#5F6B78").move_to([0, -3.75, 0])
        self.add(damga)
        self.play(FadeIn(ust, shift=DOWN * 0.2), run_time=0.6)
        self.govde()
        self.wait(1.5)

    def anlat(self, metin, bekle=None, renk=ink, boy=25):
        """Alt banttaki cümleyi değiştirir, okuma süresi kadar bekler. bekle=0: beklemez."""
        metin = sar(metin)
        yeni = VGroup(*[yazi(satir, boy, renk) for satir in metin.split("\n")]).arrange(DOWN, buff=0.13)
        if yeni.width > 12.6:
            yeni.scale_to_fit_width(12.6)
        yeni.move_to([0, -3.05, 0])
        if self._alt is None:
            self.play(FadeIn(yeni, shift=UP * 0.15), run_time=0.4)
        else:
            self.play(FadeOut(self._alt), run_time=0.12)
            self.play(FadeIn(yeni, shift=UP * 0.08), run_time=0.22)
        self._alt = yeni
        if bekle is None:
            bekle = max(1.8, len(metin.replace("\n", " ")) / 17.0)
        if bekle > 0:
            self.wait(bekle)
        return yeni


class Kisa3B(ThreeDScene):
    """Üç boyutlu sahneler için Kisa'nın eşi: başlık, damga ve alt bant ekrana sabitlenir (kamera dönse de kımıldamaz).

    no, baslik alanlarını doldur ve govde() yaz. Kamerayı govde() içinde set_camera_orientation ile kur.
    """
    no = 0
    baslik = ""
    dizi = "Pekiştirmeli öğrenme"

    def construct(self):
        self.camera.background_color = zemin_rengi
        self._alt = None
        ust = yazi("%s · sayfa %d · %s" % (self.dizi, self.no, self.baslik), 24, dim, True).move_to([0, 3.45, 0])
        damga = yazi("kısa film · iki eklemli kol üzerinde · sade benzetim", 13, "#5F6B78").move_to([0, -3.75, 0])
        self.add_fixed_in_frame_mobjects(damga, ust)
        self.remove(ust)
        self.play(FadeIn(ust), run_time=0.6)
        self.govde()
        self.wait(1.5)

    def sabit(self, *mobs):
        """Ekrana sabit (kameradan bağımsız) nesne ekler; FadeIn ile göstermek için önce bunu çağır, sonra remove."""
        self.add_fixed_in_frame_mobjects(*mobs)
        self.remove(*mobs)
        return mobs[0] if len(mobs) == 1 else VGroup(*mobs)

    def anlat(self, metin, bekle=None, renk=ink, boy=25):
        """Kisa.anlat ile aynı davranış, ekrana sabit."""
        metin = sar(metin)
        yeni = VGroup(*[yazi(satir, boy, renk) for satir in metin.split("\n")]).arrange(DOWN, buff=0.13)
        if yeni.width > 12.6:
            yeni.scale_to_fit_width(12.6)
        yeni.move_to([0, -3.05, 0])
        yeni.add_to_back(BackgroundRectangle(yeni, color=zemin_rengi, fill_opacity=0.85, buff=0.08))
        self.sabit(yeni)
        if self._alt is None:
            self.play(FadeIn(yeni), run_time=0.4)
        else:
            self.play(FadeOut(self._alt), run_time=0.12)
            self.play(FadeIn(yeni), run_time=0.22)
        self._alt = yeni
        if bekle is None:
            bekle = max(1.8, len(metin.replace("\n", " ")) / 17.0)
        if bekle > 0:
            self.wait(bekle)
        return yeni
