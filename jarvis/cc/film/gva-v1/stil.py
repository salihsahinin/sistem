"""Ortak stil ve yardımcılar (MTH 416 görsel veri analizi filmi v1, hafta 2-7).

Her bölüm dosyası `from stil import *` ile başlar; renk, yazı, kod-çıktı ikilisi, piksel ızgarası
ve anlatım yardımcılarını buradan alır, yeniden tanımlamaz.

Çerçeve: 1280x720, 30 kare/sn; sahne alanı x [-7.1, 7.1], y [-4, 4].
Güvenli alan: x [-6.5, 6.5], y [-2.45, 2.75]. Üst satır (y = 3.45) başlığa, alt bant (y = -3.05)
anlatım cümlesine, en alt satır (y = -3.75) damgaya ayrılmıştır; oralara başka nesne koyma.

Anlatım araçları (hangisi ne zaman):
  goruntu(dizi)            gerçek görüntü (NumPy dizisi) ekranda
  PikselIzgara(matris)     küçük matris: hücre rengi = piksel değeri, içinde sayı (elle hesap için)
  kod(metin)               sözdizimi renkli Python kodu
  kos(metin)               aynı kod metnini gerçekten çalıştırır (ekrandaki kod = koşan kod)
  cikti(metin)             terminal çıktısı paneli (print sonuçları)
  histogram(dizi)          256 kutulu histogram çubukları
  formul(...) / Turetme    LaTeX formül ve "nereden geliyor?" bloğu
"""
import contextlib
import io
import math
import os

import cv2
import numpy as np
from manim import *

from PIL import Image as _PIL

# Uyum yaması: Manim 0.20.1 görüntü çizerken Image.fromarray(2 boyutlu sıfır dizisi, mode="RGBA") çağırır;
# Pillow 13 bunu "Invalid mode for data type" ile reddeder. Yalnız o çağrı boş saydam tuvale çevrilir.
_fromarray = _PIL.fromarray


def _fromarray_uyum(obj, mode=None, *a, **kw):
    if mode == "RGBA" and getattr(obj, "ndim", 0) == 2:
        return _PIL.new("RGBA", (obj.shape[1], obj.shape[0]), (0, 0, 0, 0))
    return _fromarray(obj, mode, *a, **kw) if mode is not None else _fromarray(obj, *a, **kw)


_PIL.fromarray = _fromarray_uyum

KOK = os.path.dirname(os.path.abspath(__file__))
VERI = os.path.join(KOK, "veri")
BOLUM_SAYISI = 22

# ---------- palet (film boyunca anlam sabittir) ----------
BG = "#101418"        # arka plan
INK = "#ECE6D8"       # gövde metni ve formül
DIM = "#8E99A6"       # ikincil metin
MAVI = "#58C4DD"      # girdi görüntüsü, piksel, B kanalı
SARI = "#F4D35E"      # çekirdek (kernel), pencere, parametre
YESIL = "#83C167"     # çıktı görüntüsü, doğru sonuç, G kanalı
KIRMIZI = "#FC6255"   # hata, tuzak, taşma, R kanalı
MOR = "#C59BF0"       # eşik, olasılık, histogram
TURUNCU = "#FF9F5A"   # vurgu, sonuç kutusu, sınav notu
CIZGI = "#66788A"     # ince çizgi, ızgara
PANEL = "#1A2028"     # kod ve çıktı paneli zemini
MONO = "Consolas"

SOL = np.array([-3.45, 0.15, 0.0])   # iki sütunlu yerleşimde sol sütun merkezi
SAG = np.array([3.45, 0.15, 0.0])    # sağ sütun merkezi
ORTA = np.array([0.0, 0.15, 0.0])    # güvenli alanın merkezi


def yazi(s, boy=24, renk=INK, kalin=False, egik=False, font="Segoe UI"):
    """Türkçe düz metin. Türkçe sözcük MathTex içine yazılmaz; bunu kullan."""
    return Text(s, font=font, font_size=boy, color=renk,
                weight=BOLD if kalin else NORMAL, slant=ITALIC if egik else NORMAL)


def formul(*s, boy=38, renk=INK, **kw):
    """LaTeX formül. Birden çok parça verirsen parçalar ayrı indekslenir (TransformMatchingTex için)."""
    return MathTex(*s, font_size=boy, color=renk, **kw)


def sayi(x, basamak=2):
    """Sayıyı Türkçe ondalık virgülle LaTeX metnine çevirir."""
    return ("%.*f" % (basamak, x)).replace(".", "{,}")


def sayi_d(x, basamak=2):
    """yazi() içinde kullanmak için virgüllü düz metin."""
    return ("%.*f" % (basamak, x)).replace(".", ",")


def kutu(m, renk=TURUNCU, pay=0.18):
    """Sonuç çerçevesi."""
    return SurroundingRectangle(m, color=renk, buff=pay, corner_radius=0.08, stroke_width=2.5)


def sigdir(m, gen=12.6, yuk=4.9, merkez=ORTA):
    """Nesneyi güvenli alanı dolduracak kadar büyütür ya da küçültür ve ortalar.

    Küçük ve ekranın üst yarısında kalan içerik bu filmde kusur sayılır; ana görseli bununla yerleştir.
    """
    k = min(gen / m.width, yuk / m.height)
    m.scale(k)
    m.move_to(merkez)
    return m


def etiket(m, metin, yon=DOWN, boy=20, renk=DIM, pay=0.16):
    """Nesnenin altına (ya da yanına) kısa Türkçe etiket üretir ve döndürür (sahneye sen eklersin)."""
    return yazi(metin, boy, renk).next_to(m, yon, buff=pay)


def sinav_notu(metin, boy=22):
    """Sınav tuzağı ya da sınavda sorulabilecek nokta: turuncu çerçeveli kısa not."""
    t = yazi("sınav: " + metin, boy, TURUNCU, kalin=True)
    return VGroup(SurroundingRectangle(t, color=TURUNCU, buff=0.16, corner_radius=0.08, stroke_width=2), t)


# ---------- gerçek görüntü ----------

def ornek(ad="camera"):
    """Paketle gelen örnek görüntü (uint8). Gri: camera, coins, brick, grass, gravel, text, page,
    checkerboard. Renkli (OpenCV sırası BGR olarak döner): astronaut, cat."""
    from skimage import data
    a = getattr(data, ad)()
    if a.ndim == 3:
        a = cv2.cvtColor(a, cv2.COLOR_RGB2BGR)
    return a


def goruntu(dizi, yuk=3.6, bgr=True, cerceve=True):
    """NumPy dizisini ekranda görüntü yapar. Gri (H,W) ya da renkli (H,W,3).

    bgr=True: renkli dizi OpenCV sırasındadır (BGR), ekranda doğru renkle görünür.
    bgr=False: dizi olduğu gibi RGB sayılır (BGR-RGB karışıklığı tuzağını göstermek için).
    float ya da bool dizi 0-255 aralığına taşınır. Küçük diziler (ör. 8x8) blok blok görünür.
    """
    a = np.asarray(dizi)
    if a.dtype == bool:
        a = a.astype(np.uint8) * 255
    if a.dtype != np.uint8:
        a = a.astype(np.float64)
        lo, hi = float(a.min()), float(a.max())
        a = ((a - lo) / (hi - lo) * 255 if hi > lo else np.zeros_like(a)).astype(np.uint8)
    if a.ndim == 2:
        a = np.stack([a, a, a], axis=-1)
    elif bgr:
        a = a[:, :, ::-1]
    a = np.ascontiguousarray(a)
    m = ImageMobject(a)
    m.set_resampling_algorithm(RESAMPLING_ALGORITHMS["nearest"])
    m.height = yuk
    if cerceve:
        r = Rectangle(width=m.width, height=m.height, color=CIZGI, stroke_width=1.5).move_to(m)
        return Group(m, r)
    return Group(m)


class PikselIzgara(VGroup):
    """Küçük matrisi piksel ızgarası olarak çizer: hücre zemini gri ton, içinde sayı.

    matris: 2 boyutlu liste ya da dizi. ton=False verirsen zemin boyanmaz (çekirdek, GLCM gibi tablolar).
    Erişim: g.hucre[i][j] (kare), g.sayi[i][j] (yazı), g.pencere(i, j, h, w, renk) -> o bloğu saran çerçeve.
    vmax: en parlak değer (uint8 için 255). Ondalıklı değerler `bicim` ile yazılır (ör. "%.2f").
    """

    def __init__(self, matris, hucre=0.62, boy=20, ton=True, vmax=255, bicim=None, renk=INK, **kw):
        super().__init__(**kw)
        a = np.asarray(matris, dtype=float)
        self.deger = a
        self.h = hucre
        self.hucre, self.sayi = [], []
        H, W = a.shape
        for i in range(H):
            hs, ss = [], []
            for j in range(W):
                v = a[i, j]
                p = np.array([(j - (W - 1) / 2) * hucre, ((H - 1) / 2 - i) * hucre, 0.0])
                k = Square(side_length=hucre, stroke_color=CIZGI, stroke_width=1.5)
                if ton:
                    g = float(np.clip(v / vmax, 0, 1))
                    k.set_fill(rgb_to_color([g, g, g]), opacity=1)
                    yr = "#101418" if g > 0.55 else "#ECE6D8"
                else:
                    k.set_fill(PANEL, opacity=1)
                    yr = renk
                k.move_to(p)
                if bicim:
                    s = (bicim % v).replace(".", ",")
                else:
                    s = str(int(round(v))) if abs(v - round(v)) < 1e-9 else ("%.2f" % v).replace(".", ",")
                t = Text(s, font=MONO, font_size=boy, color=yr).move_to(p)
                if t.width > hucre * 0.86:
                    t.scale_to_fit_width(hucre * 0.86)
                hs.append(k)
                ss.append(t)
            self.hucre.append(hs)
            self.sayi.append(ss)
        self.add(*[k for r in self.hucre for k in r], *[t for r in self.sayi for t in r])

    def pencere(self, i, j, h=3, w=3, renk=SARI):
        """(i, j) sol üst köşeli h x w bloğu saran çerçeve (kayan çekirdek penceresi)."""
        g = VGroup(*[self.hucre[a][b] for a in range(i, i + h) for b in range(j, j + w)])
        return SurroundingRectangle(g, color=renk, buff=0, stroke_width=4)


def histogram(dizi, gen=5.2, yuk=2.6, renk=MOR, kutu_sayisi=64, eksen=True):
    """Gri görüntünün histogramı (çubuklar). kutu_sayisi 256'yı böler (64 -> her çubuk 4 ton)."""
    a = np.asarray(dizi).ravel()
    h, _ = np.histogram(a, bins=kutu_sayisi, range=(0, 256))
    hm = max(int(h.max()), 1)
    bw = gen / kutu_sayisi
    g = VGroup()
    for i, v in enumerate(h):
        if v == 0:
            continue
        r = Rectangle(width=bw, height=max(yuk * v / hm, 0.01), stroke_width=0, fill_color=renk, fill_opacity=0.9)
        r.move_to([-gen / 2 + (i + 0.5) * bw, 0, 0], aligned_edge=DOWN)
        g.add(r)
    out = VGroup(g)
    if eksen:
        ex = Line([-gen / 2, 0, 0], [gen / 2, 0, 0], color=CIZGI, stroke_width=2)
        e0 = Text("0", font=MONO, font_size=16, color=DIM).next_to(ex.get_start(), DOWN, buff=0.08)
        e1 = Text("255", font=MONO, font_size=16, color=DIM).next_to(ex.get_end(), DOWN, buff=0.08)
        out.add(ex, e0, e1)
    return out


# ---------- kod ve çıktı ----------

_ATLA = ("cv2.imshow", "cv2.waitKey", "cv2.destroyAllWindows", "plt.show", "plt.imshow", "plt.figure",
         "plt.subplot", "plt.title", "plt.axis", "plt.plot", "plt.tight_layout", "plt.xlabel", "plt.ylabel",
         "plt.bar", "plt.hist", "plt.legend", "import matplotlib")


def kod(metin, boy=22, numara=False):
    """Sözdizimi renkli Python kodu (Code nesnesi). Satırlar: k.code_lines[i].

    Kod paneli en çok 12 satır ve satır başına en çok 52 karakter taşır; uzunsa iki panele böl.
    """
    return Code(code_string=metin.strip("\n"), language="python", formatter_style="monokai",
                add_line_numbers=numara, background="rectangle",
                background_config={"buff": 0.22, "fill_color": PANEL, "stroke_color": CIZGI,
                                   "stroke_width": 1.5, "corner_radius": 0.1, "fill_opacity": 1},
                paragraph_config={"font": MONO, "font_size": boy, "line_spacing": 0.6,
                                  "disable_ligatures": True})


def satir_vurgu(k, i, j=None, renk=SARI):
    """Kod panelinde i. satırı (ya da i..j satırlarını) saran ince çerçeve. Satır sayımı 0'dan başlar."""
    j = i if j is None else j
    g = VGroup(*[k.code_lines[n] for n in range(i, j + 1)])
    return SurroundingRectangle(g, color=renk, buff=0.07, stroke_width=2.5, corner_radius=0.05)


def kos(metin, **girdi):
    """Ekranda gösterilen kod metnini gerçekten çalıştırır; (değişkenler sözlüğü, print çıktısı) döner.

    Çalışma dizini `veri/` olur: cv2.imread("ornek.jpg") gibi çağrılar oradaki dosyaları bulur.
    Pencere açan satırlar (cv2.imshow, cv2.waitKey, plt.show ...) atlanır; ekranda kalabilirler.
    girdi: koda önceden verilecek değişkenler (ör. kos(metin, img=ornek("camera"))).
    """
    satirlar = [s for s in metin.strip("\n").split("\n") if not any(a in s for a in _ATLA)]
    ad = {"cv2": cv2, "np": np}
    ad.update(girdi)
    eski = os.getcwd()
    tampon = io.StringIO()
    try:
        os.chdir(VERI)
        with contextlib.redirect_stdout(tampon):
            exec("\n".join(satirlar), ad)
    finally:
        os.chdir(eski)
    return ad, tampon.getvalue().rstrip("\n")


def cikti(metin, boy=22, baslik="çıktı"):
    """Terminal çıktısı paneli: print sonuçlarını tek aralıklı yazıyla gösterir."""
    satir = VGroup(*[Text(s if s else " ", font=MONO, font_size=boy, color=YESIL)
                     for s in metin.split("\n")]).arrange(DOWN, buff=0.12, aligned_edge=LEFT)
    zemin = RoundedRectangle(width=satir.width + 0.5, height=satir.height + 0.45, corner_radius=0.1,
                             fill_color="#0B0E11", fill_opacity=1, stroke_color=CIZGI, stroke_width=1.5)
    satir.move_to(zemin)
    b = yazi(baslik, 16, DIM).next_to(zemin, UP, buff=0.08, aligned_edge=LEFT)
    return VGroup(zemin, satir, b)


def ok(a, b, renk=CIZGI, pay=0.15):
    """a nesnesinden b nesnesine ok (kod -> çıktı, girdi -> çıktı)."""
    return Arrow(a.get_right(), b.get_left(), buff=pay, color=renk, stroke_width=3,
                 max_tip_length_to_length_ratio=0.12)


class Bolum(Scene):
    """Her bölüm bundan türer. NO, BASLIK, HAFTA alanlarını doldur ve govde() yaz."""
    NO = 0
    BASLIK = ""
    HAFTA = ""  # örn. "hafta 2"

    def construct(self):
        self.camera.background_color = BG
        self._alt = None
        self.ust = yazi("%d · %s" % (self.NO, self.BASLIK), 24, DIM, True).move_to([0, 3.45, 0])
        damga = yazi("MTH 416 · görsel veri analizi · %s · bölüm %d / %d" % (self.HAFTA, self.NO, BOLUM_SAYISI),
                     13, "#5F6B78").move_to([0, -3.75, 0])
        self.sabit = Group(self.ust, damga)
        self.add(damga)
        self.play(FadeIn(self.ust, shift=DOWN * 0.2), run_time=0.6)
        self.govde()
        self.wait(1.0)

    def anlat(self, metin, bekle=None, renk=INK, boy=25):
        """Alt banttaki anlatım cümlesini değiştirir ve okuma süresi kadar bekler.

        metin en çok iki satır olabilir (satır sonu için "\\n"); her satır en çok 78 karakter.
        bekle verilmezse süre uzunluktan hesaplanır (en az 1.8 sn). bekle=0 verirsen beklemez;
        o durumda cümle ekrandayken kendi animasyonunu oynatıp sonra self.wait ile tamamla.
        """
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

    def temizle(self, *kalsin, sure=0.6):
        """Başlık, damga, anlatım cümlesi ve `kalsin` dışındaki her şeyi söndürür."""
        tut = set(self.sabit.get_family())
        if self._alt is not None:
            tut |= set(self._alt.get_family())
        for k in kalsin:
            tut |= set(k.get_family())
        git = [m for m in self.mobjects if m not in tut and not (set(m.get_family()) & tut)]
        if git:
            self.play(*[FadeOut(m) for m in git], run_time=sure)


# ---------- "nereden geliyor?" türetme bloğu ----------

class Turetme(VGroup):
    """Bir formülün nereden geldiğini adım adım gösteren blok.

    Kullanım:
        t = Turetme(formul(...), formul(...), formul(...))   # satırlar yukarıdan aşağı, sola hizalı
        t.move_to(ORTA)                                       # gerekirse t.scale_to_fit_width(12)
        self.play(FadeIn(t.cubuk), FadeIn(t.etiket))
        self.play(Write(t.satir[0])); ...                     # satırları anlatımla eşleyerek tek tek getir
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
