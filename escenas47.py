"""Cuadragésima séptima tanda de escenas dibujadas para el motor v7; se registran solas en escenas.SC.

balcones  dos pisos: arriba música, abajo un vecino harto                 {"arriba", "abajo", "fiesta", "text"}
tiara     corona con piedras de colores sobre un cojín; duda opcional     {"duda", "text"}
tristan   isla volcán con aldea; erupción y barco opcionales              {"humo", "barco", "text"}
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
def _edificio(w, h):
    im = grad(w, h, (28, 32, 70), (78, 66, 108)).copy()

    def f(d, s):
        p, R, E = _tr(s, d); R(110, -10, 690, h + 10, (196, 116, 86), 8)
        for y, c in ((12, (252, 218, 130)), (254, (122, 142, 170))): R(236, y, 564, y + 214, c, 8)
        for y in (12, 254):
            for x in (136, 600): R(x, y + 40, x + 64, y + 150, ((252, 218, 130) if y == 12 else (70, 80, 110)), 6); R(x + 28, y + 40, x + 36, y + 150, (240, 234, 222), 3)
    l = S(w, h, f); im.paste(l, (0, 0), l); return im


def _reja(d, y):
    d.rectangle((214, y, 586, y + 12), fill=(52, 52, 66), outline=INK, width=4)
    for x in range(222, 584, 22): d.line((x, y + 10, x, y + 48), fill=INK, width=6)
    d.rectangle((206, y + 46, 594, y + 60), fill=(224, 212, 194), outline=INK, width=5)


def balcones(it, t, w, h):
    im = _edificio(w, h).copy(); d = ImageDraw.Draw(im); fi = it.get("fiesta", True); C = ((236, 84, 92), (250, 208, 84), (116, 208, 230), (170, 226, 130))
    if fi:
        for i in range(4): a = t * 1.6 + i * 1.57; x = 400 + 150 * math.cos(a); d.polygon([(400, 14), (x - 26, 222), (x + 26, 222)], fill=tuple(int(c * .5 + b * .5) for c, b in zip(C[i], (252, 218, 130))))
    for who, y, H, sd in ((it.get("arriba"), 216, 220, 3), (it.get("abajo"), 460, 226, 5)):
        if who:
            c = Image.new("RGBA", (312, 198), (0, 0, 0, 0)); mu.draw(c, who, 156 + (int(10 * math.sin(t * 6)) if y < 300 and fi else 0), 250, 250, t, gest="saluda" if y < 300 else "duda", talk=y > 300, seed=sd); im.paste(c, (244, y - 188), c)
    d = ImageDraw.Draw(im); _reja(d, 178); _reja(d, 420)
    if fi:
        for i in range(6):
            u = (t * .5 + i / 6) % 1; x = (90 if i % 2 else 700) + 26 * math.sin(t * 3 + i); y = 220 - 200 * u + 20 * (i % 3); c = C[i % 4]; d.ellipse((x - 11, y - 8, x + 11, y + 9), fill=c, outline=INK, width=4); d.line((x + 9, y, x + 9, y - 40), fill=INK, width=6); d.line((x + 9, y - 40, x + 26, y - 30), fill=INK, width=6)
    if it.get("text"): tag(im, w // 2, 446, it["text"], ease((t - .5) / .3))
    return im


@functools.lru_cache(None)
def _diadema():
    def f(d, s):
        p, R, E = _tr(s, d); G, O = (236, 240, 246), (206, 214, 226)
        for i, (x, k) in enumerate(((60, .8), (142, .95), (230, 1.12), (318, .95), (400, .8))):
            y = 176; p([(x - 34 * k, y), (x - 18 * k, y - 48 * k), (x - 44 * k, y - 84 * k), (x - 14 * k, y - 88 * k), (x, y - 128 * k), (x + 14 * k, y - 88 * k), (x + 44 * k, y - 84 * k), (x + 18 * k, y - 48 * k), (x + 34 * k, y)], G, 6); E(x, y - 58 * k, 16 * k, 19 * k, ((52, 150, 96), (206, 44, 62), (52, 150, 96), (206, 44, 62), (52, 150, 96))[i], 5); E(x - 5 * k, y - 65 * k, 4 * k, 4 * k, (255, 255, 255), 0)
        p([(16, 172), (444, 172), (430, 222), (30, 222)], O, 7)
        for i in range(12): E(48 + i * 33, 197, 10, 10, (255, 255, 255), 4)
    return S(460, 236, f)


def tiara(it, t, w, h):
    im = grad(w, h, (62, 42, 92), (30, 22, 50)).copy(); d = ImageDraw.Draw(im); d.ellipse((130, 40, 670, 470), fill=(84, 60, 118))
    d.polygon([(120, 356), (680, 356), (724, 432), (76, 432)], fill=(176, 36, 58)); d.line([(120, 356), (680, 356), (724, 432), (76, 432), (120, 356)], fill=INK, width=8, joint="curve")
    for x in (76, 724): d.ellipse((x - 14, 418, x + 14, 446), fill=(236, 194, 84), outline=INK, width=5)
    g = _diadema(); im.paste(g, (170, 138), g); d = ImageDraw.Draw(im)
    for i, (x, y) in enumerate(((232, 210), (330, 176), (400, 134), (486, 190), (570, 214), (300, 330), (520, 330))):
        r = 16 * max(0, math.sin(t * 2.6 + i * 1.7))
        if r > 2: d.polygon([(x, y - r), (x + r * .25, y - r * .25), (x + r, y), (x + r * .25, y + r * .25), (x, y + r), (x - r * .25, y + r * .25), (x - r, y), (x - r * .25, y - r * .25)], fill=(255, 252, 226))
    if it.get("duda"):
        for i, (x, y) in enumerate(((116, 150), (690, 130), (640, 270))): d.text((x, y + 6 * math.sin(t * 2 + i)), "?", font=F(int(84 * ease((t - .6 - i * .3) / .3)) + 1, "Black"), fill=(250, 208, 84), anchor="mm", stroke_width=6, stroke_fill=INK)
    if it.get("text"): tag(im, w // 2, 40, it["text"], ease((t - .5) / .3))
    return im


@functools.lru_cache(None)
def _tris(w, h):
    im = grad(w, h, (140, 178, 206), (232, 230, 214)).copy()

    def f(d, s):
        p, R, E = _tr(s, d); R(-10, 330, w + 10, h + 10, (44, 104, 146), 7)
        p([(60, 346), (150, 270), (240, 226), (330, 110), (372, 92), (408, 104), (430, 92), (470, 112), (560, 226), (660, 262), (740, 346)], (112, 118, 108), 9)
        p([(330, 110), (372, 92), (408, 104), (430, 92), (470, 112), (446, 136), (420, 122), (396, 142), (366, 124), (346, 140)], (244, 246, 248), 6)
        p([(60, 346), (150, 270), (240, 236), (420, 268), (600, 244), (660, 264), (740, 346), (700, 366), (100, 366)], (108, 152, 88), 7)
        for i, x in enumerate((190, 240, 292, 346, 398)): y = 306 + (i * 17) % 16; R(x, y, x + 36, y + 26, (250, 246, 236), 5); p([(x - 5, y), (x + 18, y - 17), (x + 41, y)], ((190, 74, 62), (74, 118, 160), (74, 140, 96))[i % 3], 5)
    l = S(w, h, f); im.paste(l, (0, 0), l); return im


def tristan(it, t, w, h):
    im = _tris(w, h).copy(); d = ImageDraw.Draw(im)
    if it.get("humo"):
        for i in range(9): u = (t * .28 + i / 9) % 1; r = 14 + 54 * u; x = 500 + 90 * u + 14 * math.sin(i * 2 + t); y = 296 - 260 * u; g = int(92 + 90 * u); d.ellipse((x - r, y - r, x + r, y + r), fill=(g, g - 4, g - 2))
        d.polygon([(470, 318), (488, 276), (514, 276), (536, 318)], fill=(74, 66, 66), outline=INK, width=6); k = ease(t / 2.5); d.line([(500, 280), (506, 304), (518, 326), (520, 326 + 30 * k)], fill=INK, width=18); d.line([(500, 280), (506, 304), (518, 326), (520, 326 + 30 * k)], fill=(244, 116, 42), width=9)
    for i in range(8): x = (i * 113 + t * 20) % (w + 60) - 30; y = 386 + (i * 37) % 84; d.arc((x, y, x + 48, y + 15), 200, 340, fill=(166, 206, 226), width=5)
    if it.get("barco"):
        s = 1 if it["barco"] == "vuelve" else -1; x = (-240 + min(330, t * 80)) if s == 1 else 90 - t * 34; y = 386 + 4 * math.sin(t * 2); P = lambda L: [(x + (a if s == 1 else 300 - a), y + b) for a, b in L]
        d.polygon(P([(0, 0), (300, 0), (262, 58), (26, 58)]), fill=(44, 50, 74), outline=INK, width=8); d.polygon(P([(50, -40), (220, -40), (220, 0), (50, 0)]), fill=(248, 246, 240), outline=INK, width=6); d.polygon(P([(120, -88), (160, -88), (160, -40), (120, -40)]), fill=(222, 120, 52), outline=INK, width=6)
        for i in range(5): a = x + (76 + i * 30 if s == 1 else 300 - 76 - i * 30); d.ellipse((a - 8, y - 28, a + 8, y - 12), fill=(112, 160, 190), outline=INK, width=4)
    if it.get("text"): tag(im, w // 2 - 150 if it.get("humo") else w // 2, 40, it["text"], ease((t - .5) / .3))
    return im


es.SC.update(balcones=balcones, tiara=tiara, tristan=tristan)
