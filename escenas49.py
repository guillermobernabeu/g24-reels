"""Cuadragésima novena tanda de escenas dibujadas para el motor v7; se registran solas en escenas.SC.

sentinel  isla de selva cerrada con playa; flechas, helicóptero, cocos o barrera opcionales   {"heli", "flechas", "cocos", "veto", "text"}
bodega    avión cortado por la mitad: pasajeros arriba y una caja misteriosa en la bodega     {"rotulo", "text"}
panam     carretera que se acaba en la selva, con señal; barco con el coche opcional          {"km", "barco", "text"}
"""
import functools, math
from PIL import Image, ImageDraw

import escenas as es
from engine3 import F, ease, RED
from escenas import INK, S, grad, tag
from escenas6 import _tr


@functools.lru_cache(None)
def _isla(w, h):
    im = grad(w, h, (128, 200, 226), (224, 240, 232)).copy()

    def f(d, s):
        p, R, E = _tr(s, d); R(-10, 330, w + 10, h + 10, (36, 128, 160), 7); E(400, 356, 372, 44, (110, 206, 206), 0); E(400, 350, 326, 32, (244, 226, 176), 8)
        for i in range(12): E(118 + i * 51, 306 - 34 * math.sin(i / 11 * math.pi), 48, 52, ((44, 104, 66), (58, 124, 74), (36, 88, 58))[i % 3], 7)
        for i in range(11): E(142 + i * 51, 326, 38, 24, ((62, 132, 78), (48, 110, 68))[i % 2], 5)
        for x, k in ((210, .9), (398, 1.15), (586, .85)):
            y = 262 - 30 * k; p([(x - 6, 296), (x + 4, y), (x + 14, y), (x + 8, 296)], (150, 106, 70), 6)
            for a, b in ((-66, 8), (-50, -32), (4, -50), (58, -30), (72, 10)): p([(x + 9, y - 2), (x + 9 + a * k * .55, y - 16 + b * k), (x + 9 + a * k, y + 10 + b * k)], (70, 150, 82), 5)
    l = S(w, h, f); im.paste(l, (0, 0), l); return im


@functools.lru_cache(None)
def _heli():
    def f(d, s):
        p, R, E = _tr(s, d); p([(150, 78), (300, 58), (300, 74), (150, 108)], (214, 122, 60), 6); p([(292, 30), (314, 30), (308, 84), (290, 80)], (190, 98, 48), 6)
        E(104, 92, 84, 48, (232, 142, 70), 7); d.pieslice([v * s for v in (28, 52, 116, 132)], 150, 290, fill=(196, 226, 238), outline=INK, width=int(6 * s)); R(98, 28, 112, 48, (90, 90, 100), 5)
        for x in (70, 138): R(x, 136, x + 8, 160, (90, 90, 100), 4)
        R(40, 158, 176, 168, (90, 90, 100), 4)
    return S(330, 180, f)


def sentinel(it, t, w, h):
    im = _isla(w, h).copy(); d = ImageDraw.Draw(im)
    if it.get("heli"):
        x = int(640 - 190 * ease(t / 1.4) + 60 * max(0, t - 2.4)); y = int(38 + 8 * math.sin(t * 3)); g = _heli().resize((240, 131)); im.paste(g, (x, y), g); d = ImageDraw.Draw(im); k = abs(math.sin(t * 26)); d.line((x + 76 - 110 * k, y + 18, x + 76 + 110 * k, y + 18), fill=INK, width=8)
    if it.get("flechas"):
        for i in range(5):
            u = (t * .8 - i * .28) % 1.7
            if 0 < u < 1:
                q = lambda v: (300 + i * 40 + v * (190 + i * 12), 300 - 330 * v + 150 * v * v); (a, b), (c, e) = q(u), q(u + .04); n = math.hypot(c - a, e - b) or 1; ux, uy = (c - a) / n, (e - b) / n
                d.line((a - ux * 54, b - uy * 54, a, b), fill=INK, width=7); d.polygon([(a + ux * 20, b + uy * 20), (a - uy * 9, b + ux * 9), (a + uy * 9, b - ux * 9)], fill=(120, 120, 130), outline=INK); d.polygon([(a - ux * 60 - uy * 10, b - uy * 60 + ux * 10), (a - ux * 38, b - uy * 38), (a - ux * 60 + uy * 10, b - uy * 60 - ux * 10)], fill=RED)
    if it.get("cocos"):
        for i in range(7):
            u = min(1, max(0, t * .55 - i * .12)); x = 40 + i * 24 + (170 + i * 62) * u; y = 440 - 62 * u + 9 * math.sin(t * 3 + i); d.ellipse((x - 21, y - 19, x + 21, y + 19), fill=(132, 88, 56), outline=INK, width=6)
            for a in (-6, 2, 10): d.ellipse((x + a - 3, y - 9, x + a + 3, y - 3), fill=INK)
        d.polygon([(-30, 420), (150, 420), (116, 474), (-30, 474)], fill=(236, 236, 240)); d.line((-30, 420, 150, 420, 116, 474, -30, 474), fill=INK, width=8)
    if it.get("veto"):
        k = ease((t - .3) / .6); r = 380 * k
        if r > 20:
            for i in range(30):
                a = i * math.tau / 30 + t * .12; x, y = 400 + r * math.cos(a), 350 + 86 * k * math.sin(a); d.ellipse((x - 9, y - 7, x + 9, y + 7), fill=RED, outline=INK, width=3)
        k = ease((t - .8) / .3); q = int(66 * k)
        if q > 6: d.ellipse((660 - q, 110 - q, 660 + q, 110 + q), fill=(255, 255, 255), outline=RED, width=max(2, int(15 * k))); d.line((660 - q * .62, 110 - q * .62, 660 + q * .62, 110 + q * .62), fill=RED, width=max(2, int(15 * k)))
    d.line([(x, 414 + 5 * math.sin(x / 34 + t * 2)) for x in range(0, w + 20, 20)], fill=(210, 238, 240), width=5)
    if it.get("text"): tag(im, w // 2, 458, it["text"], ease((t - .5) / .3))
    return im


@functools.lru_cache(None)
def _jumbo(rot):
    def f(d, s):
        p, R, E = _tr(s, d)
        p([(640, 170), (716, 26), (776, 26), (748, 186)], (200, 40, 52), 8); p([(660, 214), (800, 178), (800, 200), (690, 244)], (214, 218, 226), 6)
        d.rounded_rectangle([v * s for v in (20, 118, 740, 330)], int(100 * s), fill=(244, 246, 250), outline=INK, width=int(9 * s)); d.rounded_rectangle([v * s for v in (56, 78, 280, 200)], int(56 * s), fill=(244, 246, 250), outline=INK, width=int(9 * s)); d.rounded_rectangle([v * s for v in (40, 128, 720, 220)], int(40 * s), fill=(244, 246, 250))
        R(96, 226, 690, 240, (200, 40, 52), 0); p([(70, 104), (112, 98), (112, 124), (62, 128)], (150, 198, 224), 5)
        for i in range(12):
            x = 116 + i * 47; d.rounded_rectangle([v * s for v in (x, 146, x + 34, 204)], int(12 * s), fill=(178, 218, 236), outline=INK, width=int(5 * s))
            E(x + 17, 180, 11, 12, ((234, 184, 144), (206, 148, 108), (244, 200, 164))[i % 3], 4); d.pieslice([v * s for v in (x + 5, 165, x + 29, 188)], 180, 360, fill=((60, 44, 38), (176, 128, 74), (96, 62, 44))[i % 3])
        d.rounded_rectangle([v * s for v in (150, 248, 606, 320)], int(14 * s), fill=(86, 72, 66), outline=INK, width=int(7 * s))
        R(214, 256, 540, 314, (208, 158, 96), 6)
        for x in (270, 484): R(x, 256, x + 13, 314, (172, 122, 70), 4)
        d.text((377 * s, 285 * s), rot, font=F(int(36 * s), "Black"), fill=INK, anchor="mm")
    return S(800, 350, f)


def bodega(it, t, w, h):
    im = grad(w, h, (74, 118, 186), (206, 224, 238)).copy(); d = ImageDraw.Draw(im)
    for i in range(6):
        X = (i * 190 - t * (110 + 30 * (i % 3))) % (w + 260) - 130; Y = (46, 430, 86, 470, 26, 448)[i]
        for a, b, r in ((-44, 6, 26), (0, -8, 38), (46, 6, 28)): d.ellipse((X + a - r, Y + b - r * .7, X + a + r, Y + b + r * .7), fill=(250, 252, 255))
    g = _jumbo(it.get("rotulo", "¿?")); y = int(56 + 6 * math.sin(t * 1.8)); im.paste(g, (0, y), g); d = ImageDraw.Draw(im); k = .5 + .5 * math.sin(t * 5); d.rounded_rectangle((204, y + 248, 550, y + 322), 12, outline=(250, int(190 + 50 * k), 74), width=int(4 + 5 * k))
    if it.get("text"): tag(im, w // 2, 454, it["text"], ease((t - .5) / .3))
    return im


@functools.lru_cache(None)
def _carretera(w, h, barco):
    im = grad(w, h, (142, 202, 226), (232, 240, 220)).copy()

    def f(d, s):
        p, R, E = _tr(s, d)
        if barco:
            R(-10, 300, w + 10, h + 10, (38, 122, 158), 7); return
        R(-10, 300, w + 10, h + 10, (132, 166, 88), 7); R(-10, 366, 520, 452, (92, 92, 104), 7)
        for i in range(5): R(14 + i * 100, 404, 72 + i * 100, 413, (246, 240, 214), 0)
        p([(500, 362), (536, 380), (512, 396), (542, 414), (510, 432), (530, 458), (490, 458), (490, 362)], (132, 166, 88), 0)
        for x, k in ((520, 1), (610, 1.2), (700, 1), (786, 1.25)): R(x - 17 * k, 150, x + 17 * k, 400, (92, 66, 48), 7)
        for i in range(10): E(508 + (i * 67) % 320, 92 + (i * 43) % 120, 72, 58, ((38, 96, 62), (52, 118, 72), (32, 80, 54))[i % 3], 7)
        for i in range(8): E(556 + i * 38, 408 - (i % 2) * 22, 42, 40, ((58, 128, 74), (44, 104, 64))[i % 2], 6)
    l = S(w, h, f); im.paste(l, (0, 0), l); return im


def _coche(d, x, y, c):
    d.polygon([(x + 34, y), (x + 58, y - 40), (x + 124, y - 40), (x + 152, y)], fill=(202, 228, 238)); d.line((x + 34, y, x + 58, y - 40, x + 124, y - 40, x + 152, y), fill=INK, width=7, joint="curve"); d.line((x + 92, y - 38, x + 92, y), fill=INK, width=6)
    d.rounded_rectangle((x, y - 4, x + 184, y + 44), 16, fill=c, outline=INK, width=7); d.ellipse((x + 168, y + 6, x + 184, y + 22), fill=(255, 236, 150), outline=INK, width=4)
    for a in (42, 142): d.ellipse((x + a - 21, y + 24, x + a + 21, y + 66), fill=(34, 34, 40), outline=INK, width=6); d.ellipse((x + a - 8, y + 37, x + a + 8, y + 53), fill=(206, 206, 214))


def panam(it, t, w, h):
    b = bool(it.get("barco")); im = _carretera(w, h, b).copy(); d = ImageDraw.Draw(im)
    if b:
        x = -40 + 60 * ease(t / 3) + 14 * t; y = 268 + 6 * math.sin(t * 2.2); _coche(d, x + 150, y - 34, (222, 92, 62)); _coche(d, x + 360, y - 34, (72, 130, 186))
        d.polygon([(x + 60, y + 32), (x + 640, y + 32), (x + 582, y + 132), (x + 112, y + 132)], fill=(44, 52, 82)); d.line((x + 60, y + 32, x + 640, y + 32, x + 582, y + 132, x + 112, y + 132, x + 60, y + 32), fill=INK, width=8, joint="curve"); d.rectangle((x + 72, y + 48, x + 628, y + 62), fill=(236, 236, 240)); d.rounded_rectangle((x + 82, y - 74, x + 138, y + 32), 8, fill=(246, 246, 248), outline=INK, width=7); d.rectangle((x + 92, y - 60, x + 128, y - 34), fill=(178, 218, 236), outline=INK, width=4)
        d.polygon([(0, h)] + [(X, 390 + 8 * math.sin(X / 40 + t * 2.6)) for X in range(0, w + 20, 20)] + [(w, h)], fill=(30, 108, 146)); d.line([(X, 390 + 8 * math.sin(X / 40 + t * 2.6)) for X in range(0, w + 20, 20)], fill=(232, 246, 250), width=6)
    else:
        x = -200 + 450 * ease(t / 1.5); _coche(d, x, 356 + (2 * math.sin(t * 30) if t < 1.5 else 0), (222, 92, 62))
        d.rectangle((428, 250, 442, 366), fill=(120, 120, 130), outline=INK, width=4); k = 1 + .05 * math.sin(t * 5); q = 78 * k; d.polygon([(435, 190 - q), (435 + q, 190), (435, 190 + q), (435 - q, 190)], fill=(250, 202, 62), outline=INK); d.line((435, 190 - q, 435 + q, 190, 435, 190 + q, 435 - q, 190, 435, 190 - q), fill=INK, width=8, joint="curve"); d.text((435, 190), it.get("km", "FIN"), font=F(40 if len(it.get("km", "FIN")) < 5 else 28, "Black"), fill=INK, anchor="mm")
    if it.get("text"): tag(im, w // 2 if b else 270, 40 if not b else 460, it["text"], ease((t - .5) / .3))
    return im


es.SC.update(sentinel=sentinel, bodega=bodega, panam=panam)
