"""Undécima tanda de escenas dibujadas para el motor v7; se registran solas en escenas.SC.

pazo    palacio de piedra con torres; llueven monedas o cae un cartel   {"monedas": bool, "cartel", "who", "text"}
arca    arca antigua con tres llaves que giran                          {"text"}
tabaco  huerta de tabaco entre dos países                               {"who", "text"}
cerco   croquis de Ifni: el territorio encoge hasta la ciudad           {"encoge": segundo, "text"}
"""
import functools, math, random
from PIL import Image, ImageDraw

import escenas as es
import munecos as mu
from engine3 import F, ease, RED
from escenas import INK, S, grad, tag
from escenas2 import bandera
from escenas6 import _tr


@functools.lru_cache(None)
def _pazo(w, h):
    im = grad(w, h, (132, 178, 212), (224, 232, 222)).copy()

    def f(d, s):
        p, R, E = _tr(s, d); g, g2, tj = (196, 188, 172), (170, 162, 148), (160, 84, 62)
        for x, y, r in ((40, 300, 110), (150, 330, 80), (800, 290, 120), (700, 330, 84)): E(x, y, r, r, (74, 126, 86), 5)
        R(250, 230, 600, 420, g, 7); p([(238, 232), (612, 232), (590, 196), (260, 196)], tj, 6)
        for x, top in ((190, 130), (540, 96)):                 # torres almenadas
            R(x, top, x + 116, 420, g, 7)
            for i in range(4): R(x - 6 + i * 33, top - 30, x + 18 + i * 33, top + 4, g2, 5)
            for y in (top + 40, top + 130): p([(x + 40, y + 56), (x + 40, y + 16), (x + 58, y), (x + 76, y + 16), (x + 76, y + 56)], (70, 92, 116), 5)
        for x in (330, 400, 470): R(x, 262, x + 38, 312, (70, 92, 116), 5); R(x - 6, 312, x + 44, 322, g2, 4)
        p([(386, 420), (386, 366), (418, 340), (450, 366), (450, 420)], (104, 66, 44), 6)
        for x, y in ((276, 350), (300, 390), (500, 356), (346, 340), (220, 350), (600, 350), (250, 260), (576, 300)): R(x, y, x + 24, y + 10, g2, 1)
        R(-10, 418, w + 10, h + 10, (120, 164, 98), 6); p([(396, 420), (440, 420), (520, h + 8), (310, h + 8)], (214, 198, 160), 5)
    l = S(w, h, f); im.paste(l, (0, 0), l)
    return im


def pazo(it, t, w, h):
    im = _pazo(w, h).copy(); d = ImageDraw.Draw(im)
    if it.get("monedas"):
        for i in range(22):
            q = random.Random(i * 7 + 3); x = q.randint(256, 600); y = (q.randint(0, 520) + t * 260) % 520 - 60
            if y > 400: continue
            rx = 15 * abs(math.cos(t * 5 + i)) + 3; d.ellipse((x - rx, y - 15, x + rx, y + 15), fill=(240, 194, 70), outline=INK, width=4)
    if it.get("cartel"):
        u = max(0, t - .7); k = min(1, u / .35); y = -120 + 420 * k * k - (22 * abs(math.sin((u - .35) * 9)) * math.exp(-4 * (u - .35)) if u > .35 else 0)
        s = 46
        while d.textlength(it["cartel"], font=F(s, "Black")) > 360: s -= 2
        l = Image.new("RGBA", (440, 120)); e = ImageDraw.Draw(l); e.rounded_rectangle((6, 6, 434, 114), 12, fill=(255, 250, 236), outline=INK, width=8); e.text((220, 60), it["cartel"], font=F(s, "Black"), fill=RED, anchor="mm")
        l = l.rotate(-4, Image.BICUBIC, expand=True); im.paste(l, (int(420 - l.width / 2), int(y)), l)
    if it.get("who"): mu.draw(im, it["who"], 690, h, h * .8, t + .3, gest=it.get("gest", "explica"), talk=True, seed=1)
    if it.get("text"): tag(im, 190, 44, it["text"], ease((t - .5) / .3))
    return im


def arca(it, t, w, h):
    im = grad(w, h, (70, 46, 40), (126, 88, 66)).copy()

    def f(d, s):
        p, R, E = _tr(s, d); m, m2, hi = (150, 94, 54), (120, 72, 42), (92, 96, 108)
        R(-10, 400, w + 10, h + 10, (90, 58, 42), 6)
        p([(180, 210), (210, 120), (630, 120), (660, 210)], m2, 8); R(180, 206, 660, 420, m, 8)
        for x in (214, 600): R(x, 118, x + 28, 420, hi, 5)
        R(180, 300, 660, 312, m2, 4)
        for x in (310, 420, 530): R(x - 28, 192, x + 28, 262, (214, 178, 84), 6); E(x, 218, 8, 8, INK, 1); R(x - 3, 220, x + 3, 244, INK, 1)
    l = S(w, h, f); im.paste(l, (0, 0), l)
    for i, x in enumerate((310, 420, 530)):                   # llaves que entran y giran
        u = ease((t - .5 - i * .7) / .5); a = 90 * ease((t - 1.1 - i * .7) / .3)
        k = Image.new("RGBA", (150, 150)); e = ImageDraw.Draw(k)
        e.ellipse((45, 88, 105, 148), fill=(206, 210, 220), outline=INK, width=6); e.ellipse((62, 105, 88, 131), fill=(0, 0, 0, 0), outline=INK, width=5); e.rectangle((68, 56, 82, 92), fill=(206, 210, 220), outline=INK, width=4)
        k = k.rotate(a, Image.BICUBIC, center=(75, 64))
        if u > 0: im.paste(k, (int(x - 75), int(170 + (1 - u) * 330)), k)
    if it.get("text"): tag(im, w / 2, 52, it["text"], ease((t - .5) / .3))
    return im


@functools.lru_cache(None)
def _huerta(w, h):
    im = grad(w, h, (150, 202, 230), (236, 238, 216)).copy()

    def f(d, s):
        p, R, E = _tr(s, d)
        p([(-10, 250), (170, 150), (380, 236), (620, 130), (w + 10, 230), (w + 10, 330), (-10, 330)], (120, 158, 116), 5)
        for x, q in ((520, 1.0), (640, .9), (740, 1.0)):       # tres casas de piedra
            R(x, 250, x + 84 * q, 326, (206, 198, 180), 5); p([(x - 10, 252), (x + 42 * q, 206), (x + 84 * q + 10, 252)], (150, 82, 62), 5); R(x + 32, 286, x + 54, 326, (96, 62, 44), 4)
        R(-10, 324, w + 10, h + 10, (140, 100, 66), 5)
        for y in (372, 434, 492): d.line((-10 * s, y * s, (w + 10) * s, y * s), fill=(108, 76, 50), width=int(12 * s))
        for y in (366, 428, 486):
            for x in range(30 + (y % 40), w, 92):
                for a in (-1, 1): p([(x, y), (x + a * 34, y - 26), (x + a * 40, y - 52), (x + a * 10, y - 34)], (86, 150, 76), 4)
                p([(x, y), (x - 14, y - 40), (x, y - 70), (x + 14, y - 40)], (108, 172, 88), 4)
    l = S(w, h, f); im.paste(l, (0, 0), l)
    return im


def tabaco(it, t, w, h):
    im = _huerta(w, h).copy()
    bandera(im, "es", 60, 200, 80, t); bandera(im, "pt", 700, 216, 80, t)
    if it.get("who"): mu.draw(im, it["who"], 280, h, h * .9, t + .3, gest=it.get("gest", "brazos"), talk=True, seed=1)
    if it.get("text"): tag(im, 560, 60, it["text"], ease((t - .6) / .3))
    return im


def cerco(it, t, w, h):
    u = ease((t - it.get("encoge", 99)) / 1.6); im = grad(w, h, (62, 140, 182), (112, 186, 208)).copy(); d = ImageDraw.Draw(im)
    d.polygon([(330, -10), (w + 10, -10), (w + 10, h + 10), (150, h + 10), (196, 400), (250, 300), (270, 200), (310, 90)], fill=(226, 196, 140), outline=INK, width=7)
    G, P = [(310, 90), (430, 70), (560, 130), (610, 250), (540, 380), (400, 440), (196, 400), (250, 300), (270, 200)], [(268, 212), (300, 214), (330, 226), (340, 256), (330, 290), (300, 304), (248, 304), (252, 296), (262, 250)]
    q = [(a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u) for a, b in zip(G, P)]
    if u > 0: d.polygon(G, fill=(210, 176, 118)); d.line(G + G[:1], fill=(120, 96, 66), width=4)
    d.polygon(q, fill=(236, 178, 60), outline=INK, width=7)
    if it.get("encoge") is not None:
        for x, y in ((720, 110), (740, 260), (700, 420)):      # flechas que empujan
            k = ease((t - .3) / .6); X = x - (150 + 130 * u) * k; d.line((x, y, X, y + (252 - y) * .35 * k), fill=INK, width=24); d.line((x, y, X, y + (252 - y) * .35 * k), fill=RED, width=14)
            Y = y + (252 - y) * .35 * k; d.polygon([(X - 34, Y), (X + 8, Y - 24), (X + 8, Y + 24)], fill=RED, outline=INK, width=5)
    d.ellipse((256, 246, 280, 270), fill=(255, 255, 255), outline=INK, width=6)
    tag(im, 140, 258, "SIDI IFNI", ease((t - .2) / .3)); tag(im, 690, 452, "MARRUECOS", ease((t - .4) / .3))
    if u < .4: tag(im, 440, 250, "IFNI", ease((t - .3) / .3))
    if it.get("text"): tag(im, 160, 44, it["text"], ease((t - .8) / .3))
    return im


for _n in ("pazo", "arca", "tabaco", "cerco"):
    es.SC[_n] = globals()[_n]
