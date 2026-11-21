"""Ortak stil ve yardımcılar (CatBoost filmi v1). Her bölüm dosyası bunu içe aktarır.

Kural: bölüm dosyası renk, yazı tipi ve örnek veriyi buradan alır; yeniden tanımlamaz.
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
        damga = yazi("catboost · sıfırdan · bölüm %d / 6" % self.NO, 13, "#778492").to_edge(DOWN, buff=0.25)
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


# ---------- ortak örnek veri (tüm bölümler aynı tabloyu kullanır; sayı elle yazılmaz, buradan hesaplanır) ----------
# Satır sırası = CatBoost'un rastgele permütasyon sırası (film boyunca sabit).
# sehir: kategorik özellik · yas: sayısal özellik · aldi: ikili hedef (müşteri ürünü aldı mı) · harcama: sayısal hedef (TL)
VERI = [
    {"sehir": "Ankara", "yas": 25, "aldi": 1, "harcama": 20},
    {"sehir": "İzmir", "yas": 32, "aldi": 0, "harcama": 35},
    {"sehir": "Ankara", "yas": 47, "aldi": 1, "harcama": 50},
    {"sehir": "Bursa", "yas": 51, "aldi": 0, "harcama": 65},
    {"sehir": "İzmir", "yas": 38, "aldi": 1, "harcama": 40},
    {"sehir": "Ankara", "yas": 29, "aldi": 0, "harcama": 25},
    {"sehir": "Bursa", "yas": 60, "aldi": 1, "harcama": 80},
    {"sehir": "İzmir", "yas": 44, "aldi": 0, "harcama": 55},
]


def onsel():
    """Önsel p: hedefin tüm tablodaki ortalaması."""
    return sum(r["aldi"] for r in VERI) / len(VERI)


def acgozlu_hedef_istatistigi():
    """Açgözlü (sızıntılı) kodlama: her satıra, kendi şehrinin TÜM satırlardaki hedef ortalaması yazılır."""
    c = []
    for r in VERI:
        ayni = [q["aldi"] for q in VERI if q["sehir"] == r["sehir"]]
        c.append(sum(ayni) / len(ayni))
    return c


def sirali_hedef_istatistigi(a=1.0):
    """Sıralı kodlama (CatBoost): satır i için yalnız i'den ÖNCEKİ aynı şehirli satırlar sayılır.
    değer = (önceki_aldi_toplamı + a * p) / (önceki_sayı + a)"""
    p = onsel()
    c = []
    for i, r in enumerate(VERI):
        onceki = [q["aldi"] for q in VERI[:i] if q["sehir"] == r["sehir"]]
        c.append((sum(onceki) + a * p) / (len(onceki) + a))
    return c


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
