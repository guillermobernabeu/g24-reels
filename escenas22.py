"""Vigesimosegunda tanda de escenas dibujadas para el motor v7; se registran solas en escenas.SC.

gasogeno   coche de los años 40 con la caldera de leña detrás      {"parado": bool, "who", "text"}
athos      monasterio sobre un acantilado, con barca               {"stop": bool, "who", "text"}
tanger     ciudad blanca con puerto; «banderas» y barco al fondo   {"banderas": [códigos], "cambia": segundo, "queda": código, "text"}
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
def _coche40():
    def f(d, s):
        p, R, E = _tr(s, d); K = (74, 60, 92)
        p([(150, 150), (190, 60), (360, 60), (410, 146)], K, 8); p([(174, 142), (204, 76), (268, 76), (268, 142)], (190, 220, 232), 5); p([(284, 142), (284, 76), (350, 76), (384, 142)], (190, 220, 232), 5)
        p([(120, 150), (420, 146), (556, 158), (576, 236), (110, 240)], K, 8); E(550, 184, 15, 17, (255, 240, 170), 5); R(566, 214, 592, 232, (200, 204, 210), 4)
        d.pieslice((410 * s, 168 * s, 550 * s, 308 * s), 180, 360, fill=(54, 44, 68), outline=INK, width=8 * s); d.pieslice((120 * s, 168 * s, 260 * s, 308 * s), 180, 360, fill=(54, 44, 68), outline=INK, width=8 * s)
        R(34, 96, 104, 244, (92, 96, 104), 8); E(69, 96, 35, 13, (124, 128, 136), 6); R(46, 200, 92, 232, (232, 120, 50), 5); R(62, 62, 76, 90, (92, 96, 104), 5); R(100, 196, 146, 212, (124, 128, 136), 5)
        for i in range(3): R(212 + i * 42, 38, 250 + i * 42, 60, (150, 102, 62), 5); E(231 + i * 42, 49, 6, 6, (214, 170, 116), 2)
    return S(620, 320, f)


def gasogeno(it, t, w, h):
    from escenas20 import _campo
    im = _campo(w, h).copy(); d = ImageDraw.Draw(im); par = it.get("parado"); v = 0 if par else t * 110
    d.rectangle((-5, 396, w + 5, h + 5), fill=(156, 142, 124), outline=INK, width=6)
    for i in range(7): x = (i * 150 - v) % (w + 150) - 75; d.rectangle((x, 452, x + 70, 462), fill=(236, 228, 206))
    for i in range(4): x = (i * 260 - v * .7) % (w + 260) - 130; d.rectangle((x - 7, 300, x + 7, 384), fill=(112, 78, 54), outline=INK, width=4); d.ellipse((x - 44, 210, x + 44, 318), fill=(96, 142, 92), outline=INK, width=5)
    x0 = 120 if not it.get("who") else 20; b = (2.5 if not par else .8) * math.sin(t * 17)
    for i in range(8):
        q = (t * .7 + i / 8) % 1; r = 10 + 32 * q; X, Y = x0 + 69 - (170 if not par else 20) * q, 210 + b - 130 * q; d.ellipse((X - r, Y - r, X + r, Y + r), fill=(120, 118, 122), outline=(80, 78, 84), width=3)
    c = _coche40(); im.paste(c, (x0, int(152 + b)), c); d = ImageDraw.Draw(im); f = 5 * math.sin(t * 21)
    d.polygon([(x0 + 52, 380 + b), (x0 + 60, 360 + b - f), (x0 + 68, 372 + b), (x0 + 77, 356 + b + f), (x0 + 86, 380 + b)], fill=(255, 220, 90))
    for q in (190, 480):
        X, Y = x0 + q, 404; d.ellipse((X - 46, Y - 46, X + 46, Y + 46), fill=(36, 34, 40), outline=INK, width=6); d.ellipse((X - 24, Y - 24, X + 24, Y + 24), fill=(206, 200, 186), outline=INK, width=4)
        for k in range(4): a = v / 46 + k * 1.57; d.line((X, Y, X + 22 * math.cos(a), Y + 22 * math.sin(a)), fill=INK, width=4)
    if it.get("who"): mu.draw(im, it["who"], 710, h, h * .82, t + .3, gest=it.get("gest", "explica"), talk=True, seed=1)
    if it.get("text"): tag(im, w // 2, 40, it["text"], ease((t - .5) / .3))
    return im


@functools.lru_cache(None)
def _athos(w, h):
    im = grad(w, h, (140, 196, 232), (240, 236, 214)).copy()

    def f(d, s):
        p, R, E = _tr(s, d); W = (240, 228, 204); T = (178, 82, 60)
        p([(200, 380), (330, 190), (450, 90), (560, 40), (640, 120), (760, 210), (w + 10, 300), (w + 10, 400)], (150, 166, 150), 7); p([(500, 76), (560, 40), (602, 82), (566, 96), (540, 78), (520, 98)], (244, 246, 250), 4)
        p([(330, 420), (350, 330), (420, 300), (500, 312), (620, 290), (760, 300), (w + 10, 280), (w + 10, h + 10), (310, h + 10)], (134, 116, 96), 8)
        for a, b, c, e in ((400, 214, 480, 306), (476, 176, 570, 312), (566, 200, 660, 300), (656, 158, 716, 300), (712, 210, 800, 296)): R(a, b, c, e, W, 6)
        for a, b, y, q in ((392, 488, 214, 30), (560, 666, 200, 30), (706, 806, 210, 28)): p([(a, y), ((a + b) / 2, y - q), (b, y)], T, 6)
        E(523, 168, 40, 38, (196, 78, 62), 6); R(484, 170, 562, 190, W, 5); d.line((523 * s, 130 * s, 523 * s, 96 * s), fill=INK, width=6 * s); d.line((511 * s, 108 * s, 535 * s, 108 * s), fill=INK, width=6 * s)
        p([(648, 160), (686, 108), (724, 160)], T, 6)
        for a, y, n in ((412, 236, 3), (492, 210, 3), (580, 222, 3), (668, 186, 2), (724, 230, 3)):
            for r in range(2):
                for c in range(n): R(a + c * 25, y + r * 36, a + 13 + c * 25, y + 20 + r * 36, (84, 72, 76), 3)
        for x in range(410, 800, 48): d.line((x * s, 306 * s, (x + 14) * s, 344 * s), fill=(96, 66, 46), width=6 * s)
    l = S(w, h, f); im.paste(l, (0, 0), l); return im


def athos(it, t, w, h):
    im = _athos(w, h).copy(); waves(im, 414, t, (52, 126, 172), amp=8); d = ImageDraw.Draw(im); bx = 60 + 90 * ease(t / 3); b = 5 * math.sin(t * 1.8)
    d.polygon([(bx - 10, 402 + b), (bx + 170, 402 + b), (bx + 146, 440 + b), (bx + 14, 440 + b)], fill=(250, 246, 236), outline=INK); d.line([(bx - 10, 402 + b), (bx + 170, 402 + b), (bx + 146, 440 + b), (bx + 14, 440 + b), (bx - 10, 402 + b)], fill=INK, width=6); d.rectangle((bx + 40, 366 + b, bx + 112, 402 + b), fill=(66, 116, 170), outline=INK, width=5); d.rectangle((bx + 52, 376 + b, bx + 98, 390 + b), fill=(214, 236, 244))
    waves(im, 452, t + 1, (36, 100, 148), amp=9); d = ImageDraw.Draw(im)
    if it.get("stop"):
        k = ease((t - .6) / .3)
        if k > 0: r = 74 * (1.3 - .3 * k); d.ellipse((170 - r, 190 - r, 170 + r, 190 + r), fill=(250, 248, 242), outline=RED, width=16); d.ellipse((156, 142, 184, 170), fill=INK); d.polygon([(170, 172), (136, 232), (204, 232)], fill=INK); d.line((158, 226, 158, 248), fill=INK, width=9); d.line((182, 226, 182, 248), fill=INK, width=9); d.line((170 - r * .66, 190 - r * .66, 170 + r * .66, 190 + r * .66), fill=RED, width=15)
    if it.get("who"): mu.draw(im, it["who"], 160, h, h * .84, t + .3, gest=it.get("gest", "duda"), talk=True, seed=1)
    if it.get("text"): tag(im, 220, 36, it["text"], ease((t - .5) / .3))
    return im


@functools.lru_cache(None)
def _tanger(w, h):
    im = grad(w, h, (120, 186, 230), (250, 232, 200)).copy()

    def f(d, s):
        p, R, E = _tr(s, d); C = ((250, 246, 236), (240, 228, 206), (226, 206, 176), (196, 220, 228))
        p([(-10, 260), (180, 160), (420, 100), (660, 150), (w + 10, 240), (w + 10, 420), (-10, 420)], (206, 184, 142), 6)
        for r in range(4):
            for i in range(12):
                x = -20 + i * 76 + (r % 2) * 34; y = 200 + r * 50 + abs(i - 5.5) * 11 * (1 - r * .22); a = 60 + (i * 7 + r * 3) % 24; R(x, y, x + a, y + 90, C[(i * 3 + r) % 4], 5)
                for q in range(2): R(x + 12 + q * 24, y + 18, x + 23 + q * 24, y + 38, (76, 116, 140), 3)
        R(566, 60, 612, 270, (232, 212, 176), 7); R(556, 90, 622, 104, (120, 160, 130), 5); R(576, 30, 602, 62, (232, 212, 176), 6); p([(572, 32), (589, 8), (606, 32)], (86, 140, 112), 5)
        R(-10, 404, w + 10, 432, (170, 152, 132), 6)
    l = S(w, h, f); im.paste(l, (0, 0), l); return im


def tanger(it, t, w, h):
    im = _tanger(w, h).copy(); waves(im, 436, t, (44, 122, 170), amp=7); B = it.get("banderas", ["fr", "gb", "es", "us"]); c = it.get("cambia"); q = it.get("queda", "es"); n = len(B)
    for i, f_ in enumerate(B):
        x = int(120 + i * 600 / max(1, n - 1)); u = 0 if c is None else ease((t - c - i * .15) / .4)
        if f_ == q or c is None or u <= 0: bandera(im, f_, x, 404, 84, t + i)
        elif u < 1: bandera(im, f_, x, int(404 + 120 * u), 84, t + i)
        else: bandera(im, q, x, 404, 84, t + i)
    if it.get("who"): mu.draw(im, it["who"], 420, h, h * .8, t + .3, gest=it.get("gest", "explica"), talk=True, seed=1)
    if it.get("text"): tag(im, 260, 36, it["text"], ease((t - .5) / .3))
    return im


es.SC.update(gasogeno=gasogeno, athos=athos, tanger=tanger)
