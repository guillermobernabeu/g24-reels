"""Septuagésima séptima tanda de escenas dibujadas para el motor v7; se registran solas en escenas.SC.

estatua77   estatua sobre su pedestal junto a la muralla; con «quita», una grúa se la lleva        {"quita": bool, "text"}
firma77     cola de firmas: el libro abierto, una dedicatoria que se tacha                          {"tacha": seg, "text"}
cuna77      habitación de hospital con cuna y tulipanes; con «raya», un trozo de otro país dentro    {"raya": bool, "tulipanes": bool, "text"}
"""
import functools, math
from PIL import Image, ImageDraw

import escenas as es
from engine3 import F, ease, RED
from escenas import INK, S, grad, tag
from escenas2 import _flag
from escenas6 import _tr


@functools.lru_cache(None)
def _plaza(w, h):
    im = grad(w, h, (150, 198, 226), (246, 232, 206)).copy()

    def f(d, s):
        p, R, E = _tr(s, d); R(-10, 170, w + 10, 390, (206, 178, 132), 7)
        for x in range(-10, w + 10, 74): R(x, 140, x + 44, 180, (206, 178, 132), 6)
        for i in range(22): x = (i * 131) % w; y = 206 + (i * 47) % 150; d.line([v * s for v in (x, y, x + 34, y)], fill=(168, 140, 98), width=int(4 * s))
        R(-10, 384, w + 10, h + 10, (178, 166, 150), 7); R(150, 296, 290, 410, (196, 192, 184), 7); R(138, 282, 302, 304, (216, 212, 204), 6)
    l = S(w, h, f); im.paste(l, (0, 0), l); return im


@functools.lru_cache(None)
def _estatua():
    C = (108, 122, 104)

    def f(d, s):
        p, R, E = _tr(s, d); R(44, 172, 64, 236, C, 5); R(74, 172, 94, 236, C, 5); p([(36, 92), (102, 92), (110, 178), (28, 178)], C, 6); p([(34, 96), (16, 150), (32, 156), (46, 112)], C, 5); p([(104, 96), (122, 150), (106, 156), (92, 112)], C, 5)
        d.line([v * s for v in (120, 146, 128, 232)], fill=INK, width=int(6 * s)); E(69, 62, 26, 30, C, 6); p([(36, 46), (102, 46), (92, 26), (46, 26)], C, 6); d.line([v * s for v in (36, 132, 102, 132)], fill=INK, width=int(5 * s))
        for x in (60, 78): E(x, 62, 3, 3, INK, 0)
    return S(138, 240, f)


def estatua77(it, t, w, h):
    im = _plaza(w, h).copy(); d = ImageDraw.Draw(im); q = it.get("quita"); g = _estatua(); k = ease((t - 1.1) / 2.2) if q else 0; x, y = 151 + int(250 * max(0, k - .35) / .65), 48 - int(24 * min(1, k / .35))
    if q:
        d.rounded_rectangle((470, 318, 680, 400), 12, fill=(240, 186, 62), outline=INK, width=8); d.rounded_rectangle((604, 256, 680, 326), 10, fill=(240, 186, 62), outline=INK, width=8); d.rectangle((622, 272, 664, 304), fill=(170, 210, 224), outline=INK, width=4)
        for a in (520, 636): d.ellipse((a - 29, 376, a + 29, 434), fill=(44, 44, 50), outline=INK, width=6)
        c = x + 69; d.line((540, 322, c, 14), fill=INK, width=20); d.line((540, 322, c, 14), fill=(240, 186, 62), width=10); sl = c
    if q and k > 0 and k < 1: g = g.rotate(4 * math.sin(t * 3), resample=Image.BICUBIC, center=(69, 0))
    im.paste(g, (x, y), g)
    if q: [d.line((sl, 6, a, y + 112), fill=(246, 236, 210), width=6) for a in (x + 30, x + 108)]; d.rectangle((x + 28, y + 108, x + 110, y + 118), fill=(246, 236, 210), outline=INK, width=2)
    if it.get("text"): tag(im, w // 2, 456, it["text"], ease((t - .5) / .3))
    return im


def firma77(it, t, w, h):
    im = grad(w, h, (128, 92, 70), (92, 66, 54)).copy(); d = ImageDraw.Draw(im)
    d.polygon([(96, 72), (w / 2, 92), (w - 96, 72), (w - 70, 398), (w / 2, 420), (70, 398)], fill=(248, 240, 220), outline=INK); d.line((96, 72, w / 2, 92, w - 96, 72, w - 70, 398, w / 2, 420, 70, 398, 96, 72), fill=INK, width=8); d.line((w / 2, 92, w / 2, 420), fill=INK, width=6)
    for i in range(8): d.line((118 - i * 2, 122 + i * 32, w / 2 - 32, 134 + i * 32), fill=(178, 168, 150), width=7)
    d.text((w * .72, 136), "Dedicado a…", font=F(32, "Black"), fill=(60, 74, 130), anchor="mm"); k = min(1, max(0, (t - .3) / 1.5))
    P = [(w / 2 + 44 + u * 2.3, 198 + (u // 40) * 0 + 16 * math.sin(u / 5) * (1 if u % 34 > 7 else .3)) for u in range(0, 101)]
    for j in range(3):
        n = int(max(0, min(1, k * 3 - j)) * 100)
        if n > 1: d.line([(a, b + 52 * j) for a, b in P[:n]], fill=(60, 74, 130), width=6, joint="curve")
    c = it.get("tacha")
    if c and t > c: a = ease((t - c) / .4); d.line((w / 2 + 34, 316, w / 2 + 34 + 240 * a, 316 - 136 * a), fill=RED, width=13); d.line((w / 2 + 34, 180, w / 2 + 34 + 240 * a, 180 + 136 * a), fill=RED, width=13)
    if it.get("text"): tag(im, w // 2, 458, it["text"], ease((t - .5) / .3))
    return im


@functools.lru_cache(None)
def _hosp(w, h):
    im = grad(w, h, (206, 226, 226), (232, 240, 234)).copy()

    def f(d, s):
        p, R, E = _tr(s, d); R(-10, 376, w + 10, h + 10, (176, 190, 184), 7); R(40, 60, 190, 220, (150, 200, 228), 7); d.line([v * s for v in (115, 60, 115, 220)], fill=INK, width=int(6 * s)); d.line([v * s for v in (40, 140, 190, 140)], fill=INK, width=int(6 * s)); R(28, 218, 202, 236, (250, 248, 240), 5)
        R(w - 176, 90, w - 60, 384, (226, 214, 190), 7); E(w - 82, 244, 7, 7, (214, 172, 84), 4); R(w - 146, 124, w - 90, 172, (250, 248, 240), 5); R(w - 124, 132, w - 112, 164, (206, 60, 58), 0); R(w - 136, 142, w - 100, 154, (206, 60, 58), 0)
        R(264, 254, 456, 338, (252, 250, 244), 7); [R(x, 254, x + 6, 338, (206, 200, 186), 0) for x in range(284, 450, 26)]; p([(276, 256), (276, 236), (330, 216), (420, 226), (446, 256)], (236, 158, 96), 6); E(312, 226, 25, 23, (240, 200, 170), 5); d.arc([v * s for v in (302, 224, 311, 231)], 0, 180, fill=INK, width=int(3 * s)); d.arc([v * s for v in (315, 224, 324, 231)], 0, 180, fill=INK, width=int(3 * s))
        for x in (284, 436): d.line([v * s for v in (x, 338, x, 372)], fill=INK, width=int(9 * s)); E(x, 378, 11, 11, (80, 80, 88), 4)
    l = S(w, h, f); im.paste(l, (0, 0), l); return im


def cuna77(it, t, w, h):
    im = _hosp(w, h).copy(); d = ImageDraw.Draw(im)
    if it.get("raya"):
        k = ease((t - .5) / 1.2); X = [(226, 110), (496, 110), (496, 408), (226, 408), (226, 110)]; L = 1136 * k; e = 0
        for a, b in zip(X, X[1:]):
            n = math.dist(a, b); m = 0
            while m < n and e + m < L: u, v = m / n, min(1, (m + 16) / n); d.line((a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u, a[0] + (b[0] - a[0]) * v, a[1] + (b[1] - a[1]) * v), fill=RED, width=9); m += 28
            e += n
        if k > .9: d.rectangle((311, 126, 411, 190), fill=INK); im.paste(_flag("nl", 92, 52), (315, 128))
    if it.get("tulipanes"):
        C = [(214, 62, 70), (246, 190, 66), (232, 122, 160), (240, 128, 60)]
        for i in range(15):
            k = ease((t - .3 - i * .08) / .5); x = 26 + i * 47; y = 446 - (i % 2) * 16
            if k <= 0: continue
            top = y - 62 * k; d.line((x, y + 40, x, top), fill=(74, 134, 78), width=8); d.polygon([(x - 17, top - 28 * k), (x - 8, top - 15 * k), (x, top - 34 * k), (x + 8, top - 15 * k), (x + 17, top - 28 * k), (x + 15, top + 4), (x, top + 13), (x - 15, top + 4)], fill=C[i % 4], outline=INK)
    if it.get("text"): tag(im, w // 2, 34, it["text"], ease((t - .5) / .3))
    return im


es.SC.update(estatua77=estatua77, firma77=firma77, cuna77=cuna77)
