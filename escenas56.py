"""Quincuagésima sexta tanda de escenas dibujadas para el motor v7; se registran solas en escenas.SC.

jungholz   dos trozos de un país que solo se tocan en la cima de una montaña; coche que da el rodeo  {"coche": bool, "lupa": bool, "text"}
buzon      buzón de pueblo de montaña con dos códigos postales o dos monedas                          {"a", "b", "ta", "tb", "text"}
clipper    atolón en anillo visto desde arriba, con su laguna; barco y banderas opcionales            {"flags": [códigos], "gana": código, "barco": bool, "text"}
maletin40  maletín lleno de dólares que va pasando por delante de una fila de generales               {"text"}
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
def _croquis(w, h):
    im = Image.new("RGB", (w, h), (236, 222, 176))

    def f(d, s):
        p, R, E = _tr(s, d)
        for x, y in ((90, 70), (180, 420), (60, 300), (640, 60), (730, 150), (560, 90), (330, 60)): p([(x - 20, y + 20), (x, y - 24), (x + 20, y + 20)], (112, 150, 96), 5)
        p([(-10, h + 10), (-10, 474), (150, 462), (330, 476), (430, 420), (470, 330), (520, 372), (610, 392), (700, 360), (w + 10, 380), (w + 10, h + 10)], (222, 108, 96), 9)
        p([(470, 330), (424, 306), (330, 312), (250, 270), (236, 190), (290, 130), (380, 118), (440, 160), (462, 230)], (222, 108, 96), 9)
        for x, y, c in ((300, 200, (246, 240, 226)), (346, 176, (240, 214, 160)), (352, 236, (246, 240, 226))): R(x, y, x + 34, y + 28, c, 5); p([(x - 6, y + 2), (x + 17, y - 20), (x + 40, y + 2)], (122, 66, 50), 5)
    l = S(w, h, f); im.paste(l, (0, 0), l); return im


@functools.lru_cache(None)
def _coche(c):
    def f(d, s):
        p, R, E = _tr(s, d); d.rounded_rectangle([v * s for v in (24, 6, 76, 34)], int(10 * s), fill=c, outline=INK, width=int(5 * s)); d.rounded_rectangle([v * s for v in (4, 24, 96, 50)], int(9 * s), fill=c, outline=INK, width=int(5 * s)); R(34, 13, 66, 26, (200, 226, 238), 3)
        for x in (26, 74): E(x, 50, 10, 10, (40, 40, 46), 4)
    return S(100, 64, f)


CAMINO = ((372, 226), (470, 190), (560, 210), (640, 270), (650, 350), (620, 440))


def jungholz(it, t, w, h):
    im = _croquis(w, h).copy(); d = ImageDraw.Draw(im)
    for x, y, s, c in ((610, 470, "AUSTRIA", (255, 255, 255)), (640, 34, "ALEMANIA", (92, 92, 70)), (338, 284, "JUNGHOLZ", (255, 255, 255))): d.text((x, y), s, font=F(34 if s != "JUNGHOLZ" else 26, "Black"), fill=c, anchor="mm", stroke_width=5 if c[0] > 200 else 0, stroke_fill=INK)
    if it.get("coche"):
        for (a, b), (e, g) in zip(CAMINO, CAMINO[1:]):
            n = 6
            for j in range(0, n, 2): d.line((a + (e - a) * j / n, b + (g - b) * j / n, a + (e - a) * (j + 1) / n, b + (g - b) * (j + 1) / n), fill=(250, 250, 250), width=9)
        u = (t * .3 % 1.12) * (len(CAMINO) - 1); i = min(int(u), len(CAMINO) - 2); f = min(1, u - i); (a, b), (e, g) = CAMINO[i], CAMINO[i + 1]; c = _coche((58, 108, 172)); im.paste(c, (int(a + (e - a) * f - 50), int(b + (g - b) * f - 46)), c); d = ImageDraw.Draw(im)
    q = 20 + 5 * math.sin(t * 5); d.ellipse((470 - q, 330 - q, 470 + q, 330 + q), outline=RED, width=8)
    if it.get("lupa"):
        k = ease((t - .4) / .5); r = int(150 * k)
        if r > 20:
            L = Image.new("RGB", (300, 300), (236, 222, 176)); D = ImageDraw.Draw(L); D.polygon([(-10, -10), (120, -10), (150, 150), (-10, 110)], fill=(222, 108, 96), outline=INK, width=8); D.polygon([(310, 310), (120, 310), (150, 150), (310, 200)], fill=(222, 108, 96), outline=INK, width=8); D.ellipse((134, 134, 166, 166), fill=RED, outline=INK, width=6)
            M = Image.new("L", (1200, 1200), 0); ImageDraw.Draw(M).ellipse((20, 20, 1180, 1180), fill=255); L = L.resize((2 * r, 2 * r)); im.paste(L, (190 - r, 330 - r), M.resize((2 * r, 2 * r))); d = ImageDraw.Draw(im); d.ellipse((190 - r, 330 - r, 190 + r, 330 + r), outline=INK, width=12); d.line((190 + r * .98, 330, 450, 330), fill=INK, width=6)
    if it.get("text"): tag(im, w // 2 - 130, 36, it["text"], ease((t - .5) / .3))
    return im


@functools.lru_cache(None)
def _alpes(w, h):
    im = grad(w, h, (140, 196, 232), (230, 240, 240)).copy()

    def f(d, s):
        p, R, E = _tr(s, d); p([(-10, 380), (120, 170), (220, 280), (390, 110), (540, 290), (660, 180), (w + 10, 360), (w + 10, 420), (-10, 420)], (122, 128, 150), 8)
        for a in ([(120, 170), (84, 228), (118, 218), (140, 236), (166, 220)], [(390, 110), (336, 176), (376, 164), (406, 184), (446, 178)], [(660, 180), (612, 224), (650, 218), (676, 232), (704, 220)]): p(a, (250, 250, 252), 6)
        p([(-10, 400), (240, 372), (520, 384), (w + 10, 362), (w + 10, h + 10), (-10, h + 10)], (122, 172, 92), 8); R(110, 300, 210, 404, (246, 238, 218), 7); p([(92, 304), (160, 238), (228, 304)], (122, 66, 50), 7); R(146, 350, 176, 404, (110, 72, 50), 5)
        d.rounded_rectangle([v * s for v in (300, 190, 740, 420)], int(28 * s), fill=(246, 206, 72), outline=INK, width=int(10 * s)); R(360, 226, 680, 246, (54, 44, 30), 5)
        for x in (356, 672): R(x, 420, x + 24, 490, (92, 84, 80), 7)
    l = S(w, h, f); im.paste(l, (0, 0), l); return im


def buzon(it, t, w, h):
    im = _alpes(w, h).copy(); d = ImageDraw.Draw(im)
    for i, (x, c, s) in enumerate(((410, it.get("a", "at"), it["ta"]), (630, it.get("b", "de"), it["tb"]))):
        k = ease((t - .4 - i * .9) / .35)
        if k <= 0: continue
        W, H = int(186 * k), int(132 * k); d.rounded_rectangle((x - W // 2, 334 - H // 2, x + W // 2, 334 + H // 2), 12, fill=(252, 250, 242), outline=INK, width=6)
        if k > .5: im.paste(_flag(c, int(84 * k), int(50 * k)), (int(x - 42 * k), int(334 - 56 * k))); d = ImageDraw.Draw(im); d.text((x, 334 + 34 * k), s, font=F(int(38 * k), "Black"), fill=INK, anchor="mm")
    if it.get("text"): tag(im, w // 2 + 100, 36, it["text"], ease((t - .5) / .3))
    return im


@functools.lru_cache(None)
def _anillo(w, h):
    im = grad(w, h, (26, 92, 142), (34, 116, 160)).copy()

    def f(d, s):
        p, R, E = _tr(s, d); P = lambda r, q: [(400 + (r + q * math.sin(a * .23562 + 1) + q * .6 * math.sin(a * .3927)) * 1.42 * math.cos(a * math.pi / 40), 262 + (r + q * math.sin(a * .23562 + 1)) * math.sin(a * math.pi / 40)) for a in range(80)]
        p(P(186, 7), (70, 164, 186), 0); p(P(166, 8), (238, 220, 166), 8); p(P(150, 8), (226, 204, 146), 0); p(P(128, 9), (58, 142, 120), 7)
        for x, y in ((206, 250), (232, 318), (560, 360), (610, 250), (398, 408)): E(x, y, 14, 9, (112, 160, 88), 4)
        p([(540, 170), (556, 120), (586, 104), (610, 126), (622, 176)], (142, 130, 126), 7)                   # la roca
    l = S(w, h, f); im.paste(l, (0, 0), l); return im


@functools.lru_cache(None)
def _barco():
    def f(d, s):
        p, R, E = _tr(s, d); p([(6, 60), (174, 60), (150, 96), (28, 96)], (92, 100, 112), 7); R(52, 34, 128, 60, (226, 228, 228), 6); R(82, 8, 100, 34, (62, 62, 70), 5)
    return S(180, 104, f)


def clipper(it, t, w, h):
    im = _anillo(w, h).copy(); d = ImageDraw.Draw(im)
    for i in range(7): x, y = (i * 137 + t * 14) % (w + 60) - 40, (22 + i * 73) % h; (abs(x - 400) > 300 or abs(y - 262) > 210) and d.arc((x, y, x + 36, y + 14), 180, 360, fill=(140, 196, 214), width=4)
    if it.get("barco"): b = _barco(); im.paste(b, (int(-190 + 200 * ease(t / 1.8)), int(388 + 4 * math.sin(t * 3))), b)
    F_ = it.get("flags") or []; g = it.get("gana")
    for i, c in enumerate(F_):
        k = ease((t - .5 - i * .5) / .4)
        if g and c != g: k *= 1 - ease((t - 1.6) / .5)
        if k <= .06: continue
        x = {1: (380,), 2: (280, 470)}[len(F_)][i]
        if g == c: x += (380 - x) * ease((t - 2) / .5)
        d.line((x, 420, x, 420 - 230 * k), fill=INK, width=10); im.paste(_flag(c, 132, 84), (int(x) + 5, int(420 - 228 * k + 3 * math.sin(t * 3 + i)))); d = ImageDraw.Draw(im)
    if it.get("text"): tag(im, w // 2, 36, it["text"], ease((t - .5) / .3))
    return im


@functools.lru_cache(None)
def _salon(w, h):
    im = grad(w, h, (92, 66, 58), (132, 96, 78)).copy()

    def f(d, s):
        p, R, E = _tr(s, d)
        for x in (60, 330, 600): R(x, 40, x + 140, 200, (72, 104, 130), 8); R(x + 64, 40, x + 76, 200, (214, 186, 120), 0)
    l = S(w, h, f); im.paste(l, (0, 0), l); return im


@functools.lru_cache(None)
def _maleta():
    def f(d, s):
        p, R, E = _tr(s, d); p([(14, 100), (34, 10), (246, 10), (266, 100)], (112, 70, 46), 8); p([(36, 92), (50, 24), (230, 24), (244, 92)], (72, 44, 34), 0)
        for x in range(4): R(36 + x * 53, 62, 82 + x * 53, 102, (112, 164, 108), 5); E(59 + x * 53, 82, 10, 10, (222, 238, 208), 0)
        R(8, 100, 272, 160, (142, 92, 58), 8); R(116, 94, 164, 114, (222, 186, 96), 6)
    return S(280, 168, f)


def maletin40(it, t, w, h):
    im = _salon(w, h).copy(); c = Image.new("RGBA", (w, h), (0, 0, 0, 0)); X = -160 + 1000 * ((t * .26) % 1)
    for i, x in enumerate((130, 400, 670)): mu.draw(c, "general_40", x, h + 40, 410, t + i * .7, gest="explica" if abs(X - x) < 150 else "quieto", talk=False, seed=i + 2)
    im.paste(c, (0, 0), c); d = ImageDraw.Draw(im); d.rectangle((-10, 432, w + 10, h + 10), fill=(84, 52, 38), outline=INK, width=9); m = _maleta(); im.paste(m, (int(X - 140), 298), m)
    for i in range(4): y = 280 - ((t * 70 + i * 40) % 160); d.text((X - 60 + i * 42, y), "$", font=F(38, "Black"), fill=(140, 214, 130), anchor="mm", stroke_width=5, stroke_fill=INK)
    if it.get("text"): tag(im, w // 2, 34, it["text"], ease((t - .5) / .3))
    return im


es.SC.update(jungholz=jungholz, buzon=buzon, clipper=clipper, maletin40=maletin40)
