"""Cuadragésima octava tanda de escenas dibujadas para el motor v7; se registran solas en escenas.SC.

copito    cría de gorila blanco en la selva o en el zoo                    {"zoo", "flashes", "text"}
reliquia  mano de plata y oro sobre un cojín, con velas; viaje opcional    {"viaja", "text"}
atolon    isla finísima con una tele gigante; monedas y olas opcionales    {"monedas", "ola", "rotulo", "text"}
"""
import functools, math
from PIL import Image, ImageDraw

import escenas as es
from engine3 import F, ease, RED
from escenas import INK, S, grad, tag
from escenas6 import _tr


@functools.lru_cache(None)
def _selva(w, h, zoo):
    im = grad(w, h, (150, 200, 214) if zoo else (62, 112, 84), (214, 228, 214) if zoo else (26, 58, 46)).copy()

    def f(d, s):
        p, R, E = _tr(s, d)
        if zoo:
            for i in range(9): E(-40 + i * 100, 90 + (i * 37) % 40, 74, 60, (92, 146, 92), 6)
            R(-10, 168, w + 10, 372, (196, 182, 160), 7)
            for i in range(7): R(i * 126 - 30, 176, i * 126 + 84, 262, (208, 196, 176), 4); R(i * 126 + 24, 268, i * 126 + 138, 364, (208, 196, 176), 4)
            R(-10, 372, w + 10, h + 10, (126, 160, 92), 7)
        else:
            for x, k in ((40, 1), (168, .8), (640, .85), (764, 1.05)): R(x - 26 * k, -10, x + 26 * k, 400, (84, 62, 46), 7)
            for i in range(11): E(-20 + i * 84, 34 + (i * 53) % 46, 78, 56, ((44, 100, 66), (56, 120, 76), (38, 86, 60))[i % 3], 6)
            R(-10, 372, w + 10, h + 10, (58, 84, 50), 7)
        for i in range(12):
            x = (i * 71 + 20) % w; y = 402 + (i * 29) % 70
            for a in (-16, 0, 16): p([(x - 6, y), (x + a, y - 34), (x + 6, y)], (78, 134, 74), 4)
    l = S(w, h, f); im.paste(l, (0, 0), l); return im


@functools.lru_cache(None)
def _gorila(ojos):
    B, O, K = (246, 242, 234), (222, 214, 204), (244, 190, 176)

    def f(d, s):
        p, R, E = _tr(s, d)
        E(170, 282, 104, 96, B, 8); E(170, 300, 62, 60, O, 0)
        for x in (66, 274): E(x, 372, 52, 26, B, 8); E(x + (12 if x > 170 else -12), 376, 26, 13, K, 5)
        for x in (52, 288): E(x, 276, 32, 74, B, 8); E(x, 346, 28, 22, K, 6)
        for x in (72, 268): E(x, 128, 24, 28, K, 7)
        E(170, 118, 98, 94, B, 8); E(170, 140, 74, 62, K, 6); E(170, 100, 66, 38, K, 0); d.arc([v * s for v in (104, 60, 236, 124)], 190, 350, fill=INK, width=int(7 * s))
        if ojos:
            for x in (140, 200): E(x, 108, 12, 13, (108, 156, 196), 5); E(x, 108, 5, 6, INK, 0); E(x + 4, 103, 3, 3, (255, 255, 255), 0)
        else:
            for x in (140, 200): d.line([v * s for v in (x - 12, 110, x + 12, 110)], fill=INK, width=int(7 * s))
        for x in (156, 184): E(x, 142, 8, 6, (196, 122, 116), 0)
        d.arc([v * s for v in (130, 138, 210, 184)], 25, 155, fill=INK, width=int(7 * s))
    return S(340, 410, f)


def copito(it, t, w, h):
    im = _selva(w, h, bool(it.get("zoo"))).copy(); g = _gorila((t % 3.1) > .16)
    y = 60 + int(5 * math.sin(t * 3)); x = 230 + int(8 * math.sin(t * 1.4)); a = g.rotate(3 * math.sin(t * 1.9), Image.BICUBIC, center=(170, 390)); im.paste(a, (x, y), a); d = ImageDraw.Draw(im)
    if it.get("zoo"):
        for i in range(9):
            X = 30 + i * 94; Y = 486 + int(4 * math.sin(t * 5 + i)); c = ((58, 62, 92), (150, 64, 60), (70, 104, 82))[i % 3]; d.ellipse((X - 26, Y - 62, X + 26, Y - 8), fill=((92, 62, 44), (60, 44, 38), (176, 128, 74))[i % 3], outline=INK, width=6); d.rounded_rectangle((X - 38, Y - 18, X + 38, Y + 60), 20, fill=c, outline=INK, width=6)
        if it.get("flashes"):
            for i, X in enumerate((78, 262, 548, 716)):
                k = max(0, math.sin(t * 5 + i * 2.3)); r = 46 * k ** 6
                if r > 4: d.polygon([(X + (r if j % 2 == 0 else r * .35) * math.cos(j * math.pi / 8), 408 + (r if j % 2 == 0 else r * .35) * math.sin(j * math.pi / 8)) for j in range(16)], fill=(255, 252, 220))
    if it.get("text"): tag(im, w // 2, 36, it["text"], ease((t - .5) / .3))
    return im


@functools.lru_cache(None)
def _guante():
    P1, P2, O = (214, 220, 230), (178, 188, 204), (232, 188, 84)

    def f(d, s):
        p, R, E = _tr(s, d)
        for x, top, k in ((74, 84, 24), (122, 36, 26), (172, 20, 27), (222, 48, 25)): R(x - k, top + 20, x + k, 210, P1, 7); E(x, top + 22, k, 26, P1, 7); R(x - k + 5, top + 26, x + k - 5, 206, P1, 0); R(x - k, 128, x + k, 142, O, 5); E(x, 110, 7, 9, (188, 44, 60), 4)
        p([(258, 262), (318, 170), (346, 178), (344, 214), (288, 330)], P1, 7)
        p([(48, 186), (250, 186), (272, 262), (248, 340), (72, 340), (46, 262)], P1, 7); R(54, 190, 244, 214, P1, 0)
        E(150, 258, 40, 40, O, 6); E(150, 258, 23, 23, (52, 140, 98), 5); E(143, 250, 6, 6, (255, 255, 255), 0)
        R(60, 336, 258, 372, O, 7); R(72, 372, 246, 420, P2, 7)
        for i in range(5): E(84 + i * 37, 354, 8, 8, (188, 44, 60), 4)
    return S(370, 430, f)


def reliquia(it, t, w, h):
    im = grad(w, h, (74, 44, 40), (34, 22, 30)).copy(); d = ImageDraw.Draw(im); vi = it.get("viaja")
    if vi:
        im = grad(w, h, (160, 200, 222), (236, 222, 190)).copy(); d = ImageDraw.Draw(im)
        for i in range(5): X = (i * 230 - t * 60) % (w + 260) - 160; d.polygon([(X, 372), (X + 120, 250 + 30 * (i % 2)), (X + 250, 372)], fill=(154, 146, 110))
        d.rectangle((0, 370, w, h), fill=(92, 92, 104)); d.line((0, 370, w, 370), fill=INK, width=7)
        for i in range(6): X = (i * 170 - t * 260) % (w + 170) - 90; d.rectangle((X, 446, X + 84, 456), fill=(240, 236, 220))
        y = 4 * math.sin(t * 9); d.polygon([(90, 350 + y), (110, 272 + y), (690, 272 + y), (720, 350 + y)], fill=(38, 38, 48)); d.rounded_rectangle((70, 290 + y, 736, 404 + y), 26, fill=(42, 42, 54), outline=INK, width=8); d.polygon([(200, 292 + y), (244, 120 + y), (560, 120 + y), (620, 292 + y)], fill=(42, 42, 54), outline=INK); d.line([(200, 292 + y), (244, 120 + y), (560, 120 + y), (620, 292 + y)], fill=INK, width=8, joint="curve"); d.polygon([(232, 284 + y), (264, 140 + y), (542, 140 + y), (588, 284 + y)], fill=(206, 226, 234))
        g = _guante().resize((124, 144)); im.paste(g, (346, int(142 + y)), g); d = ImageDraw.Draw(im); d.rectangle((228, 280 + y, 592, 296 + y), fill=(200, 200, 210), outline=INK, width=4)
        for X in (190, 610): d.ellipse((X - 50, 350 + y / 2, X + 50, 450 + y / 2), fill=(30, 30, 36), outline=INK, width=8); d.ellipse((X - 20, 380 + y / 2, X + 20, 420 + y / 2), fill=(206, 206, 214), outline=INK, width=5)
    else:
        for r, c in ((250, (98, 60, 46)), (190, (126, 80, 52)), (130, (158, 106, 62))): d.ellipse((400 - r, 210 - r, 400 + r, 210 + r), fill=c)
        d.rectangle((0, 398, w, h), fill=(108, 66, 44)); d.line((0, 398, w, 398), fill=INK, width=8); d.rounded_rectangle((206, 372, 594, 432), 28, fill=(172, 34, 54), outline=INK, width=8)
        for X in (206, 594): d.ellipse((X - 14, 390, X + 14, 418), fill=(232, 188, 84), outline=INK, width=5)
        g = _guante().resize((292, 340)); im.paste(g, (260, 48), g); d = ImageDraw.Draw(im)
        for i, X in enumerate((92, 160, 640, 708)):
            top = 214 + (i % 3 == 0) * 46; d.rectangle((X - 19, top, X + 19, 400), fill=(246, 238, 214), outline=INK, width=6); k = 1 + .14 * math.sin(t * 9 + i * 2); d.polygon([(X - 14, top - 14), (X + 3 * math.sin(t * 7 + i), top - 60 * k), (X + 14, top - 14), (X, top - 2)], fill=(252, 178, 62)); d.ellipse((X - 6, top - 26, X + 6, top - 6), fill=(255, 240, 180))
        for i, (x, y) in enumerate(((300, 110), (470, 90), (516, 210), (350, 256))):
            r = 15 * max(0, math.sin(t * 2.4 + i * 1.8))
            if r > 2: d.polygon([(x, y - r), (x + r * .25, y - r * .25), (x + r, y), (x + r * .25, y + r * .25), (x, y + r), (x - r * .25, y + r * .25), (x - r, y), (x - r * .25, y - r * .25)], fill=(255, 252, 226))
    if it.get("text"): tag(im, w // 2, 454 if not vi else 40, it["text"], ease((t - .5) / .3))
    return im


@functools.lru_cache(None)
def _islita(w, h):
    im = grad(w, h, (120, 198, 230), (222, 242, 240)).copy()

    def f(d, s):
        p, R, E = _tr(s, d); R(-10, 336, w + 10, h + 10, (40, 142, 176), 7)
        p([(20, 372), (120, 340), (680, 340), (780, 372), (690, 400), (110, 400)], (242, 222, 170), 8); p([(90, 352), (160, 334), (640, 334), (712, 354), (640, 372), (150, 372)], (108, 172, 96), 6)
        for x, k in ((112, 1), (178, .8), (640, .85), (700, 1.05)):
            p([(x - 8, 352), (x + 6, 352 - 120 * k), (x + 18, 352 - 120 * k), (x + 10, 352)], (150, 106, 70), 6)
            for a, b in ((-70, 6), (-52, -34), (4, -52), (62, -30), (76, 10)): p([(x + 12, 352 - 124 * k), (x + 12 + a * k * .55, 352 - 124 * k + b * k - 16), (x + 12 + a * k, 352 - 124 * k + b * k + 8)], (64, 142, 78), 5)
        for x in (246, 560): R(x, 300, x + 54, 352, (250, 246, 236), 6); p([(x - 10, 302), (x + 27, 270), (x + 64, 302)], (206, 92, 62), 6)
    l = S(w, h, f); im.paste(l, (0, 0), l); return im


def atolon(it, t, w, h):
    im = _islita(w, h).copy(); d = ImageDraw.Draw(im); k = ease((t - .2) / .4); y = int(110 - 130 * (1 - k))
    d.line((372, y + 16, 330, y - 56), fill=INK, width=8); d.line((428, y + 16, 476, y - 56), fill=INK, width=8); d.line((352, y + 226, 336, y + 246), fill=INK, width=14); d.line((448, y + 226, 464, y + 246), fill=INK, width=14)
    d.rounded_rectangle((290, y + 8, 510, y + 230), 26, fill=(86, 62, 54), outline=INK, width=9); d.rounded_rectangle((310, y + 28, 490, y + 184), 18, fill=(28, 36, 62), outline=INK, width=6)
    r = it.get("rotulo", ".tv"); d.text((400, y + 104), r, font=F(92 if len(r) < 4 else 50, "Black"), fill=((255, 255, 255), (250, 208, 84))[int(t * 1.5) % 2], anchor="mm")
    for x in (438, 470): d.ellipse((x - 10, y + 196, x + 10, y + 216), fill=(232, 188, 84), outline=INK, width=4)
    if it.get("monedas"):
        for i in range(16):
            u = t * .75 - i * .13
            if u > 0: u = min(1, u); X = 96 + (i * 137) % 610; Y = -40 + (398 - (i % 3) * 14 + 40) * u * u; d.ellipse((X - 19, Y - 19, X + 19, Y + 19), fill=(248, 204, 74), outline=INK, width=5); d.text((X, Y), "$", font=F(24, "Black"), fill=INK, anchor="mm")
    n = it.get("ola", 0); sub = 34 * n * ease(t / 3)
    d.polygon([(0, h)] + [(x, 408 - sub + 7 * math.sin(x / 38 + t * 2.4)) for x in range(0, w + 20, 20)] + [(w, h)], fill=(30, 124, 162))
    d.line([(x, 408 - sub + 7 * math.sin(x / 38 + t * 2.4)) for x in range(0, w + 20, 20)], fill=(236, 248, 250), width=7)
    if it.get("text"): tag(im, w // 2, 454, it["text"], ease((t - .5) / .3))
    return im


es.SC.update(copito=copito, reliquia=reliquia, atolon=atolon)
