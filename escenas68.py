"""Sexagésima octava tanda de escenas dibujadas para el motor v7; se registran solas en escenas.SC.

villa68     villa amurallada con castillo junto al embalse; el agua sube y se queda a las puertas   {"sube": bool, "vacia": bool, "text"}
moscu68     calle de Moscú de decorado, con cúpulas y nieve; con «detras» se ven los andamios          {"detras": bool, "who", "text"}
cima68      montaña nevada con la raya de la frontera por la cima o por debajo                         {"raya": "cima"|"abajo"|"dos", "who", "text"}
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
def _villa(w, h, vacia):
    im = grad(w, h, (146, 194, 222), (240, 232, 206)).copy()

    def f(d, s):
        p, R, E = _tr(s, d); p([(-10, 250), (150, 190), (330, 236), (540, 180), (w + 10, 240), (w + 10, 320), (-10, 320)], (150, 160, 120), 6)
        p([(90, h + 10), (150, 330), (250, 292), (560, 292), (660, 330), (730, h + 10)], (176, 156, 104), 8)
        for x, y, a in ((250, 226, 66), (326, 214, 60), (470, 222, 64), (540, 232, 56)):
            R(x, y, x + a, 300, (232, 218, 190), 6); p([(x - 8, y + 2), (x + a / 2, y - 28), (x + a + 8, y + 2)], (178, 92, 68), 6); R(x + a / 2 - 9, y + 24, x + a / 2 + 9, y + 48, (60, 56, 62) if vacia else (250, 214, 120), 4)
        R(388, 120, 462, 300, (204, 182, 140), 8)
        for x in (380, 404, 428, 452): R(x, 102, x + 16, 124, (204, 182, 140), 5)
        R(416, 160, 434, 192, (70, 60, 56), 4); R(170, 280, 640, 336, (198, 176, 132), 8)
        for x in range(170, 640, 36): R(x, 264, x + 20, 284, (198, 176, 132), 5)
        R(376, 292, 432, 338, (84, 62, 50), 6)
    l = S(w, h, f); im.paste(l, (0, 0), l); return im


def villa68(it, t, w, h):
    im = _villa(w, h, bool(it.get("vacia"))).copy(); k = ease((t - .3) / 2.0) if it.get("sube") else 1; y = h + 10 - (h + 10 - 366) * k; d = ImageDraw.Draw(im)
    P = [(x, y + 5 * math.sin(x / 46 + t * 1.8)) for x in range(-10, w + 20, 14)]; d.polygon(P + [(w + 10, h + 10), (-10, h + 10)], fill=(72, 132, 172)); d.line(P, fill=INK, width=7)
    for i in range(6): x = (i * 151 + t * 16) % (w + 60) - 30; yy = y + 32 + (i % 3) * 26; d.line((x, yy, x + 40, yy), fill=(156, 200, 222), width=5)
    if it.get("seco"): im = _villa(w, h, False).copy(); d = ImageDraw.Draw(im); d.polygon([(330, h + 10), (384, 338), (424, 338), (470, h + 10)], fill=(222, 204, 160), outline=INK, width=6)
    if it.get("text"): tag(im, w // 2, 40, it["text"], ease((t - .5) / .3))
    return im


@functools.lru_cache(None)
def _moscu(w, h, det):
    im = grad(w, h, (150, 170, 196) if not det else (240, 196, 130), (226, 232, 238) if not det else (250, 232, 190)).copy(); N = (240, 244, 248)

    def cup(d, p, R, E, x, y, r, c):
        R(x - r * .62, y, x + r * .62, y + 70, (226, 206, 176), 6); p([(x - r * .7, y + 4), (x - r, y - r * .7), (x - r * .5, y - r * 1.5), (x, y - r * 2.3), (x + r * .5, y - r * 1.5), (x + r, y - r * .7), (x + r * .7, y + 4)], c, 6)

    def f(d, s):
        p, R, E = _tr(s, d); R(-10, 392, w + 10, h + 10, N if not det else (206, 180, 134), 8)
        if not det:
            for x, y, r, c in ((330, 160, 34, (196, 70, 62)), (410, 142, 42, (224, 176, 70)), (490, 160, 34, (72, 128, 110))): cup(d, p, R, E, x, y, r, c)
            R(286, 210, 534, 396, (188, 92, 74), 8); R(384, 290, 436, 396, (70, 52, 50), 7)
            for x, y, c in ((-20, 150, (222, 196, 152)), (560, 130, (170, 184, 190))):
                R(x, y, x + 270, 396, c, 8); R(x - 8, y - 16, x + 278, y + 8, N, 6)
                for a in range(3):
                    for b in range(3): R(x + 34 + a * 78, y + 34 + b * 66, x + 72 + a * 78, y + 74 + b * 66, (250, 218, 130), 5)
        else:
            for x, y, a in ((30, 130, 250), (320, 90, 200), (560, 140, 230)):
                R(x, y, x + a, 396, (214, 178, 122), 8)
                for q in range(int(x) + 40, int(x + a), 46): d.line([v * s for v in (q, y, q, 396)], fill=(172, 134, 84), width=int(4 * s))
                d.line([v * s for v in (x, 396, x - 40, 446)], fill=(120, 84, 54), width=int(12 * s)); d.line([v * s for v in (x + a, y + 60, x + a - 70, 440)], fill=(120, 84, 54), width=int(12 * s)); d.line([v * s for v in (x, y + 100, x + a, y + 100)], fill=(120, 84, 54), width=int(10 * s))
    l = S(w, h, f); im.paste(l, (0, 0), l); return im


def moscu68(it, t, w, h):
    det = bool(it.get("detras")); im = _moscu(w, h, det).copy()
    if it.get("who"): z = Image.new("RGBA", (w, h), (0, 0, 0, 0)); mu.draw(z, it["who"], it.get("x", 180), h + 40, 420, t + .05, gest=it.get("gest", "explica"), talk=True, seed=5); im.paste(z, (0, 0), z)
    d = ImageDraw.Draw(im)
    if not det:
        for i in range(46): x = (i * 97 + 14 * math.sin(t * 1.3 + i)) % w; y = (i * 53 + t * (50 + i % 4 * 14)) % h; r = 3 + i % 3; d.ellipse((x - r, y - r, x + r, y + r), fill=(255, 255, 255))
    if it.get("text"): tag(im, w // 2 + (90 if it.get("who") else 0), 462, it["text"], ease((t - .5) / .3))
    return im


@functools.lru_cache(None)
def _cima(w, h):
    im = grad(w, h, (92, 150, 206), (214, 232, 242)).copy()

    def f(d, s):
        p, R, E = _tr(s, d); p([(-10, 330), (90, 230), (190, 300), (270, 250), (w + 10, 380), (w + 10, h + 10), (-10, h + 10)], (122, 146, 172), 6); p([(500, 330), (640, 210), (w + 10, 320), (w + 10, h + 10), (460, h + 10)], (122, 146, 172), 6)
        p([(40, h + 10), (220, 300), (300, 226), (400, 96), (470, 150), (560, 270), (640, 330), (770, h + 10)], (128, 118, 122), 9)
        p([(236, 292), (300, 226), (400, 96), (470, 150), (560, 270), (520, 262), (486, 306), (440, 250), (400, 312), (350, 256), (300, 306)], (246, 250, 254), 6)
    l = S(w, h, f); im.paste(l, (0, 0), l); return im


def cima68(it, t, w, h):
    im = _cima(w, h).copy(); d = ImageDraw.Draw(im); m = it.get("raya", "cima")
    R = {"cima": [(400, 86), (404, 160), (394, 240), (404, 320), (396, 400), (400, h)], "abajo": [(452, 130), (478, 160), (506, 210), (496, 300), (430, 360), (400, 420), (400, h)]}
    for j, q in enumerate([m] if m != "dos" else ["cima", "abajo"]):
        P = []; L = R[q]
        for a, b in zip(L, L[1:]): P += [(a[0] + (b[0] - a[0]) * i / 12, a[1] + (b[1] - a[1]) * i / 12) for i in range(12)]
        n = int(len(P) * ease((t - .3 - j * .8) / .9))
        for i in range(0, n - 1, 3): d.line([P[i], P[min(i + 2, n - 1)]], fill=(28, 104, 66) if q == "cima" else (28, 60, 160), width=11)
    for x, c in ((130, "fr"), (w - 222, "it")): d.rectangle((x - 5, 385, x + 97, 445), fill=INK); im.paste(_flag(c, 92, 50), (x, 390))
    if it.get("quien"):
        k = ease((t - .4) / .3)
        if k > .1: r = int(38 * k); d.ellipse((400 - r, 50 - r, 400 + r, 50 + r), fill=(255, 255, 255), outline=RED, width=8); d.text((400, 50), "?", font=F(max(8, int(54 * k)), "Black"), fill=RED, anchor="mm")
    if it.get("text"): tag(im, w // 2, 462, it["text"], ease((t - .5) / .3))
    return im


es.SC.update(villa68=villa68, moscu68=moscu68, cima68=cima68)
