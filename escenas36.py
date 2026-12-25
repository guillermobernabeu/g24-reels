"""Trigésima sexta tanda de escenas dibujadas para el motor v7; se registran solas en escenas.SC.

partitura  himno en el pentagrama, con la letra debajo (o el hueco) y tachón   {"letra": [..], "tacha": t, "who", "text"}
fila       futbolistas en fila durante el himno, unos tararean y otros callan  {"text"}
civis      valle con la única carretera, de Andorra al pueblo español          {"muro": bool, "text"}
ademuz     mapa con el trozo valenciano suelto entre Teruel y Cuenca           {"union": bool, "text"}
"""
import functools, math
from PIL import Image, ImageDraw

import escenas as es
import munecos as mu
from engine3 import F, ease, RED
from escenas import INK, S, grad, tag
from escenas2 import _flag
from escenas6 import _tr


def partitura(it, t, w, h):
    im = grad(w, h, (120, 44, 50), (66, 24, 34)).copy(); d = ImageDraw.Draw(im); x0 = 300 if it.get("who") else 60
    d.rounded_rectangle((x0, 40, w - 40, 420), 14, fill=(250, 244, 226), outline=INK, width=8); W = w - 40 - x0
    for i in range(5): d.line((x0 + 26, 110 + i * 24, w - 66, 110 + i * 24), fill=(120, 110, 104), width=4)
    n = 5 if it.get("who") else 8
    for i in range(n):
        k = ease((t - .15 - i * .12) / .25)
        if k <= 0: continue
        x = x0 + 70 + i * (W - 130) / (n - 1); y = 182 - (0, 24, 48, 24, 60, 36, 12, 48)[i] + 5 * math.sin(t * 5 + i) + 40 * (1 - k)
        d.line((x + 13, y, x + 13, y - 62), fill=INK, width=6); d.ellipse((x - 17, y - 12, x + 15, y + 13), fill=INK)
        if i % 2: d.line((x + 13, y - 60, x + 32, y - 38), fill=INK, width=7)
    L = it.get("letra")
    for j in range(3):
        y = 270 + j * 50
        if L and j < len(L):
            c = L[j][:int(max(0, t - .5 - j * .35) * 34)]; d.text((x0 + W / 2, y), c, font=F(29, "Bold"), fill=(70, 50, 46), anchor="mm")
        elif not L:
            for q in range(4): a = x0 + 50 + q * (W - 100) / 4; d.line((a, y + 12, a + (W - 100) / 4 - 16, y + 12), fill=(196, 178, 150), width=6)
    if not L:
        k = ease((t - .9) / .35)
        if k > 0: d.text((x0 + W / 2, 320), "?", font=F(int(130 * k) + 1, "Black"), fill=RED, stroke_width=7, stroke_fill=INK, anchor="mm")
    if it.get("tacha"):
        k = ease((t - it["tacha"]) / .35)
        if k > 0:
            for a, b in ((258, 390), (390, 258)): d.line((x0 + 50, a, x0 + 50 + (W - 100) * k, a + (b - a) * k), fill=INK, width=22); d.line((x0 + 50, a, x0 + 50 + (W - 100) * k, a + (b - a) * k), fill=RED, width=13)
    if it.get("who"): mu.draw(im, it["who"], 158, h + 10, 440, t, gest="senala", talk=True, seed=3)
    if it.get("text"): tag(im, w // 2 + (110 if it.get("who") else 0), 440, it["text"], ease((t - .5) / .3))
    return im


@functools.lru_cache(None)
def _campo(w, h):
    im = grad(w, h, (40, 58, 96), (92, 122, 160)).copy()

    def f(d, s):
        p, R, E = _tr(s, d); R(-10, 60, w + 10, 270, (70, 76, 104), 6)
        for r in range(6):
            for i in range(42): E(i * 21 + r % 2 * 10, 84 + r * 32, 8, 9, ((206, 60, 52), (246, 208, 80), (206, 60, 52), (236, 226, 214))[(i * 5 + r * 3) % 4], 3)
        R(-10, 268, w + 10, 304, (232, 228, 218), 6)
        for i in range(9): R(i * 100 - 20, 304, i * 100 + 80, h + 10, ((96, 166, 88), (110, 182, 100))[i % 2], 0)
    l = S(w, h, f); im.paste(l, (0, 0), l); return im


def fila(it, t, w, h):
    im = _campo(w, h).copy(); d = ImageDraw.Draw(im)
    for i in range(5):
        x = 100 + i * 156; y = 474; canta = i % 2 == 1; b = 3 * math.sin(t * 3 + i) if canta else 0
        for g in (-15, 15): d.rounded_rectangle((x + g - 13, y - 60, x + g + 13, y + 6), 7, fill=(34, 50, 96), outline=INK, width=5)
        d.rounded_rectangle((x - 46, y - 176, x + 46, y - 52), 20, fill=(200, 40, 44), outline=INK, width=6); d.line((x - 28, y - 172, x - 28, y - 58), fill=(248, 208, 74), width=8)
        d.line((x + 42, y - 150, x + 8, y - 122), fill=INK, width=28); d.line((x + 42, y - 150, x + 8, y - 122), fill=(200, 40, 44), width=17); d.ellipse((x - 10, y - 136, x + 16, y - 110), fill=(238, 196, 166), outline=INK, width=5)
        Y = y + b; d.ellipse((x - 40, Y - 262, x + 40, Y - 172), fill=((238, 196, 166), (170, 116, 82), (238, 196, 166), (226, 180, 144), (240, 202, 174))[i], outline=INK, width=6)
        d.pieslice((x - 42, Y - 268, x + 42, Y - 176), 184, 356, fill=((60, 44, 38), (34, 26, 28), (150, 104, 58), (44, 32, 32), (96, 62, 42))[i], outline=INK, width=5)
        cl = (t * .9 + i * .37) % 2.6 < .12
        for g in (-14, 14):
            if cl: d.line((x + g - 7, Y - 212, x + g + 7, Y - 212), fill=INK, width=5)
            else: d.ellipse((x + g - 6, Y - 219, x + g + 6, Y - 205), fill=INK)
        if canta:
            r = 5 + 5 * abs(math.sin(t * 6 + i)); d.ellipse((x - 9, Y - 192 - r, x + 9, Y - 192 + r), fill=(110, 34, 40), outline=INK, width=4)
            q = (t * .6 + i * .2) % 1; X = x + 52 + 10 * math.sin(q * 7); yy = Y - 240 - 90 * q; d.rounded_rectangle((X - 38, yy - 22, X + 38, yy + 22), 14, fill="white", outline=INK, width=5); d.text((X, yy), "LOLO", font=F(24, "Black"), fill=RED, anchor="mm")
        else: d.line((x - 11, Y - 192, x + 11, Y - 192), fill=INK, width=6)
    if it.get("text"): tag(im, w // 2, 36, it["text"], ease((t - .5) / .3))
    return im


CAR = [(-20, 440), (110, 424), (220, 384), (300, 402), (400, 372), (470, 322), (560, 330), (640, 292)]


@functools.lru_cache(None)
def _valle(w, h):
    im = grad(w, h, (136, 200, 232), (226, 240, 236)).copy()

    def f(d, s):
        p, R, E = _tr(s, d)
        p([(250, 330), (420, 110), (500, 190), (620, 50), (720, 170), (w + 20, 70), (w + 20, h), (250, h)], (128, 138, 152), 8)
        p([(620, 50), (582, 98), (616, 90), (636, 112), (664, 100)], (246, 248, 250), 5); p([(420, 110), (390, 150), (422, 144), (454, 146)], (246, 248, 250), 5)
        p([(-10, 300), (120, 210), (250, 300), (400, 270), (560, 290), (w + 10, 230), (w + 10, h + 10), (-10, h + 10)], (120, 168, 104), 8)
        d.line([(x * s, y * s) for x, y in CAR], fill=INK, width=44 * s, joint="curve"); d.line([(x * s, y * s) for x, y in CAR], fill=(116, 118, 126), width=32 * s, joint="curve"); d.line([(x * s, y * s) for x, y in CAR], fill=(240, 236, 220), width=4 * s, joint="curve")
        for x, y, c in ((610, 268, (206, 186, 160)), (672, 282, (220, 200, 172)), (738, 262, (198, 178, 150)), (640, 226, (214, 194, 166))): R(x, y - 40, x + 54, y + 10, c, 6); p([(x - 8, y - 38), (x + 27, y - 74), (x + 62, y - 38)], (96, 84, 92), 6); R(x + 20, y - 22, x + 34, y + 8, (90, 66, 52), 4)
        R(700, 150, 734, 230, (206, 188, 164), 6); p([(692, 152), (717, 116), (742, 152)], (96, 84, 92), 6)
        for x, y in ((60, 330), (330, 330), (520, 410), (700, 400), (190, 450), (610, 440)): p([(x - 24, y), (x, y - 62), (x + 24, y)], (62, 116, 78), 5)
        d.line((300 * s, 300 * s, 336 * s, 470 * s), fill=(214, 58, 48), width=8 * s)
    l = S(w, h, f); im.paste(l, (0, 0), l); return im


def civis(it, t, w, h):
    im = _valle(w, h).copy(); d = ImageDraw.Draw(im); T = []
    for a, b in zip(CAR, CAR[1:]):
        for j in range(16): T.append((a[0] + (b[0] - a[0]) * j / 16, a[1] + (b[1] - a[1]) * j / 16))
    x, y = T[int(min(.97, (t * .2) % 1.15) * (len(T) - 1))]
    d.rounded_rectangle((x - 34, y - 26, x + 34, y + 4), 9, fill=RED, outline=INK, width=5); d.rounded_rectangle((x - 20, y - 46, x + 18, y - 22), 8, fill=(190, 224, 238), outline=INK, width=5)
    for g in (-18, 18): d.ellipse((x + g - 10, y - 6, x + g + 10, y + 14), fill=(40, 40, 48), outline=INK, width=3)
    for f, a, b, n in (("ad", 70, 236, "ANDORRA"), ("es", 506, 200, "ESPAÑA")):
        d.line((a, b - 50, a, b + 66), fill=INK, width=8); fl = _flag(f, 88, 56).convert('RGB'); d.rectangle((a + 1, b - 53, a + 96, b + 11), fill=INK); im.paste(fl, (a + 5, b - 49)); d = ImageDraw.Draw(im); d.text((a + 46, b + 34), n, font=F(27, "Black"), fill="white", stroke_width=5, stroke_fill=INK, anchor="mm")
    if it.get("muro"):
        k = ease((t - .8) / .35)
        if k > 0: X, Y, r = 420, 210, 42 * k; d.ellipse((X - r, Y - r, X + r, Y + r), fill=RED, outline="white", width=6); d.rounded_rectangle((X - r * .62, Y - r * .18, X + r * .62, Y + r * .18), 4, fill="white")
        if k > .9: tag(im, 420, 278, "Sin carretera", 1)
    if it.get("text"): tag(im, w // 2, 436, it["text"], ease((t - .5) / .3))
    return im


ISLA = [(336, 208), (392, 178), (448, 196), (470, 246), (440, 300), (378, 312), (332, 270)]


@functools.lru_cache(None)
def _mapa_ad(w, h):
    im = Image.new("RGB", (w, h), (226, 206, 170))

    def f(d, s):
        p, R, E = _tr(s, d)
        p([(150, -10), (w + 10, -10), (w + 10, 120), (640, 170), (560, 216), (520, 260), (470, 250), (392, 178), (330, 190), (240, 150)], (240, 214, 120), 8)
        p([(520, 260), (560, 216), (640, 170), (w + 10, 120), (w + 10, h + 10), (560, h + 10), (520, 420), (540, 340)], (246, 150, 90), 8)
        p([(766, h + 10), (742, 420), (758, 330), (790, 240), (w + 10, 170), (w + 10, h + 10)], (96, 166, 206), 7)
        for i in range(26):
            x, y = 40 + i * 173 % 470, 20 + i * 97 % 440
            if not (300 < x < 500 and 150 < y < 330): p([(x - 13, y + 9), (x, y - 11), (x + 13, y + 9)], (190, 166, 130), 4)
    l = S(w, h, f); im.paste(l, (0, 0), l); return im


def ademuz(it, t, w, h):
    im = _mapa_ad(w, h).copy(); d = ImageDraw.Draw(im); k = ease((t - .3) / .4); c = (400, 246); z = .3 + .7 * k + .035 * math.sin(t * 4)
    P = [(c[0] + (x - c[0]) * z, c[1] + (y - c[1]) * z) for x, y in ISLA]; d.polygon(P, fill=(246, 150, 90)); d.line(P + P[:2], fill=INK, width=9, joint="curve")
    for tx, x, y in (("TERUEL", 470, 80), ("CUENCA", 170, 330), ("VALENCIA", 646, 330)): d.text((x, y), tx, font=F(38, "Black"), fill="white", stroke_width=6, stroke_fill=INK, anchor="mm")
    if k > .8: d.text((400, 246), "ADEMUZ", font=F(25, "Black"), fill="white", stroke_width=5, stroke_fill=INK, anchor="mm")
    if it.get("union"):
        q = ease((t - 1) / .8); n = int(9 * q)
        for i in range(n): x = 470 + (620 - 470) * i / 8; y = 280 + 26 * math.sin(i / 8 * math.pi); d.ellipse((x - 6, y - 6, x + 6, y + 6), fill=RED, outline="white", width=2)
    if it.get("text"): tag(im, w // 2, 436, it["text"], ease((t - .6) / .3))
    return im


es.SC.update(partitura=partitura, fila=fila, civis=civis, ademuz=ademuz)
