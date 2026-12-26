"""Septuagésima quinta tanda de escenas dibujadas para el motor v7; se registran solas en escenas.SC.

aguila75   libro de la Constitución con un águila en la portada; con «vuela», el águila se marcha     {"vuela": seg, "text"}
mastil75   dos pueblos frente a frente con mástiles que crecen por turnos                             {"text"}
decorado75 bloques de colores del pueblo falso; con «truco» se ve que las ventanas son pintura         {"truco": bool, "text"}
palacio75  palacio de Roma con la bandera roja de cruz blanca                                         {"who", "text"}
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
def _aguila():
    def f(d, s):
        p, R, E = _tr(s, d); N = (52, 48, 56)
        for k in (1, -1): p([(100 + k * a, b) for a, b in ((14, 66), (40, 30), (92, 14), (86, 44), (80, 70), (68, 92), (54, 108), (22, 116))], N, 5); [d.line([v * s for v in (100 + k * a, b, 100 + k * c, e)], fill=(120, 114, 124), width=int(4 * s)) for a, b, c, e in ((44, 44, 78, 62), (38, 62, 66, 84), (30, 80, 50, 100))]
        p([(78, 60), (122, 60), (126, 112), (112, 134), (124, 162), (76, 162), (88, 134), (74, 112)], N, 5); E(100, 40, 21, 22, N, 5); p([(116, 34), (142, 44), (118, 52)], (236, 186, 70), 4); E(106, 36, 4, 4, (255, 255, 255), 0)
    return S(200, 170, f)


def aguila75(it, t, w, h):
    im = grad(w, h, (126, 94, 66), (88, 64, 48)).copy(); d = ImageDraw.Draw(im)
    d.rounded_rectangle((204, 34, w - 190, 424), 10, fill=(70, 28, 34), outline=INK, width=8); d.rounded_rectangle((196, 26, w - 204, 414), 10, fill=(150, 48, 52), outline=INK, width=8); d.rectangle((216, 46, w - 224, 394), outline=(226, 184, 92), width=5)
    c = (196 + w - 204) / 2; f = F(30, "Black"); d.text((c, 86), "CONSTITUCIÓN", font=f, fill=(240, 206, 120), anchor="mm"); d.text((c, 122), "1978", font=f, fill=(240, 206, 120), anchor="mm")
    v = it.get("vuela"); k = max(0, t - v) if v else 0; g = _aguila(); x, y = c - 100 + 170 * k * k, 176 - 150 * k * k
    if k: g = g.resize((200, max(60, int(170 * (.8 + .2 * math.cos(k * 16)))))); fl = _flag("es", 132, 88); im.paste(fl, (int(c - 66), 210)); d.rectangle((c - 68, 208, c + 68, 300), outline=INK, width=5)
    if y > -170: im.paste(g, (int(x), int(y)), g)
    if it.get("text"): tag(im, w // 2, 456, it["text"], ease((t - .5) / .3))
    return im


@functools.lru_cache(None)
def _valle(w, h):
    im = grad(w, h, (136, 190, 224), (240, 236, 212)).copy()

    def f(d, s):
        p, R, E = _tr(s, d); p([(-10, 330), (130, 250), (290, 300), (450, 236), (620, 296), (w + 10, 250), (w + 10, 380), (-10, 380)], (130, 168, 120), 6); R(-10, 362, w + 10, h + 10, (166, 194, 116), 7)
        for i, (x, c) in enumerate(((22, (120, 170, 210)), (84, (236, 230, 214)), (w - 146, (222, 160, 110)), (w - 84, (236, 230, 214)))):
            R(x, 318, x + 56, 388, c, 6); p([(x - 6, 320), (x + 28, 292), (x + 62, 320)], (90, 120, 160) if i < 2 else (176, 84, 66), 6); R(x + 20, 350, x + 36, 388, (84, 70, 66), 4)
        for x in range(w // 2 - 60, w // 2 + 61, 30): R(x - 3, 352, x + 4, 398, (96, 84, 76), 3)
        for y in (362, 378): d.line([v * s for v in (w // 2 - 66, y, w // 2 + 66, y)], fill=INK, width=int(4 * s))
    l = S(w, h, f); im.paste(l, (0, 0), l); return im


def mastil75(it, t, w, h):
    im = _valle(w, h).copy(); d = ImageDraw.Draw(im); s = 90 + 100 * ease((t - .4) / .8); n = 70 + 234 * ease((t - 1.5) / 1.1)
    for x, H, c, m, k in ((w * .26, n, "kp", "160 m", t > 2.5), (w * .74, s, "kr", "100 m", t > 1.1)):
        y = 374 - H; d.rectangle((x - 5, y, x + 5, 382), fill=(214, 214, 220), outline=INK, width=3); im.paste(_flag(c, 108, 68), (int(x + 5), int(y)))
        if k: tag(im, int(x), 426, m, 1)
    if it.get("text"): tag(im, w // 2, 462, it["text"], ease((t - .5) / .3))
    return im


@functools.lru_cache(None)
def _bloques(w, h):
    im = grad(w, h, (150, 196, 226), (238, 236, 218)).copy()

    def f(d, s):
        p, R, E = _tr(s, d); R(-10, 376, w + 10, h + 10, (166, 194, 116), 7)
        for x, y, c in ((40, 170, (124, 172, 206)), (246, 116, (236, 226, 206)), (468, 176, (220, 172, 150))):
            R(x, y, x + 180, 386, c, 7); R(x - 8, y - 14, x + 188, y + 6, (96, 126, 168), 6)
            for yy in range(y + 24, 350, 50):
                for xx in range(x + 18, x + 160, 42): R(xx, yy, xx + 26, yy + 30, (88, 104, 124), 4)
    l = S(w, h, f); im.paste(l, (0, 0), l); return im


def decorado75(it, t, w, h):
    im = _bloques(w, h).copy(); d = ImageDraw.Draw(im)
    if it.get("truco"):
        k = ease((t - .5) / 1); x, y = int(160 + 130 * k), 210; d.ellipse((x - 96, y - 96, x + 96, y + 96), fill=(236, 226, 206), outline=INK, width=9)
        d.rectangle((x - 40, y - 48, x + 40, y + 44), outline=(88, 104, 124), width=12); d.line((x, y - 44, x, y + 40), fill=(88, 104, 124), width=8)
        for i in range(3): d.line((x - 26 + i * 26, y + 44, x - 26 + i * 26, y + 58 + i * 7), fill=(88, 104, 124), width=7)
        d.line((x + 70, y + 72, x + 146, y + 150), fill=INK, width=26); d.line((x + 74, y + 76, x + 142, y + 146), fill=(150, 104, 66), width=14)
    if it.get("text"): tag(im, w // 2, 446, it["text"], ease((t - .5) / .3))
    return im


@functools.lru_cache(None)
def _palacio(w, h):
    im = grad(w, h, (236, 190, 140), (250, 228, 190)).copy()

    def f(d, s):
        p, R, E = _tr(s, d); R(230, 70, w - 20, 400, (222, 170, 118), 7); R(218, 56, w - 8, 82, (244, 226, 196), 6)
        for y in (112, 214):
            for x in range(258, w - 60, 76): R(x, y, x + 38, y + 62, (92, 112, 130), 5); R(x - 6, y - 10, x + 44, y + 2, (244, 226, 196), 4)
        R(420, 296, 500, 400, (96, 66, 50), 6); d.pieslice([v * s for v in (420, 262, 500, 334)], 180, 360, fill=(96, 66, 50), outline=INK, width=int(6 * s)); R(-10, 396, w + 10, h + 10, (168, 152, 138), 7)
    l = S(w, h, f); im.paste(l, (0, 0), l); return im


def palacio75(it, t, w, h):
    im = _palacio(w, h).copy(); d = ImageDraw.Draw(im); y0 = 238; P = lambda a, b: (400 + a + 4 * math.sin(t * 3 + a / 26), y0 - 96 + b + 7 * math.sin(t * 3 + a / 26)); q = lambda A: d.polygon([P(*z) for z in A], fill=(250, 250, 248))
    d.line((398, y0 - 104, 398, y0 + 70), fill=INK, width=10); d.polygon([P(a, 0) for a in range(0, 153, 19)] + [P(a, 98) for a in range(152, -1, -19)], fill=(204, 40, 48), outline=INK)
    q([(a, 38) for a in range(0, 153, 19)] + [(a, 60) for a in range(152, -1, -19)]); q([(64, 1), (88, 1), (88, 97), (64, 97)])
    if it.get("who"): mu.draw(im, it["who"], 128, h + 6, h * .8, t, gest="explica", talk=t % 3 < 1.8, seed=1)
    if it.get("text"): tag(im, w * 5 // 8, 446, it["text"], ease((t - .5) / .3))
    return im


es.SC.update(aguila75=aguila75, mastil75=mastil75, decorado75=decorado75, palacio75=palacio75)
