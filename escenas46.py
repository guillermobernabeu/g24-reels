"""Cuadragésima sexta tanda de escenas dibujadas para el motor v7; se registran solas en escenas.SC.

chipre    base británica junto a un pueblo chipriota                      {"avion", "text"}
caracas   hotel de noche del que sale un coche                            {"sale": segundo o None, "text"}
tabarca   isla llana amurallada con barcas que llegan                     {"barcas", "who", "text"}
"""
import functools, math
from PIL import Image, ImageDraw

import escenas as es
import munecos as mu
from engine3 import F, ease
from escenas import INK, S, grad, tag
from escenas2 import _flag
from escenas6 import _tr


@functools.lru_cache(None)
def _chipre(w, h):
    im = grad(w, h, (120, 190, 232), (246, 238, 208)).copy()

    def f(d, s):
        p, R, E = _tr(s, d); R(-10, 262, w + 10, 306, (66, 158, 200), 6); R(-10, 300, w + 10, h + 10, (226, 202, 144), 7)
        for i, x in enumerate((26, 112, 206)): R(x, 266 + (i % 2) * 18, x + 78, 356 + (i % 2) * 10, (250, 248, 240), 6); R(x + 14, 290 + (i % 2) * 18, x + 32, 314 + (i % 2) * 18, (70, 128, 184), 4); R(x + 46, 312 + (i % 2) * 14, x + 64, 356 + (i % 2) * 10, (70, 128, 184), 4)
        p([(112, 284), (112, 262), (150, 226), (190, 262), (190, 284)], (74, 134, 194), 6); d.line((151 * s, 226 * s, 151 * s, 200 * s), fill=INK, width=6 * s); d.line((142 * s, 210 * s, 160 * s, 210 * s), fill=INK, width=6 * s)
        # base: hangar, torre de control y antenas
        p([(470, 366), (470, 306), (510, 268), (600, 268), (640, 306), (640, 366)], (128, 142, 116), 7); R(496, 310, 614, 366, (84, 94, 82), 5)
        R(690, 226, 722, 366, (196, 200, 206), 6); p([(674, 226), (682, 186), (730, 186), (738, 226)], (112, 168, 200), 6); R(-10, 404, w + 10, h + 10, (120, 126, 136), 6)
        for i in range(8): R(20 + i * 104, 434, 74 + i * 104, 446, (248, 248, 244), 0)
        for y in range(278, 388, 22): d.line((364 * s, y * s, 436 * s, (y + 22) * s), fill=INK, width=4 * s); d.line((364 * s, (y + 22) * s, 436 * s, y * s), fill=INK, width=4 * s)
        for x in (364, 400, 436): R(x - 4, 268, x + 5, 398, (150, 156, 164), 4)
    l = S(w, h, f); im.paste(l, (0, 0), l); return im


def chipre(it, t, w, h):
    im = _chipre(w, h).copy(); d = ImageDraw.Draw(im); d.line((400, 128, 400, 276), fill=INK, width=8)
    for x, fl in ((286, "cy"), (404, "gb")): im.paste(_flag(fl, 110, 68), (x, 130 + int(3 * math.sin(t * 2))))
    if it.get("avion", True):
        x = -160 + (t * 190) % (w + 360); y = 92 - 10 * math.sin(t); d.polygon([(x, y), (x + 116, y - 6), (x + 146, y + 6), (x + 114, y + 16), (x, y + 14)], fill=(142, 154, 168), outline=INK, width=6); d.polygon([(x, y + 2), (x - 14, y - 32), (x + 16, y - 30), (x + 34, y)], fill=(120, 132, 148), outline=INK, width=6); d.polygon([(x + 46, y + 8), (x + 22, y + 42), (x + 48, y + 42), (x + 88, y + 10)], fill=(120, 132, 148), outline=INK, width=6)
    if it.get("text"): tag(im, w // 2, 440, it["text"], ease((t - .5) / .3))
    return im


@functools.lru_cache(None)
def _caracas(w, h):
    im = grad(w, h, (24, 30, 66), (78, 72, 110)).copy()

    def f(d, s):
        p, R, E = _tr(s, d); p([(-10, 270), (120, 170), (260, 214), (420, 130), (590, 206), (w + 10, 150), (w + 10, 380), (-10, 380)], (38, 52, 76), 6)
        for i in range(34): x = (i * 97) % w; y = 238 + (i * 53) % 90; R(x, y, x + 7, y + 7, (246, 206, 110), 0)
        R(70, 74, 330, 388, (214, 188, 150), 8); R(96, 88, 304, 130, (60, 36, 56), 6); d.text((200 * s, 109 * s), "HOTEL", font=F(30 * s, "Black"), fill=(252, 196, 92), anchor="mm")
        for r in range(3):
            for c in range(4): R(94 + c * 56, 146 + r * 54, 126 + c * 56, 182 + r * 54, ((250, 214, 120), (70, 78, 108), (70, 78, 108), (250, 214, 120), (70, 78, 108))[(r * 3 + c * 2) % 5], 5)
        R(164, 314, 236, 388, (92, 58, 44), 6); R(146, 302, 254, 318, (182, 60, 60), 6); R(-10, 384, w + 10, h + 10, (72, 74, 90), 7)
        for i in range(7): R(30 + i * 120, 440, 90 + i * 120, 450, (240, 220, 140), 0)
        R(700, 200, 710, 390, (120, 124, 136), 5); R(664, 192, 712, 206, (120, 124, 136), 5)
    l = S(w, h, f); im.paste(l, (0, 0), l); return im


@functools.lru_cache(None)
def _coche63():
    def f(d, s):
        p, R, E = _tr(s, d); p([(8, 96), (12, 66), (60, 58), (92, 22), (190, 22), (222, 58), (286, 68), (292, 98)], (62, 92, 122), 8); p([(76, 58), (98, 32), (136, 32), (136, 58)], (190, 214, 230), 5); p([(146, 58), (146, 32), (184, 32), (206, 58)], (190, 214, 230), 5); R(10, 78, 290, 86, (206, 212, 220), 3)
        for x in (68, 234): E(x, 98, 24, 24, (34, 34, 42), 6); E(x, 98, 10, 10, (206, 212, 220), 4)
        E(284, 74, 7, 8, (254, 236, 150), 4)
    return S(300, 128, f)


def caracas(it, t, w, h):
    im = _caracas(w, h).copy(); sale = it.get("sale", 1.3); x = 264
    if sale is not None and t > sale: x += 60 * (t - sale) + 120 * (t - sale) ** 2
    g = _coche63(); d = ImageDraw.Draw(im, "RGBA"); X = int(x); d.polygon([(X + 288, 366), (X + 440, 336), (X + 440, 424), (X + 288, 384)], fill=(254, 236, 150, 90)); im.paste(g, (X, int(296 + 2 * math.sin(t * 16))), g)
    if it.get("text"): tag(im, w // 2 + 130, 40, it["text"], ease((t - .5) / .3))
    return im


@functools.lru_cache(None)
def _tabarca(w, h):
    im = grad(w, h, (124, 194, 234), (246, 240, 214)).copy()

    def f(d, s):
        p, R, E = _tr(s, d); R(-10, 270, w + 10, h + 10, (52, 152, 188), 7); p([(250, 336), (290, 292), (780, 286), (w + 10, 300), (w + 10, 350), (300, 356)], (206, 178, 122), 7)
        R(310, 236, 780, 306, (232, 206, 154), 7)
        for i in range(16): R(310 + i * 30, 224, 324 + i * 30, 240, (232, 206, 154), 5)
        p([(520, 306), (520, 262), (548, 240), (576, 262), (576, 306)], (108, 78, 58), 6)
        R(600, 130, 700, 226, (246, 230, 196), 7); R(690, 96, 728, 226, (246, 230, 196), 7); p([(592, 132), (650, 98), (694, 132)], (190, 104, 74), 6); E(709, 126, 9, 13, (80, 80, 98), 4)
        for i, x in enumerate((336, 396, 456, 740)): R(x, 190, x + 50, 228, ((250, 246, 236), (150, 196, 214), (246, 214, 160))[i % 3], 5); R(x + 18, 204, x + 32, 228, (92, 96, 118), 3)
    l = S(w, h, f); im.paste(l, (0, 0), l); return im


@functools.lru_cache(None)
def _barca():
    def f(d, s):
        p, R, E = _tr(s, d); d.line((96 * s, 10 * s, 96 * s, 112 * s), fill=INK, width=8 * s); p([(102, 12), (102, 92), (174, 92)], (250, 244, 226), 6)
        for x, c in ((52, (190, 74, 62)), (76, (74, 118, 160)), (128, (214, 166, 74))): R(x - 12, 78, x + 12, 114, c, 5); E(x, 64, 13, 14, (232, 184, 146), 5)
        p([(8, 108), (190, 108), (164, 144), (34, 144)], (156, 96, 60), 7)
    return S(200, 150, f)


def tabarca(it, t, w, h):
    im = _tabarca(w, h).copy(); d = ImageDraw.Draw(im)
    for i in range(8): x = (i * 113 + t * 16) % (w + 60) - 30; y = 366 + (i * 41) % 100; d.arc((x, y, x + 44, y + 14), 200, 340, fill=(208, 236, 240), width=5)
    if it.get("barcas", True):
        g = _barca()
        for i in range(2): im.paste(g, (int((200 if it.get("who") else -20) + i * 210 + min(t * 24, 110)), int(296 + i * 24 + 4 * math.sin(t * 2 + i))), g)
    if it.get("who"): mu.draw(im, it["who"], 140, h + 10, 400, t, gest="explica", talk=True, seed=2)
    if it.get("text"): tag(im, w // 2, 40, it["text"], ease((t - .5) / .3))
    return im


es.SC.update(chipre=chipre, caracas=caracas, tabarca=tabarca)
