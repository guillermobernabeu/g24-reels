"""Octogésima novena tanda de escenas dibujadas para el motor v7; se registran solas en escenas.SC.

hojas89    dos hojas de calendario; una flecha pasa de la primera a la segunda                     {"a": [mes, dia], "b": [mes, dia], "ta", "tb", "cambia": seg, "text"}
tiendas89  dos grandes almacenes enfrentados, cada uno con su fecha en el escaparate               {"na", "nb", "fa", "fb", "text"}
barco89    barco de pasajeros en un río donde se juntan tres países; con «firma», el papel          {"firma": bool, "text"}
cortejo89  comitiva de noche por la carretera, con antorchas                                       {"text"}
"""
import functools, math
from PIL import Image, ImageDraw

import escenas as es
from engine3 import F, ease, RED
from escenas import INK, S, grad, tag
from escenas2 import _flag
from escenas6 import _tr


@functools.lru_cache(None)
def _hoja(mes, dia):
    def f(d, s):
        p, R, E = _tr(s, d); R(8, 22, 252, 296, (250, 246, 236), 8); R(8, 22, 252, 88, RED, 8); [R(x, 4, x + 14, 40, (120, 126, 138), 5) for x in (62, 184)]
        d.text((130 * s, 58 * s), mes, font=F(int(32 * s), "Black"), fill=(255, 255, 255), anchor="mm"); z = 128 if len(dia) < 3 else 40
        if len(dia) < 3: d.text((130 * s, 194 * s), dia, font=F(int(z * s), "Black"), fill=INK, anchor="mm")
        else: [d.text((130 * s, (166 + i * 50) * s), q, font=F(int(z * s), "Black"), fill=INK, anchor="mm") for i, q in enumerate(dia.split())]
    return S(260, 304, f)


def _flor(d, x, y, r, c):
    d.line((x, y, x, y + r * 3), fill=INK, width=10); d.line((x, y, x, y + r * 3), fill=(92, 150, 88), width=5)
    for i in range(6): a = i * math.pi / 3; d.ellipse((x + r * .75 * math.cos(a) - r * .5, y + r * .75 * math.sin(a) - r * .5, x + r * .75 * math.cos(a) + r * .5, y + r * .75 * math.sin(a) + r * .5), fill=c, outline=INK, width=4)
    d.ellipse((x - r * .4, y - r * .4, x + r * .4, y + r * .4), fill=(250, 214, 90), outline=INK, width=4)


def hojas89(it, t, w, h):
    im = grad(w, h, (250, 224, 214), (246, 206, 200)).copy(); s = it.get("cambia", .8); k = ease((t - s) / .5); d = ImageDraw.Draw(im); [_flor(d, x, y + 6 * math.sin(t * 2 + x), 30, c) for x, y, c in ((44, 372, (232, 120, 130)), (800, 366, (240, 160, 110)), (420, 380, (206, 120, 190)))]
    a = _hoja(*it["a"]); im.paste(a, (92, 70), a)
    if k > 0:
        b = _hoja(*it["b"]); im.paste(b, (490, int(70 - 380 * (1 - k))), b); d = ImageDraw.Draw(im); x = 372 + 88 * k; d.line((366, 214, x, 214), fill=INK, width=24); d.line((366, 214, x, 214), fill=RED, width=13); d.polygon([(x - 6, 184), (x + 34, 214), (x - 6, 244)], fill=RED, outline=INK, width=6)
        if k >= 1: d.line((116, 172, 330, 352), fill=RED, width=15)
    if it.get("ta"): tag(im, 222, 40, it["ta"], 1)
    if it.get("tb") and k > 0: tag(im, 620, 40, it["tb"], k)
    if it.get("text"): tag(im, w // 2, 460, it["text"], ease((t - .5) / .3))
    return im


def tiendas89(it, t, w, h):
    im = grad(w, h, (178, 212, 230), (228, 236, 234)).copy(); d = ImageDraw.Draw(im); d.rectangle((-5, 416, w + 5, h + 5), fill=(150, 152, 162), outline=INK, width=7)
    for x, c, n, f in ((30, (214, 176, 128), it["na"], it["fa"]), (450, (142, 172, 150), it["nb"], it["fb"])):
        d.rectangle((x, 70, x + 360, 418), fill=c, outline=INK, width=8); [d.rectangle((x + 26 + i * 80, 164, x + 78 + i * 80, 222), fill=(116, 146, 172), outline=INK, width=5) for i in range(4)]; d.rectangle((x - 6, 60, x + 366, 140), fill=(38, 42, 58), outline=INK, width=7); z = 34 if len(n) < 13 else 27; d.text((x + 180, 100), n, font=F(z, "Black"), fill=(250, 244, 226), anchor="mm")
        d.rectangle((x + 24, 250, x + 336, 392), fill=(250, 246, 232), outline=INK, width=7); d.text((x + 196, 290), "DÍA DE LA MADRE", font=F(23, "Black"), fill=RED, anchor="mm"); d.text((x + 196, 340), f, font=F(38, "Black"), fill=INK, anchor="mm"); _flor(d, x + 58, 300 + 4 * math.sin(t * 2 + x), 20, (232, 120, 130))
    if it.get("text"): tag(im, w // 2, 462, it["text"], ease((t - .5) / .3))
    return im


@functools.lru_cache(None)
def _nave():
    def f(d, s):
        p, R, E = _tr(s, d); p([(4, 96), (420, 96), (446, 78), (404, 156), (40, 156)], (52, 84, 138), 7); R(40, 52, 378, 98, (250, 248, 240), 7); R(80, 14, 330, 54, (250, 248, 240), 7); [R(x, 64, x + 28, 84, (130, 176, 200), 4) for x in range(56, 360, 42)]; [R(x, 24, x + 28, 42, (130, 176, 200), 4) for x in range(96, 316, 42)]
    return S(450, 164, f)


def barco89(it, t, w, h):
    im = grad(w, h, (156, 206, 230), (224, 238, 240)).copy(); d = ImageDraw.Draw(im); d.polygon([(-10, 250), (140, 150), (330, 214), (520, 140), (700, 210), (w + 10, 150), (w + 10, 300), (-10, 300)], fill=(126, 170, 108), outline=INK, width=7); [d.line((x, 200 + (x % 90) * .3, x + 60, 226 + (x % 90) * .3), fill=(94, 138, 82), width=6) for x in range(20, w, 74)]
    d.rectangle((-5, 288, w + 5, h + 5), fill=(82, 142, 172), outline=INK, width=6)
    for x, c, n in ((86, "fr", "FRANCIA"), (372, "lu", "LUXEMBURGO"), (658, "de", "ALEMANIA")): d.rectangle((x - 6, 60, x + 2, 210), fill=INK); f = _flag(c, 96, 62); im.paste(f, (x + 2, 60)); d = ImageDraw.Draw(im); d.rectangle((x + 2, 60, x + 98, 122), outline=INK, width=5); tag(im, x + 50, 34, n, 1); d = ImageDraw.Draw(im)
    g = _nave(); im.paste(g, (int(180 + 26 * math.sin(t * .8)), int(246 + 5 * math.sin(t * 2.4))), g); d = ImageDraw.Draw(im); [d.arc((x + 7 * math.sin(t * 2 + x), y, x + 60 + 7 * math.sin(t * 2 + x), y + 22), 200, 340, fill=(206, 230, 238), width=5) for x, y in ((40, 420), (230, 440), (480, 428), (700, 444), (700, 350), (50, 340))]
    if it.get("firma"): k = ease((t - .8) / .4); z = int(150 * k); d.rectangle((420 - z, 330 - 30, 420 + z, 330 + 104), fill=(250, 244, 226), outline=INK, width=7) if z > 8 else None; k >= 1 and [d.text((420, 330), "SCHENGEN", font=F(36, "Black"), fill=INK, anchor="mm"), [d.line((310 + i * 46, 396, 340 + i * 46, 380 + 8 * (i % 2)), fill=(52, 84, 170), width=6) for i in range(5)]]
    if it.get("text"): tag(im, w // 2, 466, it["text"], ease((t - .5) / .3))
    return im


def cortejo89(it, t, w, h):
    im = grad(w, h, (26, 32, 58), (64, 66, 96)).copy(); d = ImageDraw.Draw(im); [d.ellipse((x, y, x + 5, y + 5), fill=(236, 232, 214)) for x, y in ((60, 60), (180, 34), (300, 90), (440, 40), (560, 96), (690, 50), (790, 110))]; d.polygon([(-10, 300), (150, 190), (330, 270), (540, 180), (720, 260), (w + 10, 200), (w + 10, 400), (-10, 400)], fill=(38, 42, 64), outline=INK, width=6); d.rectangle((-5, 390, w + 5, h + 5), fill=(74, 70, 84), outline=INK, width=6)
    o = (t * 26) % 104
    for i in range(-1, 10):
        x = i * 104 - 0 + o; y = 392 + 3 * abs(math.sin(t * 4 + i)); d.rounded_rectangle((x - 20, y - 92, x + 20, y + 4), 14, fill=(24, 24, 40), outline=INK, width=5); d.ellipse((x - 17, y - 124, x + 17, y - 88), fill=(120, 96, 88), outline=INK, width=5)
        if i % 2 == 0: d.line((x + 24, y - 40, x + 24, y - 134), fill=(116, 82, 56), width=8); r = 13 + 3 * math.sin(t * 13 + i); d.ellipse((x + 24 - r * 2, y - 148 - r * 2, x + 24 + r * 2, y - 148 + r * 2), fill=(116, 84, 72)); d.ellipse((x + 24 - r, y - 148 - r * 1.4, x + 24 + r, y - 148 + r), fill=(250, 170, 70), outline=INK, width=4)
    if it.get("text"): tag(im, w // 2, 460, it["text"], ease((t - .5) / .3))
    return im


es.SC.update(hojas89=hojas89, tiendas89=tiendas89, barco89=barco89, cortejo89=cortejo89)
