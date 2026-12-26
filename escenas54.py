"""Quincuagésima cuarta tanda de escenas dibujadas para el motor v7; se registran solas en escenas.SC.

calle     calle de Madrid de los años 20 vista desde arriba; coches por un lado o por el otro  {"lado": "izq"|"der"|"lio", "text"}
metro     túnel con dos trenes de metro antiguos que se cruzan por la izquierda                {"text"}
tanque    depósito de aceite que se vacía, con un inspector asomado                            {"who", "vacio": bool, "text"}
pasillo   valle altísimo entre montañas con caravana de yaks; dos imperios a los lados         {"a", "b", "na", "nb", "text"}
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
def _via(w, h):
    im = Image.new("RGB", (w, h), (204, 192, 172))

    def f(d, s):
        p, R, E = _tr(s, d); R(196, -10, 604, h + 10, (112, 110, 116), 9)
        for y in range(-10, h, 66): R(394, y, 406, y + 36, (240, 234, 214), 0)
        for y, c in ((-20, (196, 122, 92)), (150, (222, 190, 136)), (322, (160, 150, 172))):
            for x in (-10, 654): R(x, y, x + 156, y + 160, c, 8); [R(x + 22 + i * 44, y + 26 + j * 60, x + 48 + i * 44, y + 62 + j * 60, (92, 104, 128), 5) for i in range(3) for j in range(2)]
        for y in (70, 262, 446):
            for x in (172, 628): E(x, y, 17, 17, (98, 142, 86), 6)
    l = S(w, h, f); im.paste(l, (0, 0), l); return im


@functools.lru_cache(None)
def _auto(c):
    def f(d, s):                                                  # mira hacia arriba
        p, R, E = _tr(s, d); r = lambda b, q, k, a: d.rounded_rectangle([v * s for v in b], int(q * s), fill=k, outline=INK, width=int(a * s))
        for x in (6, 84):
            for y in (30, 116): r((x, y, x + 16, y + 38), 6, (38, 38, 44), 4)
        r((16, 6, 90, 168), 16, c, 7); r((26, 62, 80, 150), 8, (52, 46, 48), 5); R(28, 48, 78, 62, (196, 222, 234), 4)
        for x in (28, 78): E(x, 14, 8, 8, (255, 236, 150), 4)
    return S(106, 176, f)


def calle(it, t, w, h):
    im = _via(w, h).copy(); l = it.get("lado", "izq"); C = ((58, 92, 142), (164, 52, 52), (62, 112, 84), (58, 56, 66))
    for i in range(4):
        up = i % 2 == 0; Y = (t * 130 + i * 157) % (h + 220) - 190; y = h - Y - 176 if up else Y; der = l == "der" or (l == "lio" and i in (0, 3)); x = (488 if up else 206) if der else (206 if up else 488)
        if l == "lio": y = (330 - 40 * ease(t / 1.2) if up else -10 + 60 * ease(t / 1.2)) if i < 2 else (560 if up else -300); x = 206 if up else 212 
        g = _auto(C[i]); g = g if up else g.transpose(Image.FLIP_TOP_BOTTOM); im.paste(g, (int(x), int(y)), g)
    d = ImageDraw.Draw(im)
    if l == "lio" and t > 1.0:
        k = ease((t - 1) / .2); d.text((260, 256), "¡!", font=F(int(110 * k) + 1, "Black"), fill=RED, anchor="mm", stroke_width=8, stroke_fill=(255, 255, 255)); d.text((506, 256), "¡PIII!", font=F(int(62 * k * (1 + .06 * math.sin(t * 20))) + 1, "Black"), fill=(250, 208, 84), anchor="mm", stroke_width=6, stroke_fill=INK)
    if it.get("text"): tag(im, w // 2, 456, it["text"], ease((t - .5) / .3))
    return im


@functools.lru_cache(None)
def _tunel(w, h):
    im = Image.new("RGB", (w, h), (46, 44, 54))

    def f(d, s):
        p, R, E = _tr(s, d); d.pieslice([v * s for v in (14, 14, 786, 860)], 180, 360, fill=(236, 230, 214), outline=INK, width=int(10 * s)); R(18, 420, 782, h + 10, (92, 86, 88), 0)
        for r in (330, 260):
            d.arc([v * s for v in (400 - r - 20, 437 - r - 24, 400 + r + 20, 437 + r + 24)], 180, 360, fill=(206, 198, 178), width=int(4 * s))
        d.pieslice([v * s for v in (300, 190, 500, 500)], 180, 360, fill=(40, 38, 48), outline=INK, width=int(7 * s))
        for a, b in ((120, 322), (300, 376), (680, 478), (500, 424)): d.line([v * s for v in (a, h, b, 346)], fill=INK, width=int(9 * s)); d.line([v * s for v in (a, h, b, 346)], fill=(178, 178, 186), width=int(4 * s))
        for x in (250, 400, 550): E(x, 74 if x == 400 else 106, 15, 10, (255, 240, 170), 5)
    l = S(w, h, f); im.paste(l, (0, 0), l); return im


@functools.lru_cache(None)
def _vagon(luz):
    def f(d, s):
        p, R, E = _tr(s, d); d.rounded_rectangle([v * s for v in (10, 10, 270, 300)], int(34 * s), fill=(196, 48, 46), outline=INK, width=int(10 * s)); R(16, 176, 264, 206, (242, 236, 220), 5)
        for x in (32, 114, 196): R(x, 58, x + 54, 158, (178, 214, 228), 7)
        d.rounded_rectangle([v * s for v in (92, 22, 188, 48)], int(8 * s), fill=(34, 34, 42), outline=INK, width=int(4 * s)); d.text((140 * s, 35 * s), "SOL", font=F(int(20 * s), "Black"), fill=(250, 214, 96), anchor="mm")
        for x in (56, 224): E(x, 244, 21, 21, (255, 238, 160) if luz else (150, 34, 34), 7)
        R(30, 296, 250, 326, (52, 52, 62), 7)
    return S(280, 334, f)


def metro(it, t, w, h):
    im = _tunel(w, h).copy(); k = min(1, .16 + .84 * ((t * .42) % 1) ** 1.5); q = 1 - .8 * min(1, (t * .42) % 1)
    for luz, m, z in ((False, q, 1), (True, k, -1)):              # cada tren va por su izquierda
        W, H = int(280 * m * .98) + 2, int(334 * m * .98) + 2; g = _vagon(luz).resize((W, H)); x = 400 + (-z) * (36 + 168 * m); y = 336 + 128 * m; im.paste(g, (int(x - W / 2), int(y - H)), g)
    if it.get("text"): tag(im, w // 2, 456, it["text"], ease((t - .5) / .3))
    return im


@functools.lru_cache(None)
def _nave(w, h):
    im = grad(w, h, (148, 160, 172), (198, 200, 196)).copy()

    def f(d, s):
        p, R, E = _tr(s, d)
        for x in range(0, w, 100): R(x, -10, x + 8, 400, (132, 144, 156), 0)
        R(-10, 404, w + 10, h + 10, (140, 134, 126), 8)
    l = S(w, h, f); im.paste(l, (0, 0), l); return im


def tanque(it, t, w, h):
    im = _nave(w, h).copy(); d = ImageDraw.Draw(im); who = it.get("who"); v = it.get("vacio"); CX = (470, 690) if who else (190, 400, 610); lv = 1 - ease((t - .5) / 1.8) if v else 1
    for i, x in enumerate(CX):
        a, b, r = 96, 412, 92; d.rounded_rectangle((x - r, a, x + r, b), 18, fill=(120, 130, 142), outline=INK, width=9); d.ellipse((x - r, a - 26, x + r, a + 26), fill=(158, 168, 180), outline=INK, width=8)
        d.rounded_rectangle((x - 58, a + 46, x + 58, b - 28), 14, fill=(54, 58, 68), outline=INK, width=7); H = (b - 34 - (a + 54)) * lv
        if H > 6:
            Y = b - 34 - H; d.rectangle((x - 51, Y, x + 51, b - 34), fill=(222, 184, 58)); d.line([(X, Y + 3 * math.sin(X / 9 + t * 5)) for X in range(x - 51, x + 52, 6)], fill=(250, 224, 120), width=6)
        elif t > 2.2: d.text((x, 254), "0", font=F(84, "Black"), fill=RED, anchor="mm")
        d.rounded_rectangle((x - 56, b - 22, x + 56, b + 14), 7, fill=(250, 244, 226), outline=INK, width=5); d.text((x, b - 4), "ACEITE", font=F(24, "Black"), fill=INK, anchor="mm")
    if who: c = Image.new("RGBA", (w, h), (0, 0, 0, 0)); mu.draw(c, who, 180, h + 50, 410, t, gest="duda", talk=True, seed=6); im.paste(c, (0, 0), c)
    if it.get("text"): tag(im, w // 2 + (150 if who else 0), 34 if who else 460, it["text"], ease((t - .5) / .3))
    return im


@functools.lru_cache(None)
def _pamir(w, h):
    im = grad(w, h, (112, 172, 220), (226, 236, 240)).copy()

    def f(d, s):
        p, R, E = _tr(s, d)
        for pts, c in (([(-10, 400), (-10, 190), (70, 96), (150, 176), (226, 70), (330, 230), (352, 400)], (128, 122, 132)), ([(448, 400), (480, 226), (580, 80), (660, 180), (736, 104), (w + 10, 200), (w + 10, 400)], (118, 114, 126))): p(pts, c, 8)
        for a in ([(70, 96), (36, 136), (62, 130), (78, 146), (108, 134)], [(226, 70), (186, 128), (214, 118), (236, 138), (268, 134)], [(580, 80), (544, 124), (574, 116), (596, 134), (624, 134)], [(736, 104), (706, 134), (734, 130), (756, 140), (776, 134)]): p(a, (250, 250, 252), 6)
        p([(-10, 400), (300, 330), (400, 318), (500, 330), (w + 10, 400), (w + 10, h + 10), (-10, h + 10)], (158, 158, 98), 8); p([(370, 322), (430, 322), (520, h + 10), (250, h + 10)], (206, 188, 138), 5)
    l = S(w, h, f); im.paste(l, (0, 0), l); return im


@functools.lru_cache(None)
def _yak(paso):
    def f(d, s):
        p, R, E = _tr(s, d)
        for x, a in ((44, paso), (74, -paso), (112, paso), (140, -paso)): R(x + a, 84, x + a + 13, 122, (52, 40, 36), 5)
        E(92, 62, 70, 38, (74, 56, 48), 7); p([(30, 70), (44, 104), (62, 90), (80, 108), (100, 92), (120, 108), (140, 90), (154, 70)], (74, 56, 48), 5); E(166, 58, 25, 22, (62, 46, 40), 6); d.arc([v * s for v in (156, 14, 186, 48)], 90, 250, fill=(236, 226, 204), width=int(7 * s)); d.arc([v * s for v in (168, 14, 198, 48)], 290, 90, fill=(236, 226, 204), width=int(7 * s)); E(174, 56, 4, 4, (250, 250, 250), 0); d.rounded_rectangle([v * s for v in (64, 14, 118, 56)], int(8 * s), fill=(196, 72, 60), outline=INK, width=int(6 * s)); R(64, 30, 118, 38, (250, 208, 84), 0)
    return S(204, 126, f)


def pasillo(it, t, w, h):
    im = _pamir(w, h).copy()
    for i in range(3):
        k = 1.02 - i * .17; g = _yak(5 if int(t * 5 + i) % 2 else -5); g = g.resize((int(204 * k), int(126 * k))); im.paste(g, (int(-30 + 88 * t + 250 - i * 176), int(456 - 126 * k + 4 * math.sin(t * 8 + i))), g)
    d = ImageDraw.Draw(im)
    for x, a, n in ((52, it.get("a"), it.get("na")), (w - 170, it.get("b"), it.get("nb"))):
        if a: k = ease((t - .4) / .4); d.line((x, 40, x, 40 + 172 * k), fill=INK, width=9); im.paste(_flag(a, 118, 74), (x + 4, 42 + int(3 * math.sin(t * 2 + x)))); d = ImageDraw.Draw(im)
        if n: tag(im, x + 58, 146, n, ease((t - .8) / .3)); d = ImageDraw.Draw(im)
    if it.get("text"): tag(im, w // 2, 36, it["text"], ease((t - .5) / .3))
    return im


es.SC.update(calle=calle, metro=metro, tanque=tanque, pasillo=pasillo)
