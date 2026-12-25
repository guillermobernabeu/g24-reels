"""Décima tanda de escenas dibujadas para el motor v7; se registran solas en escenas.SC.

salto     una corona pasa por encima del padre y cae en el hijo   {"a", "b", "na", "nb", "t0", "text"}
roberts   croquis de Point Roberts con el paralelo 49             {"raya": segundo, "text"}
autobus   autobús escolar que cruza fronteras y las cuenta        {"n", "text"}
"""
import functools, math
from PIL import Image, ImageDraw

import escenas as es
import munecos as mu
from engine3 import F, ease, RED
from escenas import INK, S, grad, tag
from escenas2 import bandera, cache
from escenas6 import _tr


def _corona(im, x, y, s, a):
    l = Image.new("RGBA", (260, 200)); d = ImageDraw.Draw(l)
    d.polygon([(34, 150), (16, 56), (74, 100), (130, 22), (186, 100), (244, 56), (226, 150)], fill=(240, 194, 70), outline=INK, width=9)
    d.rectangle((34, 146, 226, 178), fill=(216, 162, 46), outline=INK, width=8)
    for q, c in ((78, RED), (130, (70, 120, 190)), (182, RED)): d.ellipse((q - 12, 150, q + 12, 174), fill=c, outline=INK, width=4)
    l = l.rotate(a, Image.BICUBIC, expand=True).resize((int(260 * s), int(200 * s)), Image.LANCZOS)
    im.paste(l, (int(x - l.width / 2), int(y - l.height / 2)), l)


def salto(it, t, w, h):
    im = cache("vagon", w, h).copy(); t0 = it.get("t0", 1.2); u = max(0, min(1, (t - t0) / 1.0))
    mu.draw(im, it["a"], 250, h, h * .84, t + .3, gest="explica" if u < .6 else "brazos", talk=False, seed=1)
    mu.draw(im, it["b"], 600, h, h * .84, t + .3, gest="explica", talk=u >= 1, seed=2)
    x0, y0, x1, y1 = 250, 64, 600, 72                         # sobre cada cabeza
    x = x0 + (x1 - x0) * ease(u) if u > 0 else x0; y = (y0 - 14 + 6 * math.sin(t * 3)) * (1 - u) + y1 * u - 40 * math.sin(math.pi * u)
    if u >= 1: y = y1 - 16 * abs(math.sin((t - t0) * 6)) * math.exp(-2.4 * (t - t0 - 1))
    _corona(im, x, max(44, y), .52, -360 * ease(u) if u < 1 else 0)
    tag(im, 250, h - 62, it["na"], ease((t - .2) / .3)); tag(im, 600, h - 62, it["nb"], ease((t - .4) / .3))
    return im


@functools.lru_cache(None)
def _costa(w, h, cortada):
    im = grad(w, h, (72, 152, 196), (128, 196, 218)).copy(); ca, us = (232, 196, 150), (120, 158, 208)

    def f(d, s):
        p, R, E = _tr(s, d)
        p([(-10, -10), (w + 10, -10), (w + 10, 250), (640, 250), (600, 196), (520, 158), (440, 140), (372, 168), (350, 250), (350, 350), (300, 400), (232, 388), (196, 330), (206, 250), (190, 160), (110, 120), (-10, 112)], ca, 7)
        p([(640, 250), (w + 10, 250), (w + 10, h + 10), (700, h + 10), (664, 420), (690, 350), (650, 300)], us, 7)
        if cortada: p([(206, 250), (350, 250), (350, 350), (300, 400), (232, 388), (196, 330)], us, 7)
    l = S(w, h, f); im.paste(l, (0, 0), l)
    return im


def roberts(it, t, w, h):
    t0 = it.get("raya", .6); u = ease((t - t0) / 1.2); im = _costa(w, h, u > .55).copy(); d = ImageDraw.Draw(im)
    if u > 0:
        d.line((0, 250, w * u, 250), fill=INK, width=13); d.line((0, 250, w * u, 250), fill=RED, width=8)
        if u < 1: d.ellipse((w * u - 14, 236, w * u + 14, 264), fill=(255, 236, 160), outline=INK, width=4)
    q = ease((t - t0 - .7) / .3)
    bandera(im, "ca", 470, 150, 70, t)
    if q > 0: bandera(im, "us", 744, 400, 70, t); bandera(im, "us", 256, 372, 74, t)
    tag(im, 100, 60, "CANADÁ", ease((t - .2) / .3)); tag(im, 716, 452, "ESTADOS UNIDOS", q); tag(im, 274, 440, "POINT ROBERTS", q); tag(im, 480, 290, "PARALELO 49", ease((t - t0 - 1) / .3))
    if it.get("text"): tag(im, 560, 210, it["text"], ease((t - 1.6) / .3))
    return im


def autobus(it, t, w, h):
    im = grad(w, h, (140, 200, 232), (226, 238, 226)).copy(); d = ImageDraw.Draw(im); n = it.get("n", 4); v = 330
    for i in range(16):                                        # pinos al fondo
        x = (i * 74 - t * 90) % (w + 160) - 80; k = 150 + (i * 53) % 70
        d.polygon([(x - 34, 328), (x, 330 - k), (x + 34, 330)], fill=(62, 122, 92), outline=INK, width=4)
    d.rectangle((-10, 326, w + 10, h + 10), fill=(112, 172, 104), outline=INK, width=5); d.rectangle((-10, 372, w + 10, 470), fill=(88, 90, 102), outline=INK, width=5)
    for i in range(9): x = (i * 120 - t * v) % (w + 160) - 100; d.rectangle((x, 416, x + 62, 426), fill=(244, 232, 170))
    c = 0
    for i in range(n):                                         # barreras que quedan atrás
        x = 700 + i * 380 - t * v
        if x < 420: c += 1
        if -160 < x < w + 100:
            a = math.radians(-78 * ease((620 - x) / 130)); d.rectangle((x - 13, 240, x + 13, 372), fill=(236, 236, 240), outline=INK, width=5)
            X, Y = x - 150 * math.cos(a), 270 + 150 * math.sin(a); d.line((x, 270, X, Y), fill=INK, width=19); d.line((x, 270, X, Y), fill=RED, width=11)
            bandera(im, ("ca", "us")[i % 2], int(x), 240, 74, t); d = ImageDraw.Draw(im)
    b = 3 * math.sin(t * 17); x, y = 210, 268 + b               # autobús
    d.rounded_rectangle((x, y, x + 330, y + 140), 22, fill=(246, 190, 48), outline=INK, width=8); d.rounded_rectangle((x + 320, y + 66, x + 396, y + 140), 14, fill=(246, 190, 48), outline=INK, width=8)
    d.line((x + 8, y + 92, x + 320, y + 92), fill=INK, width=7)
    for i in range(4): d.rounded_rectangle((x + 20 + i * 74, y + 20, x + 78 + i * 74, y + 74), 8, fill=(206, 232, 244), outline=INK, width=6); X = x + 49 + i * 74; d.ellipse((X - 16, y + 34, X + 16, y + 66), fill=((238, 190, 160), (176, 122, 88))[i % 2], outline=INK, width=4); d.arc((X - 16, y + 32, X + 16, y + 62), 180, 360, fill=((92, 58, 38), (36, 28, 30), (206, 158, 74), (150, 70, 40))[i], width=9)
    d.text((x + 164, y + 116), "SCHOOL BUS", font=F(26, "Black"), fill=INK, anchor="mm")
    for X in (x + 70, x + 316):
        d.ellipse((X - 34, 384, X + 34, 452), fill=(44, 44, 54), outline=INK, width=6); r = t * 9
        d.ellipse((X - 15, 403, X + 15, 433), fill=(204, 206, 214), outline=INK, width=4); d.line((X, 418, X + 13 * math.cos(r), 418 + 13 * math.sin(r)), fill=INK, width=4)
    tag(im, 160, 44, f"FRONTERAS: {c}", ease((t - .2) / .3))
    if it.get("text"): tag(im, 600, 44, it["text"], ease((t - .8) / .3))
    return im


for _n in ("salto", "roberts", "autobus"):
    es.SC[_n] = globals()[_n]
