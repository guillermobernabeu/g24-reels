"""Vigesimotercera tanda de escenas dibujadas para el motor v7; se registran solas en escenas.SC.

hidro      hidroavión de 1926 sobre el mar, o avión que suelta octavillas sobre Madrid {"madrid": bool, "text"}
arrozal    hospital de campaña entre arrozales y palmeras                              {"who", "flag", "text"}
mina       bocamina con vagoneta y un hito con varias banderas                          {"banderas": [códigos], "who", "text"}
moresnet   croquis de una cuña neutral entre tres países                                {"text"}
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
def _hidro():
    def f(d, s):
        p, R, E = _tr(s, d); G = (206, 212, 218)
        p([(20, 150), (60, 60), (100, 60), (120, 144)], (206, 60, 58), 7)
        p([(40, 150), (500, 138), (556, 160), (520, 208), (330, 226), (120, 192)], G, 8); d.line((60 * s, 172 * s, 540 * s, 166 * s), fill=(206, 60, 58), width=9 * s)
        R(250, 44, 262, 144, (150, 120, 90), 4); R(360, 44, 372, 144, (150, 120, 90), 4); R(170, 28, 470, 50, (228, 206, 150), 7)
        R(280, 66, 346, 98, (90, 94, 104), 6); E(412, 134, 22, 17, (190, 220, 232), 5); E(462, 138, 16, 13, (190, 220, 232), 5)
        for x in (170, 206, 242): E(x, 164, 8, 8, (70, 90, 110), 3)
    return S(580, 250, f)


@functools.lru_cache(None)
def _madrid(w, h):
    im = grad(w, h, (150, 176, 206), (240, 222, 196)).copy()

    def f(d, s):
        p, R, E = _tr(s, d); W = (238, 230, 214)
        for i in range(9): x = i * 98 - 20; y = 330 + (i * 31) % 40; R(x, y, x + 92, h + 10, ((206, 150, 112), (190, 130, 102), (222, 178, 134))[i % 3], 5); p([(x - 5, y), (x + 46, y - 24), (x + 97, y)], (160, 84, 64), 5)
        R(170, 330, 670, h + 10, W, 7); R(170, 318, 670, 340, W, 6); R(370, 290, 470, 330, W, 6); E(420, 310, 13, 13, (250, 250, 246), 4)
        for i in range(11):
            x = 188 + i * 43; R(x, 356, x + 22, 392, (96, 108, 126), 4); R(x, 412, x + 22, 452, (96, 108, 126), 4)
        R(394, 420, 446, h + 10, (92, 62, 46), 5)
    l = S(w, h, f); im.paste(l, (0, 0), l); return im


def hidro(it, t, w, h):
    a = _hidro(); m = it.get("madrid")
    if m: im = _madrid(w, h).copy(); x = -200 + 170 * t; y = 60 + 8 * math.sin(t * 1.7); a = a.resize((377, 162), Image.LANCZOS)
    else:
        im = grad(w, h, (128, 190, 232), (244, 236, 214)).copy(); x = 110 + 30 * math.sin(t * .7); y = 96 + 12 * math.sin(t * 1.4)
        d = ImageDraw.Draw(im)
        for i in range(4):
            X = (i * 270 - t * 90) % (w + 260) - 130; Y = 60 + (i * 67) % 150
            for q, r in ((-34, 24), (0, 34), (36, 22)): d.ellipse((X + q - r, Y - r * .7, X + q + r, Y + r * .7), fill="white")
        waves(im, 390, t * 2, (52, 130, 180), amp=9); waves(im, 446, t * 2 + 1, (34, 100, 150), amp=9)
    if m:
        d = ImageDraw.Draw(im)
        for i in range(26):                                    # octavillas
            t0 = .3 + i * .16; q = t - t0
            if q <= 0: continue
            X = -200 + 170 * t0 + 150 + 30 * math.sin(q * 2 + i) + q * 12; Y = 190 + q * 66
            if Y > h - 20: continue
            b = q * 3 + i; c, s_ = math.cos(b), math.sin(b) * .5; d.polygon([(X - 10 * c, Y - 10 * s_ - 6), (X + 10 * c, Y + 10 * s_ - 6), (X + 10 * c, Y + 10 * s_ + 7), (X - 10 * c, Y - 10 * s_ + 7)], fill=(255, 252, 240), outline=INK)
    r = a.rotate(3 + 2 * math.sin(t * 1.2), Image.BICUBIC, expand=True); im.paste(r, (int(x), int(y)), r); d = ImageDraw.Draw(im); k = a.width / 580
    for q, lado in ((352, 1),): X, Y = x + q * k + 6, y + 92 * k + 8; R_ = 42 * k; g = abs(math.sin(t * 31)); d.ellipse((X - 6, Y - R_ * (.3 + .7 * g), X + 6, Y + R_ * (.3 + .7 * g)), fill=(120, 96, 74), outline=INK, width=3)
    if it.get("text"): tag(im, w // 2, 36, it["text"], ease((t - .5) / .3))
    return im


@functools.lru_cache(None)
def _arroz(w, h):
    im = grad(w, h, (150, 206, 218), (242, 234, 200)).copy()

    def f(d, s):
        p, R, E = _tr(s, d)
        p([(-10, 280), (160, 200), (320, 262), (520, 180), (w + 10, 270), (w + 10, 340), (-10, 340)], (116, 164, 132), 6); R(-10, 300, w + 10, h + 10, (126, 178, 96), 6)
        for i in range(4): p([(-10, 336 + i * 44), (w + 10, 322 + i * 44), (w + 10, 342 + i * 44), (-10, 356 + i * 44)], (150, 200, 206), 4)
        for x, y in ((80, 330), (770, 350)):
            p([(x - 8, y), (x + 6, y - 170), (x + 16, y - 168), (x + 8, y)], (140, 104, 70), 5)
            for a in range(7): b = math.radians(180 + a * 30); X, Y = x + 11, y - 170; p([(X, Y), (X + 50 * math.cos(b), Y + 44 * math.sin(b) - 9), (X + 96 * math.cos(b), Y + 52 * math.sin(b) + 34), (X + 48 * math.cos(b), Y + 40 * math.sin(b) + 13)], (70, 140, 84), 4)
        p([(190, 420), (190, 270), (330, 190), (470, 270), (470, 420)], (232, 228, 206), 8); p([(174, 280), (330, 182), (486, 280), (470, 290), (330, 206), (190, 290)], (150, 158, 118), 6); R(284, 306, 376, 420, (110, 104, 84), 6); R(232, 262, 428, 300, (250, 250, 244), 5)
    l = S(w, h, f); im.paste(l, (0, 0), l); d = ImageDraw.Draw(im); d.text((330, 281), "HOSPITAL", font=F(28, "Black"), fill=(40, 120, 84), anchor="mm"); return im


def arrozal(it, t, w, h):
    im = _arroz(w, h).copy(); d = ImageDraw.Draw(im)
    for i in range(3): x = 40 + i * 60 + 8 * math.sin(t + i); y = 440 + i * 18; d.line((x - 16, y, x - 16, y + 30), fill=INK, width=6); d.rounded_rectangle((x - 17, y - 14, x + 17, y + 26), 8, fill=((86, 100, 130), (150, 92, 80), (96, 130, 104))[i], outline=INK, width=4); d.ellipse((x - 13, y - 36, x + 13, y - 10), fill=(226, 180, 136), outline=INK, width=4); d.polygon([(x - 30, y - 24), (x, y - 50), (x + 30, y - 24)], fill=(230, 204, 140), outline=INK)
    if it.get("flag"): bandera(im, it["flag"], 500, 420, 80, t)
    if it.get("who"): mu.draw(im, it["who"], 668, h, h * .84, t + .3, gest=it.get("gest", "explica"), talk=True, seed=1)
    if it.get("text"): tag(im, w // 2, 40, it["text"], ease((t - .5) / .3))
    return im


@functools.lru_cache(None)
def _mina(w, h):
    im = grad(w, h, (160, 200, 222), (240, 232, 210)).copy()

    def f(d, s):
        p, R, E = _tr(s, d)
        p([(-10, 400), (-10, 190), (100, 110), (250, 80), (400, 140), (500, 260), (560, 400)], (140, 124, 104), 8); R(-10, 396, w + 10, h + 10, (178, 160, 128), 7)
        p([(130, 400), (130, 280), (170, 220), (290, 220), (330, 280), (330, 400)], (34, 30, 34), 6); R(116, 262, 140, 402, (142, 100, 62), 6); R(320, 262, 344, 402, (142, 100, 62), 6); R(104, 238, 356, 266, (142, 100, 62), 6)
        for i in range(12): d.line(((150 + i * 60) * s, 424 * s, (142 + i * 60) * s, 446 * s), fill=(110, 78, 54), width=9 * s)
        d.line((140 * s, 424 * s, (w + 10) * s, 424 * s), fill=(96, 98, 108), width=6 * s); d.line((132 * s, 446 * s, (w + 10) * s, 446 * s), fill=(96, 98, 108), width=6 * s)
    l = S(w, h, f); im.paste(l, (0, 0), l); d = ImageDraw.Draw(im); d.text((230, 252), "ZINC", font=F(22, "Black"), fill=(255, 240, 200), anchor="mm"); return im


def mina(it, t, w, h):
    im = _mina(w, h).copy(); d = ImageDraw.Draw(im); x = 200 + 190 * ease(t / 3); r = 2 * math.sin(t * 19)
    for i in range(7): q = i * 24; d.ellipse((x + 12 + q - 16, 342 + r - (i * 7) % 16, x + 12 + q + 20, 376 + r), fill=((176, 190, 204), (142, 158, 176), (206, 214, 222))[i % 3], outline=INK, width=4)
    d.polygon([(x - 14, 362 + r), (x + 186, 362 + r), (x + 166, 424 + r), (x + 6, 424 + r)], fill=(92, 96, 108), outline=INK); d.line([(x - 14, 362 + r), (x + 186, 362 + r), (x + 166, 424 + r), (x + 6, 424 + r), (x - 14, 362 + r)], fill=INK, width=7)
    for q in (38, 134): d.ellipse((x + q - 18, 416, x + q + 18, 452), fill=(56, 56, 66), outline=INK, width=5)
    for i, f_ in enumerate(it.get("banderas", [])): bandera(im, f_, 540 + i * 100, 390, 80, t + i)
    if it.get("who"): mu.draw(im, it["who"], 700, h, h * .8, t + .3, gest=it.get("gest", "explica"), talk=True, seed=1)
    if it.get("text"): tag(im, 600, 40, it["text"], ease((t - .5) / .3))
    return im


def moresnet(it, t, w, h):
    im = Image.new("RGB", (w, h), (232, 196, 110)); d = ImageDraw.Draw(im); V = (430, 70); A, B = (330, 420), (560, 430)
    d.polygon([(0, 0), (w, 0), (w, 60), V, (0, 90)], fill=(236, 150, 90)); d.polygon([(w, 60), V, (445, 300), (460, h), (w, h)], fill=(126, 150, 180)); k = ease((t - .8) / .5)
    P = [V, (380, 200), A, (440, 450), B, (510, 220)]; c = (430, 290); q = [(c[0] + (x - c[0]) * k, c[1] + (y - c[1]) * k) for x, y in P]
    for a, b in (((0, 90), V), (V, (w, 60)), (V, (445, 300)), ((445, 300), (460, h))): d.line((*a, *b), fill=INK, width=8)
    if k > 0: d.polygon(q, fill=(104, 176, 120)); d.line(q + q[:2], fill=INK, width=9, joint="curve")
    if k >= 1: d.polygon([(418, 330), (446, 286), (474, 330)], fill=(120, 104, 88), outline=INK); d.rectangle((438, 312, 454, 330), fill=INK)
    d.ellipse((V[0] - 13, V[1] - 13, V[0] + 13, V[1] + 13), fill=RED, outline=INK, width=5)
    tag(im, 200, 36, "Países Bajos", ease((t - .2) / .3)); tag(im, 150, 270, "Bélgica", ease((t - .35) / .3)); tag(im, 700, 270, "Prusia", ease((t - .5) / .3)); tag(im, 446, 390, "Moresnet", ease((t - 1.3) / .3))
    if it.get("text"): tag(im, 640, 36, it["text"], ease((t - 1.5) / .3))
    return im


es.SC.update(hidro=hidro, arrozal=arrozal, mina=mina, moresnet=moresnet)
