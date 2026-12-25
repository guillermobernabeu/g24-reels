"""Trigésima quinta tanda de escenas dibujadas para el motor v7; se registran solas en escenas.SC.

antena    antena parabólica en la sierra, con la Luna y la señal que baja        {"who", "text"}
luna      módulo lunar posado y la Tierra al fondo                               {"frase", "text"}
trenraya  vía de tren belga que cruza Alemania y deja trozos sueltos             {"trozos": bool, "bici": bool, "text"}
desfile   desfile olímpico; con «falta» un hueco donde iba España                {"falta": bool, "text"}
"""
import functools, math
from PIL import Image, ImageDraw

import escenas as es
import munecos as mu
from engine3 import F, ease, RED
from escenas import INK, S, grad, tag
from escenas2 import _flag, bandera
from escenas6 import _tr


@functools.lru_cache(None)
def _sierra(w, h):
    im = grad(w, h, (16, 22, 58), (74, 74, 118)).copy()

    def f(d, s):
        p, R, E = _tr(s, d)
        for i in range(44): x, y = i * 191 % w, i * 67 % 260; E(x, y, 2, 2, (236, 232, 208), 0)
        E(690, 92, 58, 58, (240, 236, 214), 6)
        for x, y, r in ((672, 78, 12), (708, 106, 16), (704, 66, 7), (666, 114, 8)): E(x, y, r, r, (212, 206, 184), 0)
        p([(-10, 380), (110, 300), (230, 346), (380, 276), (560, 350), (720, 290), (w + 10, 356), (w + 10, h + 10), (-10, h + 10)], (54, 62, 88), 7); p([(-10, 424), (300, 398), (w + 10, 420), (w + 10, h + 10), (-10, h + 10)], (72, 84, 76), 7)
        R(470, 372, 610, 430, (214, 210, 200), 7); R(490, 386, 530, 408, (250, 226, 140), 4); R(548, 386, 588, 408, (250, 226, 140), 4)
    l = S(w, h, f); im.paste(l, (0, 0), l); return im


@functools.lru_cache(None)
def _plato_ant():
    def f(d, s):
        p, R, E = _tr(s, d)
        p([(130, 390), (166, 236), (196, 236), (236, 390)], (196, 200, 208), 8); d.line((148 * s, 320 * s, 220 * s, 320 * s), fill=INK, width=6 * s); d.line((152 * s, 316 * s, 226 * s, 386 * s), fill=INK, width=5 * s)
        E(181, 238, 24, 24, (150, 156, 168), 7)
    base = S(330, 400, f)

    def g(d, s):
        p, R, E = _tr(s, d); d.pieslice((20 * s, 60 * s, 300 * s, 260 * s), 0, 180, fill=(238, 240, 244), outline=INK, width=8 * s); E(160, 160, 140, 34, (208, 214, 224), 8)
        for x in (70, 250): d.line((x * s, 152 * s, 160 * s, 54 * s), fill=INK, width=7 * s)
        E(160, 50, 15, 15, RED, 6)
    return base, S(320, 270, g).rotate(-38, Image.BICUBIC, expand=True)


def antena(it, t, w, h):
    im = _sierra(w, h).copy(); b, p = _plato_ant(); X = 210 if not it.get("who") else 300; im.paste(b, (X - 20, 66), b); q = p.rotate(2 * math.sin(t * 1.1), Image.BICUBIC); im.paste(q, (X - 42, 24), q); d = ImageDraw.Draw(im)
    x0, y0, x1, y1 = 634, 116, X + 232, 128
    for i in range(5):
        u = (t * .45 + i / 5) % 1; x, y = x0 + (x1 - x0) * u, y0 + (y1 - y0) * u; r = 12 + 16 * (1 - u); d.arc((x - r, y - r, x + r, y + r), 120, 240, fill=(255, 224, 120), width=6)
    if it.get("who"): mu.draw(im, it["who"], 130, h, h * .74, t + .3, gest=it.get("gest", "senala"), talk=t % 3 < 1.7, seed=3)
    if it.get("text"): tag(im, 560, 460, it["text"], ease((t - .5) / .3))
    return im


@functools.lru_cache(None)
def _lunar(w, h):
    im = Image.new("RGB", (w, h), (8, 9, 20))

    def f(d, s):
        p, R, E = _tr(s, d)
        for i in range(50): x, y = i * 173 % w, i * 59 % 300; E(x, y, 2, 2, (230, 230, 220), 0)
        E(140, 104, 52, 52, (62, 120, 196), 6); p([(112, 82), (140, 72), (150, 96), (128, 112)], (98, 158, 96), 0); p([(146, 118), (172, 104), (170, 136), (150, 142)], (98, 158, 96), 0); E(130, 130, 20, 6, (236, 240, 244), 0)
        p([(-10, 372), (200, 350), (460, 366), (w + 10, 340), (w + 10, h + 10), (-10, h + 10)], (176, 174, 172), 7)
        for x, y, r in ((90, 430, 44), (320, 470, 34), (770, 410, 38), (650, 476, 26)): E(x, y, r, r * .34, (148, 146, 146), 5)
        for a, b in (((470, 300), (400, 402)), ((640, 300), (712, 398)), ((530, 312), (512, 414)), ((590, 312), (612, 414))): d.line((a[0] * s, a[1] * s, b[0] * s, b[1] * s), fill=INK, width=14 * s); d.line((a[0] * s, a[1] * s, b[0] * s, b[1] * s), fill=(214, 170, 74), width=6 * s); E(b[0], b[1], 24, 8, (214, 170, 74), 5)
        R(462, 230, 648, 314, (222, 178, 82), 8); p([(478, 230), (490, 150), (532, 116), (586, 116), (626, 150), (634, 230)], (206, 210, 218), 8); p([(506, 160), (546, 160), (534, 192)], (44, 52, 70), 5); p([(610, 160), (572, 160), (584, 192)], (44, 52, 70), 5); R(530, 200, 584, 232, (150, 156, 166), 5); d.line((558 * s, 116 * s, 558 * s, 78 * s), fill=INK, width=6 * s); E(558, 72, 12, 12, (226, 230, 236), 5)
        for i in range(5): d.line((526 * s, (320 + i * 18) * s, 590 * s, (320 + i * 18) * s), fill=INK, width=5 * s)
    l = S(w, h, f); im.paste(l, (0, 0), l); return im


def luna(it, t, w, h):
    im = _lunar(w, h).copy(); d = ImageDraw.Draw(im); X = 330 - 6 * math.sin(t * 1.3); y = 418 - 12 * abs(math.sin(t * 2.2))
    for g in (-13, 13): d.rounded_rectangle((X + g - 12, y - 36, X + g + 12, y + 8), 8, fill=(232, 234, 238), outline=INK, width=5)
    d.rounded_rectangle((X - 48, y - 106, X - 20, y - 40), 8, fill=(196, 200, 208), outline=INK, width=5); d.rounded_rectangle((X - 30, y - 104, X + 30, y - 24), 16, fill=(240, 242, 246), outline=INK, width=6); d.line((X + 28, y - 84, X + 66, y - 108 - 10 * math.sin(t * 4)), fill=INK, width=24); d.line((X + 28, y - 84, X + 66, y - 108 - 10 * math.sin(t * 4)), fill=(240, 242, 246), width=13)
    d.ellipse((X - 34, y - 164, X + 34, y - 98), fill=(240, 242, 246), outline=INK, width=6); d.rounded_rectangle((X - 20, y - 150, X + 30, y - 114), 14, fill=(226, 170, 70), outline=INK, width=5); d.line((X - 6, y - 142, X + 8, y - 142), fill=(255, 236, 190), width=5)
    k = ease((t - .7) / .3)
    if it.get("frase") and k > 0:
        tx = it["frase"].split("\n"); H = 38 * len(tx) + 26; d.rounded_rectangle((200, 34, 200 + 250 * k, 34 + H), 14, fill=(252, 250, 242), outline=INK, width=6); d.polygon([(306, 30 + H), (346, 30 + H), (330, 58 + H)], fill=(252, 250, 242))
        if k > .9:
            for i, x in enumerate(tx): d.text((325, 66 + 38 * i), x, font=F(27, "Black"), fill=INK, anchor="mm")
    if it.get("text"): tag(im, w // 2, 456, it["text"], ease((t - .5) / .3))
    return im


VIA = [(560, -20), (540, 60), (470, 110), (452, 180), (500, 240), (486, 310), (420, 350), (404, 420), (440, 530)]


@functools.lru_cache(None)
def _venn(w, h):
    im = Image.new("RGB", (w, h), (150, 184, 124))

    def f(d, s):
        p, R, E = _tr(s, d)
        p([(-10, -10), (330, -10), (300, 90), (350, 170), (326, 260), (270, 350), (300, h + 10), (-10, h + 10)], (238, 206, 110), 8)
        for i in range(30):
            x, y = 330 + i * 197 % 500, i * 89 % 500
            if x > 600 or x < 380: E(x, y, 16, 13, (106, 146, 92), 4)
    l = S(w, h, f); im.paste(l, (0, 0), l); return im


def trenraya(it, t, w, h):
    im = _venn(w, h).copy(); d = ImageDraw.Draw(im); T = []
    for a, b in zip(VIA, VIA[1:]):
        for j in range(14): T.append((a[0] + (b[0] - a[0]) * j / 14, a[1] + (b[1] - a[1]) * j / 14))
    d.line(T, fill=INK, width=52, joint="curve"); d.line(T, fill=(238, 206, 110), width=40, joint="curve")
    if not it.get("bici"):
        for i in range(0, len(T) - 1, 2): a, b = T[i], T[i + 1]; n = math.hypot(b[0] - a[0], b[1] - a[1]) or 1; u, v = (b[1] - a[1]) / n * 17, -(b[0] - a[0]) / n * 17; d.line((a[0] - u, a[1] - v, a[0] + u, a[1] + v), fill=(120, 84, 58), width=7)
        for g in (-9, 9): d.line([(x + g, y) for x, y in T], fill=(70, 72, 82), width=5, joint="curve")
    else: d.line(T, fill=(120, 124, 132), width=26, joint="curve"); [d.line((*T[i], *T[i + 2]), fill="white", width=4) for i in range(0, len(T) - 2, 6)]
    k = (t * .14) % 1; i = int(k * (len(T) - 6))
    if it.get("bici"):
        x, y = T[i]
        for g in (-20, 20): d.ellipse((x + g - 15, y - 12, x + g + 15, y + 18), outline=INK, width=6)
        d.line([(x - 20, y + 3), (x - 4, y - 18), (x + 14, y - 18), (x + 20, y + 3)], fill=RED, width=7, joint="curve"); d.rounded_rectangle((x - 13, y - 56, x + 9, y - 18), 9, fill=(252, 200, 70), outline=INK, width=5); d.ellipse((x - 12, y - 84, x + 14, y - 56), fill=(236, 190, 160), outline=INK, width=5); d.pieslice((x - 15, y - 89, x + 17, y - 58), 180, 360, fill=(60, 110, 180), outline=INK, width=5)
    else:
        for q, c in ((4, (178, 60, 54)), (2, (178, 60, 54)), (0, (44, 52, 64))): x, y = T[max(0, i + 5 - int(q * 3.5))]; d.rounded_rectangle((x - 21, y - 22, x + 21, y + 22), 7, fill=c, outline=INK, width=5)
    for tx, x, y in (("BÉLGICA", 150, 256), ("ALEMANIA", 694, 256)): d.text((x, y), tx, font=F(40, "Black"), fill="white", stroke_width=6, stroke_fill=INK, anchor="mm")
    if it.get("trozos"):
        z = ease((t - 1) / .4)
        if z > 0:
            for x, y in ((398, 70), (400, 230), (356, 400)): r = 27 * z; d.ellipse((x - r, y - r, x + r, y + r), fill=(150, 184, 124), outline=RED, width=7); d.text((x, y), "DE", font=F(int(22 * z) + 1, "Black"), fill=INK, anchor="mm")
    if it.get("text"): tag(im, w // 2, 36, it["text"], ease((t - .5) / .3))
    return im


@functools.lru_cache(None)
def _estadio(w, h):
    im = grad(w, h, (128, 196, 232), (214, 236, 240)).copy()

    def f(d, s):
        p, R, E = _tr(s, d); R(-10, 120, w + 10, 300, (198, 190, 184), 7)
        C = ((214, 92, 80), (246, 214, 110), (96, 146, 196), (238, 236, 230), (120, 170, 120))
        for r in range(5):
            for i in range(42): E(i * 21 + r % 2 * 10, 144 + r * 33, 8, 9, C[(i * 7 + r * 3) % 5], 3)
        R(-10, 296, w + 10, 326, (232, 228, 218), 6); R(-10, 326, w + 10, h + 10, (196, 98, 70), 0)
        for y in (376, 440): d.line((0, y * s, w * s, (y + 8) * s), fill=(244, 236, 226), width=5 * s)
        R(696, 60, 760, 122, (222, 218, 210), 6); p([(690, 62), (766, 62), (750, 40), (706, 40)], (176, 172, 168), 5)
    l = S(w, h, f); im.paste(l, (0, 0), l); return im


def desfile(it, t, w, h):
    im = _estadio(w, h).copy(); d = ImageDraw.Draw(im)
    for i in range(3): q = 9 * math.sin(t * 8 + i); d.polygon([(706 + i * 8, 42), (728 + q, -4 + i * 7), (750 - i * 8, 42)], fill=((236, 90, 50), (246, 160, 60), (252, 220, 110))[i])
    F_ = ("fr", "gb", "es", "it", "se")
    for i, f in enumerate(F_):
        x = 96 + i * 164; y = 474 + 5 * abs(math.sin(t * 5 + i))
        if f == "es" and it.get("falta"):
            k = ease((t - .6) / .4)
            for j in range(14): a = j * math.pi / 7; d.arc((x - 52, y - 170, x + 52, y + 6), j * 25.7, j * 25.7 + 14, fill="white", width=7)
            if k > 0: d.text((x, y - 82), "?", font=F(int(110 * k) + 1, "Black"), fill="white", stroke_width=8, stroke_fill=INK, anchor="mm")
            continue
        for g in (-12, 12): d.rounded_rectangle((x + g - 10, y - 50, x + g + 10, y + 10 - 7 * abs(math.sin(t * 5 + i + g))), 6, fill=(244, 242, 236), outline=INK, width=5)
        d.rounded_rectangle((x - 30, y - 124, x + 30, y - 40), 14, fill=((44, 70, 130), (60, 60, 74), (190, 44, 48), (70, 130, 190), (246, 208, 80))[i], outline=INK, width=6); d.ellipse((x - 25, y - 176, x + 25, y - 124), fill=(238, 196, 166), outline=INK, width=6); d.pieslice((x - 27, y - 180, x + 27, y - 126), 180, 360, fill=((60, 44, 38), (150, 104, 58), (38, 30, 34), (70, 50, 40), (222, 180, 96))[i], outline=INK, width=5)
        for g in (-8, 9): d.ellipse((x + g - 3, y - 152, x + g + 3, y - 145), fill=INK)
        bandera(im, f, int(x + 30), int(y - 60), 74, t + i * .4); d = ImageDraw.Draw(im)
    if it.get("text"): tag(im, w // 2 - 60, 36, it["text"], ease((t - .5) / .3))
    return im


es.SC.update(antena=antena, luna=luna, trenraya=trenraya, desfile=desfile)
