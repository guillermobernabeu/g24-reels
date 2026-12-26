"""Sexagésima sexta tanda de escenas dibujadas para el motor v7; se registran solas en escenas.SC.

modla66     pueblo pequeño partido por un arroyo y, si acaso, un muro que sube o cae       {"muro": bool, "cae": seg, "fb": bandera derecha, "text"}
teleclub66  local de pueblo con vecinos sentados delante de la única tele                  {"titulo", "sub", "text"}
"""
import functools, math
from PIL import Image, ImageDraw

import escenas as es
from engine3 import F, ease, RED
from escenas import INK, S, grad, tag
from escenas12 import PELO
from escenas2 import _flag
from escenas6 import _tr


@functools.lru_cache(None)
def _modla(w, h):
    im = grad(w, h, (142, 196, 226), (236, 230, 206)).copy()

    def f(d, s):
        p, R, E = _tr(s, d); p([(-10, 220), (150, 160), (330, 206), (520, 150), (690, 200), (w + 10, 166), (w + 10, 320), (-10, 320)], (126, 164, 108), 6); R(-10, 260, w + 10, h + 10, (136, 188, 104), 7)
        p([(376, 260), (424, 260), (452, h + 10), (348, h + 10)], (94, 162, 206), 6)
        for x, y, c, t in ((36, 236, (250, 244, 228), (188, 78, 58)), (196, 216, (240, 214, 160), (160, 70, 54)), (510, 216, (236, 228, 212), (124, 92, 74)), (662, 236, (214, 196, 168), (138, 84, 66))):
            R(x, y, x + 116, y + 112, c, 7); p([(x - 14, y + 4), (x + 58, y - 56), (x + 130, y + 4)], t, 7); R(x + 16, y + 28, x + 46, y + 58, (96, 124, 146), 5); R(x + 70, y + 28, x + 100, y + 58, (96, 124, 146), 5); R(x + 44, y + 70, x + 72, y + 112, (112, 78, 54), 5)
    l = S(w, h, f); im.paste(l, (0, 0), l); return im


@functools.lru_cache(None)
def _muro66(h):
    def f(d, s):
        p, R, E = _tr(s, d); p([(10, 300), (30, 6), (90, 6), (110, 300)], (190, 192, 196), 9)
        for y in (80, 150, 220): d.line([v * s for v in (24 - (y - 80) * .06, y, 96 + (y - 80) * .06, y)], fill=(150, 152, 158), width=int(5 * s))
        d.rounded_rectangle([v * s for v in (20, 2, 100, 24)], 10 * s, fill=(160, 162, 168), outline=INK, width=int(7 * s))
    return S(120, 304, f)


def modla66(it, t, w, h):
    im = _modla(w, h).copy(); c = it.get("cae")
    if it.get("muro", 1):
        g = _muro66(h); k = ease(t / .7); q = 0 if c is None else ease((t - c) / .8); y = int(180 + (1 - k) * 330 + q * 330); im.paste(g, (340, y), g); d = ImageDraw.Draw(im)
        if 0 < q < 1:
            for i in range(9): x = 330 + i * 18; r = 10 + 26 * q; Y = 440 - 40 * q * (i % 3); d.ellipse((x - r, Y - r, x + r, Y + r), fill=(206, 200, 190), outline=INK, width=3)
    d = ImageDraw.Draw(im)
    for f, n, x in ((it.get("fa", "de"), it.get("na", "BAVIERA"), 96), (it.get("fb", "ddr"), it.get("nb", "ALEMANIA DEL ESTE"), 590)):
        if f: d.rectangle((x - 5, 27, x + 115, 101), fill=INK); im.paste(_flag(f, 110, 64), (x, 32)); d.text((x + 55, 122), n, font=F(25, "Black"), fill="white", stroke_width=5, stroke_fill=INK, anchor="mm")
    if it.get("text"): tag(im, w // 2, 462, it["text"], ease((t - .5) / .3))
    return im


@functools.lru_cache(None)
def _club(w, h):
    im = grad(w, h, (222, 206, 168), (196, 172, 128)).copy()

    def f(d, s):
        p, R, E = _tr(s, d); R(-10, 350, w + 10, h + 10, (150, 98, 66), 8)
        R(40, 70, 150, 200, (120, 170, 206), 8); d.line([v * s for v in (95, 70, 95, 200)], fill=INK, width=int(6 * s)); R(650, 70, 760, 200, (120, 170, 206), 8); d.line([v * s for v in (705, 70, 705, 200)], fill=INK, width=int(6 * s))
        R(250, 268, 550, 350, (128, 84, 58), 7); R(276, 60, 524, 270, (110, 74, 54), 9); d.rounded_rectangle([v * s for v in (294, 78, 470, 252)], 24 * s, fill=(36, 40, 48), outline=INK, width=int(6 * s))
        for y in (110, 160): E(498, y, 13, 13, (226, 214, 184), 5)
        R(486, 190, 512, 240, (70, 48, 38), 4); d.line([v * s for v in (400, 60, 350, 10)], fill=INK, width=int(6 * s)); d.line([v * s for v in (400, 60, 456, 14)], fill=INK, width=int(6 * s))
    l = S(w, h, f); im.paste(l, (0, 0), l); return im


def teleclub66(it, t, w, h):
    im = _club(w, h).copy(); d = ImageDraw.Draw(im); v = 206 + int(14 * math.sin(t * 17)); d.rounded_rectangle((302, 86, 462, 244), 20, fill=(v, v, min(255, v + 8)))
    for y in range(90, 240, 9): d.line((306, y, 458, y), fill=(v - 16, v - 16, v - 10), width=2)
    a, b = it.get("titulo", "TVE"), it.get("sub", ""); s = 44
    while d.textlength(a, font=F(s, "Black")) > 146: s -= 1
    d.text((382, 156 if b else 166), a, font=F(s, "Black"), fill=(40, 42, 52), anchor="mm")
    if b: d.text((382, 200), b, font=F(20, "Bold"), fill=(70, 72, 84), anchor="mm")
    for fila, (y, r, n) in enumerate(((392, 29, 7), (452, 40, 6))):
        for i in range(n):
            x = (i + .5 + .25 * (fila % 2)) * w / n; m = 3 * math.sin(t * 2 + i * 1.7 + fila); c = ((92, 116, 150), (160, 84, 72), (100, 132, 96), (176, 146, 86))[(i + fila) % 4]
            d.rounded_rectangle((x - r * 1.5, y + r * .5 + m, x + r * 1.5, h + 30), 18, fill=c, outline=INK, width=6); d.ellipse((x - r, y - r + m, x + r, y + r + m), fill=PELO[(i * 3 + fila) % 5], outline=INK, width=6)
            if (i + fila) % 3 == 0: d.pieslice((x - r - 3, y - r - 6 + m, x + r + 3, y + r - 6 + m), 180, 360, fill=(54, 52, 60), outline=INK, width=5)
    if it.get("text"): tag(im, w // 2, 32, it["text"], ease((t - .5) / .3))
    return im


es.SC.update(modla66=modla66, teleclub66=teleclub66)
