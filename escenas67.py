"""Sexagésima séptima tanda de escenas dibujadas para el motor v7; se registran solas en escenas.SC.

cajas67     puerto de isla con montones de cajas de licor y un barco; con «casa», la casa hecha de cajas    {"casa": bool, "text"}
naval67     academia naval con ancla y verja; se puede cerrar                                                {"cierra": seg, "who", "text"}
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
def _caja67(n, k=1.0):
    def f(d, s):
        p, R, E = _tr(s, d); R(5, 5, 125, 85, (206, 160, 98), 7)
        for y in (30, 60): d.line([v * s for v in (8, y, 122, y)], fill=(166, 122, 70), width=int(4 * s))
    g = S(130, 90, f).copy(); ImageDraw.Draw(g).text((65, 45), n, font=F(24, "Black"), fill=(120, 50, 40), anchor="mm"); return g


@functools.lru_cache(None)
def _puerto67(w, h):
    im = grad(w, h, (120, 158, 184), (214, 222, 220)).copy()

    def f(d, s):
        p, R, E = _tr(s, d); p([(-10, 240), (130, 170), (300, 214), (460, 186), (w + 10, 240), (w + 10, 290), (-10, 290)], (112, 134, 116), 6); R(-10, 268, w + 10, h + 10, (72, 124, 160), 7); R(-10, 372, 560, h + 10, (166, 138, 106), 8)
        for x in range(20, 560, 70): d.line([v * s for v in (x, 376, x, h + 10)], fill=(136, 108, 80), width=int(4 * s))
    l = S(w, h, f); im.paste(l, (0, 0), l); return im


@functools.lru_cache(None)
def _barca67():
    def f(d, s): p, R, E = _tr(s, d); p([(6, 70), (264, 60), (230, 130), (40, 130)], (54, 66, 84), 8); R(60, 20, 130, 68, (240, 236, 224), 6); R(74, 32, 96, 52, (96, 130, 150), 4); d.line([v * s for v in (170, 62, 170, 2)], fill=INK, width=int(7 * s))
    return S(270, 140, f)


def cajas67(it, t, w, h):
    im = _puerto67(w, h).copy()
    if it.get("casa"):
        N = ("WHISKY", "RON", "GIN", "BRANDY")
        for r in range(3):
            for c in range(3):
                k = ease((t - .1 - (r * 3 + c) * .09) / .25)
                if k > 0: g = _caja67(N[(r * 2 + c) % 4]); im.paste(g, (150 + c * 118, int(296 - r * 78 - (1 - k) * 160)), g)
        d = ImageDraw.Draw(im); k = ease((t - 1.0) / .3)
        if k > .05: d.polygon([(124, 146), (330, 146 - 104 * k), (540, 146)], fill=(150, 66, 56), outline=INK, width=9); d.rectangle((296, 270, 364, 384), fill=(92, 62, 48), outline=INK, width=7)
    else:
        g = _barca67(); im.paste(g, (int(560 + 20 * math.sin(t * .9)), 236 + int(4 * math.sin(t * 2))), g); N = ("WHISKY", "GIN", "RON", "BRANDY"); P = [(20, 330), (148, 330), (276, 330), (84, 252), (212, 252), (148, 174)]
        for i, (x, y) in enumerate(P):
            k = ease((t - .1 - i * .16) / .25)
            if k > 0: q = _caja67(N[i % 4]); im.paste(q, (x, int(y - (1 - k) * 180)), q)
    d = ImageDraw.Draw(im); d.rectangle((663, 27, 777, 97), fill=INK); im.paste(_flag("fr", 104, 60), (668, 32))
    if it.get("text"): tag(im, w // 2, 462, it["text"], ease((t - .5) / .3))
    return im


@functools.lru_cache(None)
def _naval(w, h):
    im = grad(w, h, (134, 190, 226), (236, 232, 212)).copy()

    def f(d, s):
        p, R, E = _tr(s, d); R(-10, 384, w + 10, h + 10, (176, 170, 158), 8); R(300, 130, 770, 390, (238, 226, 200), 8); R(286, 104, 784, 136, (196, 92, 70), 7); p([(440, 106), (535, 44), (630, 106)], (238, 226, 200), 8)
        for x in (322, 392, 640, 710): R(x, 170, x + 42, 236, (92, 124, 150), 5); R(x, 280, x + 42, 346, (92, 124, 150), 5)
        R(476, 236, 594, 390, (92, 62, 48), 8); d.line([v * s for v in (535, 236, 535, 390)], fill=INK, width=int(6 * s))
        E(535, 156, 11, 11, (62, 88, 128), 6); d.line([v * s for v in (535, 166, 535, 220)], fill=(62, 88, 128), width=int(10 * s)); d.line([v * s for v in (515, 180, 555, 180)], fill=(62, 88, 128), width=int(9 * s)); d.arc([v * s for v in (503, 166, 567, 226)], 15, 165, fill=(62, 88, 128), width=int(10 * s))
    l = S(w, h, f); im.paste(l, (0, 0), l); return im


def naval67(it, t, w, h):
    im = _naval(w, h).copy(); c = it.get("cierra"); k = 0 if c is None else ease((t - c) / .25)
    if k > 0:
        q = Image.new("RGBA", (330, 110)); d = ImageDraw.Draw(q); d.rounded_rectangle((5, 5, 325, 105), 14, fill=(252, 248, 236), outline=RED, width=10); d.text((165, 54), "CERRADA", font=F(58, "Black"), fill=RED, anchor="mm"); m = 1.6 - .6 * k; q = q.resize((int(330 * m), int(110 * m))).rotate(-7, expand=True, resample=Image.BICUBIC); im.paste(q, (int(535 - q.width / 2), int(300 - q.height / 2)), q)
    if it.get("who"): z = Image.new("RGBA", (w, h), (0, 0, 0, 0)); mu.draw(z, it["who"], 150, h + 40, 430, t, gest=it.get("gest", "duda"), talk=True, seed=3); im.paste(z, (0, 0), z)
    if it.get("text"): tag(im, w // 2 + 120, 452, it["text"], ease((t - .5) / .3))
    return im


es.SC.update(cajas67=cajas67, naval67=naval67)
