"""Sexagésima primera tanda de escenas dibujadas para el motor v7; se registran solas en escenas.SC.

golf61     campo de golf partido por un río fronterizo; la bola cruza de un país (y una hora) a otro   {"text"}
pasaporte  pasaporte abierto con la foto y la lista de países adonde no se puede ir                    {"who", "vetos": [texto...], "text"}
pueblo61   cartel de entrada a un pueblo; el apellido se puede tachar                                  {"nombre", "apellido", "tacha": seg, "text"}
tres61     lago entre tres países con un barquito y un interrogante en medio                           {"text"}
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
def _campo(w, h):
    im = grad(w, h, (142, 200, 232), (232, 238, 220)).copy()

    def f(d, s):
        p, R, E = _tr(s, d)
        for x in range(10, w, 52): p([(x - 24, 214), (x, 128 + x * 37 % 30), (x + 24, 214)], (62, 112, 78), 5)
        R(-10, 206, w + 10, h + 10, (118, 184, 92), 8)
        p([(350, 206), (440, 206), (400, 300), (470, 380), (430, h + 10), (290, h + 10), (330, 380), (280, 300)], (92, 160, 206), 8)
        E(640, 392, 110, 34, (150, 212, 114), 6); E(130, 416, 84, 26, (150, 212, 114), 6)
        E(660, 392, 16, 6, (40, 60, 40), 0); d.line([v * s for v in (660, 392, 660, 270)], fill=INK, width=int(8 * s)); p([(660, 270), (720, 290), (660, 312)], (226, 52, 44), 6)
    l = S(w, h, f); im.paste(l, (0, 0), l); return im


def golf61(it, t, w, h):
    im = _campo(w, h).copy(); d = ImageDraw.Draw(im)
    for i, (f, n, x) in enumerate((("se", "SUECIA", 54), ("fi", "FINLANDIA", 636))):
        d.rectangle((x - 5, 19, x + 115, 95), fill=INK); im.paste(_flag(f, 110, 66), (x, 24)); d.text((x + 55, 116), n, font=F(28, "Black"), fill="white", stroke_width=5, stroke_fill=INK, anchor="mm")
        X = 236 if i == 0 else 562; d.ellipse((X - 46, 12, X + 46, 104), fill=(250, 246, 234), outline=INK, width=7)
        a = math.radians(30 * i - 90); d.line((X, 58, X + 20 * math.cos(a), 58 + 20 * math.sin(a)), fill=INK, width=8); d.line((X, 58, X, 26), fill=INK, width=5)
        d.text((X, 126), ("12:00", "13:00")[i], font=F(30, "Black"), fill="white", stroke_width=5, stroke_fill=INK, anchor="mm")
    k = min(1, (t * .42 % 1.35)); P = lambda q: (130 + 530 * q, 408 - 14 * q - 250 * 4 * q * (1 - q) * .9)
    for j in range(8):
        q = k - j * .03
        if 0 < q < 1: x, y = P(q); r = 5 - j * .5; d.ellipse((x - r, y - r, x + r, y + r), fill=(255, 255, 255))
    if k < 1: x, y = P(k); d.ellipse((x - 13, y - 13, x + 13, y + 13), fill="white", outline=INK, width=5)
    if it.get("text"): tag(im, w // 2, 462, it["text"], ease((t - .5) / .3))
    return im


@functools.lru_cache(None)
def _pasap(w, h):
    im = grad(w, h, (96, 74, 58), (62, 46, 38)).copy()

    def f(d, s):
        p, R, E = _tr(s, d); R(66, 26, 734, 432, (54, 82, 60), 9); R(82, 40, 400, 418, (244, 236, 212), 6); R(400, 40, 718, 418, (248, 241, 220), 6)
        R(116, 72, 300, 300, (206, 216, 222), 6)
        for y in (330, 356, 382): d.line([v * s for v in (116, y, 116 + (240, 190, 220)[(y // 26) % 3], y)], fill=(170, 156, 128), width=int(6 * s))
    l = S(w, h, f); im.paste(l, (0, 0), l); return im


def pasaporte(it, t, w, h):
    im = _pasap(w, h).copy(); d = ImageDraw.Draw(im)
    if it.get("who"): c = Image.new("RGBA", (184, 228), (0, 0, 0, 0)); mu.draw(c, it["who"], 92, 330, 330, t, gest="quieto", talk=False, seed=2); im.paste(c, (116, 72), c); d.rectangle((116, 72, 300, 300), outline=INK, width=6)
    d.text((559, 72), "PASAPORTE", font=F(34, "Black"), fill=(54, 82, 60), anchor="mm"); d.text((559, 114), "Vale para todo el mundo", font=F(22, "Bold"), fill=INK, anchor="mm")
    V = it.get("vetos") or []; k = ease((t - .5) / .3)
    if V and k > .1: d.rounded_rectangle((559 - 118 * k, 140, 559 + 118 * k, 184), 9, fill=RED, outline=INK, width=5); (k > .8) and d.text((559, 162), "EXCEPTO", font=F(28, "Black"), fill="white", anchor="mm")
    for i, v in enumerate(V):
        q = ease((t - .9 - i * .5) / .25)
        if q > .05: y = 218 + i * 46; d.text((444 + 14 * (1 - q), y), v, font=F(27, "Black"), fill=INK, anchor="lm"); d.line((420, y - 10, 434, y + 10), fill=RED, width=7); d.line((434, y - 10, 420, y + 10), fill=RED, width=7)
    if it.get("text"): tag(im, w // 2, 462, it["text"], ease((t - .5) / .3))
    return im


@functools.lru_cache(None)
def _pueblo61(w, h):
    im = grad(w, h, (128, 186, 222), (240, 224, 186)).copy()

    def f(d, s):
        p, R, E = _tr(s, d); R(-10, 330, w + 10, h + 10, (206, 178, 112), 8)
        for i, x in enumerate(range(30, w, 120)): R(x, 262, x + 92, 340, (248, 244, 232), 6); p([(x - 10, 264), (x + 46, 226), (x + 102, 264)], (190, 92, 66), 6); R(x + 36, 296, x + 58, 340, (112, 80, 58), 4)
        R(372, 118, 430, 340, (248, 244, 232), 6); p([(362, 120), (401, 70), (440, 120)], (190, 92, 66), 6); E(401, 158, 13, 17, (82, 70, 66), 4)
        for x in (190, 590): R(x, 300, x + 20, h + 10, (150, 154, 164), 6)
    l = S(w, h, f); im.paste(l, (0, 0), l); return im


def pueblo61(it, t, w, h):
    im = _pueblo61(w, h).copy(); d = ImageDraw.Draw(im); d.rounded_rectangle((120, 236, 680, 412), 16, fill=(250, 250, 250), outline=INK, width=8); d.rounded_rectangle((133, 249, 667, 399), 11, outline=INK, width=5)
    a, b = it.get("nombre", "FERROL"), it.get("apellido"); k = ease((t - it.get("sale", .4)) / .3) if b else 0
    d.text((400, 290 if b else 324), a, font=F(62, "Black"), fill=INK, anchor="mm")
    if k > .1: d.text((400, 360), b, font=F(int(46 * k) + 2, "Black"), fill=INK, anchor="mm")
    if it.get("tacha") is not None:
        q = ease((t - it["tacha"]) / .35)
        if q > 0: d.line((190, 372, 190 + 420 * q, 372 - 26 * q), fill=RED, width=13)
    if it.get("text"): tag(im, w // 2, 452, it["text"], ease((t - .5) / .3))
    return im


@functools.lru_cache(None)
def _tres(w, h):
    im = Image.new("RGB", (w, h), (166, 204, 132))

    def f(d, s):
        p, R, E = _tr(s, d); p([(-10, 260), (250, 330), (430, 360), (590, 400), (620, h + 10), (-10, h + 10)], (238, 214, 150), 7); p([(590, 380), (700, 300), (w + 10, 250), (w + 10, h + 10), (610, h + 10)], (222, 170, 150), 7)
        p([(60, 120), (170, 90), (330, 150), (520, 190), (690, 240), (716, 330), (640, 400), (500, 370), (360, 330), (210, 270), (90, 200)], (86, 156, 208), 9)
    l = S(w, h, f); im.paste(l, (0, 0), l); return im


def tres61(it, t, w, h):
    im = _tres(w, h).copy(); d = ImageDraw.Draw(im)
    for i, (f, n, x, y) in enumerate((("de", "ALEMANIA", 420, 30), ("ch", "SUIZA", 110, 316), ("at", "AUSTRIA", 690, 356))): d.rectangle((x - 5, y - 5, x + 91, y + 59), fill=INK); im.paste(_flag(f, 86, 54), (x, y)); d.text((x + 43, y + 78), n, font=F(25, "Black"), fill="white", stroke_width=5, stroke_fill=INK, anchor="mm")
    x = 250 + 330 * (.5 - .5 * math.cos(t * .5)); y = 190 + (x - 250) * .3 + 4 * math.sin(t * 2.4)
    d.polygon([(x - 34, y + 20), (x + 38, y + 20), (x + 24, y + 42), (x - 22, y + 42)], fill=(250, 246, 236), outline=INK, width=5); d.line((x, y + 20, x, y - 46), fill=INK, width=6); d.polygon([(x + 5, y - 44), (x + 40, y + 10), (x + 5, y + 10)], fill=(226, 70, 60), outline=INK, width=5)
    if it.get("duda", 1): s = int(74 + 8 * math.sin(t * 3)); d.text((x - 44, y - 40), "¿?", font=F(s, "Black"), fill="white", stroke_width=7, stroke_fill=INK, anchor="mm")
    if it.get("text"): tag(im, w // 2, 462, it["text"], ease((t - .5) / .3))
    return im


es.SC.update(golf61=golf61, pasaporte=pasaporte, pueblo61=pueblo61, tres61=tres61)
