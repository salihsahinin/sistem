"""Ortak stil ve yardımcılar (faz uzayı filmi v1). Her bölüm dosyası bunu içe aktarır.

Kural: bölüm dosyası renk, yazı tipi ve sarkaç denklemini buradan alır; yeniden tanımlamaz.
Çerçeve: 1280x720, 30 kare/sn; Manim sahne alanı x [-7.1, 7.1], y [-4, 4].
Güvenli alan: x [-6.5, 6.5], y [-3.3, 3.2]. Alt damga y = -3.7 satırını kullanır; oraya metin koyma.
"""
import math
import os

import numpy as np
from manim import *

KOK = os.path.dirname(os.path.abspath(__file__))

BG = "#070A0F"
INK = "#E8E2D7"
DIM = "#9BA7B4"
CYAN = "#86D8FF"
GREEN = "#6EE7A8"
RED = "#FF6B6B"
AMBER = "#F5C86B"
SLAB = "#243447"
PANEL = "#0B1016"


def yazi(s, boy=22, renk=INK, kalin=False):
    """Türkçe metin. Formül için MathTex kullan (LaTeX kurulu)."""
    return Text(s, font="Consolas", font_size=boy, color=renk, weight=BOLD if kalin else NORMAL)


def formul(s, boy=34, renk=INK):
    return MathTex(s, font_size=boy, color=renk)


class Bolum(Scene):
    """Her bölüm bundan türer. NO ve BASLIK sınıf alanlarını doldur, govde() yaz."""
    NO = 0
    BASLIK = ""

    def construct(self):
        self.camera.background_color = BG
        self.ust = yazi("%d · %s" % (self.NO, self.BASLIK), 26, CYAN, True).to_edge(UP, buff=0.35)
        damga = yazi("faz uzayı · sıfırdan · bölüm %d / 5" % self.NO, 13, "#778492").to_edge(DOWN, buff=0.25)
        self.add(damga)
        self.play(FadeIn(self.ust), run_time=0.5)
        self.govde()
        self.wait(0.6)

    def altyazi(self, metin, renk=INK, eski=None, boy=20):
        """Ekranın altında tek satır anlatım (y = -3.0). Eski altyazıyı verirsen değiştirir."""
        yeni = yazi(metin, boy, renk).move_to([0, -3.0, 0])
        if eski is None:
            self.play(FadeIn(yeni), run_time=0.4)
        else:
            self.play(FadeOut(eski), FadeIn(yeni), run_time=0.4)
        return yeni


# ---------- sarkaç fiziği (birimsiz: g/L = 1) ----------
def turev(d, surtunme=0.0):
    """Durum d = (theta, omega). theta' = omega, omega' = -sin(theta) - surtunme*omega."""
    th, om = d
    return np.array([om, -math.sin(th) - surtunme * om])


def cozum(th0, om0, sure, dt=1 / 60, surtunme=0.0):
    """RK4 ile deterministik çözüm. Dönen dizi: satır = (t, theta, omega)."""
    d = np.array([th0, om0], dtype=float)
    cikti = [(0.0, d[0], d[1])]
    n = int(round(sure / dt))
    for i in range(n):
        k1 = turev(d, surtunme)
        k2 = turev(d + dt / 2 * k1, surtunme)
        k3 = turev(d + dt / 2 * k2, surtunme)
        k4 = turev(d + dt * k3, surtunme)
        d = d + dt / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
        cikti.append(((i + 1) * dt, d[0], d[1]))
    return np.array(cikti)


def sarkac(theta, mil=None, boy=2.2, renk=AMBER):
    """Açısı theta (radyan, düşeyden) olan sarkaç çizimi. mil = askı noktası."""
    mil = np.array([0, 1.5, 0]) if mil is None else np.array(mil, dtype=float)
    uc = mil + boy * np.array([math.sin(theta), -math.cos(theta), 0])
    return VGroup(
        Line(mil + LEFT * 0.5, mil + RIGHT * 0.5, color=DIM, stroke_width=4),
        Line(mil, uc, color=INK, stroke_width=3),
        Dot(uc, radius=0.16, color=renk),
    )


def faz_eksen(x_ar=(-3.6, 3.6, 1), y_ar=(-2.6, 2.6, 1), gen=5.6, yuk=4.2, x_ad=r"\theta", y_ad=r"\omega"):
    """Faz düzlemi eksenleri: yatay konum (theta), düşey hız (omega)."""
    ek = Axes(x_range=list(x_ar), y_range=list(y_ar), x_length=gen, y_length=yuk,
              axis_config={"color": DIM, "stroke_width": 2, "include_ticks": True, "tick_size": 0.05},
              tips=False)
    et = VGroup(formul(x_ad, 30, CYAN).next_to(ek.x_axis.get_end(), DOWN, buff=0.15),
                formul(y_ad, 30, CYAN).next_to(ek.y_axis.get_end(), LEFT, buff=0.15))
    return ek, et
