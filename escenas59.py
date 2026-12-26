"""Quincuagésima novena tanda de escenas dibujadas para el motor v7; se registran solas en escenas.SC.

fuerte59   fuerte en lo alto de un monte, de noche; linternas que bajan u horizonte con Francia   {"luces": bool, "francia": bool, "text"}
frasco     botella antigua de jarabe en un mostrador; con «duda» aparece otra botella y un «?»    {"etiqueta": [2 líneas], "otra": bool, "duda": bool, "text"}
martin     croquis de dos islas en un río que se van juntando; frontera opcional                  {"junta": segundo, "raya": bool, "text"}
"""
import functools, math
from PIL import Image, ImageDraw

import escenas as es
from engine3 import F, ease, RED
from escenas import INK, S, grad, tag
from escenas2 import _flag
from escenas6 import _tr


@functools.lru_cache(None)
def _monte(w, h, fr):
    im = grad(w, h, (18, 24, 48), (64, 74, 112)).copy()

    def f(d, s):
        p, R, E = _tr(s, d); E(680, 80, 36, 36, (244, 238, 208), 0)
        for x, y in ((60, 60), (150, 110), (300, 36), (420, 70), (560, 40), (600, 140), (770, 150)): E(x, y, 3, 3, (236, 234, 214), 0)
        if fr:
            p([(-10, 330), (120, 236), (230, 300), (360, 200), (500, 292), (620, 216), (w + 10, 320), (w + 10, h + 10), (-10, h + 10)], (52, 60, 92), 7); p([(320, 230), (360, 200), (402, 228), (380, 236), (356, 226)], (206, 214, 228), 4)
            p([(-10, 420), (200, 380), (460, 410), (w + 10, 366), (w + 10, h + 10), (-10, h + 10)], (36, 52, 58), 8)
        else:
            p([(-10, 440), (150, 330), (290, 196), (560, 190), (690, 320), (w + 10, 430), (w + 10, h + 10), (-10, h + 10)], (42, 62, 62), 9)
            R(286, 130, 566, 204, (112, 108, 112), 8)
            for x in range(286, 560, 44): R(x, 112, x + 24, 132, (112, 108, 112), 6)
            R(398, 150, 450, 204, (44, 40, 50), 6)
            for x in (314, 350, 480, 520): R(x, 152, x + 16, 176, (240, 206, 110), 4)
            for x, y in ((120, 380), (230, 330), (600, 330), (700, 400), (420, 300), (330, 420), (520, 420)): p([(x - 20, y + 26), (x, y - 26), (x + 20, y + 26)], (30, 48, 48), 5)
    l = S(w, h, f); im.paste(l, (0, 0), l); return im


def fuerte59(it, t, w, h):
    fr = bool(it.get("francia")); im = _monte(w, h, fr).copy(); d = ImageDraw.Draw(im)
    if it.get("luces"):
        for i in range(16):
            u = (t * .16 + i * .061) % 1; s = -1 if i % 2 else 1; x = 424 + s * (20 + 300 * u ** 1.1) + 14 * math.sin(i * 2.3 + t); y = 210 + 236 * u + 10 * math.sin(i * 1.7); r = 5 + 3 * u; d.ellipse((x - 3 * r, y - 3 * r, x + 3 * r, y + 3 * r), fill=(74, 84, 66)); d.ellipse((x - r, y - r, x + r, y + r), fill=(255, 232, 140))
    if fr:
        k = ease((t - .5) / .4)
        if k > .05: d.line((500, 290, 500, 290 - 170 * k), fill=INK, width=8); im.paste(_flag("fr", 104, 66), (504, int(294 - 170 * k + 3 * math.sin(t * 3)))); d = ImageDraw.Draw(im)
        for i in range(3): x = 90 + i * 62 + 60 * min(t, 5); y = 404 - 12 * math.sin(x / 60) * .4 + 3 * math.sin(t * 7 + i); d.ellipse((x - 11, y - 46, x + 11, y - 24), fill=(20, 24, 36)); d.rounded_rectangle((x - 13, y - 24, x + 13, y + 10), 9, fill=(20, 24, 36)); q = 7 * math.sin(t * 7 + i * 2); d.line((x, y + 6, x - q, y + 32), fill=(20, 24, 36), width=8); d.line((x, y + 6, x + q, y + 32), fill=(20, 24, 36), width=8)
    if it.get("text"): tag(im, w // 2, 40 if not it.get("bajo") else 460, it["text"], ease((t - .5) / .3))
    return im


@functools.lru_cache(None)
def _botica(w, h):
    im = grad(w, h, (142, 98, 66), (110, 72, 50)).copy()

    def f(d, s):
        p, R, E = _tr(s, d)
        for y in (110, 236):
            R(-10, y, w + 10, y + 16, (92, 58, 40), 6)
            for i, x in enumerate(range(20, w, 62)):
                c = ((120, 158, 128), (190, 142, 82), (150, 98, 92), (108, 132, 158))[(i + y) % 4]; H = 54 + (i * 7) % 20; d.rounded_rectangle([v * s for v in (x, y - H, x + 36, y)], int(7 * s), fill=c, outline=INK, width=int(5 * s)); R(x + 11, y - H - 14, x + 25, y - H + 2, (222, 200, 160), 4)
        R(-10, 414, w + 10, h + 10, (76, 46, 34), 9)
    l = S(w, h, f); im.paste(l, (0, 0), l); return im


@functools.lru_cache(None)
def _bote(c, a, b, curva):
    def f(d, s):
        p, R, E = _tr(s, d)
        if curva: p([(66, 60), (114, 60), (118, 130), (152, 176), (140, 236), (152, 330), (28, 330), (40, 236), (28, 176), (62, 130)], c, 9); R(60, 34, 120, 62, (186, 46, 42), 7)
        else: d.rounded_rectangle([v * s for v in (20, 118, 160, 334)], int(24 * s), fill=c, outline=INK, width=int(9 * s)); R(66, 52, 114, 126, c, 8); R(58, 28, 122, 56, (212, 176, 120), 7)
        R(24 if not curva else 34, 196, 156 if not curva else 146, 284, (250, 240, 212), 6)
        d.text((90 * s, 224 * s), a, font=F(int((26 if len(a) < 7 else 20) * s), "Black"), fill=RED, anchor="mm"); d.text((90 * s, 258 * s), b, font=F(int((30 if len(b) < 7 else 22) * s), "Black"), fill=INK, anchor="mm")
        d.line([v * s for v in (44, 150, 44, 186)], fill=(255, 255, 255), width=int(7 * s))
    return S(180, 346, f)


def frasco(it, t, w, h):
    im = _botica(w, h).copy(); e = it.get("etiqueta", ["KOLA", "COCA"]); o = it.get("otra"); k = ease((t - .15) / .4); g = _bote((112, 66, 40), e[0], e[1], False); x = 200 if o else 400; im.paste(g, (x - 90, int(82 + 40 * (1 - k))), g)
    if o: q = ease((t - .8) / .4); g = _bote((82, 44, 34), "1886", "EE. UU.", True); q > .05 and im.paste(g, (510, int(82 + 60 * (1 - q))), g)
    d = ImageDraw.Draw(im)
    if it.get("duda"):
        z = ease((t - 1.3) / .3)
        if z > .05: d.text((400, 236), "?", font=F(int((170 + 10 * math.sin(t * 4)) * z), "Black"), fill=(250, 214, 90), anchor="mm", stroke_width=9, stroke_fill=INK)
    if it.get("text"): tag(im, w // 2, 456, it["text"], ease((t - .5) / .3))
    return im


@functools.lru_cache(None)
def _isl(tipo):
    def f(d, s):
        p, R, E = _tr(s, d)
        if tipo: p([(20, 150), (50, 60), (140, 20), (250, 40), (300, 120), (280, 210), (170, 250), (60, 226)], (106, 162, 90), 9); [E(x, y, 17, 17, (74, 130, 70), 5) for x, y in ((90, 90), (200, 80), (150, 190), (240, 170))]; R(130, 116, 164, 142, (246, 238, 218), 5); p([(122, 118), (147, 98), (172, 118)], (168, 66, 54), 5)
        else: p([(16, 110), (60, 30), (170, 16), (240, 70), (232, 150), (130, 190), (40, 176)], (222, 204, 140), 9); [E(x, y, 11, 11, (128, 164, 92), 4) for x, y in ((90, 80), (150, 60), (180, 120))]
    return S(320, 270, f)


def martin(it, t, w, h):
    im = grad(w, h, (170, 140, 96), (150, 122, 84)).copy(); d = ImageDraw.Draw(im)
    for r in range(9): y = 30 + r * 56; d.line([(x, y + 5 * math.sin(x / 40 + t * 1.6 + r)) for x in range(-10, w + 12, 10)], fill=(188, 160, 116), width=4)
    T = it.get("junta"); k = 1 if T is None else ease((t - T) / 1.6); s = .35 + .65 * k; a = _isl(True); b = _isl(False); b = b.resize((int(320 * s), int(270 * s))); im.paste(b, (int(184 + 320 * .5 * (1 - s) - 90 * (1 - k)), int(88 + 135 * (1 - s) - 20 * (1 - k))), b); im.paste(a, (330, 156), a); d = ImageDraw.Draw(im)
    if it.get("raya"):
        q = ease((t - .5) / .6); P = [(366, 244), (386, 214), (420, 196), (446, 184)]; n = max(1, int(len(P) * q + .01)); d.line(P[:n + 1] if n < len(P) else P, fill=RED, width=11)
        for x, y, c in ((230, 60, "uy"), (560, 180, "ar")): z = ease((t - .9) / .3); z > .05 and (d.line((x, y + 110, x, y + 110 - 120 * z), fill=INK, width=7), im.paste(_flag(c, 96, 60), (x + 3, int(y + 112 - 122 * z)))); d = ImageDraw.Draw(im)
    for x, y, n in ((500, 438, "MARTÍN GARCÍA"), (190, 300, "TIMOTEO DOMÍNGUEZ")): (n[0] == "M" or k > .5) and d.text((x, y), n, font=F(27, "Black"), fill=(255, 255, 255), anchor="mm", stroke_width=5, stroke_fill=INK)
    if it.get("text"): tag(im, w // 2 - 190, 456, it["text"], ease((t - .5) / .3))
    return im


es.SC.update(fuerte59=fuerte59, frasco=frasco, martin=martin)
