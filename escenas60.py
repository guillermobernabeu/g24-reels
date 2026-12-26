"""Sexagésima tanda de escenas dibujadas para el motor v7; se registran solas en escenas.SC.

pekin     puerta y murallas de Pekín de cartón piedra; por detrás se ve que es decorado     {"detras": bool, "who", "text"}
rosco     croquis de países metidos unos en otros, del más grande al más pequeño             {"pasos": segundo por capa, "text"}
palco     palco de honor del estadio con un líder y la grada                                  {"who", "who2", "text"}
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
def _plato60(w, h, detras):
    im = grad(w, h, (138, 192, 228), (238, 226, 196)).copy()

    def f(d, s):
        p, R, E = _tr(s, d); p([(-10, 330), (160, 268), (330, 320), (520, 250), (700, 312), (w + 10, 280), (w + 10, 420), (-10, 420)], (150, 162, 140), 6); R(-10, 400, w + 10, h + 10, (212, 188, 140), 8)
        if detras:
            for x in (70, 270, 470, 670): R(x, 120, x + 16, 420, (150, 104, 66), 6); p([(x + 16, 200), (x + 120, 420), (x + 100, 420), (x + 10, 226)], (150, 104, 66), 6)
            for y in (130, 220, 310): R(50, y, 760, y + 16, (166, 118, 76), 6)
            R(40, 92, 770, 128, (206, 182, 140), 8)
        else:
            R(-10, 250, w + 10, 406, (164, 74, 60), 9)
            for x in range(0, w, 60): R(x, 230, x + 34, 256, (164, 74, 60), 7)
            for y in (290, 330, 370): d.line([v * s for v in (-10, y, w + 10, y)], fill=(136, 56, 46), width=int(4 * s))
            R(236, 176, 564, 406, (184, 62, 50), 9); d.pieslice([v * s for v in (346, 292, 454, 440)], 180, 360, fill=(66, 34, 30), outline=INK, width=int(8 * s)); R(346, 364, 454, 406, (66, 34, 30), 0)
            for a, b, c in ((190, 178, 610), (238, 104, 562)): p([(a - 26, b), (a + 30, b - 44), (c - 30, b - 44), (c + 26, b), (c, b + 8), (a, b + 8)], (222, 164, 62), 8)
            R(280, 110, 520, 140, (70, 116, 110), 7)
            for x in (290, 350, 450, 510): E(x, 212, 15, 20, (226, 52, 44), 5)
    l = S(w, h, f); im.paste(l, (0, 0), l); return im


@functools.lru_cache(None)
def _camara():
    def f(d, s):
        p, R, E = _tr(s, d)
        for a in ((92, 130, 40, 250), (92, 130, 92, 250), (92, 130, 146, 250)): d.line([v * s for v in a], fill=INK, width=int(12 * s))
        R(40, 60, 146, 134, (62, 64, 74), 8); E(66, 36, 30, 30, (62, 64, 74), 8); E(122, 36, 30, 30, (62, 64, 74), 8); p([(146, 80), (184, 64), (184, 130), (146, 114)], (90, 94, 106), 7)
    return S(196, 256, f)


def pekin(it, t, w, h):
    b = bool(it.get("detras")); im = _plato60(w, h, b).copy()
    if not b:
        for i in range(9):
            x = (i * 97 + t * 34 * (1 if i % 2 else -1)) % (w + 60) - 30; y = 420 + (i % 3) * 14 + 3 * math.sin(t * 8 + i); d = ImageDraw.Draw(im); c = ((58, 92, 142), (196, 150, 62), (92, 122, 84))[i % 3]; d.rounded_rectangle((x - 12, y, x + 12, y + 42), 8, fill=c, outline=INK, width=4); d.ellipse((x - 11, y - 18, x + 11, y + 4), fill=(236, 196, 152), outline=INK, width=4); d.pieslice((x - 12, y - 22, x + 12, y + 2), 180, 360, fill=(44, 44, 56), outline=INK, width=3)
    if it.get("camara", 1): g = _camara(); im.paste(g, (598, 236), g)
    if it.get("who"): c = Image.new("RGBA", (w, h), (0, 0, 0, 0)); mu.draw(c, it["who"], 180, h + 50, 410, t, gest="explica", talk=True, seed=3); im.paste(c, (0, 0), c)
    if it.get("text"): tag(im, w // 2, 36, it["text"], ease((t - .5) / .3))
    return im


CAPAS = (("ae", "EMIRATOS", (236, 216, 164), None), ("om", "OMÁN", (214, 96, 84), [(110, 250), (170, 110), (330, 62), (520, 70), (690, 160), (716, 300), (600, 420), (400, 440), (200, 400)]), ("ae", "EMIRATOS", (236, 216, 164), [(330, 250), (380, 180), (480, 172), (548, 232), (530, 316), (430, 342), (350, 316)]))


def rosco(it, t, w, h):
    im = Image.new("RGB", (w, h), CAPAS[0][2]); d = ImageDraw.Draw(im); P = it.get("pasos", 0)
    for x, y in ((60, 330), (90, 440), (740, 70), (770, 430), (610, 30)): d.polygon([(x - 26, y + 18), (x, y - 20), (x + 26, y + 18)], fill=(206, 180, 128), outline=INK, width=4)
    for i, (f, n, c, q) in enumerate(CAPAS):
        k = ease((t - .2 - i * P) / .5) if P else 1
        if k <= .03: continue
        if q: cx, cy = sum(a for a, _ in q) / len(q), sum(b for _, b in q) / len(q); d.polygon([(cx + (a - cx) * k, cy + (b - cy) * k) for a, b in q], fill=c, outline=INK, width=9)
        x, y = ((26, 40), (210, 200), (392, 204))[i]
        if k > .6: im.paste(_flag(f, 90, 56), (x, y + int(3 * math.sin(t * 2 + i)))); d = ImageDraw.Draw(im); d.text((x + 45, y + 78), n, font=F(25, "Black"), fill=(255, 255, 255), anchor="mm", stroke_width=5, stroke_fill=INK)
    if it.get("coche"):
        from escenas56 import _coche
        g = _coche((58, 108, 172)); X = int(-100 + (w + 160) * ((t * .2) % 1)); im.paste(g, (X, 262), g)
    if it.get("text"): tag(im, w // 2, 462, it["text"], ease((t - .5) / .3))
    return im


@functools.lru_cache(None)
def _grada(w, h):
    im = Image.new("RGB", (w, h), (92, 100, 118)); d = ImageDraw.Draw(im); C = ((216, 176, 140), (196, 70, 62), (242, 238, 226), (62, 92, 142), (232, 196, 92))
    for r in range(9):
        for c in range(34): x, y = c * 26 + (r % 2) * 13, 10 + r * 34; d.ellipse((x - 9, y, x + 9, y + 18), fill=C[0]); d.rounded_rectangle((x - 11, y + 17, x + 11, y + 34), 5, fill=C[(r * 7 + c * 3) % 4 + 1])

    def f(d, s): p, R, E = _tr(s, d); R(-10, 330, w + 10, h + 10, (222, 212, 194), 10); R(120, 366, 680, h + 10, (150, 40, 46), 8); R(120, 366, 680, 388, (236, 190, 74), 0)
    l = S(w, h, f); im.paste(l, (0, 0), l); return im


def palco(it, t, w, h):
    im = _grada(w, h).copy(); c = Image.new("RGBA", (w, h), (0, 0, 0, 0)); q = [x for x in (it.get("who"), it.get("who2")) if x]
    for i, n in enumerate(q): mu.draw(c, n, 400 if len(q) == 1 else (270, 530)[i], 430, 400, t + i, gest="quieto" if i else it.get("gest", "saluda"), talk=False, seed=i + 5)
    im.paste(c, (0, 0), c); d = ImageDraw.Draw(im); d.rectangle((110, 384, 690, h + 10), fill=(150, 40, 46), outline=INK, width=9); d.rectangle((110, 384, 690, 404), fill=(236, 190, 74), outline=INK, width=6)
    if it.get("text"): tag(im, w // 2, 452, it["text"], ease((t - .5) / .3))
    return im


es.SC.update(pekin=pekin, rosco=rosco, palco=palco)
