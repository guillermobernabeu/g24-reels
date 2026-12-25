"""Cuadragésima quinta tanda de escenas dibujadas para el motor v7; se registran solas en escenas.SC.

cohete    cohete en la estepa que despega                                 {"sale": segundo o None, "text"}
lienzo    caballete con una niña a caballo; se va pintando                {"who", "gest", "text"}
mediasta  plaza con bandera a media asta                                  {"flag", "who", "text"}
"""
import functools, math
from PIL import Image, ImageDraw

import escenas as es
import munecos as mu
from engine3 import F, ease
from escenas import INK, S, grad, tag
from escenas2 import _flag
from escenas6 import _tr


@functools.lru_cache(None)
def _estepa(w, h):
    im = grad(w, h, (122, 176, 224), (246, 226, 188)).copy()

    def f(d, s):
        p, R, E = _tr(s, d); R(-10, 340, w + 10, h + 10, (214, 184, 118), 7); p([(-10, 342), (130, 316), (300, 338), (560, 312), (w + 10, 336), (w + 10, 352), (-10, 352)], (188, 160, 104), 6)
        for x, y in ((90, 420), (210, 452), (600, 446), (720, 408)): p([(x - 18, y), (x - 8, y - 22), (x, y - 4), (x + 8, y - 26), (x + 18, y)], (150, 158, 92), 4)
        for x in (40, 104, 168): R(x, 276, x + 54, 342, (236, 232, 222), 6); [R(x + 10 + i * 20, 290 + j * 22, x + 22 + i * 20, 302 + j * 22, (110, 146, 170), 3) for i in range(2) for j in range(2)]
        # torre de lanzamiento y plataforma
        R(330, 352, 540, 384, (128, 132, 142), 7)
        for x in (346, 372): d.line((x * s, 96 * s, x * s, 354 * s), fill=INK, width=9 * s)
        for y in range(104, 350, 34): d.line((346 * s, y * s, 372 * s, (y + 34) * s), fill=INK, width=5 * s); d.line((346 * s, y * s, 372 * s, y * s), fill=INK, width=5 * s)
    l = S(w, h, f); im.paste(l, (0, 0), l); return im


@functools.lru_cache(None)
def _soyuz():
    def f(d, s):
        p, R, E = _tr(s, d); G = (150, 160, 150)
        p([(24, 250), (44, 140), (54, 140), (54, 262), (24, 262)], (196, 120, 70), 6); p([(116, 250), (96, 140), (86, 140), (86, 262), (116, 262)], (196, 120, 70), 6)
        p([(50, 256), (50, 96), (54, 60), (86, 60), (90, 96), (90, 256)], (236, 238, 234), 7); R(50, 110, 90, 130, G, 5); p([(54, 62), (60, 26), (70, 0), (80, 26), (86, 62)], (236, 238, 234), 6); R(56, 262, 84, 274, (80, 84, 94), 5)
        d.text((70 * s, 168 * s), "Р", font=F(26 * s, "Black"), fill=(206, 52, 52), anchor="mm")
    return S(140, 280, f)


def cohete(it, t, w, h):
    im = _estepa(w, h).copy(); d = ImageDraw.Draw(im); sale = it.get("sale", 1.2); y = 78; x = 384
    if sale is not None and t > sale:
        u = t - sale; y -= 60 * u * u + 10 * u; j = 5 * math.sin(t * 40)
        for i in range(9): r = min(60, 22 + u * 30) * (.8 + .3 * math.sin(i * 2.1 + t * 3)); X = 454 + (i - 4) * (24 + u * 12); d.ellipse((X - r, 366 - r, X + r, 366 + r), fill=((238, 236, 232), (222, 218, 214))[i % 2])
        d.polygon([(x + 40, y + 266), (x + 100, y + 266), (x + 78 + j, y + 370), (x + 70, y + 410 + j), (x + 60 - j, y + 370)], fill=(248, 160, 52), outline=INK, width=5); d.polygon([(x + 54, y + 268), (x + 86, y + 268), (x + 70, y + 346 + j)], fill=(254, 232, 128))
    g = _soyuz(); im.paste(g, (x, int(y)), g)
    if it.get("text"): tag(im, w // 2, 440, it["text"], ease((t - .5) / .3))
    return im


@functools.lru_cache(None)
def _cuadro():
    def f(d, s):
        p, R, E = _tr(s, d); R(4, 4, 336, 266, (190, 142, 66), 8); R(24, 24, 316, 246, (150, 196, 226), 6); R(26, 186, 314, 244, (222, 192, 130), 0)
        p([(28, 186), (80, 150), (140, 186)], (176, 140, 110), 5); B = (240, 236, 226)
        for x in (128, 150, 196, 214): R(x, 172, x + 12, 226, B, 5)
        E(172, 156, 58, 30, B, 6); p([(212, 146), (238, 92), (262, 86), (278, 108), (270, 122), (246, 122), (228, 168)], B, 6); p([(238, 92), (242, 74), (252, 88)], B, 5); E(256, 102, 3, 3, INK, 0); p([(116, 146), (96, 176), (100, 206), (122, 166)], (214, 206, 192), 5); p([(234, 94), (212, 128), (206, 146), (226, 140)], (214, 206, 192), 5)
        p([(152, 140), (156, 88), (190, 88), (196, 140)], (206, 84, 110), 6); p([(158, 134), (150, 176), (166, 178), (184, 138)], (72, 82, 122), 5); d.line((186 * s, 102 * s, 218 * s, 122 * s), fill=INK, width=13 * s); d.line((186 * s, 102 * s, 218 * s, 122 * s), fill=(206, 84, 110), width=6 * s); p([(150, 70), (144, 104), (160, 98), (172, 40), (192, 52), (194, 72), (186, 46), (166, 42)], (88, 58, 40), 5); E(174, 64, 18, 20, (246, 206, 176), 5); p([(154, 62), (158, 42), (176, 36), (194, 48), (192, 58), (174, 50)], (88, 58, 40), 5)
    return S(340, 270, f)


def lienzo(it, t, w, h):
    im = grad(w, h, (238, 226, 204), (212, 192, 160)).copy(); d = ImageDraw.Draw(im); who = it.get("who"); cx = w // 2 + (130 if who else 0); d.rectangle((-5, 410, w + 5, h + 5), fill=(156, 108, 74), outline=INK, width=7)
    for a, b in ((-70, -120), (70, 120)): d.line((cx + a, 60, cx + b, 462), fill=INK, width=20); d.line((cx + a, 60, cx + b, 462), fill=(176, 122, 76), width=9)
    g = _cuadro(); im.paste(g, (cx - 170, 66), g); d.rectangle((cx - 190, 332, cx + 190, 352), fill=(176, 122, 76), outline=INK, width=6)
    if it.get("pinta"):
        k = ease((t - .3) / 2.6); y0 = 90 + 222 * k
        if k < 1: d.rectangle((cx - 146, y0, cx + 146, 312), fill=(250, 248, 240)); X = cx + 130 * math.sin(t * 5); d.line((X, y0, X - 50, y0 + 74), fill=INK, width=15); d.line((X, y0, X - 50, y0 + 74), fill=(190, 140, 80), width=7); d.ellipse((X - 10, y0 - 10, X + 10, y0 + 12), fill=(206, 84, 110), outline=INK, width=4)
    if who: mu.draw(im, who, 140, h + 10, 400, t, gest=it.get("gest", "explica"), talk=True, seed=9)
    if it.get("text"): tag(im, cx, 440, it["text"], ease((t - .5) / .3))
    return im


@functools.lru_cache(None)
def _malecon(w, h):
    im = grad(w, h, (156, 178, 204), (232, 218, 206)).copy()

    def f(d, s):
        p, R, E = _tr(s, d)
        for i, (x, y, c) in enumerate(((0, 190, (232, 190, 128)), (118, 150, (160, 196, 190)), (240, 206, (228, 160, 138)), (520, 176, (226, 206, 150)), (650, 142, (168, 186, 206)))):
            R(x, y, x + 116, 392, c, 7); [R(x + 16 + a * 34, y + 22 + b * 50, x + 34 + a * 34, y + 52 + b * 50, (92, 96, 112), 4) for a in range(3) for b in range(int((372 - y) / 54))]
        R(-10, 388, w + 10, h + 10, (178, 172, 164), 7); R(340, 372, 470, 402, (212, 208, 200), 7)
    l = S(w, h, f); im.paste(l, (0, 0), l); return im


def mediasta(it, t, w, h):
    im = _malecon(w, h).copy(); d = ImageDraw.Draw(im); d.rounded_rectangle((398, 24, 412, 376), 6, fill=(230, 230, 234), outline=INK, width=6); d.ellipse((393, 12, 417, 34), fill=(232, 190, 84), outline=INK, width=5)
    k = ease((t - .3) / 1.6); im.paste(_flag(it.get("flag", "cu"), 164, 102), (414, int(42 + 96 * k + 3 * math.sin(t * 2))))
    if it.get("who"): mu.draw(im, it["who"], 150, h + 10, 390, t, gest="explica", talk=True, seed=3)
    if it.get("text"): tag(im, w // 2, 440, it["text"], ease((t - .5) / .3))
    return im


es.SC.update(cohete=cohete, lienzo=lienzo, mediasta=mediasta)
