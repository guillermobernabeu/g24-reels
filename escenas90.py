"""Nonagésima tanda de escenas dibujadas para el motor v7; se registran solas en escenas.SC.

radio90    radio antigua de madera de la que salen ondas; con «dice», un bocadillo                 {"dice": str, "text"}
cartas90   montaña de cartas en una masía que va creciendo                                          {"text"}
avion90    niños con maleta que suben a un avión de hélices                                         {"text"}
cuatro90   plaza vista desde arriba con cuatro estados y un turista a cuatro patas                  {"real": seg, "text"}
"""
import functools, math
from PIL import Image, ImageDraw

import escenas as es
from engine3 import F, ease, RED
from escenas import INK, S, grad, tag
from escenas6 import _tr


@functools.lru_cache(None)
def _radio():
    def f(d, s):
        p, R, E = _tr(s, d); d.rounded_rectangle([v * s for v in (6, 6, 354, 226)], 34 * s, fill=(150, 92, 56), outline=INK, width=int(9 * s)); d.rounded_rectangle([v * s for v in (28, 30, 206, 202)], 20 * s, fill=(226, 200, 150), outline=INK, width=int(6 * s)); [d.line([v * s for v in (x, 40, x, 192)], fill=(176, 140, 92), width=int(5 * s)) for x in range(46, 200, 18)]
        R(226, 40, 334, 96, (250, 236, 186), 6); [d.line([v * s for v in (x, 50, x, 72)], fill=INK, width=int(3 * s)) for x in range(238, 330, 12)]; d.line([v * s for v in (286, 46, 286, 90)], fill=RED, width=int(5 * s)); [E(x, 154, 24, 24, (92, 58, 44), 6) or d.line([v * s for v in (x, 154, x + 12, 138)], fill=(236, 220, 190), width=int(5 * s)) for x in (252, 312)]
    return S(360, 232, f)


def radio90(it, t, w, h):
    im = grad(w, h, (206, 178, 150), (176, 144, 122)).copy(); d = ImageDraw.Draw(im); [d.rectangle((x, 0, x + 30, 384), fill=(196, 166, 140)) for x in range(0, w, 60)]; d.rectangle((-5, 384, w + 5, h + 5), fill=(120, 78, 54), outline=INK, width=8); q = it.get("dice"); x0 = 60 if q else 240; g = _radio(); im.paste(g, (x0, 158), g); d = ImageDraw.Draw(im)
    for i in range(3): r = 40 + ((t * 60 + i * 44) % 132); d.arc((x0 + 100 - r, 150 - r, x0 + 100 + r, 150 + r), 220, 320, fill=INK, width=9); d.arc((x0 + 100 - r, 150 - r, x0 + 100 + r, 150 + r), 220, 320, fill=(250, 236, 186), width=4)
    if q:
        k = ease((t - .5) / .3); L = q.split("|"); b = (450, 90, 816, 110 + 56 * len(L))
        if k > .2: d.polygon([(456, b[3] - 40), (404, b[3] + 26), (500, b[3] - 8)], fill=(252, 250, 244), outline=INK, width=6); d.rounded_rectangle(b, 26, fill=(252, 250, 244), outline=INK, width=7); d.polygon([(462, b[3] - 38), (418, b[3] + 14), (500, b[3] - 12)], fill=(252, 250, 244)); [d.text((633, 128 + i * 56), l, font=F(33, "Black"), fill=INK, anchor="mm") for i, l in enumerate(L)]
    if it.get("text"): tag(im, w // 2, 460, it["text"], ease((t - .5) / .3))
    return im


def cartas90(it, t, w, h):
    im = grad(w, h, (118, 96, 86), (86, 68, 64)).copy(); d = ImageDraw.Draw(im); [d.line((x, 0, x - 60, 130), fill=(70, 50, 44), width=26) for x in range(40, w + 100, 150)]; d.line((0, 126, w, 126), fill=INK, width=36); d.line((0, 126, w, 126), fill=(126, 84, 58), width=22); d.polygon([(600, 0), (740, 0), (560, h), (300, h)], fill=(134, 112, 98)); d.rectangle((-5, 420, w + 5, h + 5), fill=(98, 72, 60), outline=INK, width=6); n = 0
    for f in range(7):
        for i in range(13 - f * 2 + 1):
            k = ease((t - .035 * n) / .25); n += 1
            if k <= 0: continue
            x = 40 + f * 56 + i * 56 + (f * 31 + i * 17) % 22; y = 404 - f * 40 - (i * 13) % 14 - 260 * (1 - k); a = ((f * 7 + i * 11) % 9 - 4) * 3; c = ((250, 246, 234), (246, 226, 206), (228, 236, 240), (250, 236, 190))[(f + i) % 4]
            d.polygon([(x, y + a), (x + 82, y - a), (x + 84, y + 50 - a), (x + 2, y + 50 + a)], fill=c, outline=INK, width=4); d.line((x, y + a, x + 42, y + 28, x + 82, y - a), fill=INK, width=4)
    if it.get("text"): tag(im, w // 2, 462, it["text"], ease((t - .5) / .3))
    return im


@functools.lru_cache(None)
def _avion():
    def f(d, s):
        p, R, E = _tr(s, d); p([(30, 120), (14, 20), (70, 20), (116, 96)], (206, 66, 56), 7); d.rounded_rectangle([v * s for v in (24, 90, 600, 190)], 48 * s, fill=(246, 246, 248), outline=INK, width=int(8 * s)); d.line([v * s for v in (36, 152, 586, 152)], fill=(206, 66, 56), width=int(13 * s)); [d.rounded_rectangle([v * s for v in (x, 108, x + 26, 138)], 7 * s, fill=(130, 176, 204), outline=INK, width=int(4 * s)) for x in range(130, 480, 46)]; p([(530, 104), (572, 106), (590, 128), (530, 130)], (130, 176, 204), 5)
        p([(260, 168), (380, 168), (330, 250), (220, 250)], (206, 212, 222), 7); d.rounded_rectangle([v * s for v in (316, 188, 400, 224)], 16 * s, fill=(206, 212, 222), outline=INK, width=int(6 * s))
    return S(620, 260, f)


def avion90(it, t, w, h):
    im = grad(w, h, (140, 200, 232), (222, 238, 242)).copy(); d = ImageDraw.Draw(im); d.rectangle((-5, 376, w + 5, h + 5), fill=(164, 168, 178), outline=INK, width=6); g = _avion(); im.paste(g, (196, 120), g); d = ImageDraw.Draw(im); r = 44 * abs(math.sin(t * 17)) + 6; d.ellipse((594, 326 - r, 608, 326 + r), fill=(92, 96, 108), outline=INK, width=4)
    d.polygon([(150, 420), (330, 262), (352, 262), (352, 292), (196, 420)], fill=(230, 200, 110), outline=INK, width=6)
    for i in range(4):
        k = (t * .16 + i * .25) % 1; x = -30 + 380 * k; y = 420 if x < 150 else 420 - (x - 150) * .86
        if k > .97: continue
        c = ((206, 66, 56), (74, 112, 168), (110, 158, 100), (222, 164, 72))[i]; b = 3 * abs(math.sin(t * 7 + i)); d.rectangle((x - 13, y - 22, x - 3, y), fill=(62, 56, 74), outline=INK, width=4); d.rectangle((x + 3, y - 22, x + 13, y), fill=(62, 56, 74), outline=INK, width=4); d.rounded_rectangle((x - 18, y - 68 - b, x + 18, y - 18 - b), 9, fill=c, outline=INK, width=5); d.ellipse((x - 20, y - 106 - b, x + 20, y - 64 - b), fill=(238, 194, 158), outline=INK, width=5); d.pieslice((x - 21, y - 109 - b, x + 21, y - 66 - b), 180, 360, fill=((92, 60, 42), (40, 34, 38), (190, 140, 74), (110, 66, 44))[i], outline=INK, width=4); d.rectangle((x - 40, y - 36, x - 18, y - 14), fill=(150, 96, 62), outline=INK, width=4)
    if it.get("text"): tag(im, w // 2, 466, it["text"], ease((t - .5) / .3))
    return im


def cuatro90(it, t, w, h):
    im = Image.new("RGB", (w, h), (222, 190, 146)); d = ImageDraw.Draw(im); s = it.get("real"); cx, cy = 520, 240
    for (x0, y0, x1, y1), c, n, p in (((0, 0, cx, cy), (228, 176, 132), "UTAH", (110, 60)), ((cx, 0, w, cy), (176, 200, 152), "COLORADO", (720, 60)), ((0, cy, cx, h), (236, 202, 128), "ARIZONA", (110, 376)), ((cx, cy, w, h), (206, 152, 128), "NUEVO MÉXICO", (706, 376))): d.rectangle((x0, y0, x1, y1), fill=c); tag(im, *p, n, 1); d = ImageDraw.Draw(im)
    d.line((cx, 0, cx, h), fill=INK, width=9); d.line((0, cy, w, cy), fill=INK, width=9); d.ellipse((cx - 44, cy - 44, cx + 44, cy + 44), fill=(196, 160, 96), outline=INK, width=8)
    a = 4 * math.sin(t * 3)
    for x, y in ((cx - 92, cy - 74), (cx + 92, cy - 74 + a), (cx - 92, cy + 74 + a), (cx + 92, cy + 74)): d.line((cx + (28 if x > cx else -28), cy + (24 if y > cy else -24), x, y), fill=INK, width=30); d.line((cx + (28 if x > cx else -28), cy + (24 if y > cy else -24), x, y), fill=(74, 112, 168) if y > cy else (238, 194, 158), width=18)
    d.rounded_rectangle((cx - 38, cy - 40, cx + 38, cy + 48), 22, fill=(206, 66, 56), outline=INK, width=7); d.ellipse((cx - 32, cy - 88 + a, cx + 32, cy - 26 + a), fill=(116, 72, 48), outline=INK, width=7)
    if s is not None and t > s:
        k = ease((t - s) / .5); x = 236; d.line((cx - 120, cy, cx - 120 - 130 * k, cy), fill=RED, width=13); d.line((x - 26 * k, cy - 26 * k, x + 26 * k, cy + 26 * k), fill=INK, width=24); d.line((x - 26 * k, cy + 26 * k, x + 26 * k, cy - 26 * k), fill=INK, width=24); d.line((x - 26 * k, cy - 26 * k, x + 26 * k, cy + 26 * k), fill=RED, width=13); d.line((x - 26 * k, cy + 26 * k, x + 26 * k, cy - 26 * k), fill=RED, width=13); tag(im, 236, 160, "MEDIO KILÓMETRO", k)
    if it.get("text"): tag(im, w // 2, 464, it["text"], ease((t - .5) / .3))
    return im


es.SC.update(radio90=radio90, cartas90=cartas90, avion90=avion90, cuatro90=cuatro90)
