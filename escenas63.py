"""Sexagésima tercera tanda de escenas dibujadas para el motor v7; se registran solas en escenas.SC.

docs63     ventanilla con documentos denegados o concedidos                      {"who", "docs": [texto, texto], "sello": "NO", "ok": bool, "text"}
trenvat    cúpula de San Pedro, muralla con puerta y un tren que sale            {"text"}
costura63  aula con máquina de coser, cazuela y libro                            {"who", "text"}
"""
import functools, math
from PIL import Image, ImageDraw

import escenas as es
import munecos as mu
from engine3 import F, ease, RED
from escenas import INK, S, grad, tag
from escenas6 import _tr


def docs63(it, t, w, h):
    im = grad(w, h, (96, 116, 122), (66, 82, 90)).copy(); d = ImageDraw.Draw(im); d.rectangle((-8, 396, w + 8, h + 8), fill=(132, 90, 60), outline=INK, width=8); W = bool(it.get("who")); D = it.get("docs") or ["PASAPORTE", "CARNÉ"]
    if W: c = Image.new("RGBA", (w, h), (0, 0, 0, 0)); mu.draw(c, it["who"], 170, h + 40, 440, t, gest=it.get("gest", "duda"), talk=True, seed=4); im.paste(c, (0, 0), c); d = ImageDraw.Draw(im)
    for i, n in enumerate(D):
        a = ease((t - .1 - i * .35) / .3)
        if a <= .02: continue
        x = (330 if W else 170) + i * (222 if W else 250); y = 78 + int((1 - a) * 90) + int(3 * math.sin(t * 1.7 + i))
        d.rounded_rectangle((x, y, x + 204, y + 276), 14, fill=((52, 88, 62), (206, 150, 164), (70, 96, 146))[i % 3], outline=INK, width=8); s = 30
        while d.textlength(n, font=F(s, "Black")) > 182: s -= 1
        d.text((x + 102, y + 48), n, font=F(s, "Black"), fill=(250, 244, 222), anchor="mm", stroke_width=4, stroke_fill=INK); d.ellipse((x + 60, y + 92, x + 144, y + 176), outline=(250, 226, 150), width=7); d.line((x + 40, y + 212, x + 164, y + 212), fill=(250, 244, 222), width=6); d.line((x + 40, y + 236, x + 130, y + 236), fill=(250, 244, 222), width=6)
        k = ease((t - it.get("sello_t", 1.0) - i * .5) / .2)
        if it.get("sello", "NO") and k > 0:
            col = (44, 140, 74) if it.get("ok") else RED; z = Image.new("RGBA", (190, 96)); q = ImageDraw.Draw(z); q.rounded_rectangle((5, 5, 185, 91), 12, fill=(252, 248, 236), outline=col, width=9); q.text((95, 47), it.get("sello", "NO"), font=F(54, "Black"), fill=col, anchor="mm"); m = 1.7 - .7 * k; z = z.resize((int(190 * m), int(96 * m))).rotate(-11, expand=True, resample=Image.BICUBIC); im.paste(z, (int(x + 102 - z.width / 2), int(y + 146 - z.height / 2)), z); d = ImageDraw.Draw(im)
    if it.get("text"): tag(im, w // 2 + (140 if W else 0), 440, it["text"], ease((t - .5) / .3))
    return im


@functools.lru_cache(None)
def _vat(w, h):
    im = grad(w, h, (128, 186, 226), (250, 226, 190)).copy()

    def f(d, s):
        p, R, E = _tr(s, d)
        for x in (40, 560): R(x, 214, x + 190, 330, (226, 200, 160), 6)
        R(250, 200, 550, 330, (240, 226, 196), 7); R(290, 150, 510, 206, (240, 226, 196), 7)
        for x in range(304, 500, 34): R(x, 158, x + 14, 200, (170, 150, 124), 0)
        d.pieslice([v * s for v in (292, 34, 508, 270)], 180, 360, fill=(124, 156, 172), outline=INK, width=int(8 * s))
        for x in (346, 400, 454): d.line([v * s for v in (400 + (x - 400) * .35, 44, x, 150)], fill=(86, 116, 134), width=int(5 * s))
        R(386, 12, 414, 42, (240, 226, 196), 6)
        for x in range(270, 540, 48): R(x, 226, x + 18, 320, (206, 186, 150), 4)
        R(-10, 296, w + 10, 408, (196, 142, 104), 8)
        for y in (326, 356, 386): d.line([v * s for v in (-10, y, w + 10, y)], fill=(166, 114, 82), width=int(4 * s))
        d.pieslice([v * s for v in (470, 262, 650, 442)], 180, 360, fill=(58, 44, 44), outline=INK, width=int(9 * s)); R(470, 350, 650, 412, (58, 44, 44), 0)
        R(-10, 406, w + 10, h + 10, (156, 146, 132), 8)
        for x in range(0, w, 44): R(x, 432, x + 20, 452, (112, 78, 56), 3)
        R(-10, 428, w + 10, 436, (90, 94, 106), 2)
    l = S(w, h, f); im.paste(l, (0, 0), l); return im


@functools.lru_cache(None)
def _loco():
    def f(d, s):
        p, R, E = _tr(s, d); R(10, 20, 150, 96, (250, 246, 232), 7); R(158, 20, 298, 96, (250, 246, 232), 7)
        for a in (10, 158): R(a, 66, a + 140, 96, (232, 190, 74), 6); [R(a + q, 32, a + q + 26, 56, (90, 126, 146), 4) for q in (14, 56, 98)]
        for x in (38, 118, 186, 266): E(x, 102, 13, 13, (54, 56, 64), 5)
    return S(308, 120, f)


def trenvat(it, t, w, h):
    im = _vat(w, h).copy(); g = _loco(); X = int(560 - (t * 95) % 900); c = Image.new("RGBA", (w, h), (0, 0, 0, 0)); c.paste(g, (X, 316), g)
    if X + 308 > 560: ImageDraw.Draw(c).rectangle((560, 300, w, h), fill=(0, 0, 0, 0))
    im.paste(c, (0, 0), c)
    if it.get("text"): tag(im, w // 2, 466, it["text"], ease((t - .5) / .3))
    return im


@functools.lru_cache(None)
def _aula(w, h):
    im = grad(w, h, (226, 214, 186), (200, 184, 150)).copy()

    def f(d, s):
        p, R, E = _tr(s, d); R(330, 40, 760, 200, (54, 96, 78), 9); R(-10, 380, w + 10, h + 10, (166, 116, 76), 8)
        R(300, 356, 780, 384, (196, 142, 94), 7)
        R(330, 326, 500, 356, (48, 50, 60), 6); R(462, 236, 492, 330, (48, 50, 60), 6); R(352, 236, 480, 268, (48, 50, 60), 6); R(356, 266, 374, 312, (48, 50, 60), 5); E(500, 256, 21, 21, (236, 190, 74), 6)
        R(540, 296, 640, 356, (196, 72, 62), 7); R(530, 284, 650, 300, (170, 56, 50), 6); E(590, 276, 11, 9, INK, 0); R(520, 312, 542, 324, (170, 56, 50), 5); R(638, 312, 660, 324, (170, 56, 50), 5)
        R(684, 330, 770, 356, (76, 106, 156), 6); R(692, 308, 762, 332, (232, 196, 92), 6)
    l = S(w, h, f); im.paste(l, (0, 0), l); return im


def costura63(it, t, w, h):
    im = _aula(w, h).copy(); d = ImageDraw.Draw(im); L = it.get("pizarra") or ["COSER", "COCINAR", "CUIDAR NIÑOS"]
    for i, n in enumerate(L):
        k = ease((t - .4 - i * .5) / .3)
        if k > .1: d.text((362, 74 + i * 46), n[:max(1, int(len(n) * k))], font=F(34, "Black"), fill=(248, 246, 232), anchor="lm")
    y = 312 + 8 * math.sin(t * 14); d.line((365, 300, 365, y + 36), fill=(210, 214, 220), width=5)
    for i in range(3): q = (t * .7 + i / 3) % 1; r = 8 + 14 * q; X = 590 + 12 * math.sin(q * 7 + i); d.ellipse((X - r, 262 - 80 * q - r, X + r, 262 - 80 * q + r), outline=(250, 248, 240), width=4)
    if it.get("who"): c = Image.new("RGBA", (w, h), (0, 0, 0, 0)); mu.draw(c, it["who"], 160, h + 40, 440, t, gest=it.get("gest", "explica"), talk=True, seed=4); im.paste(c, (0, 0), c)
    if it.get("text"): tag(im, w // 2 + 120, 440, it["text"], ease((t - .5) / .3))
    return im


es.SC.update(docs63=docs63, trenvat=trenvat, costura63=costura63)
