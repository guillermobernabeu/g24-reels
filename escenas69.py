"""Sexagésima novena tanda de escenas dibujadas para el motor v7; se registran solas en escenas.SC.

stops69     cruce de carreteras con una señal de stop; de noche la arrancan, y al final hay un puente    {"noche": bool, "puente": bool, "who", "text"}
isla69      isla escarpada en mitad del Pacífico; con «arde», el velero en llamas                       {"arde": bool, "casas": bool, "text"}
lazo69      un paquete atado con un lazo; con «suelta» el lazo se deshace                              {"suelta": seg, "who", "text"}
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
def _cruce(w, h, noche, puente):
    im = grad(w, h, (36, 44, 82) if noche else (150, 200, 230), (84, 92, 130) if noche else (236, 236, 214)).copy(); V = (62, 92, 76) if noche else (142, 184, 110); A = (62, 64, 78) if noche else (120, 122, 132)

    def f(d, s):
        p, R, E = _tr(s, d); p([(-10, 210), (140, 110), (290, 200), (450, 90), (640, 196), (w + 10, 120), (w + 10, 260), (-10, 260)], (70, 80, 112) if noche else (150, 166, 176), 6)
        R(-10, 236, w + 10, h + 10, V, 7); p([(300, h + 10), (372, 238), (428, 238), (520, h + 10)], A, 7)
        for y, a in ((262, 14), (306, 22), (430, 34)): d.line([v * s for v in (401 + (y - 238) * .02, y, 402 + (y - 238) * .03, y + a)], fill=(240, 240, 236), width=int(7 * s))
        if puente:
            p([(-10, 270), (w + 10, 270), (w + 10, 342), (-10, 342)], (196, 190, 180), 8); R(-10, 254, w + 10, 276, (222, 216, 204), 6)
            for x in (180, 580): R(x, 340, x + 50, h + 10, (178, 172, 162), 7)
        else: p([(-10, 322), (w + 10, 322), (w + 10, 398), (-10, 398)], A, 7); [d.line([v * s for v in (x, 360, x + 40, 360)], fill=(240, 240, 236), width=int(7 * s)) for x in range(10, w, 80)]
    l = S(w, h, f); im.paste(l, (0, 0), l); return im


@functools.lru_cache(None)
def _senal():
    def f(d, s):
        p, R, E = _tr(s, d); R(66, 110, 80, 250, (170, 174, 180), 5); q = [(73 + 66 * math.cos(math.radians(22.5 + a * 45)), 72 + 66 * math.sin(math.radians(22.5 + a * 45))) for a in range(8)]; p(q, (206, 46, 48), 6)
    g = S(146, 256, f).copy(); ImageDraw.Draw(g).text((73, 72), "STOP", font=F(40, "Black"), fill=(255, 255, 255), anchor="mm"); return g


def stops69(it, t, w, h):
    n, pu = bool(it.get("noche")), bool(it.get("puente")); im = _cruce(w, h, n, pu).copy()
    if not pu:
        g = _senal(); x, y = 532, 150
        if n: k = ease((t - 1.0) / .7); r = g.rotate(-70 * k, expand=True, resample=Image.BICUBIC); im.paste(r, (int(x + 40 * k), int(y + 60 * k)), r)
        else: k = ease((t - .3) / .3); im.paste(g, (x, int(y - (1 - k) * 260)), g)
    if it.get("who"): z = Image.new("RGBA", (w, h), (0, 0, 0, 0)); mu.draw(z, it["who"], 170, h + 40, 420, t + .05, gest=it.get("gest", "senala"), talk=True, seed=4); im.paste(z, (0, 0), z)
    d = ImageDraw.Draw(im)
    if pu: x = int((t * 150) % (w + 200)) - 140; d.rounded_rectangle((x, 226, x + 116, 258), 9, fill=(196, 62, 56), outline=INK, width=6); d.rounded_rectangle((x + 24, 200, x + 88, 230), 8, fill=(190, 220, 236), outline=INK, width=6); [d.ellipse((x + a, 246, x + a + 26, 272), fill=(40, 40, 46), outline=INK, width=4) for a in (14, 76)]
    if it.get("text"): tag(im, w // 2 + (110 if it.get("who") else 0), 462, it["text"], ease((t - .5) / .3))
    return im


@functools.lru_cache(None)
def _pit(w, h, casas):
    im = grad(w, h, (110, 178, 218), (226, 240, 240)).copy()

    def f(d, s):
        p, R, E = _tr(s, d); R(-10, 330, w + 10, h + 10, (46, 116, 158), 7)
        p([(60, 352), (100, 260), (170, 220), (230, 130), (310, 104), (370, 160), (430, 176), (486, 262), (530, 352)], (96, 142, 88), 9); p([(60, 352), (100, 300), (200, 318), (320, 298), (430, 320), (506, 306), (530, 352)], (138, 114, 96), 7)
        if casas:
            for x, y in ((170, 240), (250, 222), (330, 238), (406, 246)): R(x, y, x + 44, y + 34, (240, 232, 214), 5); p([(x - 6, y + 2), (x + 22, y - 22), (x + 50, y + 2)], (184, 82, 66), 5)
    l = S(w, h, f); im.paste(l, (0, 0), l); return im


@functools.lru_cache(None)
def _bounty():
    def f(d, s):
        p, R, E = _tr(s, d); p([(10, 150), (222, 142), (190, 204), (42, 204)], (112, 74, 52), 7)
        for x, y in ((66, 20), (118, 4), (168, 30)): d.line([v * s for v in (x, y, x, 150)], fill=INK, width=int(7 * s)); p([(x - 24, y + 16), (x + 24, y + 16), (x + 28, y + 70), (x - 28, y + 70)], (240, 232, 212), 5)
    return S(232, 212, f)


def isla69(it, t, w, h):
    im = _pit(w, h, bool(it.get("casas"))).copy(); d = ImageDraw.Draw(im)
    if not it.get("casas"):
        g = _bounty(); y = 196 + int(4 * math.sin(t * 2)); im.paste(g, (546, y), g)
        if it.get("arde") and t > .5:
            for i in range(7):
                x = 580 + i * 25; a = (34 + 13 * math.sin(t * 9 + i * 2)) * min(1, (t - .5) / .6) * 1.6
                for m, c in ((1, (232, 92, 40)), (.55, (252, 196, 70))): d.polygon([(x - 18 * m, y + 150), (x, y + 150 - a * m * 1.5), (x + 18 * m, y + 150)], fill=c)
    for i in range(7): x = (i * 133 + t * 20) % (w + 60) - 30; yy = 384 + (i % 3) * 26; d.line((x, yy, x + 42, yy), fill=(140, 192, 216), width=5)
    if it.get("text"): tag(im, w // 2, 40, it["text"], ease((t - .5) / .3))
    return im


@functools.lru_cache(None)
def _caja69(w, h, suelta):
    im = grad(w, h, (96, 60, 54), (60, 38, 40)).copy(); C = (196, 48, 52)

    def f(d, s):
        p, R, E = _tr(s, d); R(-10, 400, w + 10, h + 10, (132, 92, 64), 8); R(360, 180, 690, 410, (214, 176, 124), 9)
        if not suelta:
            R(508, 180, 542, 410, C, 6); R(360, 280, 690, 312, C, 6)
            p([(525, 176), (450, 118), (430, 160), (448, 190)], C, 7); p([(525, 176), (600, 118), (620, 160), (602, 190)], C, 7); E(525, 178, 22, 20, (164, 36, 42), 6)
        else:
            p([(340, 180), (420, 130), (510, 180)], (230, 196, 146), 7); p([(540, 180), (640, 122), (716, 180)], (230, 196, 146), 7)
            p([(300, 420), (380, 440), (470, 420), (560, 446), (660, 424), (730, 440), (728, 456), (656, 442), (560, 462), (470, 438), (380, 456), (300, 436)], C, 5)
    l = S(w, h, f); im.paste(l, (0, 0), l); im.paste(_flag("es", 120, 72), (470 if suelta else 378, 322)); return im


def lazo69(it, t, w, h):
    c = it.get("suelta"); im = _caja69(w, h, c is not None and t > c).copy()
    if it.get("who"): z = Image.new("RGBA", (w, h), (0, 0, 0, 0)); mu.draw(z, it["who"], 170, h + 40, 430, t + .05, gest=it.get("gest", "senala"), talk=True, seed=6); im.paste(z, (0, 0), z)
    if it.get("text"): tag(im, w // 2 + 110, 52, it["text"], ease((t - .5) / .3))
    return im


es.SC.update(stops69=stops69, isla69=isla69, lazo69=lazo69)
