"""Decimoquinta tanda de escenas dibujadas para el motor v7; se registran solas en escenas.SC.

caramelos  avión que suelta paracaídas de pañuelo sobre la ciudad     {"who", "text"}
nicosia    calle partida por una barrera que puede abrirse             {"abre": segundo, "text"}
rollo      cinta de película a la que unas tijeras cortan un trozo     {"rotulos": [antes, después], "corta": segundo, "text"}
"""
import functools, math
from PIL import Image, ImageDraw

import escenas as es
import munecos as mu
from engine3 import F, ease, RED
from escenas import INK, grad, tag
from escenas2 import bandera


@functools.lru_cache(None)
def _berlin(w, h):
    im = grad(w, h, (134, 160, 186), (222, 214, 196)).copy(); d = ImageDraw.Draw(im)
    for i in range(12):
        x = i * 74 - 20; k = 84 + (i * 53) % 74; d.rectangle((x, h - 60 - k, x + 70, h - 50), fill=((146, 118, 108), (170, 146, 126), (124, 120, 132))[i % 3], outline=INK, width=4)
        if i % 4 == 1: d.polygon([(x - 2, h - 62 - k), (x + 20, h - 34 - k), (x + 44, h - 58 - k), (x + 72, h - 40 - k), (x + 72, h - 70 - k), (x - 2, h - 70 - k)], fill=(188, 190, 192))   # tejado roto
        else: d.polygon([(x - 5, h - 60 - k), (x + 35, h - 88 - k), (x + 75, h - 60 - k)], fill=(110, 70, 66), outline=INK)
        for q in range(2):
            for r in range(int(k // 44)): d.rectangle((x + 12 + q * 28, h - 46 - k + r * 40, x + 28 + q * 28, h - 24 - k + r * 40), fill=(238, 222, 170) if (i + q + r) % 3 else (62, 58, 70), outline=INK, width=3)
    d.rectangle((-5, h - 54, w + 5, h + 5), fill=(120, 116, 118), outline=INK, width=5)
    return im


@functools.lru_cache(None)
def _avion():
    l = Image.new("RGBA", (720, 300)); d = ImageDraw.Draw(l); g = (196, 202, 210)
    d.polygon([(30, 40), (88, 40), (150, 140), (60, 150)], fill=(150, 160, 174), outline=INK); d.ellipse((40, 96, 690, 206), fill=g, outline=INK, width=10); d.polygon([(26, 150), (150, 128), (150, 160), (30, 172)], fill=(150, 160, 174), outline=INK)
    d.polygon([(590, 112), (650, 124), (668, 146), (600, 146)], fill=(120, 180, 214), outline=INK)
    for i in range(6): d.ellipse((190 + i * 62, 128, 216 + i * 62, 154), fill=(90, 130, 160), outline=INK, width=5)
    d.polygon([(270, 170), (470, 170), (400, 250), (250, 250)], fill=(150, 160, 174), outline=INK); d.rounded_rectangle((360, 176, 510, 232), 24, fill=(120, 130, 146), outline=INK, width=8)
    d.ellipse((520, 90 + 60, 548, 262), fill=(230, 232, 238, 150), outline=INK, width=4)
    return l.resize((360, 150), Image.LANCZOS)


def caramelos(it, t, w, h):
    im = _berlin(w, h).copy(); d = ImageDraw.Draw(im); who = it.get("who")
    X = -300 + 210 * t if not it.get("cerca") else 240 + 20 * math.sin(t)
    a = 9 * math.sin(t * 5.5); av = _avion().rotate(a, Image.BICUBIC, expand=True); y = 134 + 5 * math.sin(t * 2)
    for i in range(9):                                         # pañuelos con chocolate
        t0 = .5 + i * .42; q = t - t0
        if q <= 0: continue
        x = (-300 + 210 * t0) * (0 if it.get("cerca") else 1) + (240 if it.get("cerca") else 0) + 170 + ((i * 3 % 5 - 2) * 78 * min(1, q) if it.get("cerca") else 0) + 26 * math.sin(q * 2.2 + i) + q * 14; Y = 168 + q * 74
        if Y > h - 70: Y = h - 70
        c = ((252, 250, 244), (236, 120, 110), (120, 170, 220))[i % 3]
        d.pieslice((x - 34, Y - 34, x + 34, Y + 30), 180, 360, fill=c, outline=INK, width=4)
        for u in (-32, 0, 32): d.line((x + u, Y - 2, x, Y + 38), fill=INK, width=2)
        d.rounded_rectangle((x - 13, Y + 36, x + 13, Y + 54), 4, fill=(116, 70, 46), outline=INK, width=3)
    im.paste(av, (int(X), int(y - av.height / 2)), av); d = ImageDraw.Draw(im)
    for i in range(9):                                         # chavales con los brazos en alto
        x = 60 + i * 92; b = 8 * abs(math.sin(t * 5 + i)); y0 = h - 18 - b; col = ((206, 80, 76), (70, 120, 180), (226, 176, 70), (96, 150, 110))[i % 4]
        for s in (-1, 1): d.line((x + s * 11, y0 - 24, x + s * 26, y0 - 62), fill=INK, width=10); d.line((x + s * 11, y0 - 24, x + s * 26, y0 - 62), fill=(238, 190, 160), width=5)
        d.rounded_rectangle((x - 16, y0 - 32, x + 16, h + 10), 8, fill=col, outline=INK, width=4); d.ellipse((x - 17, y0 - 66, x + 17, y0 - 30), fill=(238, 190, 160), outline=INK, width=4); d.pieslice((x - 18, y0 - 69, x + 18, y0 - 34), 180, 360, fill=((90, 60, 40), (206, 160, 84), (46, 40, 46))[i % 3], outline=INK, width=3)
    if who: mu.draw(im, who, 690, h, h * .74, t + .3, gest="brazos", talk=True, seed=1)
    if it.get("text"): tag(im, w // 2, 34, it["text"], ease((t - .5) / .3))
    return im


def nicosia(it, t, w, h):
    im = grad(w, h, (128, 192, 230), (244, 234, 206)).copy(); d = ImageDraw.Draw(im); c = it.get("abre"); u = ease((t - c) / 1.0) if c is not None else 0
    for s in (0, 1):                                           # fachadas en fuga
        for i in range(3):
            a, b = i * 105, (i + 1) * 105; x0, x1 = (a, b) if not s else (w - a, w - b); col = ((236, 206, 150), (222, 170, 130), (242, 226, 196))[(i + s) % 3]
            d.polygon([(x0, 20 + a * .5), (x1, 20 + b * .5), (x1, h - 60 - b * .36), (x0, h - 40 - a * .36)], fill=col, outline=INK); d.line([(x0, 20 + a * .5), (x1, 20 + b * .5)], fill=INK, width=6); d.line([(x1, 20 + b * .5), (x1, h - 60 - b * .36)], fill=INK, width=5)
            m = (x0 + x1) / 2; d.rounded_rectangle((m - 17, 120 + a * .42, m + 17, 176 + a * .42), 6, fill=(92, 134, 150), outline=INK, width=4); d.rounded_rectangle((m - 20, 262 + a * .12, m + 20, 350 - a * .1), 5, fill=(120, 80, 60), outline=INK, width=4)
    d.polygon([(-5, h - 38), (315, 352), (w - 315, 352), (w + 5, h - 38), (w + 5, h + 5), (-5, h + 5)], fill=(196, 180, 156), outline=INK)
    X = 210 * u                                                # sacos y bidones que se apartan
    for s in (-1, 1):
        for r in range(4):
            for i in range(3):
                x = w / 2 + s * (18 + i * 62 + (r % 2) * 14 + X); y = 402 - r * 34; d.rounded_rectangle((x - 33 if s < 0 else x - 27, y - 18, x + 27 if s < 0 else x + 33, y + 18), 14, fill=((206, 186, 136), (190, 168, 118))[(i + r) % 2], outline=INK, width=4)
        x = w / 2 + s * (222 + X * .5)
        d.rounded_rectangle((x - 30, 330, x + 30, 424), 10, fill=(70, 120, 180), outline=INK, width=6); d.line((x - 30, 360, x + 30, 360), fill=INK, width=4); d.line((x - 30, 392, x + 30, 392), fill=INK, width=4)
    if u < .5: d.rounded_rectangle((w / 2 - 92, 206, w / 2 + 92, 262), 8, fill=RED, outline=INK, width=6); d.text((w / 2, 234), "STOP", font=F(40, "Black"), fill="white", anchor="mm")
    else:
        for i in range(5):                                     # la gente cruza
            q = ((t - c) * .22 + i * .23) % 1; x = w / 2 + (i % 3 - 1) * 62 * (1 + q); y = 372 + q * 110; r = 9 + 12 * q; d.rounded_rectangle((x - r, y, x + r, y + r * 3.2), 6, fill=((206, 80, 76), (70, 120, 180), (226, 176, 70), (96, 150, 110), (150, 100, 170))[i], outline=INK, width=4); d.ellipse((x - r * .9, y - r * 1.7, x + r * .9, y + 2), fill=(230, 180, 146), outline=INK, width=4)
    bandera(im, it.get("a", "cy"), 262, 330, 86, t); bandera(im, it.get("b", "tr"), w - 340, 330, 86, t)
    if it.get("text"): tag(im, w // 2, 36, it["text"], ease((t - .5) / .3))
    return im


def rollo(it, t, w, h):
    im = grad(w, h, (70, 46, 60), (34, 24, 36)).copy(); d = ImageDraw.Draw(im); c = it.get("corta", 1.6); u = ease((t - c) / .5); A, B = it["rotulos"]
    y0, y1 = 118, 372; x0 = -(t * 26) % 40
    d.rectangle((-5, y0, w + 5, y1), fill=(24, 22, 28), outline=INK, width=6)
    for i in range(-1, 23): X = i * 40 - x0 + 40; d.rounded_rectangle((X, y0 + 10, X + 22, y0 + 30), 4, fill=(230, 224, 206)); d.rounded_rectangle((X, y1 - 30, X + 22, y1 - 10), 4, fill=(230, 224, 206))
    for k, (cx, n) in enumerate(((140, it["cast"][0]), (420, None), (700, it["cast"][1]))):
        f = grad(236, 176, (214, 208, 190), (176, 168, 156)).copy()
        if n: mu.draw(f, n, 118, 182, 180, t, gest="explica", talk=int(t * 1.2) % 2 == k // 2, seed=k + 1)
        else:
            e = ImageDraw.Draw(f); tx = A if u < .5 else B; s = 40
            while e.textlength(tx, font=F(s, "Black")) > 214: s -= 2
            e.text((118, 88), tx, font=F(s, "Black"), fill=RED if u >= .5 else INK, anchor="mm")
        im.paste(f, (cx - 118, y0 + 39))
    d = ImageDraw.Draw(im); g = 26 * abs(math.sin(t * 9)) if u < 1 else 26; X = 420; Y = -120 + 300 * ease((t - c + .7) / .5) - 420 * ease((t - c - .5) / .5)
    for s in (-1, 1):                                          # tijeras
        l = Image.new("RGBA", (220, 460)); e = ImageDraw.Draw(l); e.polygon([(98, 230), (122, 230), (116, 440), (108, 440)], fill=(206, 210, 220), outline=INK); e.line([(98, 230), (108, 440), (116, 440), (122, 230)], fill=INK, width=5); e.ellipse((66 + s * 22, 20, 142 + s * 22, 120), outline=INK, width=30); e.ellipse((74 + s * 22, 28, 134 + s * 22, 112), outline=RED, width=16); e.line((104 + s * 18, 112, 110, 236), fill=INK, width=30); e.line((104 + s * 18, 112, 110, 236), fill=RED, width=18)
        l = l.rotate(s * g * .8, Image.BICUBIC, center=(110, 232)); im.paste(l, (int(X - 110), int(Y - 230)), l)
    if it.get("text"): tag(im, w // 2, h - 60, it["text"], ease((t - .5) / .3))
    return im


for _n in ("caramelos", "nicosia", "rollo"):
    es.SC[_n] = globals()[_n]
