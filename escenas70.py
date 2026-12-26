"""Septuagésima tanda de escenas dibujadas para el motor v7; se registran solas en escenas.SC.

belchite70  las ruinas del pueblo viejo y, con «nuevo», el pueblo nuevo al lado                  {"nuevo": bool, "text"}
rios70      mapa de Cospaia: dos arroyos con el mismo nombre y la franja de en medio              {"franja": bool, "tabaco": bool, "text"}
crucero70   barco de guerra que llega a Lisboa, con la torre de Belém                             {"who", "text"}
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
def _belch(w, h, nuevo):
    im = grad(w, h, (226, 178, 128), (246, 226, 188)).copy(); M, M2 = (190, 140, 102), (166, 116, 84)

    def f(d, s):
        p, R, E = _tr(s, d); R(-10, 372, w + 10, h + 10, (204, 172, 122), 8)
        p([(40, 380), (40, 236), (74, 250), (96, 222), (124, 252), (150, 238), (150, 380)], M, 7); R(70, 286, 104, 330, (120, 84, 66), 5)
        R(196, 90, 258, 380, M, 8); p([(190, 92), (206, 60), (222, 78), (238, 44), (264, 92)], M2, 7); R(212, 126, 242, 172, (246, 214, 168), 5); R(212, 204, 242, 246, (246, 214, 168), 5)
        p([(258, 380), (258, 206), (300, 186), (330, 214), (352, 196), (372, 240), (372, 380)], M2, 7); d.pieslice([v * s for v in (284, 276, 346, 400)], 180, 360, fill=(246, 214, 168), outline=INK, width=int(6 * s)); R(284, 338, 346, 380, (246, 214, 168), 5)
        for x, y, r in ((160, 388, 16), (186, 396, 12), (386, 390, 17), (412, 398, 11)): E(x, y, r, r * .7, M2, 5)
        if nuevo:
            for x in (468, 562, 656): R(x, 270, x + 84, 384, (250, 246, 236), 7); p([(x - 10, 274), (x + 42, 232), (x + 94, 274)], (196, 88, 64), 7); R(x + 30, 324, x + 54, 384, (94, 124, 110), 5); R(x + 8, 292, x + 26, 314, (120, 160, 180), 4)
        else:
            p([(440, 380), (440, 270), (476, 254), (506, 286), (540, 262), (556, 380)], M, 7); p([(610, 380), (612, 310), (650, 290), (686, 322), (700, 380)], M2, 7); R(476, 312, 508, 380, (120, 84, 66), 5)
    l = S(w, h, f); im.paste(l, (0, 0), l); return im


def belchite70(it, t, w, h):
    im = _belch(w, h, bool(it.get("nuevo"))).copy()
    if it.get("nuevo"): k = ease((t - .3) / .3); tag(im, 220, 420, "VIEJO", k); tag(im, 606, 420, "NUEVO", k)
    if it.get("text"): tag(im, w // 2 + 110, 40, it["text"], ease((t - .5) / .3))
    return im


@functools.lru_cache(None)
def _rios(w, h, franja, tab):
    im = grad(w, h, (196, 214, 160), (182, 202, 146)).copy()

    def f(d, s):
        p, R, E = _tr(s, d); A = [(x, 176 + 20 * math.sin(x / 90)) for x in range(-20, w + 30, 14)]; B = [(x, 326 + 18 * math.sin(x / 80 + 1.4)) for x in range(-20, w + 30, 14)]
        p([(-20, -20)] + A + [(w + 20, -20)], (226, 206, 160), 2); p([(-20, h + 20)] + B + [(w + 20, h + 20)], (232, 196, 176), 2)
        if franja: p(A + B[::-1], (244, 208, 92), 4)
        for q in (A, B): d.line([v * s for xy in q for v in xy], fill=INK, width=int(26 * s)); d.line([v * s for xy in q for v in xy], fill=(92, 156, 200), width=int(15 * s))
        if tab:
            for i in range(9): x = 60 + i * 84; y = 262 + (i % 2) * 14; d.line([v * s for v in (x, y + 20, x, y - 20)], fill=(60, 96, 52), width=int(6 * s)); E(x - 13, y - 2, 15, 8, (92, 146, 72), 4); E(x + 13, y - 10, 15, 8, (92, 146, 72), 4)
        elif franja:
            for x in (340, 400, 460): R(x - 16, 250, x + 16, 276, (250, 244, 232), 5); p([(x - 22, 252), (x, 230), (x + 22, 252)], (188, 84, 66), 5)
    l = S(w, h, f); im.paste(l, (0, 0), l); return im


def rios70(it, t, w, h):
    fr = bool(it.get("franja")) and t > it.get("a", .6); im = _rios(w, h, fr, bool(it.get("tabaco"))).copy(); k = ease((t - .15) / .3)
    tag(im, w // 2, 74, "FLORENCIA", k); tag(im, w // 2, 432, "EL PAPA", k)
    if not it.get("tabaco"): tag(im, 640, 178, "RÍO", ease((t - .4) / .3)); tag(im, 640, 326, "RÍO", ease((t - .7) / .3))
    if it.get("text") and fr: tag(im, 172, 236, it["text"], ease((t - it.get("a", .6) - .2) / .3))
    return im


@functools.lru_cache(None)
def _lisboa(w, h):
    im = grad(w, h, (126, 184, 222), (242, 232, 206)).copy()

    def f(d, s):
        p, R, E = _tr(s, d); p([(-10, 300), (130, 240), (300, 280), (520, 236), (w + 10, 290), (w + 10, 350), (-10, 350)], (196, 178, 140), 6)
        for i in range(9): x = 250 + i * 44; R(x, 262 - (i % 3) * 14, x + 40, 344, ((246, 226, 190), (236, 190, 160), (250, 244, 230))[i % 3], 5); p([(x - 4, 264 - (i % 3) * 14), (x + 20, 244 - (i % 3) * 14), (x + 44, 264 - (i % 3) * 14)], (194, 94, 70), 5)
        R(66, 150, 170, 356, (240, 230, 206), 8); R(48, 290, 220, 360, (228, 216, 190), 8)
        for x in (60, 92, 124, 156): R(x, 130, x + 22, 156, (240, 230, 206), 5)
        for x in (62, 174): p([(x - 14, 128), (x, 100), (x + 14, 128)], (228, 216, 190), 5)
        R(104, 190, 134, 236, (96, 82, 74), 5); R(-10, 350, w + 10, h + 10, (62, 126, 164), 8)
    l = S(w, h, f); im.paste(l, (0, 0), l); return im


@functools.lru_cache(None)
def _barco70():
    def f(d, s):
        p, R, E = _tr(s, d); p([(6, 120), (394, 112), (350, 184), (44, 184)], (140, 150, 162), 8); R(110, 78, 280, 120, (166, 176, 186), 6); R(160, 44, 226, 82, (166, 176, 186), 6); R(238, 40, 262, 80, (120, 130, 142), 5)
        R(60, 94, 106, 120, (120, 130, 142), 5); d.line([v * s for v in (64, 100, 20, 88)], fill=INK, width=int(8 * s)); d.line([v * s for v in (192, 44, 192, 4)], fill=INK, width=int(6 * s)); [E(x, 146, 7, 7, (70, 80, 92), 4) for x in range(100, 330, 46)]
    g = S(400, 190, f).copy(); g.paste(_flag("es", 52, 32), (196, 4)); return g


def crucero70(it, t, w, h):
    im = _lisboa(w, h).copy(); g = _barco70(); x = int(w - (w - 330) * ease((t + .4) / 2.6)); im.paste(g, (x, 236 + int(4 * math.sin(t * 2))), g); d = ImageDraw.Draw(im)
    for i in range(6): xx = (i * 151 + t * 18) % (w + 60) - 30; yy = 424 + (i % 2) * 22; d.line((xx, yy, xx + 42, yy), fill=(150, 200, 222), width=5)
    im.paste(_flag("pt", 96, 60), (668, 28))
    if it.get("text"): tag(im, w // 2 - 40, 44, it["text"], ease((t - .5) / .3))
    return im


es.SC.update(belchite70=belchite70, rios70=rios70, crucero70=crucero70)
