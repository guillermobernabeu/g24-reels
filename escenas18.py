"""Decimoctava tanda de escenas dibujadas para el motor v7; se registran solas en escenas.SC.

artico     pueblo nevado del Ártico, con aurora y, si se pide, un oso     {"oso": bool, "who", "flag", "text"}
desfile    dos líderes en un descapotable entre una multitud              {"a", "b", "fa", "fb", "text"}
market     croquis de la isla de Märket; con «mueve» la frontera hace una S {"mueve": segundo|None, "text"}
"""
import functools, math
from PIL import Image, ImageDraw

import escenas as es
import munecos as mu
from engine3 import F, ease, RED
from escenas import INK, S, grad, tag, waves
from escenas2 import bandera
from escenas6 import _tr


@functools.lru_cache(None)
def _oso():
    l = Image.new("RGBA", (900, 600)); d = ImageDraw.Draw(l); W = (250, 248, 238); G = (222, 220, 210)
    for x, c in ((250, G), (600, G), (170, W), (520, W)): d.rounded_rectangle((x, 330, x + 100, 566), 40, fill=c, outline=INK, width=13)
    d.ellipse((120, 130, 690, 450), fill=W, outline=INK, width=14); d.rounded_rectangle((182, 340, 258, 440), 30, fill=W); d.rounded_rectangle((532, 340, 608, 440), 30, fill=W)
    d.ellipse((636, 70, 690, 124), fill=W, outline=INK, width=12); d.ellipse((600, 90, 800, 270), fill=W, outline=INK, width=14); d.ellipse((740, 160, 868, 250), fill=W, outline=INK, width=13); d.polygon([(600, 200), (700, 250), (620, 330), (560, 250)], fill=W)
    d.ellipse((834, 168, 872, 204), fill=INK); d.ellipse((728, 142, 752, 168), fill=INK); d.arc((778, 194, 846, 240), 10, 150, fill=INK, width=9); d.ellipse((104, 230, 152, 280), fill=W, outline=INK, width=11)
    return l.resize((390, 260), Image.LANCZOS)


@functools.lru_cache(None)
def _nieve(w, h):
    im = grad(w, h, (26, 44, 88), (112, 150, 190)).copy()

    def f(d, s):
        p, R, E = _tr(s, d)
        for i in range(40): x, y = (i * 97) % w, (i * 41) % 170; E(x, y, 2 + i % 3, 2 + i % 3, (240, 244, 255), 0)
        p([(-10, 330), (120, 150), (210, 240), (340, 110), (480, 250), (600, 140), (760, 280), (w + 10, 190), (w + 10, 400), (-10, 400)], (156, 180, 208), 7)
        for t in ([(120, 150), (76, 214), (112, 202), (134, 220), (166, 198)], [(340, 110), (280, 172), (326, 162), (350, 184), (404, 172)], [(600, 140), (548, 186), (592, 180), (618, 196), (660, 186)]): p(t, (250, 252, 255), 5)
        p([(-10, 352), (200, 330), (480, 356), (w + 10, 326), (w + 10, h + 10), (-10, h + 10)], (244, 248, 252), 7)
        for i, c in enumerate(((206, 74, 62), (232, 186, 84), (86, 142, 116), (92, 126, 186), (206, 74, 62))):
            x, y = 40 + i * 96, 372 - (i % 2) * 14
            R(*(x, y - 62, x + 72, y), c, 5); p([(x - 10, y - 60), (x + 36, y - 100), (x + 82, y - 60)], (250, 252, 255), 5); R(*(x + 12, y - 44, x + 32, y - 22), (255, 232, 150), 3); R(*(x + 44, y - 42, x + 60, y), (74, 52, 46), 3)
    l = S(w, h, f); im.paste(l, (0, 0), l); return im


def artico(it, t, w, h):
    im = _nieve(w, h).copy(); au = Image.new("RGBA", (w, 200)); d = ImageDraw.Draw(au)
    for x in range(0, w, 6):                                   # aurora
        y = 62 + 26 * math.sin(x / 110 + t * .7) + 10 * math.sin(x / 41 - t); k = .55 + .45 * math.sin(x / 70 + t * 1.2)
        for q in range(4): d.line((x, y - 44 + q * 24, x, y - 20 + q * 24), fill=(110, 240, 180, int((60, 100, 70, 30)[q] * k)), width=6)
    im.paste(au, (0, 0), au); d = ImageDraw.Draw(im); who = it.get("who")
    if it.get("flag"): bandera(im, it["flag"], 540, 330, 92, t)
    if it.get("oso"):
        u = ease(t / 1.6); o = _oso().rotate(1.6 * math.sin(t * 5) * (1 - u), Image.BICUBIC); im.paste(o, (int(w + 10 - (w - 330) * u) if not who else int(20 + 60 * u), int(h - 272 + 4 * math.sin(t * 2))), o); d = ImageDraw.Draw(im)
    if who: mu.draw(im, who, 680, h, h * .82, t + .3, gest=it.get("gest", "explica"), talk=True, seed=1)
    d = ImageDraw.Draw(im)
    for i in range(46): x = (i * 83 + 26 * math.sin(t + i)) % w; y = (i * 47 + t * (46 + i % 5 * 12)) % h; r = 2 + i % 3; d.ellipse((x - r, y - r, x + r, y + r), fill="white")
    if it.get("text"): tag(im, w // 2, 40, it["text"], ease((t - .5) / .3))
    return im


@functools.lru_cache(None)
def _calle(w, h):
    im = grad(w, h, (150, 200, 232), (238, 236, 220)).copy()

    def f(d, s):
        p, R, E = _tr(s, d)
        for i in range(6):
            x = i * 146 - 20; y = 60 + (i * 37) % 60; R(*(x, y, x + 140, 330), ((226, 196, 156), (214, 170, 140), (236, 214, 180))[i % 3], 6)
            for r in range(3):
                for c in range(3): R(*(x + 18 + c * 40, y + 22 + r * 58, x + 42 + c * 40, y + 60 + r * 58), (104, 128, 150), 3)
        R(*(-10, 330, w + 10, h + 10), (120, 116, 122), 6)
    l = S(w, h, f); im.paste(l, (0, 0), l); return im


def desfile(it, t, w, h):
    im = _calle(w, h).copy(); d = ImageDraw.Draw(im); C = ((206, 74, 62), (64, 104, 160), (232, 186, 84), (96, 142, 104), (130, 92, 140), (60, 56, 66)); P = ((240, 196, 164), (226, 176, 140), (248, 210, 182))
    def gente(y, n, r, off, fl):
        for i in range(n):
            x = i * w / (n - 1) + off; b = 5 * abs(math.sin(t * 5 + i * 1.7)); yy = y - b; dd = ImageDraw.Draw(im); dd.rounded_rectangle((x - r * 1.3, yy + r * .7, x + r * 1.3, yy + r * 5), int(r), fill=C[(i * 5 + int(y)) % 6], outline=INK, width=4)
            if fl and i % 3 == 0:
                a = .3 * math.sin(t * 6 + i); X, Y = x + r * 1.2, yy - r * 1.9; dd.line((x + r, yy + r * 1.6, X, Y), fill=INK, width=4); bandera(im, (it.get("fa", "us"), it.get("fb", "es"))[i // 3 % 2], int(X), int(Y + 26), 30, t + i, )
            dd = ImageDraw.Draw(im); dd.ellipse((x - r, yy - r, x + r, yy + r), fill=P[i % 3], outline=INK, width=4); dd.pieslice((x - r, yy - r, x + r, yy + r), 180, 360, fill=((50, 40, 40), (110, 74, 48), (190, 150, 90))[i % 3], outline=INK, width=3)
    gente(296, 15, 17, 0, True); d = ImageDraw.Draw(im); d.rectangle((-5, 356, w + 5, h + 5), fill=(120, 116, 122), outline=INK, width=5)
    cx = w / 2 + 14 * math.sin(t * .8); b = 2.5 * math.sin(t * 9)
    for q, (k, dx) in enumerate((("a", -72), ("b", 82))): mu.draw(im, it[k], int(cx + dx), int(440 + b), h * .66, t + q * 1.1, gest="saluda" if q == 0 else "explica", talk=q == 0, seed=q + 1)
    d = ImageDraw.Draw(im); y = 356 + b; K = (34, 36, 48)
    d.rounded_rectangle((cx - 300, y, cx + 300, y + 84), 34, fill=K, outline=INK, width=8); d.rounded_rectangle((cx - 170, y - 14, cx + 160, y + 14), 12, fill=(150, 60, 56), outline=INK, width=6); d.line((cx + 176, y + 4, cx + 208, y - 66), fill=(190, 214, 226), width=9)
    d.line((cx - 282, y + 40, cx + 282, y + 40), fill=(214, 216, 224), width=6); d.ellipse((cx + 262, y + 14, cx + 296, y + 48), fill=(255, 240, 170), outline=INK, width=5); d.rectangle((cx - 316, y + 58, cx + 316, y + 74), fill=(204, 208, 216), outline=INK, width=5)
    for X in (cx - 190, cx + 190):
        d.ellipse((X - 44, y + 36, X + 44, y + 124), fill=(30, 28, 34), outline=INK, width=6); d.ellipse((X - 20, y + 60, X + 20, y + 100), fill=(222, 224, 230), outline=INK, width=4)
        for q in range(4): a = t * 7 + q * 1.57; d.line((X, y + 80, X + 18 * math.cos(a), y + 80 + 18 * math.sin(a)), fill=(120, 124, 132), width=4)
    for i in range(34): X = (i * 71 + 20 * math.sin(t * 2 + i)) % w; Y = (i * 53 + t * 110) % (h - 60); d.rectangle((X, Y, X + 8, Y + 5), fill=C[i % 5])
    if it.get("text"): tag(im, w // 2, 34, it["text"], ease((t - .6) / .3))
    return im


def market(it, t, w, h):
    im = grad(w, h, (70, 140, 186), (44, 104, 152)).copy(); waves(im, 60, t, (82, 154, 198), amp=6); d = ImageDraw.Draw(im); m = it.get("mueve"); u = 0 if m is None else ease((t - m) / 1.2)
    I = [(140, 250), (210, 150), (350, 104), (520, 96), (660, 150), (720, 250), (690, 350), (560, 420), (380, 432), (220, 390), (150, 330)]
    A = [(430, 60), (430, 140), (430, 200), (430, 250), (430, 310), (430, 370), (430, 470)]; B = [(430, 60), (430, 140), (200, 170), (200, 300), (350, 300), (560, 372), (430, 470)]
    L = [(a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u) for a, b in zip(A, B)]
    ms = Image.new("L", (w, h)); ImageDraw.Draw(ms).polygon(I, fill=255); l = Image.new("RGB", (w, h), (244, 208, 92)); ImageDraw.Draw(l).polygon(L + [(w, h), (w, 0)], fill=(222, 232, 240)); im.paste(l, (0, 0), ms); d = ImageDraw.Draw(im)
    d.line(I + I[:2], fill=INK, width=9, joint="curve")
    for i in range(len(L) - 1):
        (x0, y0), (x1, y1) = L[i], L[i + 1]; n = max(2, int(math.hypot(x1 - x0, y1 - y0) / 14))
        for q in range(0, n, 2): d.line((x0 + (x1 - x0) * q / n, y0 + (y1 - y0) * q / n, x0 + (x1 - x0) * (q + 1) / n, y0 + (y1 - y0) * (q + 1) / n), fill=RED, width=9)
    k = ease((t - it.get("faro", .4)) / .4)
    if k > 0:
        x, y = 280, 280; H = 130 * k; d.polygon([(x - 30, y), (x - 20, y - H), (x + 20, y - H), (x + 30, y)], fill="white", outline=INK); d.polygon([(x - 26, y - H * .36), (x - 22, y - H * .66), (x + 22, y - H * .66), (x + 26, y - H * .36)], fill=RED)
        d.line([(x - 30, y), (x - 20, y - H), (x + 20, y - H), (x + 30, y), (x - 30, y)], fill=INK, width=6); d.rectangle((x - 16, y - H - 26, x + 16, y - H), fill=(255, 232, 130) if math.sin(t * 5) > -.3 else (200, 170, 90), outline=INK, width=5); d.pieslice((x - 24, y - H - 48, x + 24, y - H - 6), 180, 360, fill=RED, outline=INK, width=5)
    bandera(im, "se", int(330 + 20 * u), int(396 + 26 * u), 62, t); bandera(im, "fi", 600, 260, 74, t)
    tag(im, 90, 452, "Suecia", ease((t - .2) / .3)); tag(im, 716, 452, "Finlandia", ease((t - .3) / .3))
    if it.get("text"): tag(im, w // 2, 34, it["text"], ease((t - (m or 0) - .8) / .3))
    return im


for _n in ("artico", "desfile", "market"):
    es.SC[_n] = globals()[_n]
