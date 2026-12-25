"""Cuadragésima tercera tanda de escenas dibujadas para el motor v7; se registran solas en escenas.SC.

basegtmo  bahía con valla: Cuba a un lado y la base de EE. UU. al otro    {"text"}
cheques   cajón de escritorio que se llena de cheques sin cobrar          {"n", "who", "text"}
desembarco  isla con volcán y barcos que se acercan                       {"parados", "who", "text"}
gilda     pantalla de cine con la actriz y el guante; tinta opcional      {"tinta": segundo, "text"}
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
def _bahia(w, h):
    im = grad(w, h, (126, 194, 230), (238, 240, 214)).copy()

    def f(d, s):
        p, R, E = _tr(s, d)
        p([(-10, 250), (120, 170), (250, 214), (400, 160), (560, 216), (700, 176), (w + 10, 230), (w + 10, 330), (-10, 330)], (112, 164, 104), 7)
        R(-10, 296, w + 10, 390, (74, 158, 200), 7); R(-10, 384, w + 10, h + 10, (214, 192, 136), 7)
        # barco gris atracado en la base
        p([(470, 318), (760, 318), (730, 366), (500, 366)], (150, 160, 172), 7); R(560, 270, 660, 320, (176, 186, 196), 6); R(596, 232, 626, 272, (176, 186, 196), 6); d.line((611 * s, 196 * s, 611 * s, 234 * s), fill=INK, width=6 * s)
        # casas del lado cubano
        for x, c in ((40, (240, 196, 112)), (124, (236, 146, 120)), (208, (150, 200, 190))): R(x, 316, x + 66, 392, c, 6); p([(x - 7, 318), (x + 33, 288), (x + 73, 318)], (186, 92, 70), 6); R(x + 24, 350, x + 44, 392, (110, 76, 60), 4)
        # valla
        for x in range(330, 420, 28): R(x, 262, x + 9, 470, (120, 126, 136), 5)
        for y in range(280, 460, 26): d.line((326 * s, y * s, 402 * s, (y + 18) * s), fill=INK, width=4 * s); d.line((326 * s, (y + 18) * s, 402 * s, y * s), fill=INK, width=4 * s)
    l = S(w, h, f); im.paste(l, (0, 0), l); return im


def basegtmo(it, t, w, h):
    im = _bahia(w, h).copy(); d = ImageDraw.Draw(im); k = int(3 * math.sin(t * 2))
    for x, fl in ((286, "cu"), (440, "us")): d.line((x, 120, x, 440), fill=INK, width=10); im.paste(_flag(fl, 116, 72), (x - 118 if fl == "cu" else x + 4, 124 + k))
    if it.get("text"): tag(im, w // 2, 436, it["text"], ease((t - .5) / .3))
    return im


@functools.lru_cache(None)
def _cheque():
    im = Image.new("RGBA", (250, 118), (0, 0, 0, 0)); d = ImageDraw.Draw(im); d.rounded_rectangle((4, 4, 246, 114), 6, fill=(214, 234, 214), outline=INK, width=6)
    im.paste(_flag("us", 46, 28), (18, 18)); d.text((226, 32), "4.085 $", font=F(30, "Black"), fill=INK, anchor="rm"); d.line((22, 66, 226, 66), fill=(110, 140, 116), width=4); d.line((22, 84, 130, 84), fill=(110, 140, 116), width=4); d.line([(150, 92), (168, 80), (180, 96), (200, 80), (222, 92)], fill=(52, 82, 160), width=4)
    return im


def cheques(it, t, w, h):
    im = grad(w, h, (236, 214, 176), (206, 170, 124)).copy(); d = ImageDraw.Draw(im); who = it.get("who"); cx = w // 2 + (120 if who else 0)
    d.rectangle((-5, 372, w + 5, h + 5), fill=(120, 78, 54), outline=INK, width=8); d.rounded_rectangle((cx - 230, 232, cx + 230, 440), 10, fill=(92, 58, 42), outline=INK, width=8); d.rectangle((cx - 212, 248, cx + 212, 330), fill=(54, 34, 28))
    n = it.get("n", 7); c = _cheque()
    for i in range(n):
        k = ease((t - .2 - i * .35) / .35)
        if k <= 0: continue
        g = c.rotate(((i * 47) % 25) - 12, expand=True, resample=Image.BICUBIC); im.paste(g, (int(cx - g.width / 2 + ((i * 83) % 130) - 65), int(-140 + (300 - (i % 4) * 14) * k)), g)
    d.rounded_rectangle((cx - 246, 318, cx + 246, 436), 10, fill=(158, 104, 68), outline=INK, width=8); d.rounded_rectangle((cx - 44, 364, cx + 44, 388), 10, fill=(232, 190, 84), outline=INK, width=6)
    if who: mu.draw(im, who, 140, h + 10, 400, t, gest="explica", talk=True, seed=5)
    if it.get("text"): tag(im, cx, 36, it["text"], ease((t - .5) / .3))
    return im


@functools.lru_cache(None)
def _isla(w, h):
    im = grad(w, h, (134, 196, 232), (244, 236, 210)).copy()

    def f(d, s):
        p, R, E = _tr(s, d); R(-10, 296, w + 10, h + 10, (58, 136, 184), 7)
        p([(330, 330), (400, 262), (500, 200), (580, 112), (610, 122), (640, 108), (720, 210), (w + 10, 262), (w + 10, 340)], (166, 124, 92), 8); p([(330, 332), (420, 280), (540, 262), (680, 270), (w + 10, 290), (w + 10, 346), (360, 346)], (120, 164, 96), 7)
        for i, x in enumerate((452, 500, 548, 612, 668, 716)): R(x, 290, x + 36, 326, ((250, 246, 234), (244, 206, 130), (236, 160, 130))[i % 3], 5)
        for x in (420, 588, 760): d.line((x * s, 326 * s, (x + 6) * s, 256 * s), fill=INK, width=9 * s); [p([(x + 6, 256), (x + 6 + a, 244 + b), (x + 6 + a * .7, 262 + b)], (82, 150, 82), 4) for a, b in ((36, 6), (-36, 6), (24, -16), (-24, -16))]
    l = S(w, h, f); im.paste(l, (0, 0), l); return im


@functools.lru_cache(None)
def _buque():
    def f(d, s):
        p, R, E = _tr(s, d); p([(6, 84), (214, 84), (190, 124), (24, 124)], (138, 150, 164), 7); R(76, 48, 146, 86, (168, 178, 190), 6); R(98, 20, 122, 50, (168, 178, 190), 6); R(160, 66, 184, 86, (168, 178, 190), 5); d.line((184 * s, 72 * s, 214 * s, 66 * s), fill=INK, width=8 * s)
    return S(224, 132, f)


def desembarco(it, t, w, h):
    im = _isla(w, h).copy(); d = ImageDraw.Draw(im); b = _buque(); stop = it.get("parados")
    for i in range(3):
        x = (150 if it.get("who") else -60) + i * 44 + (min(t * 26, 120) if not stop else 0); y = 268 + i * 58 + 4 * math.sin(t * 2 + i); g = b.resize((int(224 * (.7 + i * .16)), int(132 * (.7 + i * .16)))); im.paste(g, (int(x + (1 - i) * 70), int(y - 30)), g)
        im.paste(_flag("gb", 40, 26), (int(x + (1 - i) * 70 + 66 + i * 16), int(y - 48)))
    for i in range(8): x = (i * 113 + t * 18) % (w + 60) - 30; y = 366 + (i * 41) % 100; d.arc((x, y, x + 44, y + 16), 200, 340, fill=(214, 236, 244), width=5)
    if stop:
        k = ease((t - .8) / .3)
        if k > 0: r = 62 * k; d.ellipse((330 - r, 190 - r, 330 + r, 190 + r), fill=(250, 246, 238), outline=RED, width=16); d.line((330 - r * .62, 190 - r * .62, 330 + r * .62, 190 + r * .62), fill=RED, width=16)
    if it.get("who"): mu.draw(im, it["who"], 150, h + 10, 390, t, gest="explica", talk=True, seed=6)
    if it.get("text"): tag(im, w // 2, 36, it["text"], ease((t - .5) / .3))
    return im


@functools.lru_cache(None)
def _salag(w, h):
    im = grad(w, h, (46, 26, 36), (24, 14, 24)).copy(); d = ImageDraw.Draw(im); d.rectangle((110, 20, w - 110, 372), fill=(226, 222, 210), outline=INK, width=9)
    for x0 in (-6, w - 100):
        for i in range(4): d.rectangle((x0 + i * 27, -5, x0 + i * 27 + 27, h), fill=((166, 36, 48), (134, 26, 40))[i % 2], outline=INK, width=5)
    return im


def gilda(it, t, w, h):
    im = _salag(w, h).copy(); sc = Image.new("RGB", (w - 238, 334), (206, 200, 190)); s = ImageDraw.Draw(sc); W = sc.width
    s.ellipse((W / 2 - 190, -40, W / 2 + 190, 340), fill=(236, 232, 222)); s.text((20, 24), "GILDA", font=F(48, "Black"), fill=(40, 34, 40)); mu.draw(sc, "rita_hayworth", W // 2 + 20, 400, 380, t, gest="saluda", talk=False, seed=7)
    im.paste(sc.convert("L").convert("RGB") if it.get("gris") else sc, (119, 29)); d = ImageDraw.Draw(im)
    if it.get("tinta") is not None:
        k = ease((t - it["tinta"]) / .22)
        if k > 0:
            for i, (x, y, r) in enumerate(((430, 170, 74), (372, 128, 38), (500, 210, 44), (470, 104, 30), (356, 216, 34), (540, 140, 20), (320, 160, 16), (440, 262, 26))): R = r * k; d.ellipse((x - R, y - R, x + R, y + R), fill=(22, 20, 34))
            for i, x in enumerate((392, 430, 466, 508)): L = min(130, max(0, (t - it["tinta"] - .2) * (34 + i * 9))); d.rounded_rectangle((x - 8, 190, x + 8, 214 + L), 8, fill=(22, 20, 34))
    for fila, (y, r, n) in enumerate(((424, 27, 9), (476, 36, 7))):
        for i in range(n):
            x = (i + .5 + .25 * (fila % 2)) * w / n; m = 2 * math.sin(t * 1.7 + i * 1.9 + fila); d.ellipse((x - r, y - r - 14 + m, x + r, y + r - 14 + m), fill=((64, 44, 36), (110, 74, 48), (40, 34, 40), (150, 140, 130))[(i * 3 + fila) % 4], outline=INK, width=5); d.rounded_rectangle((x - w / n * .43, y + 12, x + w / n * .43, h + 30), 16, fill=((146, 34, 44), (178, 44, 54))[fila], outline=INK, width=5)
    if it.get("text"): tag(im, w // 2, 372, it["text"], ease((t - .6) / .3))
    return im


es.SC.update(basegtmo=basegtmo, cheques=cheques, desembarco=desembarco, gilda=gilda)
