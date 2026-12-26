"""Septuagésima sexta tanda de escenas dibujadas para el motor v7; se registran solas en escenas.SC.

palio76    entrada a la catedral: alguien camina bajo un palio que llevan cuatro varas          {"who", "text"}
patada76   verja entre dos países; dos guardias con cresta levantan la pierna por turnos        {"cerrada": bool, "text"}
caramelo76 caramelo con palo; con «logo», la margarita amarilla; con «mano», la mano manchada    {"logo": bool, "mano": bool, "text"}
"""
import functools, math
from PIL import Image, ImageDraw

import escenas as es
import munecos as mu
from engine3 import F, ease, RED
from escenas import INK, S, grad, tag
from escenas2 import _flag
from escenas6 import _tr


@functools.lru_cache(None)
def _catedral(w, h):
    im = grad(w, h, (142, 186, 216), (246, 232, 204)).copy()

    def f(d, s):
        p, R, E = _tr(s, d); R(150, 110, w - 150, 400, (212, 188, 150), 7); p([(150, 112), (w // 2, 30), (w - 150, 112)], (196, 170, 132), 7)
        for x in (60, w - 160): R(x, 40, x + 100, 400, (222, 200, 162), 7); p([(x - 8, 42), (x + 50, -40), (x + 108, 42)], (150, 98, 78), 7); R(x + 34, 74, x + 66, 124, (88, 74, 70), 5); R(x + 34, 170, x + 66, 220, (88, 74, 70), 5)
        E(w // 2, 128, 38, 38, (110, 150, 180), 6); d.pieslice([v * s for v in (w // 2 - 96, 186, w // 2 + 96, 390)], 180, 360, fill=(92, 62, 50), outline=INK, width=int(7 * s)); R(w // 2 - 96, 286, w // 2 + 96, 400, (92, 62, 50), 6); R(-10, 396, w + 10, h + 10, (176, 160, 140), 7)
        p([(w // 2 - 92, 400), (w // 2 + 92, 400), (w // 2 + 190, h + 10), (w // 2 - 190, h + 10)], (166, 44, 50), 5)
    l = S(w, h, f); im.paste(l, (0, 0), l); return im


def palio76(it, t, w, h):
    im = _catedral(w, h).copy(); d = ImageDraw.Draw(im); b = int(5 * abs(math.sin(t * 3))); x0, x1, y = w // 2 - 172, w // 2 + 172, 118 + b
    for x in (x0 + 34, x1 - 34): d.rectangle((x - 5, y + 20, x + 5, 420), fill=(214, 172, 84), outline=INK, width=3)
    mu.draw(im, it.get("who", "franco_1940"), w // 2, h + 34 - b, h * .74, t, gest="quieto", talk=False, seed=1); d = ImageDraw.Draw(im)
    for x in (x0, x1): d.rectangle((x - 6, y + 20, x + 6, h), fill=(232, 192, 100), outline=INK, width=3)
    d.polygon([(x0 - 14, y), (x0 + 30, y - 38), (x1 - 30, y - 38), (x1 + 14, y)], fill=(250, 240, 214), outline=INK); d.rectangle((x0 - 16, y, x1 + 16, y + 40), fill=(248, 232, 190), outline=INK, width=6)
    for i in range(13): a = x0 - 12 + i * 29; d.pieslice((a, y + 24, a + 26, y + 56), 0, 180, fill=(226, 184, 92), outline=INK, width=3)
    if it.get("text"): tag(im, w // 2, 34, it["text"], ease((t - .5) / .3))
    return im


@functools.lru_cache(None)
def _verja(w, h):
    im = grad(w, h, (242, 184, 120), (252, 230, 186)).copy()

    def f(d, s):
        p, R, E = _tr(s, d); R(-10, 380, w + 10, h + 10, (178, 164, 148), 7)
        for i in range(9):
            for x0 in (0, w - 170): R(x0 + i * 19, 300 + (i % 2) * 10, x0 + i * 19 + 17, 330 + (i % 2) * 10, ((222, 120, 70), (90, 140, 100), (240, 226, 200))[i % 3], 3); E(x0 + i * 19 + 8, 292 + (i % 2) * 10, 8, 9, (186, 134, 98), 3)
        for x0 in (-10, w - 180): R(x0, 334, x0 + 190, 382, (222, 206, 180), 5)
        for x, c in ((w // 2 - 122, (236, 140, 62)), (w // 2 + 94, (64, 124, 84))): R(x, 120, x + 28, 384, c, 6); E(x + 14, 112, 18, 18, (246, 240, 224), 5)
    l = S(w, h, f); im.paste(l, (0, 0), l); return im


def _guardia(d, x, y, m, c, tur, k):
    L = lambda pts, wd, col: (d.line(pts, fill=INK, width=wd + 8, joint="curve"), d.line(pts, fill=col, width=wd, joint="curve"))
    L([(x, y - 92), (x - 4 * m, y)], 20, c); a = math.radians(8 + 122 * k); q = (x + m * math.sin(a) * 92, y - 92 + math.cos(a) * 92); L([(x, y - 92), q], 20, c); d.ellipse((q[0] - 15, q[1] - 13, q[0] + 15, q[1] + 13), fill=(44, 40, 44)); d.ellipse((x - 19 - 4 * m, y - 10, x + 19 - 4 * m, y + 8), fill=(44, 40, 44))
    d.rounded_rectangle((x - 29, y - 190, x + 29, y - 84), 12, fill=c, outline=INK, width=6); d.rectangle((x - 29, y - 118, x + 29, y - 104), fill=tur); L([(x - 26 * m, y - 176), (x - 44 * m, y - 118)], 14, c); L([(x + 24 * m, y - 176), (x + 40 * m, y - 124 - 40 * k)], 14, c)
    d.ellipse((x - 25, y - 246, x + 25, y - 190), fill=(184, 130, 94), outline=INK, width=6); d.rectangle((x - 14, y - 212, x + 14, y - 206), fill=(40, 30, 30)); d.ellipse((x + 6 * m - 3, y - 228, x + 6 * m + 3, y - 221), fill=INK)
    d.rounded_rectangle((x - 30, y - 258, x + 30, y - 230), 9, fill=tur, outline=INK, width=5); d.polygon([(x - 6, y - 256), (x - 34, y - 304), (x - 10, y - 298), (x, y - 314), (x + 10, y - 298), (x + 34, y - 304), (x + 6, y - 256)], fill=tur, outline=INK)


def patada76(it, t, w, h):
    im = _verja(w, h).copy(); d = ImageDraw.Draw(im); a = 0 if it.get("cerrada") else ease((t - .4) / .8)
    for m in (-1, 1):
        x = w // 2 + m * 94; e = x - m * (94 - 74 * a)
        d.line((x, 200, e, 200 + 14 * a), fill=INK, width=9); d.line((x, 366, e, 366 + 18 * a), fill=INK, width=9)
        for i in range(1, 6): g = x + (e - x) * i / 5; d.line((g, 200 + 14 * a * i / 5, g, 366 + 18 * a * i / 5), fill=INK, width=7)
    for c, x in (("in", 26), ("pk", w - 134)): y = 30 + 26 * math.sin(t * .7) ** 2; d.rectangle((x - 4, y - 4, x + 112, y + 72), fill=INK); im.paste(_flag(c, 108, 62), (x, int(y)))
    k = [max(0, math.sin(t * 2.6 + z)) ** .7 for z in (0, math.pi)]; _guardia(d, w // 2 - 196, 436, 1, (178, 152, 104), (204, 58, 50), k[0]); _guardia(d, w // 2 + 196, 436, -1, (62, 66, 74), (42, 44, 50), k[1])
    if it.get("text"): tag(im, w // 2, 462, it["text"], ease((t - .5) / .3))
    return im


def caramelo76(it, t, w, h):
    lo = it.get("logo"); im = grad(w, h, (250, 214, 120) if not lo else (120, 188, 214), (246, 176, 96) if not lo else (226, 242, 246)).copy(); d = ImageDraw.Draw(im); cx, cy = w / 2, 190 + 6 * math.sin(t * 2)
    d.rounded_rectangle((cx - 9, cy + 90, cx + 9, cy + 262), 8, fill=(252, 250, 244), outline=INK, width=6); d.ellipse((cx - 122, cy - 122, cx + 122, cy + 122), fill=(214, 62, 70), outline=INK, width=9); d.arc((cx - 92, cy - 92, cx + 92, cy + 92), 190, 250, fill=(248, 170, 168), width=14)
    if lo:
        k = ease((t - .5) / .7)
        if k > 0:
            for i in range(8): a = i * math.pi / 4 + t * .3; r = 62 * k; x, y = cx + math.cos(a) * r, cy + math.sin(a) * r; q = 33 * k; d.ellipse((x - q, y - q, x + q, y + q), fill=(252, 208, 60), outline=INK, width=4)
            r = 54 * k; d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(252, 208, 60)); d.text((cx, cy), "DULCE", font=F(max(8, int(34 * k)), "Black"), fill=RED, anchor="mm")
    if it.get("mano"):
        for x, y, r in ((150, 330, 30), (206, 372, 18), (560, 316, 24), (612, 366, 34), (520, 390, 14)): e = r * ease((t - .4) / .5); d.ellipse((x - e, y - e, x + e, y + e), fill=(214, 62, 70), outline=INK, width=4)
    if it.get("text"): tag(im, w // 2, 34, it["text"], ease((t - .5) / .3))
    return im


es.SC.update(palio76=palio76, patada76=patada76, caramelo76=caramelo76)
