"""Cuadragésima cuarta tanda de escenas dibujadas para el motor v7; se registran solas en escenas.SC.

liberland   orilla con bosque junto al Danubio, bandera y lancha          {"bandera", "lancha", "text"}
ensaladilla fuente de ensaladilla con un cartel que cambia de nombre      {"nombres": [..], "paso", "who", "text"}
pista       avión que cruza una carretera con barreras y peatones         {"avion", "text"}
"""
import functools, math
from PIL import Image, ImageDraw

import escenas as es
import munecos as mu
from engine3 import F, ease, RED
from escenas import INK, S, grad, tag
from escenas6 import _tr


@functools.lru_cache(None)
def _rio(w, h):
    im = grad(w, h, (134, 196, 232), (240, 240, 214)).copy()

    def f(d, s):
        p, R, E = _tr(s, d); p([(-10, 190), (160, 170), (420, 186), (w + 10, 166), (w + 10, 260), (-10, 260)], (120, 168, 112), 7)
        R(-10, 244, w + 10, h + 10, (78, 142, 182), 7); p([(150, h + 10), (190, 392), (300, 340), (470, 326), (620, 350), (w + 10, 330), (w + 10, h + 10)], (222, 202, 150), 8); p([(300, h + 10), (330, 400), (460, 366), (640, 384), (w + 10, 366), (w + 10, h + 10)], (134, 178, 104), 7)
        for i, x in enumerate((404, 470, 640, 700, 762)):
            y = 398 + (i * 23) % 30; R(x - 7, y - 60, x + 7, y, (122, 84, 58), 5); E(x, y - 96, 36, 46, ((74, 140, 84), (92, 158, 90))[i % 2], 6)
    l = S(w, h, f); im.paste(l, (0, 0), l); return im


def liberland(it, t, w, h):
    im = _rio(w, h).copy(); d = ImageDraw.Draw(im)
    for i in range(6): x = (i * 61 + t * 14) % 330 - 40; y = 262 + (i * 37) % 60; d.arc((x, y, x + 46, y + 14), 200, 340, fill=(206, 230, 240), width=5)
    if it.get("bandera", True):
        k = ease((t - .3) / .5); y = 380 - 230 * k; d.line((560, 140, 560, 396), fill=INK, width=9); b = 4 * math.sin(t * 3); d.rectangle((564, y, 694, y + 82 + b), fill=(246, 206, 60), outline=INK, width=6); d.rectangle((567, y + 30, 691, y + 50), fill=(34, 32, 40)); d.ellipse((608, y + 20, 650, y + 62), fill=(250, 246, 238), outline=INK, width=5); d.polygon([(614, y + 50), (629, y + 28), (644, y + 50)], fill=(96, 150, 90))
    if it.get("lancha"):
        x = -220 + min(300, t * 120); y = 318 + 4 * math.sin(t * 3); d.polygon([(x, y), (x + 210, y), (x + 176, y + 44), (x + 24, y + 44)], fill=(52, 84, 150), outline=INK, width=7); d.rectangle((x + 60, y - 46, x + 130, y), fill=(238, 240, 244), outline=INK, width=6); d.text((x + 104, y + 22), "POLICÍA", font=F(24, "Black"), fill=(250, 250, 250), anchor="mm")
        on = int(t * 4) % 2; d.ellipse((x + 84, y - 62, x + 106, y - 44), fill=((226, 52, 52), (70, 130, 230))[on], outline=INK, width=5)
    if it.get("text"): tag(im, w // 2, 40, it["text"], ease((t - .5) / .3))
    return im


@functools.lru_cache(None)
def _fuente():
    def f(d, s):
        p, R, E = _tr(s, d); E(210, 150, 200, 56, (248, 248, 244), 8); E(210, 140, 160, 40, (226, 230, 234), 5)
        p([(70, 140), (100, 84), (160, 50), (220, 40), (280, 56), (326, 96), (350, 140), (210, 168)], (250, 238, 190), 8)
        for i in range(26): x = 104 + (i * 61) % 212; y = 86 + (i * 37) % 62; a = abs(x - 210) / 130; y = max(y, 62 + 50 * a); E(x, y, 9, 8, ((112, 172, 82), (236, 132, 62), (112, 172, 82), (206, 60, 56))[i % 4], 4)
        for x in (150, 210, 270): p([(x - 22, 72 - (6 if x == 210 else 0)), (x + 20, 64), (x + 24, 74), (x - 18, 84)], (206, 60, 56), 4)
        E(210, 40, 17, 15, (112, 150, 70), 5); E(210, 40, 6, 5, (206, 60, 56), 3)
    return S(420, 214, f)


def ensaladilla(it, t, w, h):
    im = grad(w, h, (246, 222, 176), (232, 190, 134)).copy(); d = ImageDraw.Draw(im); who = it.get("who"); cx = w // 2 + (120 if who else 0)
    for i in range(0, w, 100): d.rectangle((i, 300, i + 100, 372), fill=((250, 248, 240), (92, 146, 190))[(i // 100) % 2], outline=INK, width=4)
    d.rectangle((-5, 372, w + 5, h + 5), fill=(142, 92, 62), outline=INK, width=8); g = _fuente(); im.paste(g, (cx - 210, 226), g)
    L = it["nombres"]; T = it.get("paso", 1.5); i = min(len(L) - 1, int(max(0, t - .2) / T)); d.rounded_rectangle((cx - 230, 62, cx + 230, 196), 12, fill=(48, 74, 62), outline=INK, width=9); d.rounded_rectangle((cx - 218, 74, cx + 218, 184), 8, outline=(190, 146, 92), width=6)
    d.line((cx - 180, 62, cx - 150, 0), fill=INK, width=6); d.line((cx + 180, 62, cx + 150, 0), fill=INK, width=6); k = ease((t - .2 - i * T) / .25) if i else 1
    a, b = L[i].split("\n"); d.text((cx, 106), a, font=F(38, "Black"), fill=(250, 246, 232), anchor="mm"); d.text((cx, 152), b, font=F(int(34 + 8 * k), "Black"), fill=(250, 210, 96), anchor="mm")
    if who: mu.draw(im, who, 140, h + 10, 400, t, gest="explica", talk=True, seed=8)
    if it.get("text"): tag(im, cx, 446, it["text"], ease((t - .5) / .3))
    return im


@functools.lru_cache(None)
def _aeropuerto(w, h):
    im = grad(w, h, (130, 194, 232), (240, 240, 220)).copy()

    def f(d, s):
        p, R, E = _tr(s, d); p([(300, 250), (420, 130), (500, 60), (540, 40), (640, 150), (w + 10, 210), (w + 10, 260), (300, 260)], (158, 152, 146), 8); p([(330, 250), (470, 170), (620, 190), (w + 10, 236), (w + 10, 260), (330, 260)], (116, 158, 100), 6)
        R(-10, 246, w + 10, 280, (74, 146, 194), 6); R(-10, 276, w + 10, 392, (92, 96, 106), 7)
        for i in range(8): R(20 + i * 104, 326, 76 + i * 104, 340, (248, 248, 244), 0)
        p([(290, 276), (400, 276), (470, h + 10), (190, h + 10)], (120, 124, 134), 6); R(-10, 392, 200, h + 10, (138, 178, 108), 6); R(462, 392, w + 10, h + 10, (138, 178, 108), 6)
    l = S(w, h, f); im.paste(l, (0, 0), l); return im


@functools.lru_cache(None)
def _jet():
    def f(d, s):
        p, R, E = _tr(s, d); W = (246, 248, 250); p([(40, 80), (14, 10), (56, 10), (104, 74)], (206, 62, 62), 7); p([(20, 84), (60, 66), (330, 66), (376, 84), (386, 100), (364, 116), (60, 118)], W, 8)
        p([(150, 104), (220, 104), (150, 156), (118, 156)], (198, 208, 220), 6); E(206, 128, 26, 13, (120, 130, 146), 5)
        for x in range(96, 320, 26): R(x, 80, x + 12, 94, (84, 146, 196), 3)
        p([(338, 74), (362, 84), (366, 92), (336, 92)], (84, 146, 196), 4); E(112, 150, 11, 11, (50, 50, 58), 5); E(318, 136, 11, 11, (50, 50, 58), 5); R(314, 116, 322, 128, INK, 0)
    return S(400, 170, f)


def pista(it, t, w, h):
    im = _aeropuerto(w, h).copy(); d = ImageDraw.Draw(im); av = it.get("avion", True)
    if av: g = _jet(); x = int(-420 + (t * 250) % (w + 700)); im.paste(g, (x, 192), g)
    for x0, s in ((196, 1), (470, -1)):
        d.rectangle((x0 - 10, 366, x0 + 10, 436), fill=(236, 196, 70), outline=INK, width=6); a = 0 if av else 1.15; L = 128
        for q in range(4):
            u, v = q / 4, (q + 1) / 4; A = (x0 + s * L * u * math.cos(a), 378 - L * u * math.sin(a)); B = (x0 + s * L * v * math.cos(a), 378 - L * v * math.sin(a)); d.line((*A, *B), fill=INK, width=19)
        for q in range(4):
            u, v = q / 4, (q + 1) / 4; A = (x0 + s * L * u * math.cos(a), 378 - L * u * math.sin(a)); B = (x0 + s * L * v * math.cos(a), 378 - L * v * math.sin(a)); d.line((*A, *B), fill=((222, 52, 52), (250, 250, 250))[q % 2], width=10)
    d.rounded_rectangle((520, 356, 552, 424), 8, fill=(44, 46, 56), outline=INK, width=5); d.ellipse((526, 362, 546, 382), fill=(236, 54, 54) if av and int(t * 3) % 2 == 0 else (92, 40, 44)); d.ellipse((526, 394, 546, 414), fill=(38, 72, 48) if av else (72, 206, 104))
    for i, (px, c) in enumerate(((272, (206, 84, 70)), (330, (74, 130, 190)), (390, (236, 180, 76)))):
        y = 446 if av else 446 - (t * 22 + i * 14) % 130; k = 1 - (446 - y) / 330; b = 0 if av else 6 * math.sin(t * 9 + i * 2); x = 332 + (px - 332) * k
        for s in (-1, 1): d.line((x + s * 7 * k, y, x + s * 7 * k + s * b, y + 34 * k), fill=INK, width=int(13 * k))
        d.rounded_rectangle((x - 19 * k, y - 46 * k, x + 19 * k, y + 8 * k), 9, fill=c, outline=INK, width=5); d.ellipse((x - 17 * k, y - 82 * k, x + 17 * k, y - 46 * k), fill=((92, 62, 46), (52, 42, 44), (186, 134, 74))[i], outline=INK, width=5)
    if it.get("text"): tag(im, w // 2, 40, it["text"], ease((t - .5) / .3))
    return im


es.SC.update(liberland=liberland, ensaladilla=ensaladilla, pista=pista)
