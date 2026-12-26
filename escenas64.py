"""Sexagésima cuarta tanda de escenas dibujadas para el motor v7; se registran solas en escenas.SC.

slash64    bosque visto desde el aire con la franja talada de la frontera; «zig» la dibuja torcida    {"zig": bool, "text"}
rollo64    lata de película con su etiqueta de destino, que se puede corregir                         {"para", "malo", "cambia": seg, "text"}
sala64     sala de cine privada: alguien en un sillón con el proyector detrás                         {"who", "text"}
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
def _bosque(w, h, zig):
    P = [(-20, 236), (90, 214), (190, 262), (300, 210), (420, 258), (530, 204), (650, 254), (w + 20, 222)] if zig else [(-20, 236), (w + 20, 236)]

    def yy(x):
        for a, b in zip(P, P[1:]):
            if a[0] <= x <= b[0]: return a[1] + (b[1] - a[1]) * (x - a[0]) / (b[0] - a[0])
        return 236

    def f(d, s):
        p, R, E = _tr(s, d); R(-10, -10, w + 10, h + 10, (92, 150, 92), 0); L = [(x * s, y * s) for x, y in P]
        d.line(L, fill=INK, width=int(80 * s), joint="curve"); d.line(L, fill=(206, 190, 132), width=int(68 * s), joint="curve")
        for j in range(12):
            for i in range(19):
                x, y = i * 46 + (j % 2) * 23 - 10, j * 42 + 14 + (i * 7 % 5) * 2
                if abs(y - yy(x)) > 62: p([(x - 19, y + 18), (x, y - 26), (x + 19, y + 18)], ((52, 112, 76), (66, 128, 82), (44, 98, 70))[(i * 3 + j) % 3], 4)
        for x in range(60, w, 170): y = yy(x); p([(x - 9, y + 20), (x - 5, y - 26), (x, y - 36), (x + 5, y - 26), (x + 9, y + 20)], (240, 240, 244), 5)
    l = S(w, h, f); return Image.alpha_composite(Image.new("RGBA", (w, h), (92, 150, 92, 255)), l).convert("RGB")


def slash64(it, t, w, h):
    im = _bosque(w, h, bool(it.get("zig"))).copy(); d = ImageDraw.Draw(im)
    for f, n, x, y in (("ca", "CANADÁ", 50, 30), ("us", "ESTADOS UNIDOS", 640, 338)): d.rectangle((x - 5, y - 5, x + 115, y + 69), fill=INK); im.paste(_flag(f, 110, 64), (x, y)); d.text((x + 55, y + 90), n, font=F(25, "Black"), fill="white", stroke_width=5, stroke_fill=INK, anchor="mm")
    x = (t * 70) % (w + 200) - 100; y = 150 + 16 * math.sin(t * 1.3); a = 9 * math.sin(t * 9)
    for q in (0, 1): X, Y = x - q * 46, y + q * 26; d.line((X - 24, Y - 9 - a, X, Y, X + 24, Y - 9 - a), fill=INK, width=8, joint="curve")
    if it.get("text"): tag(im, w // 2 - 60, 458, it["text"], ease((t - .5) / .3))
    return im


@functools.lru_cache(None)
def _lata(w, h):
    im = grad(w, h, (150, 116, 84), (104, 78, 58)).copy()

    def f(d, s):
        p, R, E = _tr(s, d); E(236, 232, 178, 178, (150, 156, 168), 10); E(236, 232, 150, 150, (176, 182, 194), 6); E(236, 232, 26, 26, (92, 96, 108), 7)
        for a in range(5): E(236 + 88 * math.cos(a * 1.2566 - 1.57), 232 + 88 * math.sin(a * 1.2566 - 1.57), 36, 36, (92, 96, 108), 7)
        p([(372, 338), (470, 372), (610, 356), (w + 10, 396), (w + 10, 424), (606, 384), (466, 400), (350, 366)], (58, 48, 50), 6)
    l = S(w, h, f); im.paste(l, (0, 0), l); return im


def rollo64(it, t, w, h):
    im = _lata(w, h).copy(); c = it.get("cambia"); A, B = it.get("para", "SANTIAGO DE CHILE"), it.get("malo"); k = 0 if c is None else ease((t - c) / .3)
    z = Image.new("RGBA", (372, 226)); d = ImageDraw.Draw(z); d.rounded_rectangle((5, 5, 367, 221), 14, fill=(252, 246, 226), outline=INK, width=8); d.text((186, 46), "DESTINO", font=F(30, "Bold"), fill=(120, 112, 100), anchor="mm"); d.line((30, 72, 342, 72), fill=(190, 180, 156), width=4)

    def linea(y, n, col):
        s = 44
        while d.textlength(n, font=F(s, "Black")) > 320: s -= 1
        d.text((186, y), n, font=F(s, "Black"), fill=col, anchor="mm")
    linea(112 if k > 0 else 140, A, INK)
    if k > 0: d.line((34, 112, 34 + 304 * k, 112), fill=RED, width=10)
    if k > .6 and B: linea(170, B, RED)
    z = z.rotate(3 + 1.2 * math.sin(t * 1.4), expand=True, resample=Image.BICUBIC); im.paste(z, (386, 90), z)
    if it.get("text"): tag(im, w // 2, 452, it["text"], ease((t - .5) / .3))
    return im


@functools.lru_cache(None)
def _sala64(w, h):
    im = grad(w, h, (66, 44, 52), (34, 24, 34)).copy()

    def f(d, s):
        p, R, E = _tr(s, d)
        for x in (30, 640): R(x, 50, x + 130, 250, (120, 50, 54), 7); R(x + 16, 66, x + 114, 234, (148, 116, 72), 5)
        R(330, 60, 470, 130, (52, 54, 64), 8); E(362, 40, 30, 30, (74, 78, 90), 7); E(436, 40, 30, 30, (74, 78, 90), 7); E(400, 100, 17, 17, (255, 246, 206), 5)
        R(-10, 404, w + 10, h + 10, (92, 40, 46), 8)
    l = S(w, h, f); im.paste(l, (0, 0), l); return im


@functools.lru_cache(None)
def _sillon():
    def f(d, s): p, R, E = _tr(s, d); d.rounded_rectangle([v * s for v in (8, 60, 90, 250)], 30 * s, fill=(146, 54, 58), outline=INK, width=int(9 * s)); d.rounded_rectangle([v * s for v in (330, 60, 412, 250)], 30 * s, fill=(146, 54, 58), outline=INK, width=int(9 * s)); R(60, 170, 360, 250, (124, 42, 48), 8)
    return S(420, 256, f)


def sala64(it, t, w, h):
    im = _sala64(w, h).copy(); r = Image.new("L", (w, h), 0); k = 34 + int(12 * math.sin(t * 13) + 8 * math.sin(t * 7)); ImageDraw.Draw(r).polygon([(400, 100), (-60, h), (w + 60, h)], fill=max(8, k)); im.paste(Image.new("RGB", (w, h), (255, 246, 206)), (0, 0), r)
    c = Image.new("RGBA", (w, h), (0, 0, 0, 0)); ImageDraw.Draw(c).rounded_rectangle((244, 150, 556, 470), 60, fill=(146, 54, 58), outline=INK, width=9); mu.draw(c, it.get("who", "franco_mayor"), 400, h + 30, 400, t, gest="quieto", talk=False, seed=4); g = _sillon(); c.paste(g, (190, 256), g); im.paste(c, (0, 0), c)
    if it.get("text"): tag(im, w // 2, 456, it["text"], ease((t - .5) / .3))
    return im


es.SC.update(slash64=slash64, rollo64=rollo64, sala64=sala64)
