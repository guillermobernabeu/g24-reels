"""Octogésima quinta tanda de escenas dibujadas para el motor v7; se registran solas en escenas.SC.

neum85     esquema de la costa croata cortada por Neum; con «puente», el puente de Pelješac       {"puente": seg, "text"}
ecu85      monumento de la Mitad del Mundo con la raya pintada y, con «real», la línea de verdad     {"real": seg, "text"}
lata85     latas de película en un cajón; con «sale», cambian la etiqueta de España por la de México {"cambia": seg, "text"}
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
def _costa(w, h):
    im = grad(w, h, (112, 176, 204), (84, 148, 184)).copy(); d = ImageDraw.Draw(im)
    d.polygon([(-10, 90), (300, 150), (420, 196), (560, 236), (700, 300), (w + 10, 400), (w + 10, -10), (-10, -10)], fill=(232, 214, 168), outline=INK, width=7)
    d.polygon([(420, 196), (560, 236), (600, -10), (300, -10)], fill=(248, 206, 84), outline=INK, width=7)
    d.polygon([(200, 262), (330, 286), (480, 326), (640, 352), (720, 306), (742, 322), (670, 384), (470, 366), (320, 326), (196, 292)], fill=(232, 214, 168), outline=INK, width=7)
    return im


def neum85(it, t, w, h):
    im = _costa(w, h).copy(); d = ImageDraw.Draw(im); [d.arc((x + 6 * math.sin(t * 2 + x), y, x + 56 + 6 * math.sin(t * 2 + x), y + 22), 200, 340, fill=(214, 236, 244), width=5) for x, y in ((90, 380), (240, 430), (560, 440), (780, 460), (60, 190))]
    for c, x, y in (("hr", 110, 40), ("ba", 412, 60), ("hr", 690, 150)): g = _flag(c, 104, 66); im.paste(g, (x, y)); ImageDraw.Draw(im).rectangle((x, y, x + 104, y + 66), outline=INK, width=6)
    s = it.get("puente")
    if s is not None and t > s:
        k = ease((t - s) / 1.0); a, b = (300, 150), (270, 276); q = (a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k); d = ImageDraw.Draw(im); d.line((*a, *q), fill=INK, width=26); d.line((*a, *q), fill=(246, 240, 226), width=14)
        if k >= 1: tag(im, 150, 232, "EL PUENTE", 1)
    else: d = ImageDraw.Draw(im); r = 58 + 6 * math.sin(t * 4); d.ellipse((490 - r, 214 - r * .7, 490 + r, 214 + r * .7), outline=RED, width=9)
    tag(im, 830, 330, "DUBROVNIK", 1); tag(im, 464, 160, "NEUM", 1)
    if it.get("text"): tag(im, w // 2, 462, it["text"], ease((t - .5) / .3))
    return im


@functools.lru_cache(None)
def _mon():
    def f(d, s):
        p, R, E = _tr(s, d); R(10, 306, 270, 340, (206, 196, 178), 6); R(40, 276, 240, 308, (218, 208, 190), 6); p([(72, 276), (96, 96), (184, 96), (208, 276)], (190, 160, 126), 7); p([(140, 276), (140, 96), (184, 96), (208, 276)], (168, 138, 106), 5); R(84, 80, 196, 98, (218, 208, 190), 6); R(122, 214, 158, 276, (70, 54, 48), 5)
        E(140, 42, 42, 42, (92, 142, 176), 7); d.arc([v * s for v in (98, 26, 182, 58)], 0, 180, fill=(244, 206, 70), width=int(7 * s)); p([(118, 22), (138, 12), (150, 30), (134, 46), (118, 36)], (120, 160, 92), 3); p([(152, 48), (168, 46), (162, 68), (150, 64)], (120, 160, 92), 3)
    return S(280, 346, f)


def ecu85(it, t, w, h):
    im = grad(w, h, (150, 200, 228), (214, 234, 240)).copy(); d = ImageDraw.Draw(im); d.polygon([(-10, 330), (120, 180), (260, 290), (420, 150), (600, 300), (770, 190), (w + 10, 320), (w + 10, h), (-10, h)], fill=(116, 146, 116), outline=INK, width=6); d.rectangle((-5, 330, w + 5, h + 5), fill=(172, 190, 128), outline=INK, width=6)
    g = _mon(); im.paste(g, (150, 24), g); d = ImageDraw.Draw(im); d.polygon([(276, 366), (304, 366), (330, h + 5), (250, h + 5)], fill=(248, 206, 70), outline=INK, width=5)
    for i, (x, c) in enumerate(((206, (198, 72, 62)), (384, (74, 112, 168)))):
        y = 396 + 3 * abs(math.sin(t * 5 + i)); d.rounded_rectangle((x - 24, y - 40, x + 24, y + 34), 12, fill=c, outline=INK, width=6); d.ellipse((x - 24, y - 88, x + 24, y - 38), fill=(232, 184, 146), outline=INK, width=6); d.rectangle((x - 18, y + 32, x - 5, y + 60), fill=(62, 56, 74), outline=INK, width=4); d.rectangle((x + 5, y + 32, x + 18, y + 60), fill=(62, 56, 74), outline=INK, width=4)
    s = it.get("real")
    if s is not None and t > s:
        k = ease((t - s) / .5); d.polygon([(706, 334), (720, 334), (720 + 34 * k, 334 + (h - 334) * k), (706 - 34 * k, 334 + (h - 334) * k)], fill=RED, outline=INK, width=5); tag(im, 700, 280, "LA DE VERDAD", k); d = ImageDraw.Draw(im); x2 = 420 + 250 * k; d.line((420, 372, x2, 372), fill=INK, width=9); d.polygon([(x2, 354), (x2 + 24, 372), (x2, 390)], fill=INK); tag(im, 550, 412, "240 METROS", k)
    if it.get("text"): tag(im, w // 2, 462, it["text"], ease((t - .5) / .3))
    return im


def lata85(it, t, w, h):
    im = grad(w, h, (92, 66, 58), (62, 44, 42)).copy(); d = ImageDraw.Draw(im); d.rectangle((-5, 390, w + 5, h + 5), fill=(142, 96, 62), outline=INK, width=8); s = it.get("cambia"); k = 0 if s is None else ease((t - s) / .5)
    for i in range(3):
        y = 330 - i * 74; d.rounded_rectangle((250, y, 710, y + 70), 16, fill=(176, 182, 194), outline=INK, width=8); d.line((262, y + 24, 698, y + 24), fill=(120, 126, 140), width=6)
    d.rectangle((330, 206, 630, 372), fill=(250, 244, 226), outline=INK, width=8); f = F(40, "Black"); d.text((480, 236), "VIRIDIANA", font=f, fill=INK, anchor="mm")
    g = _flag("mx" if k > .5 else "es", 130, 84); z = max(4, int(130 * abs(1 - 2 * k))) if 0 < k < 1 else 130; g = g.resize((z, 84)); im.paste(g, (480 - z // 2, 268)); ImageDraw.Draw(im).rectangle((480 - z // 2, 268, 480 + z // 2, 352), outline=INK, width=6)
    if it.get("text"): tag(im, w // 2, 448, it["text"], ease((t - .5) / .3))
    return im


es.SC.update(neum85=neum85, ecu85=ecu85, lata85=lata85)
