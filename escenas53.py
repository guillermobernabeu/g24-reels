"""Quincuagésima tercera tanda de escenas dibujadas para el motor v7; se registran solas en escenas.SC.

teletipo  máquina de teletipo que escribe líneas en el papel, de noche      {"lineas": [[texto, seg]...], "who", "hora", "text"}
canonero  barco de guerra por un río; balas a las dos orillas opcionales    {"balas": bool, "regla": texto, "text"}
"""
import functools, math
from PIL import Image, ImageDraw

import escenas as es
import munecos as mu
from engine3 import F, ease, RED
from escenas import INK, S, grad, tag
from escenas6 import _tr


@functools.lru_cache(None)
def _redaccion(w, h):
    im = grad(w, h, (62, 72, 96), (38, 44, 62)).copy()

    def f(d, s):
        p, R, E = _tr(s, d)
        for x in (36, 640): R(x, 40, x + 126, 206, (22, 28, 52), 8); R(x + 59, 40, x + 67, 206, (92, 96, 112), 3); E(x + 98, 74, 12, 12, (246, 240, 206), 3)
        R(-10, 392, w + 10, h + 10, (112, 80, 60), 8); R(-10, 392, w + 10, 410, (136, 98, 72), 5)
    l = S(w, h, f); im.paste(l, (0, 0), l); return im


@functools.lru_cache(None)
def _maquina():
    def f(d, s):
        p, R, E = _tr(s, d); r = lambda b, q, c, k: d.rounded_rectangle([v * s for v in b], int(q * s), fill=c, outline=INK, width=int(k * s))
        r((10, 6, 430, 74), 18, (128, 138, 152), 8); r((0, 62, 440, 176), 24, (156, 166, 180), 9)
        for j in range(3):
            for i in range(11): E(66 + i * 30 + j * 8, 96 + j * 27, 10, 10, (244, 240, 230), 4)
        r((36, 22, 404, 40), 8, (40, 42, 52), 4)
    return S(440, 184, f)


def teletipo(it, t, w, h):
    im = _redaccion(w, h).copy(); d = ImageDraw.Draw(im); who = it.get("who"); X = 210 if not who else 330; L = it.get("lineas") or []
    n = sum(1 for _, a in L if t > a); up = sum(ease((t - a) / .3) for _, a in L if t > a) * 46; top = 224 - 46 - up
    d.rectangle((X + 42, top, X + 398, 246), fill=(252, 249, 238), outline=INK, width=7)
    for i, (s, a) in enumerate(L[:n]):
        y = top + 34 + i * 46; k = int(len(s) * min(1, (t - a) / .55)); q = 32
        while d.textlength(s, font=F(q, "Black")) > 326: q -= 1
        d.text((X + 58, y), s[:k], font=F(q, "Black"), fill=INK, anchor="lm")
    b = 2 * math.sin(t * 60) if any(0 < t - a < .6 for _, a in L) else 0
    g = _maquina(); im.paste(g, (X, int(222 + b)), g)
    if who: c = Image.new("RGBA", (w, h), (0, 0, 0, 0)); mu.draw(c, who, 156, h + 60, 400, t, gest="senala", talk=True, seed=3); im.paste(c, (0, 0), c)
    d = ImageDraw.Draw(im)
    if it.get("hora"): x = 104 if not who else 716; d.ellipse((x - 52, 236, x + 52, 340), fill=(250, 248, 240), outline=INK, width=8); H, M = it["hora"]; a = (M / 60) * math.tau; q = ((H % 12 + M / 60) / 12) * math.tau; d.line((x, 288, x + 38 * math.sin(a), 288 - 38 * math.cos(a)), fill=INK, width=6); d.line((x, 288, x + 24 * math.sin(q), 288 - 24 * math.cos(q)), fill=RED, width=8)
    if it.get("text"): tag(im, w // 2, 456, it["text"], ease((t - .5) / .3))
    return im


@functools.lru_cache(None)
def _riogrande(w, h):
    im = Image.new("RGB", (w, h), (216, 190, 122))

    def f(d, s):
        p, R, E = _tr(s, d); R(-10, -10, w + 10, 150, (128, 164, 92), 0); R(-10, 372, w + 10, h + 10, (128, 164, 92), 0); p([(-10, 176), (200, 152), (430, 176), (640, 150), (w + 10, 170), (w + 10, 356), (640, 376), (430, 352), (200, 376), (-10, 352)], (62, 142, 176), 9)
        for x, y, k in ((70, 92, .9), (196, 58, .8), (330, 104, 1), (560, 62, .9), (716, 104, 1), (106, 470, 1), (300, 440, .8), (520, 478, 1), (690, 446, .85)):
            R(x - 7 * k, y, x + 7 * k, y + 34 * k, (108, 78, 58), 5); E(x, y - 14 * k, 40 * k, 32 * k, (76, 124, 70), 6)
    l = S(w, h, f); im.paste(l, (0, 0), l); return im


def canonero(it, t, w, h):
    im = _riogrande(w, h).copy(); d = ImageDraw.Draw(im); x = -60 + 330 * ease(t / 1.4) + 9 * t; y = 262 + 4 * math.sin(t * 2.4)
    for i in range(7): X = (i * 133 - t * 60) % (w + 60) - 30; Y = 196 + (i * 47) % 138; d.line((X, Y, X + 38, Y), fill=(150, 206, 226), width=5)
    P = [(x - 90, y - 34), (x + 90, y - 34), (x + 146, y), (x + 90, y + 34), (x - 90, y + 34), (x - 108, y)]; d.polygon(P, fill=(146, 98, 64)); d.line(P + [P[0]], fill=INK, width=8, joint="curve"); d.rectangle((x - 78, y - 16, x + 74, y + 16), fill=(196, 150, 100), outline=INK, width=4)
    for m in (-44, 34): d.polygon([(x + m, y - 58), (x + m + 30, y), (x + m, y + 58)], fill=(250, 246, 234), outline=INK); d.line((x + m, y - 58, x + m + 30, y, x + m, y + 58, x + m, y - 58), fill=INK, width=6, joint="curve")
    for z in (-1, 1):
        for m in (-62, -8, 52): d.line((x + m, y + z * 30, x + m, y + z * 52), fill=(44, 44, 54), width=12)
    if it.get("balas"):
        for i in range(6):
            u = ((t - 1.1) * .8 - i * .16) % 1.2
            if t > 1.1 and 0 < u < 1:
                z = 1 if i % 2 else -1; m = (-62, -8, 52)[i // 2]; X = x + m + 30 * u; Y = y + z * (52 + 160 * u); r = 11 + 7 * math.sin(u * math.pi); d.ellipse((X - r, Y - r, X + r, Y + r), fill=(44, 44, 54), outline=INK, width=4)
                if u < .2: R = 34 * (1 - u * 3); d.ellipse((x + m - R, y + z * 64 - R, x + m + R, y + z * 64 + R), fill=(240, 236, 226))
    if it.get("regla"):
        k = ease((t - .8) / .7)
        for z, Y0, Y1 in ((-1, 168, 34), (1, 360, 478)):
            Y = Y0 + (Y1 - Y0) * k
            for i in range(20): X = i * 44 + 6; d.line((X, Y, X + 24, Y), fill=RED, width=9)
            d.line((690, Y0, 690, Y), fill=INK, width=6)
            if k > .8: tag(im, 690, (Y0 + Y1) // 2, it["regla"], 1); d = ImageDraw.Draw(im)
    if it.get("text"): tag(im, 300, 456, it["text"], ease((t - .5) / .3))
    return im


es.SC.update(teletipo=teletipo, canonero=canonero)
