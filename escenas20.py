"""Vigésima tanda de escenas dibujadas para el motor v7; se registran solas en escenas.SC.

talgo      un tren bajo y ligero adelanta a uno viejo de vapor        {"solo": bool, "text"}
muralla    línea de búnkeres; con «rota» se abre un agujero           {"rota": segundo, "text"}
super      pasillo de supermercado con carrito                        {"who", "text"}
lago       croquis de un pueblo a la orilla de un lago, en otro país  {"nombre", "text"}
"""
import functools, math
from PIL import Image, ImageDraw

import escenas as es
import munecos as mu
from engine3 import F, ease, RED
from escenas import INK, S, grad, tag, waves
from escenas2 import bandera
from escenas6 import _tr


@functools.lru_cache(None)
def _campo(w, h):
    im = grad(w, h, (142, 198, 232), (244, 236, 208)).copy(); d = ImageDraw.Draw(im)
    d.polygon([(-5, 270), (150, 190), (300, 256), (470, 176), (640, 250), (w + 5, 200), (w + 5, 330), (-5, 330)], fill=(170, 176, 130), outline=INK); d.rectangle((-5, 292, w + 5, h + 5), fill=(214, 190, 122), outline=INK, width=5); return im


def _via(d, y, w, off):
    for i in range(-1, 15): x = i * 64 - off % 64; d.rectangle((x, y + 4, x + 34, y + 14), fill=(112, 78, 56), outline=INK, width=3)
    d.rectangle((-5, y - 4, w + 5, y + 4), fill=(170, 174, 182), outline=INK, width=3)


def _rueda(d, x, y, r, a):
    d.ellipse((x - r, y - r, x + r, y + r), fill=(58, 58, 68), outline=INK, width=5); d.line((x - r * .7 * math.cos(a), y - r * .7 * math.sin(a), x + r * .7 * math.cos(a), y + r * .7 * math.sin(a)), fill=(190, 194, 202), width=4)


def talgo(it, t, w, h):
    im = _campo(w, h).copy(); d = ImageDraw.Draw(im)
    for i in range(7): x = (i * 150 - t * 180) % (w + 150) - 60; d.line((x, 210, x, 300), fill=INK, width=6); d.line((x - 18, 222, x + 18, 222), fill=INK, width=5)
    if not it.get("solo"):                                     # el viejo, de vapor
        _via(d, 318, w, t * 120); X = 560 - t * 26
        for i in range(3): x = X - 260 - i * 236; d.rectangle((x, 200, x + 222, 296), fill=(110, 74, 58), outline=INK, width=6); d.polygon([(x - 6, 202), (x + 20, 180), (x + 202, 180), (x + 228, 202)], fill=(78, 58, 52), outline=INK); [d.rectangle((x + 20 + c * 48, 218, x + 52 + c * 48, 250), fill=(246, 226, 160), outline=INK, width=4) for c in range(4)]; [_rueda(d, x + c, 300, 16, t * 7) for c in (40, 80, 142, 182)]
        d.rectangle((X - 10, 178, X + 62, 296), fill=(46, 48, 58), outline=INK, width=6); d.rounded_rectangle((X + 56, 214, X + 206, 288), 22, fill=(46, 48, 58), outline=INK, width=6); d.rectangle((X + 160, 166, X + 188, 218), fill=(46, 48, 58), outline=INK, width=6); [_rueda(d, X + c, 296, 22, t * 5) for c in (24, 88, 142, 190)]
        for i in range(6): q = (t * .8 + i / 6) % 1; r = 12 + 34 * q; xx, yy = X + 172 - 220 * q, 156 - 60 * q; d.ellipse((xx - r, yy - r, xx + r, yy + r), fill=(236, 236, 238), outline=(150, 150, 160), width=3)
    y0 = 446; _via(d, y0, w, t * 420); X = -200 + min(1, t / 2.2) * 860 if not it.get("solo") else 640 + 10 * math.sin(t)
    for i in range(7):                                         # el Talgo: bajo, plateado y rojo
        x = X - 150 - i * 128
        if x > w or x < -140: continue
        d.rounded_rectangle((x, y0 - 88, x + 124, y0 - 14), 10, fill=(206, 212, 220), outline=INK, width=6); d.rectangle((x + 4, y0 - 44, x + 120, y0 - 28), fill=(204, 46, 52)); [d.rounded_rectangle((x + 12 + c * 36, y0 - 76, x + 40 + c * 36, y0 - 52), 5, fill=(84, 120, 150), outline=INK, width=3) for c in range(3)]; _rueda(d, x + 126, y0 - 14, 14, t * 14)
    d.polygon([(X - 26, y0 - 14), (X - 26, y0 - 92), (X + 70, y0 - 92), (X + 128, y0 - 62), (X + 150, y0 - 14)], fill=(214, 220, 228), outline=INK); d.line([(X - 26, y0 - 14), (X - 26, y0 - 92), (X + 70, y0 - 92), (X + 128, y0 - 62), (X + 150, y0 - 14), (X - 26, y0 - 14)], fill=INK, width=7, joint="curve"); d.polygon([(X - 22, y0 - 44), (X + 134, y0 - 44), (X + 140, y0 - 28), (X - 22, y0 - 28)], fill=(204, 46, 52)); d.polygon([(X + 60, y0 - 84), (X + 72, y0 - 84), (X + 112, y0 - 60), (X + 60, y0 - 60)], fill=(84, 120, 150), outline=INK); [_rueda(d, X + c, y0 - 14, 14, t * 14) for c in (10, 96)]
    for i in range(6): yy = y0 - 80 + i * 14; x = X - 900 - (t * 700 + i * 130) % 300; d.line((x, yy, x - 80, yy), fill="white", width=4)
    if it.get("text"): tag(im, w // 2, 40, it["text"], ease((t - .5) / .3))
    return im


def muralla(it, t, w, h):
    im = grad(w, h, (150, 166, 186), (222, 216, 200)).copy(); d = ImageDraw.Draw(im); r = it.get("rota"); u = 0 if r is None else ease((t - r) / .5)
    d.polygon([(-5, 250), (180, 150), (360, 226), (560, 130), (w + 5, 230), (w + 5, 400), (-5, 400)], fill=(112, 146, 104), outline=INK); d.rectangle((-5, 350, w + 5, h + 5), fill=(142, 156, 98), outline=INK, width=5)
    for i in range(7):
        x = -20 + i * 128; hu = u if i == 3 else 0
        if hu < 1: hh = 100 * (1 - hu); d.polygon([(x, 384), (x + 14, 384 - hh), (x + 108, 384 - hh), (x + 122, 384)], fill=(172, 172, 168), outline=INK); d.line([(x, 384), (x + 14, 384 - hh), (x + 108, 384 - hh), (x + 122, 384), (x, 384)], fill=INK, width=7)
        if hu < .2: d.rectangle((x + 32, 316, x + 90, 334), fill=(40, 40, 48), outline=INK, width=4)
        if i == 3 and hu > 0:
            for q in range(8): X = x + 6 + q * 15; Y = 378 + (q * 7) % 18; d.polygon([(X, Y), (X + 10, Y - 16), (X + 22, Y + 4)], fill=(150, 150, 146), outline=INK)
            if t - r < .8:
                for q in range(9): a = q * .7; R = 40 + 80 * min(1, (t - r) * 1.8); xx, yy = x + 60 + R * math.cos(a), 330 + R * .6 * math.sin(a); g = 34 * (1.1 - (t - r)); d.ellipse((xx - g, yy - g, xx + g, yy + g), fill=(236, 232, 224), outline=INK, width=4)
    for x in range(-10, w + 20, 40):
        if u > 0 and 350 < x < 500: continue
        d.line((x, 412, x, 456), fill=INK, width=7); d.line((x, 424, x + 40, 444), fill=(90, 90, 100), width=3); d.line((x, 444, x + 40, 424), fill=(90, 90, 100), width=3)
    if it.get("text"): tag(im, w // 2, 40, it["text"], ease((t - .5) / .3))
    return im


@functools.lru_cache(None)
def _super(w, h):
    im = grad(w, h, (240, 236, 220), (226, 218, 200)).copy()

    def f(d, s):
        p, R, E = _tr(s, d); C = ((206, 70, 62), (232, 186, 84), (74, 132, 172), (96, 156, 110), (240, 238, 228), (190, 110, 150))
        R(-10, 410, w + 10, h + 10, (206, 200, 190), 6)
        for x in range(0, w, 70): d.line((x * s, 410 * s, (x * 1.5 - 210) * s, (h + 10) * s), fill=(180, 174, 166), width=3 * s)
        R(20, 84, w - 20, 420, (188, 198, 204), 8)
        for r in range(3):
            y = 186 + r * 104; R(26, y, w - 26, y + 14, (120, 132, 142), 4)
            for i in range(20):
                x = 40 + i * 38.5; c = C[(i // 3 + r * 2) % 6]
                if (i // 3 + r) % 3 == 0: R(x, y - 62, x + 30, y, c, 4); R(x + 5, y - 42, x + 25, y - 20, (250, 248, 238), 2)
                elif (i // 3 + r) % 3 == 1: R(x + 9, y - 72, x + 19, y - 50, c, 3); R(x + 3, y - 54, x + 27, y, c, 4)
                else: E(x + 15, y - 40, 14, 6, c, 3); R(x + 1, y - 40, x + 29, y, c, 4); E(x + 15, y - 20, 8, 8, (250, 248, 238), 2)
        R(200, 16, w - 200, 70, (204, 56, 56), 7)
    l = S(w, h, f); im.paste(l, (0, 0), l); d = ImageDraw.Draw(im); d.text((w / 2, 43), "SUPERMERCADO", font=F(36, "Black"), fill="white", anchor="mm"); return im


def super_(it, t, w, h):
    im = _super(w, h).copy(); who = it.get("who"); X = 150 + 150 * ease(t / 2.4) + 6 * math.sin(t * 2)
    if who: mu.draw(im, who, int(X - 10), h, h * .78, t + .3, gest="explica", talk=True, seed=1)
    d = ImageDraw.Draw(im); x = X + 130; d.line((x - 44, 330, x, 340), fill=INK, width=9)
    for i, c in enumerate(((206, 70, 62), (232, 186, 84), (96, 156, 110), (74, 132, 172))):
        k = ease((t - .5 - i * .5) / .3); y = 352 - 170 * (1 - k)
        if k > 0: d.rectangle((x + 22 + i * 38, y - 34, x + 52 + i * 38, y + 30), fill=c, outline=INK, width=4)
    d.polygon([(x, 340), (x + 190, 340), (x + 166, 430), (x + 24, 430)], outline=INK); d.line([(x, 340), (x + 190, 340), (x + 166, 430), (x + 24, 430), (x, 340)], fill=(70, 76, 88), width=8)
    for i in range(1, 7): d.line((x + i * 27, 340, x + 24 + i * 20, 430), fill=(70, 76, 88), width=4)
    for i in (1, 2): d.line((x + 8 * i, 340 + 30 * i, x + 190 - 8 * i, 340 + 30 * i), fill=(70, 76, 88), width=4)
    d.line((x + 30, 430, x + 40, 468), fill=(70, 76, 88), width=6); d.line((x + 160, 430, x + 150, 468), fill=(70, 76, 88), width=6)
    for q in (40, 150): _rueda(d, x + q, 474, 13, t * 5)
    if it.get("text"): tag(im, w - 200, 110, it["text"], ease((t - .5) / .3))
    return im


@functools.lru_cache(None)
def _lago(w, h):
    im = grad(w, h, (228, 82, 78), (212, 62, 62)).copy()

    def f(d, s):
        p, R, E = _tr(s, d)
        p([(-10, -10), (90, -10), (180, 90), (250, 210), (330, 300), (360, 400), (330, h + 10), (-10, h + 10)], (86, 156, 206), 7)
        p([(170, 78), (250, 96), (350, 150), (430, 236), (430, 320), (352, 366), (330, 300), (250, 210)], (120, 186, 110), 7)
    l = S(w, h, f); im.paste(l, (0, 0), l); return im


def lago(it, t, w, h):
    im = _lago(w, h).copy(); d = ImageDraw.Draw(im)
    for i in range(5): y = 90 + i * 84; x = 20 + i * 34 + 8 * math.sin(t + i); d.arc((x, y, x + 60, y + 22), 200, 340, fill="white", width=4)
    for x, y in ((300, 190), (350, 236), (392, 290)): d.rectangle((x - 20, y - 22, x + 20, y), fill=(250, 246, 236), outline=INK, width=4); d.polygon([(x - 26, y - 22), (x, y - 44), (x + 26, y - 22)], fill=(176, 74, 58), outline=INK)
    bx = 120 + 40 * math.sin(t * .5); d.polygon([(bx - 30, 330), (bx + 30, 330), (bx + 18, 346), (bx - 18, 346)], fill=(250, 246, 236), outline=INK); d.polygon([(bx, 326), (bx, 276), (bx + 28, 322)], fill="white", outline=INK)
    bandera(im, "it", 252, 180, 66, t); bandera(im, "ch", 600, 210, 84, t); bandera(im, "ch", 700, 450, 84, t)
    tag(im, 556, 330, it.get("nombre", "Campione d'Italia"), ease((t - .3) / .3)); d = ImageDraw.Draw(im); tag(im, 100, 440, "Lago de Lugano", ease((t - .6) / .3)); tag(im, 650, 250, "Suiza", ease((t - .5) / .3))
    if it.get("text"): tag(im, w // 2, 40, it["text"], ease((t - .9) / .3))
    return im


es.SC.update(talgo=talgo, muralla=muralla, super=super_, lago=lago)
