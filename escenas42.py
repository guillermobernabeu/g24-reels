"""Cuadragésima segunda tanda de escenas dibujadas para el motor v7; se registran solas en escenas.SC.

lanceros  escolta a caballo con capa y turbante delante de un palacio     {"n", "text"}
titano    monte con tres torres y la bandera de San Marino                {"who", "text"}
titulos   diplomas nobiliarios con corona que se van tachando             {"lista": [..], "tacha": segundo, "text"}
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
def _palacio(w, h):
    im = grad(w, h, (138, 192, 228), (238, 236, 216)).copy()

    def f(d, s):
        p, R, E = _tr(s, d); R(60, 120, 740, 340, (232, 204, 168), 8); R(48, 100, 752, 126, (176, 92, 72), 7)
        for x in (60, 660): R(x, 70, x + 80, 340, (238, 214, 180), 8); p([(x - 8, 72), (x + 40, 14), (x + 88, 72)], (92, 98, 116), 8)
        for r in range(2):
            for i in range(9): x = 164 + i * 54; R(x, 148 + r * 88, x + 28, 196 + r * 88, (112, 142, 164), 5)
        R(-10, 336, w + 10, h + 10, (218, 188, 142), 7)
    l = S(w, h, f); im.paste(l, (0, 0), l); return im


@functools.lru_cache(None)
def _lancero():
    def f(d, s):
        p, R, E = _tr(s, d); H = (238, 236, 230)
        E(120, 170, 66, 38, H, 7); p([(166, 150), (206, 84), (236, 78), (256, 104), (244, 122), (214, 124), (184, 184)], H, 7); p([(206, 84), (212, 62), (224, 80)], H, 6); E(232, 98, 4, 4, INK, 0)
        p([(200, 82), (176, 122), (168, 152), (186, 150)], (206, 200, 192), 5); p([(56, 160), (30, 190), (34, 232), (50, 200)], (206, 200, 192), 6)
        p([(86, 180), (92, 88), (126, 72), (152, 96), (150, 176)], (250, 246, 236), 7); p([(92, 88), (60, 176), (66, 206), (110, 180), (118, 84)], (44, 82, 158), 7)
        R(126, 158, 148, 214, (190, 50, 52), 5); E(122, 52, 24, 26, (176, 124, 88), 6); p([(94, 48), (100, 22), (122, 12), (146, 22), (150, 46), (122, 38)], (250, 246, 236), 6); E(132, 54, 3, 4, INK, 0); d.line((116 * s, 66 * s, 138 * s, 68 * s), fill=INK, width=4 * s)
        d.line((164 * s, -10 * s, 164 * s, 200 * s), fill=INK, width=11 * s); d.line((164 * s, -10 * s, 164 * s, 200 * s), fill=(150, 104, 66), width=5 * s); p([(168, 6), (214, 18), (168, 32)], (196, 44, 48), 5); d.line((140 * s, 112 * s, 164 * s, 122 * s), fill=INK, width=17 * s); d.line((140 * s, 112 * s, 164 * s, 122 * s), fill=(250, 246, 236), width=9 * s)
    return S(270, 260, f)


def lanceros(it, t, w, h):
    im = _palacio(w, h).copy(); l = _lancero(); n = it.get("n", 3)
    for i in range(n):
        x = -270 + ((t * 52 + i * 262) % (w + 300)); y = 206 + 5 * math.sin(t * 7 + i * 2); d = ImageDraw.Draw(im); ph = t * 7 + i * 2
        for j, X in enumerate((76, 98, 146, 166)):
            a = 15 * math.sin(ph + j * 1.7); d.line((x + X, y + 192, x + X + a, y + 252), fill=INK, width=20); d.line((x + X, y + 192, x + X + a, y + 252), fill=(238, 236, 230), width=9)
        im.paste(l, (int(x), int(y)), l)
    if it.get("text"): tag(im, w // 2, 36, it["text"], ease((t - .5) / .3))
    return im


@functools.lru_cache(None)
def _titano(w, h):
    im = grad(w, h, (128, 188, 230), (240, 238, 214)).copy()

    def f(d, s):
        p, R, E = _tr(s, d)
        p([(-10, 380), (150, 300), (300, 340), (480, 320), (w + 10, 372), (w + 10, h + 10), (-10, h + 10)], (150, 186, 116), 7)
        p([(170, 400), (260, 270), (330, 200), (390, 170), (470, 176), (560, 210), (640, 250), (700, 330), (730, 400)], (150, 148, 142), 9); p([(170, 400), (260, 330), (420, 300), (600, 330), (730, 400)], (104, 150, 92), 6)
        for x, y, k in ((372, 176, 1.1), (520, 200, .95), (630, 248, .8)):
            W = 44 * k; H = 84 * k; R(x, y - H, x + W, y + 20, (226, 210, 180), 7); R(x - 7, y - H - 14, x + W + 7, y - H + 2, (238, 224, 196), 6)
            for q in range(3): R(x - 7 + q * (W + 2) / 2.3, y - H - 26, x + 5 + q * (W + 2) / 2.3, y - H - 12, (238, 224, 196), 4)
            R(x + W * .34, y - H * .6, x + W * .66, y - H * .3, (86, 96, 116), 4)
        for i in range(9): x = 250 + i * 46; y = 330 + (i * 37) % 26; R(x, y, x + 34, y + 30, ((244, 228, 200), (232, 188, 146), (250, 244, 230))[i % 3], 5); p([(x - 5, y), (x + 17, y - 20), (x + 39, y)], (186, 84, 66), 5)
    l = S(w, h, f); im.paste(l, (0, 0), l); return im


def titano(it, t, w, h):
    im = _titano(w, h).copy(); d = ImageDraw.Draw(im); d.line((396, 4, 396, 72), fill=INK, width=7); im.paste(_flag("sm", 78, 46), (400, 6 + int(3 * math.sin(t * 2))))
    if it.get("who"): mu.draw(im, it["who"], 140, h + 10, 390, t, gest="explica", talk=True, seed=4)
    if it.get("text"): tag(im, w // 2 + (90 if it.get("who") else 0), 440, it["text"], ease((t - .5) / .3))
    return im


def titulos(it, t, w, h):
    im = grad(w, h, (96, 60, 56), (54, 34, 40)).copy(); d = ImageDraw.Draw(im); L = it["lista"]; n = len(L); W = 236 if n > 2 else 320
    for i, x_ in enumerate(L):
        k = ease((t - .2 - i * .3) / .35)
        if k <= 0: continue
        x = w / 2 + (i - (n - 1) / 2) * (W + 18); y = 226 + 60 * (1 - k); d.rounded_rectangle((x - W / 2, y - 168, x + W / 2, y + 168), 10, fill=(250, 240, 214), outline=INK, width=8); d.rectangle((x - W / 2 + 14, y - 154, x + W / 2 - 14, y + 154), outline=(206, 164, 84), width=5)
        d.polygon([(x - 54, y - 62), (x - 66, y - 126), (x - 34, y - 98), (x, y - 138), (x + 34, y - 98), (x + 66, y - 126), (x + 54, y - 62)], fill=(240, 194, 68)); d.line([(x - 54, y - 62), (x - 66, y - 126), (x - 34, y - 98), (x, y - 138), (x + 34, y - 98), (x + 66, y - 126), (x + 54, y - 62), (x - 54, y - 62)], fill=INK, width=6, joint="curve")
        for g, c in ((-32, (196, 44, 48)), (0, (52, 108, 180)), (32, (196, 44, 48))): d.ellipse((x + g - 8, y - 86, x + g + 8, y - 70), fill=c, outline=INK, width=4)
        for j, tx in enumerate(x_.split("\n")): d.text((x, y - 14 + j * 40), tx, font=F(29 if n > 2 else 34, "Black"), fill=INK, anchor="mm")
        d.line((x - W / 2 + 40, y + 96, x + W / 2 - 40, y + 96), fill=(190, 170, 136), width=5); d.line((x - W / 2 + 60, y + 118, x + W / 2 - 60, y + 118), fill=(190, 170, 136), width=5)
        if it.get("tacha") is not None:
            q = ease((t - it["tacha"] - i * .3) / .3)
            if q > 0: a, b = (x - W / 2 + 20, y + 130), (x + W / 2 - 20, y - 130); e = (a[0] + (b[0] - a[0]) * q, a[1] + (b[1] - a[1]) * q); d.line((*a, *e), fill=INK, width=24); d.line((*a, *e), fill=RED, width=14)
    if it.get("text"): tag(im, w // 2, 440, it["text"], ease((t - .5) / .3))
    return im


es.SC.update(lanceros=lanceros, titano=titano, titulos=titulos)
