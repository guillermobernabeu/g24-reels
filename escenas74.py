"""Septuagésima cuarta tanda de escenas dibujadas para el motor v7; se registran solas en escenas.SC.

refugio74   refugio de montaña en la divisoria; el hielo mengua y la raya de la frontera se corre   {"mueve": bool, "text"}
rasca74     rascacielos de los años 50 en una plaza; crece, se apaga o se enciende                  {"modo": "crece"|"vacio"|"luz", "text"}
marca74     marcador de estadio con dos equipos y sus títulos                                       {"a", "b", "na", "nb", "titulo", "text"}
"""
import functools, math
from PIL import Image, ImageDraw

import escenas as es
from engine3 import F, ease, RED
from escenas import INK, S, grad, tag
from escenas2 import _flag
from escenas6 import _tr


@functools.lru_cache(None)
def _roca(w, h):
    im = grad(w, h, (120, 176, 222), (226, 240, 248)).copy()

    def f(d, s):
        p, R, E = _tr(s, d); p([(-10, 250), (90, 170), (190, 220), (300, 150), (360, 190), (w + 10, 210), (w + 10, 330), (-10, 330)], (156, 176, 198), 6)
        p([(556, 230), (604, 60), (626, 40), (652, 96), (w + 10, 190), (w + 10, 300)], (128, 134, 148), 6); p([(604, 60), (626, 40), (652, 96), (634, 88), (620, 104)], (248, 250, 252), 5)
        p([(-10, 400), (150, 330), (356, 280), (560, 330), (w + 10, 392), (w + 10, h + 10), (-10, h + 10)], (140, 128, 120), 7)
    l = S(w, h, f); im.paste(l, (0, 0), l); return im


@functools.lru_cache(None)
def _casa():
    def f(d, s):
        p, R, E = _tr(s, d); R(22, 62, 210, 138, (178, 116, 74), 7)
        for y in (82, 102, 122): d.line([v * s for v in (24, y, 208, y)], fill=(144, 90, 56), width=int(3 * s))
        p([(4, 68), (116, 10), (228, 68)], (92, 72, 66), 7); R(100, 92, 132, 138, (84, 58, 48), 5)
        for x in (44, 156): R(x, 84, x + 32, 108, (250, 226, 150), 5)
    return S(232, 142, f)


def refugio74(it, t, w, h):
    im = _roca(w, h).copy(); d = ImageDraw.Draw(im); k = ease((t - .7) / 2) if it.get("mueve") else 0; a = 1 - .75 * k
    H = [(-10, 402), (150, 330 - 40 * a), (330, 282 - 34 * a), (356, 292)]; d.polygon(H + [(300, 330 + 60 * a), (150, 372 + 60 * a), (-10, 420 + 50 * a)], fill=(238, 246, 252), outline=INK); d.line(H, fill=INK, width=6)
    g = _casa(); im.paste(g, (250, 168), g); x = 300 + 126 * k
    for y in range(140, h, 32): d.line((x, y, x, y + 17), fill=RED, width=8)
    for c, n, xx in (("ch", "SUIZA", 40), ("it", "ITALIA", w - 144)): d.rectangle((xx - 5, 27, xx + 109, 97), fill=INK); im.paste(_flag(c, 104, 60), (xx, 32)); tag(im, xx + 52, 124, n, 1)
    if it.get("text"): tag(im, w // 2, 454, it["text"], ease((t - .5) / .3))
    return im


@functools.lru_cache(None)
def _torre(on):
    V = [(140, 0, 280, 400), (84, 70, 336, 400), (30, 150, 390, 400), (0, 230, 420, 400)]

    def f(d, s):
        p, R, E = _tr(s, d)
        for i, (a, b, c, e) in enumerate(reversed(V)): R(a + 5, b + 40, c + 5, e + 36, (196, 112, 84) if on != 0 else (116, 98, 104), 6)
        R(180, 14, 240, 44, (232, 214, 184) if on != 0 else (150, 140, 142), 5); R(206, 0, 214, 16, INK, 0)
        for y in range(56, 420, 28):
            for x in range(18, 410, 26):
                if any(a + 10 < x < c - 8 and b + 46 < y + 4 for a, b, c, e in V): R(x, y, x + 12, y + 15, (255, 228, 130) if on == 2 and (x * 7 + y) % 5 else (232, 222, 200) if on == 1 else (62, 60, 74), 0)
        R(170, 392, 260, 436, (232, 214, 184) if on != 0 else (150, 140, 142), 5)
    g = S(432, 440, f); return g.resize((376, 383), Image.LANCZOS)


def rasca74(it, t, w, h):
    m = it.get("modo", "crece"); n = {"crece": 1, "vacio": 0, "luz": 2}[m]; im = grad(w, h, *{1: ((132, 186, 222), (246, 228, 196)), 0: ((78, 84, 104), (134, 134, 148)), 2: ((28, 34, 70), (96, 82, 120))}[n]).copy(); d = ImageDraw.Draw(im)
    g = _torre(n); k = ease(t / 1.6) if n == 1 else 1; q = max(2, int(g.height * k)); im.paste(g.crop((0, 0, g.width, q)), (w // 2 - 188, 414 - q), g.crop((0, 0, g.width, q))); d.rectangle((-10, 410, w + 10, h + 10), fill=(120, 116, 112), outline=INK, width=6)
    for x in (44, 96, w - 96, w - 44): d.rectangle((x - 5, 372, x + 5, 414), fill=(100, 74, 54), outline=INK, width=3); d.ellipse((x - 30, 316, x + 30, 382), fill=(86, 128, 82), outline=INK, width=6)
    if n == 0: d.rectangle((w / 2 - 92, 352, w / 2 + 92, 402), fill=(250, 246, 232), outline=RED, width=7); d.text((w / 2, 377), "CERRADO", font=F(32, "Black"), fill=RED, anchor="mm")
    if it.get("text"): tag(im, w // 2, 454, it["text"], ease((t - .5) / .3))
    return im


def marca74(it, t, w, h):
    im = grad(w, h, (70, 130, 86), (50, 104, 70)).copy(); d = ImageDraw.Draw(im)
    for x in range(-40, w, 120): d.polygon([(x, 330), (x + 60, 330), (x + 30, h), (x - 50, h)], fill=(62, 120, 80))
    for x in (110, w - 126): d.rectangle((x, 300, x + 16, 400), fill=(96, 96, 104), outline=INK, width=4)
    d.rounded_rectangle((36, 34, w - 36, 326), 16, fill=(32, 36, 46), outline=INK, width=9); d.text((w / 2, 76), it.get("titulo", "TÍTULOS"), font=F(34, "Black"), fill=(250, 214, 92), anchor="mm"); d.line((w / 2, 108, w / 2, 306), fill=(92, 98, 112), width=5)
    for x, n, v, c in ((w * .275, it.get("na", "MADRID"), it["a"], (246, 246, 240)), (w * .725, it.get("nb", "BARÇA"), it["b"], (236, 92, 92))):
        k = ease((t - .4) / 1.1); d.text((x, 136), n, font=F(32, "Black"), fill=c, anchor="mm"); d.text((x, 230), str(round(v * k)), font=F(118, "Black"), fill=c, anchor="mm")
    y = 420 - abs(math.sin(t * 3.2)) * 40; d.ellipse((w / 2 - 28, y - 28, w / 2 + 28, y + 28), fill=(250, 250, 246), outline=INK, width=6); d.regular_polygon((w / 2, y, 12), 5, rotation=int(t * 90) % 360, fill=INK)
    if it.get("text"): tag(im, w // 2, 462, it["text"], ease((t - .5) / .3))
    return im


es.SC.update(refugio74=refugio74, rasca74=rasca74, marca74=marca74)
