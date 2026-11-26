# Filmde kullanılan örnek görüntü dosyalarını üretir (kod örneklerindeki cv2.imread çağrıları bunları okur).
# kullanım: /c/tools/manim-venv/Scripts/python hazirlik/veri_uret.py  -> veri/*.png, veri/*.jpg
import os

import cv2
import numpy as np
from skimage import data

V = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "veri")
os.makedirs(V, exist_ok=True)


def yaz(ad, a):
    cv2.imwrite(os.path.join(V, ad), a)
    print(ad, a.shape, a.dtype)


astro = cv2.cvtColor(data.astronaut(), cv2.COLOR_RGB2BGR)
kedi = cv2.cvtColor(data.cat(), cv2.COLOR_RGB2BGR)
kamera = data.camera()
# slaytlardaki dosya adları: aynı görüntü farklı adlarla (kod örnekleri değişmeden çalışsın)
for ad in ["ornek.jpg", "goruntu.jpg", "image.jpg", "renkli.jpg", "resim.jpg", "input.jpg"]:
    yaz(ad, astro)
for ad in ["gri.png", "gri.jpg", "kamera.png"]:
    yaz(ad, kamera)
yaz("kedi.jpg", kedi)
yaz("madeni.png", data.coins())
yaz("tugla.png", data.brick())
yaz("cim.png", data.grass())
yaz("cakil.png", data.gravel())
yaz("metin.png", data.text())
yaz("sayfa.png", data.page())          # eşit olmayan aydınlatma: adaptive threshold ve Otsu karşılaştırması
yaz("satranc.png", data.checkerboard())  # köşe tespiti

# düşük kontrastlı görüntü (histogram eşitleme, CLAHE, min-max)
dk = (kamera.astype(np.float32) * 0.35 + 70).astype(np.uint8)
yaz("dusuk_kontrast.png", dk)

# tuz-biber gürültülü görüntü (median ve ortalama filtre karşılaştırması)
rng = np.random.default_rng(416)
g = kamera.copy()
m = rng.random(g.shape)
g[m < 0.03] = 0
g[m > 0.97] = 255
yaz("gurultulu.png", g)
# Gaussian gürültü
gg = np.clip(kamera.astype(np.float32) + rng.normal(0, 20, kamera.shape), 0, 255).astype(np.uint8)
yaz("gauss_gurultu.png", gg)

# geometrik şekiller: beyaz zemin, renkli şekiller (kontur, alan, çevre, sınır kutusu, HSV maskesi)
s = np.full((360, 480, 3), 255, np.uint8)
cv2.rectangle(s, (40, 50), (170, 160), (200, 80, 40), -1)            # mavi dikdörtgen
cv2.circle(s, (320, 110), 65, (40, 40, 220), -1)                      # kırmızı daire
cv2.fillPoly(s, [np.array([[90, 320], [200, 320], [145, 215]])], (60, 170, 60))   # yeşil üçgen
cv2.ellipse(s, (350, 265), (95, 45), 25, 0, 360, (30, 200, 230), -1)  # sarı eğik elips
yaz("sekiller.png", s)
# ikili şekil maskesi (siyah zemin, beyaz nesneler)
gri = cv2.cvtColor(s, cv2.COLOR_BGR2GRAY)
_, ikili = cv2.threshold(gri, 250, 255, cv2.THRESH_BINARY_INV)
yaz("maske.png", ikili)
yaz("ikili.png", ikili)

# belge fotoğrafı benzeri eğik dörtgen (perspektif dönüşümü)
b = np.full((360, 480, 3), 60, np.uint8)
kose = np.array([[120, 40], [400, 80], [430, 320], [70, 290]], np.int32)
cv2.fillPoly(b, [kose], (235, 235, 235))
for i in range(6):
    y0 = 90 + i * 34
    cv2.line(b, (150 + i * -6, y0), (380 + i * 4, y0 + 22), (40, 40, 40), 3)
yaz("belge.jpg", b)
print("koseler (sol-üst, sağ-üst, sağ-alt, sol-alt):", kose.tolist())
