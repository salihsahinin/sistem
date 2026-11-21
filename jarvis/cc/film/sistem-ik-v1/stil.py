"""Ortak stil ve yardımcılar (Sistem tanıtım filmi v1 (İK sunumu)). Her bölüm dosyası bunu içe aktarır.

Kural: bölüm dosyası renk, yazı tipi ve olguları (kaynak/olgular.json) buradan alır; yeniden tanımlamaz.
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
        damga = yazi("sistem nasıl çalışır · bölüm %d / 10" % self.NO, 13, "#778492").to_edge(DOWN, buff=0.25)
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


def tablo(sutunlar, satirlar, boy=18, hucre_gen=1.5, hucre_yuk=0.42, baslik_renk=CYAN):
    """Basit tablo: sutunlar = başlık listesi, satirlar = metin listelerinin listesi. Dönen VGroup; [0] başlık satırı,
    [i+1] i. veri satırı; her satır hücre metinlerinin VGroup'u."""
    g = VGroup()
    for si, satir in enumerate([sutunlar] + satirlar):
        sg = VGroup()
        for ci, h in enumerate(satir):
            t = yazi(str(h), boy, baslik_renk if si == 0 else INK, si == 0)
            t.move_to([ci * hucre_gen, -si * hucre_yuk, 0])
            sg.add(t)
        g.add(sg)
    return g


def olgular():
    """Ekrandaki her sayı buradan okunur (kaynak/olgular.json; üretim anında depodan sayıldı)."""
    import json
    return json.load(open(os.path.join(KOK, "kaynak", "olgular.json"), encoding="utf-8"))


def kutu(metin, gen=3.0, yuk=0.9, renk=CYAN, boy=20):
    """Etiketli kutu: şema ve akış çizimleri için."""
    k = RoundedRectangle(width=gen, height=yuk, corner_radius=0.12, color=renk, stroke_width=2.5, fill_color=PANEL, fill_opacity=1)
    return VGroup(k, yazi(metin, boy, INK).move_to(k))
