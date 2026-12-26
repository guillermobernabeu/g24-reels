"""Septuagésima tercera tanda de escenas dibujadas para el motor v7; se registran solas en escenas.SC.

muelle73   muelle con niños de espaldas, cada uno con su etiqueta y su maleta, y el barco que espera   {"nieve": bool, "text"}
muro73     muro de arena que cruza el desierto, con garitas y carteles de minas                       {"largo": bool, "text"}
lote73     caja de cartón con banderas asomando, como un lote de supermercado                         {"flags": [cc...], "rotulo", "text"}
"""
import functools, math
from PIL import Image, ImageDraw

import escenas as es
from engine3 import F, ease, RED
from escenas import INK, S, grad, tag
from escenas2 import _flag
from escenas6 import _tr


@functools.lru_cache(None)
def _barco(w, h, nieve):
    im = grad(w, h, (176, 192, 210) if nieve else (150, 196, 222), (232, 236, 240) if nieve else (240, 230, 206)).copy()

    def f(d, s):
        p, R, E = _tr(s, d); R(-10, 268, w + 10, 330, (70, 116, 148), 6); R(170, 60, 214, 140, (44, 44, 52), 6); R(300, 60, 344, 140, (44, 44, 52), 6); R(120, 128, 420, 176, (244, 240, 228), 6); R(70, 172, 520, 214, (244, 240, 228), 6)
        for x in range(92, 510, 38): E(x, 194, 9, 9, (110, 160, 184), 4)
        for x in range(142, 410, 38): R(x, 142, x + 18, 160, (110, 160, 184), 4)
        p([(20, 212), (650, 212), (590, 310), (60, 310)], (46, 56, 74), 7); d.line([v * s for v in (36, 240, 634, 240)], fill=(230, 226, 210), width=int(5 * s))
        R(-10, 322, w + 10, h + 10, (228, 232, 236) if nieve else (164, 150, 132), 7)
    l = S(w, h, f); im.paste(l, (0, 0), l); return im


@functools.lru_cache(None)
def _nino(i):
    C = [(196, 82, 72), (78, 118, 160), (120, 140, 92), (206, 164, 82), (134, 100, 142)][i % 5]; g = i % 2

    def f(d, s):
        p, R, E = _tr(s, d); R(34, 118, 46, 156, (232, 190, 156), 4); R(56, 118, 68, 156, (232, 190, 156), 4); R(30, 146, 48, 162, (70, 52, 44), 4); R(54, 146, 72, 162, (70, 52, 44), 4)
        p([(30, 60), (72, 60), (84 if g else 76, 126), (18 if g else 26, 126)], C, 6); E(51, 36, 25, 27, (232, 190, 156), 6); d.pieslice([v * s for v in (24, 6, 78, 62)], 170, 370, fill=(92, 62, 44), outline=INK, width=int(5 * s))
        if g: E(24, 48, 8, 14, (92, 62, 44), 4); E(78, 48, 8, 14, (92, 62, 44), 4)
        E(43, 40, 3, 4, (40, 30, 30), 0); E(59, 40, 3, 4, (40, 30, 30), 0)
        p([(42, 74), (60, 74), (60, 96), (42, 96)], (250, 246, 230), 4); R(82, 104, 116, 134, (150, 104, 66), 5); d.arc([v * s for v in (91, 94, 107, 112)], 180, 360, fill=INK, width=int(4 * s))
    return S(122, 168, f)


def muelle73(it, t, w, h):
    im = _barco(w, h, bool(it.get("nieve"))).copy()
    for i in range(6): g = _nino(i); k = ease((t - .12 * i) / .5); im.paste(g, (int(18 + i * 112 + 60 * (1 - k)), 288 + (i % 2) * 14 - int(4 * abs(math.sin(t * 2.2 + i)))), g)
    d = ImageDraw.Draw(im)
    if it.get("nieve"):
        for i in range(36): x = (i * 97 + 18 * math.sin(t + i)) % w; y = (i * 61 + t * (40 + i % 5 * 9)) % h; d.ellipse((x - 4, y - 4, x + 4, y + 4), fill=(255, 255, 255))
    if it.get("text"): tag(im, w // 2, 34, it["text"], ease((t - .5) / .3))
    return im


@functools.lru_cache(None)
def _muro(w, h):
    im = grad(w, h, (128, 190, 224), (250, 232, 196)).copy()

    def f(d, s):
        p, R, E = _tr(s, d); E(650, 74, 34, 34, (255, 232, 150), 6); p([(-10, 240), (180, 200), (400, 232), (w + 10, 190), (w + 10, h + 10), (-10, h + 10)], (230, 194, 130), 6)
        p([(-10, 300), (-10, 250), (110, 226), (260, 236), (430, 262), (600, 330), (w + 10, 392), (w + 10, h + 10), (420, h + 10), (290, 372), (140, 316)], (204, 160, 96), 7)
        d.line([v * s for v in (-10, 250, 110, 226, 260, 236, 430, 262, 600, 330, w + 10, 392)], fill=(150, 108, 62), width=int(9 * s))
        for x, y, k in ((96, 226, .6), (286, 238, .8), (470, 276, 1.05)): R(x - 20 * k, y - 60 * k, x + 20 * k, y + 6, (176, 150, 116), 6); R(x - 13 * k, y - 48 * k, x + 13 * k, y - 32 * k, (60, 52, 48), 4); p([(x - 28 * k, y - 58 * k), (x, y - 84 * k), (x + 28 * k, y - 58 * k)], (122, 92, 64), 6)
        for x, y in ((96, 372), (232, 424)): R(x - 3, y, x + 4, y + 44, (110, 84, 60), 3); p([(x - 36, y + 2), (x, y - 52), (x + 37, y + 2)], (236, 196, 62), 6); R(x - 4, y - 32, x + 5, y - 16, INK, 0); E(x, y - 8, 5, 5, INK, 0)
    l = S(w, h, f); im.paste(l, (0, 0), l); return im


def muro73(it, t, w, h):
    im = _muro(w, h).copy(); d = ImageDraw.Draw(im)
    if it.get("largo"):
        k = ease((t - .5) / 1.8); s = f"{int(2700 * k):,}".replace(",", ".") + " km"; f = F(56, "Black"); a = d.textlength("2.700 km", font=f) / 2 + 26; d.rounded_rectangle((w / 2 - a, 30, w / 2 + a, 112), 14, fill=(252, 248, 236), outline=INK, width=7); d.text((w / 2, 71), s, font=f, fill=RED, anchor="mm")
    for i in range(7): x = (i * 117 + t * 90) % (w + 80) - 40; y = 330 + (i * 53 % 120); d.line((x, y, x + 34, y - 3), fill=(244, 220, 170), width=4)
    if it.get("text"): tag(im, w // 2, 456, it["text"], ease((t - .5) / .3))
    return im


@functools.lru_cache(None)
def _caja():
    def f(d, s):
        p, R, E = _tr(s, d); p([(10, 26), (490, 26), (462, 196), (38, 196)], (206, 164, 110), 8); p([(10, 26), (490, 26), (486, 54), (14, 54)], (226, 188, 134), 6); R(228, 54, 272, 194, (232, 210, 160), 0)
    return S(500, 204, f)


def lote73(it, t, w, h):
    im = grad(w, h, (92, 128, 156), (52, 78, 104)).copy(); d = ImageDraw.Draw(im); fl = it.get("flags", []); m = (len(fl) + 1) // 2
    for i, c in enumerate(fl):
        r = i >= m; n = i - m if r else i; k = ease((t - .2 - .09 * i) / .35)
        if k <= 0: continue
        x = int(w / 2 + (n - ((len(fl) - m if r else m) - 1) / 2) * 62 - 36); y = int((162 if r else 86) + 110 * (1 - k)); big = c == "es"; d.line((x + 2, y, x + 2, 280), fill=INK, width=6); g = _flag(c, 60, 40); im.paste(g, (x, y))
        if big: d.rectangle((x - 5, y - 1, x + 65, y + 53), outline=(255, 214, 90), width=5)
    g = _caja(); im.paste(g, (w // 2 - 250, 232), g); f = F(54, "Black"); s = it.get("rotulo", "PACK DE 16"); a = d.textlength(s, font=f) / 2 + 24; d.rounded_rectangle((w / 2 - a, 308, w / 2 + a, 388), 12, fill=RED, outline=INK, width=6); d.text((w / 2, 348), s, font=f, fill=(255, 255, 255), anchor="mm")
    if it.get("text"): tag(im, w // 2, 460, it["text"], ease((t - .5) / .3))
    return im


es.SC.update(muelle73=muelle73, muro73=muro73, lote73=lote73)
