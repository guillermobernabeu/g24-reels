"""Nonagésima cuarta tanda de escenas dibujadas para el motor v7; se registran solas en escenas.SC.

guano94    islote con aves que lo van cubriendo de blanco; con banderas, clavadas a los lados       {"flags": [a, b], "text"}
venecia94  canal con góndola y un palacio con el cartel del festival                               {"cartel": str, "text"}
tijera94   tira de película que pasa y unas tijeras que cortan un trozo                             {"corta": seg, "text"}
vias94     dos vías de distinto ancho con su locomotora, vistas de frente                          {"na", "nb", "text"}
corte94    tren que llega a la frontera, donde la vía cambia de ancho, y se para                    {"text"}
"""
import functools, math
from PIL import Image, ImageDraw

import escenas as es
from engine3 import F, ease, RED
from escenas import INK, S, grad, tag
from escenas2 import _flag
from escenas6 import _tr

PIEL = (238, 194, 158)


def _ave(d, x, y, a, m=1.0):
    d.polygon([(x - 6 * m, y), (x - 44 * m, y - 26 * m * a), (x - 60 * m, y - 12 * m * a), (x, y + 10 * m), (x + 60 * m, y - 12 * m * a), (x + 44 * m, y - 26 * m * a), (x + 6 * m, y)], fill=(252, 252, 250), outline=INK, width=4); d.ellipse((x - 13 * m, y - 8 * m, x + 13 * m, y + 16 * m), fill=(252, 252, 250), outline=INK, width=4)


def guano94(it, t, w, h):
    im = grad(w, h, (134, 196, 228), (222, 238, 240)).copy(); d = ImageDraw.Draw(im); d.rectangle((-5, 356, w + 5, h + 5), fill=(58, 128, 168), outline=INK, width=6); [d.arc((x + 14 * math.sin(t * 2 + x), y, x + 70 + 14 * math.sin(t * 2 + x), y + 20), 200, 340, fill=(176, 214, 232), width=5) for x, y in ((40, 420), (700, 410), (150, 470), (600, 474), (380, 480))]
    T = [(150, 400), (182, 272), (250, 250), (310, 224), (430, 214), (540, 226), (620, 256), (660, 300), (694, 400)]; d.polygon(T, fill=(152, 142, 130), outline=INK, width=8); k = min(1, .35 + t * .16)
    d.polygon([(182, 272), (250, 250), (310, 224), (430, 214), (540, 226), (620, 256), (656, 296)] + [(640 - i * 38, 262 + (74 if i % 2 else 34) * k + 14 * math.sin(i * 1.7)) for i in range(12)], fill=(250, 250, 244), outline=INK, width=6)
    for i in range(5):
        x = ((i * 210 + t * (70 + 12 * (i % 3))) % 1060) - 110; y = 66 + (i * 47) % 96; _ave(d, x, y, math.sin(t * 9 + i * 2), .9); u = (t * .9 + i * .37) % 1
        if 180 < x < 640: d.ellipse((x - 5, y + 20 + 130 * u, x + 5, y + 36 + 130 * u), fill=(250, 250, 244), outline=INK, width=3)
    for i, c in enumerate(it.get("flags", [])): k = ease((t - .5 - .7 * i) / .35); x = (250, 536)[i]; y = 74 - 160 * (1 - k); g = _flag(c, 108, 70); d.rectangle((x - 9, y, x, y + 180), fill=(120, 84, 58), outline=INK, width=4); im.paste(g, (x, int(y + 4))) if k > 0 else None; d = ImageDraw.Draw(im); d.rectangle((x, y + 4, x + g.width, y + 4 + g.height), outline=INK, width=5) if k > 0 else None
    if it.get("text"): tag(im, w // 2, 446, it["text"], ease((t - .5) / .3))
    return im


@functools.lru_cache(None)
def _gondola():
    def f(d, s):
        p, R, E = _tr(s, d); p([(10, 40), (28, 30), (54, 96), (120, 118), (330, 118), (396, 92), (416, 20), (434, 24), (424, 112), (350, 156), (100, 156), (40, 122)], (42, 40, 52), 6); p([(20, 26), (52, 22), (52, 32), (30, 42)], (226, 188, 92), 4); R(170, 84, 270, 120, RED, 6)
        R(350, 30, 372, 100, (40, 44, 62), 6); d.rounded_rectangle([v * s for v in (340, -30 + 4, 384, 50)], 12 * s, fill=(250, 248, 242), outline=INK, width=int(6 * s)); [d.line([v * s for v in (343, y, 381, y)], fill=(60, 90, 160), width=int(5 * s)) for y in (-10, 6, 22, 38)]
    return S(446, 164, f)


def venecia94(it, t, w, h):
    im = grad(w, h, (250, 206, 150), (252, 232, 200)).copy(); d = ImageDraw.Draw(im)
    for x, a, b, c in ((-20, 170, 250, (222, 150, 116)), (150, 340, 300, (244, 222, 186)), (490, 170, 236, (206, 128, 104)), (660, 200, 286, (236, 196, 150))):
        y = 360 - b; d.rectangle((x, y, x + a, 366), fill=c, outline=INK, width=7); n = 4 if a > 300 else 2
        for i in range(n):
            for r in range(2): u = x + a * (i + .5) / n; v = y + 40 + r * 104; d.rectangle((u - 19, v + 18, u + 19, v + 72), fill=(92, 112, 132), outline=INK, width=5); d.pieslice((u - 19, v - 4, u + 19, v + 40), 180, 360, fill=(92, 112, 132), outline=INK, width=5)
    d.rectangle((-5, 360, w + 5, h + 5), fill=(74, 142, 152), outline=INK, width=6); [d.arc((x + 12 * math.sin(t * 2 + x), y, x + 80 + 12 * math.sin(t * 2 + x), y + 18), 200, 340, fill=(180, 220, 220), width=5) for x, y in ((40, 380), (640, 384), (300, 470), (720, 460))]
    for x in (96, 726): d.rectangle((x, 290, x + 18, 440), fill=(250, 246, 236), outline=INK, width=4); [d.polygon([(x + 2, 300 + i * 34), (x + 16, 310 + i * 34), (x + 16, 326 + i * 34), (x + 2, 316 + i * 34)], fill=RED) for i in range(4)]
    k = ease((t - .3) / .4); d.rounded_rectangle((170, 66 - 170 * (1 - k), 470, 138 - 170 * (1 - k)), 12, fill=(46, 44, 60), outline=(226, 188, 92), width=7); d.text((320, 102 - 170 * (1 - k)), it.get("cartel", "FESTIVAL DE CINE"), font=F(27 if len(it.get("cartel", "")) < 18 else 23, "Black"), fill=(250, 240, 210), anchor="mm")
    g = _gondola(); x = -360 + (t * 74 + 420) % 1240; y = 282 + 5 * math.sin(t * 2); im.paste(g, (int(x), int(y)), g); d = ImageDraw.Draw(im); X, Y = x + 362, y + 2; d.ellipse((X - 20, Y - 38, X + 20, Y + 4), fill=PIEL, outline=INK, width=5); d.rectangle((X - 30, Y - 30, X + 30, Y - 21), fill=(236, 206, 130), outline=INK, width=4); d.rectangle((X - 18, Y - 45, X + 18, Y - 28), fill=(236, 206, 130), outline=INK, width=4); d.line((X - 8, Y + 34, X + 60, Y + 170), fill=INK, width=10)
    if it.get("text"): tag(im, w // 2, 456, it["text"], ease((t - .5) / .3))
    return im


def tijera94(it, t, w, h):
    im = grad(w, h, (128, 96, 88), (92, 70, 72)).copy(); d = ImageDraw.Draw(im); s = it.get("corta", 1.0); k = ease((t - s) / .5); o = 0 if t < s else 46 * k; m = 46 * min(t, s)
    def tira(x0, x1, dy):
        d.rectangle((x0, 150 + dy, x1, 340 + dy), fill=(34, 32, 42), outline=INK, width=6)
        for i in range(-2, 14):
            X = i * 128 - m % 128
            if X + 108 > x0 + 12 and X < x1 - 12: d.rectangle((max(X, x0 + 5), 184 + dy, min(X + 108, x1 - 5), 306 + dy), fill=((214, 206, 190), (190, 196, 204), (222, 198, 170))[i % 3])
        [d.rectangle((q * 32 - m % 32, y + dy, q * 32 - m % 32 + 16, y + 13 + dy), fill=(228, 224, 214)) for q in range(-1, 28) for y in (159, 318) if q * 32 - m % 32 > x0 + 4 and q * 32 - m % 32 + 16 < x1 - 4]
    tira(-20, 330 - o * .4, 0); tira(510 + o * .4, w + 20, 0); u = max(0, t - s - .35); dy = 420 * u * u if k > 0 else 0; dy < 400 and tira(330, 510, dy)
    a = .42 * (1 - k) + .05 if t < s + .5 else .3 + .06 * math.sin(t * 4)
    for sg in (-1, 1):
        cx, cy = 420, 120; r = lambda u, v, g=sg * a: (cx + u * math.sin(g) + v * math.cos(g), cy + u * math.cos(g) - v * math.sin(g)); d.polygon([r(-10, -13), r(150, -13 if sg > 0 else -2), r(186, 0), r(150, 2 if sg > 0 else 13), r(-10, 13)], fill=(206, 212, 222), outline=INK, width=6); e = r(-56, 0); d.ellipse((e[0] - 34, e[1] - 40, e[0] + 34, e[1] + 40), outline=INK, width=26); d.ellipse((e[0] - 29, e[1] - 35, e[0] + 29, e[1] + 35), outline=RED, width=15)
    d.ellipse((408, 108, 432, 132), fill=(120, 126, 138), outline=INK, width=5)
    if it.get("text"): tag(im, w // 2, 446, it["text"], ease((t - .5) / .3))
    return im


def _loco(d, cx, y, g, c, m):
    d.rectangle((cx - g / 2 - 24, y - 44 * m, cx + g / 2 + 24, y - 20 * m), fill=RED, outline=INK, width=6); r = g * .5; d.ellipse((cx - r, y - 44 * m - 2 * r + 14, cx + r, y - 30 * m), fill=c, outline=INK, width=8); d.ellipse((cx - r * .66, y - 37 * m - 1.62 * r + 7, cx + r * .66, y - 37 * m - .3 * r + 7), fill=(70, 74, 90), outline=INK, width=5); d.rectangle((cx - 17, y - 44 * m - 2 * r - 34, cx + 17, y - 44 * m - 2 * r + 22), fill=(52, 54, 66), outline=INK, width=6); d.ellipse((cx - 14, y - 44 * m - r * 2 + 30, cx + 14, y - 44 * m - r * 2 + 58), fill=(250, 226, 130), outline=INK, width=4)
    for q in (-1, 1): X = cx + q * g / 2; d.rectangle((X - 10, y - 52 * m, X + 10, y), fill=(120, 126, 138), outline=INK, width=5); d.rectangle((X - 14, y, X + 14, y + 12), fill=(176, 182, 194), outline=INK, width=4)
    d.rectangle((cx - g / 2 - 44, y + 12, cx + g / 2 + 44, y + 32), fill=(140, 96, 64), outline=INK, width=5)


def vias94(it, t, w, h):
    im = grad(w, h, (250, 224, 180), (252, 240, 216)).copy(); d = ImageDraw.Draw(im); d.rectangle((-5, 352, w + 5, h + 5), fill=(196, 176, 150), outline=INK, width=6)
    for cx, g, c, n, i in ((220, 172, (74, 112, 168), it.get("na", "EUROPA"), 0), (620, 200, (92, 128, 88), it.get("nb", "ESPAÑA"), 1)):
        _loco(d, cx, 352 + 2 * math.sin(t * 14 + i), g, c, 1.0); k = ease((t - .5 - i * .5) / .4); [d.ellipse((cx - 14 - 12 * u + 20 * u, 92 - 90 * u, cx + 14 + 24 * u, 120 - 90 * u + 20 * u), fill=(236, 236, 238), outline=INK, width=4) for u in ((t * .6 + i * .3) % 1,)]
        d.line((cx - g / 2 * k, 412, cx + g / 2 * k, 412), fill=RED, width=9)
        if k > .5: [d.line((cx + q * g / 2 * k, 398, cx + q * g / 2 * k, 426), fill=RED, width=9) for q in (-1, 1)]
        tag(im, cx, 434, n, k)
    if it.get("text"): tag(im, w // 2, 20, it["text"], 1)
    return im


def corte94(it, t, w, h):
    im = grad(w, h, (160, 206, 230), (232, 238, 226)).copy(); d = ImageDraw.Draw(im); d.polygon([(-5, 300), (120, 170), (260, 280), (420, 120), (600, 290), (730, 190), (w + 5, 290), (w + 5, 360), (-5, 360)], fill=(150, 168, 158), outline=INK, width=6); d.rectangle((-5, 336, w + 5, h + 5), fill=(170, 184, 128), outline=INK, width=6); x = 470
    for a, b, y0, y1 in ((-10, x, 382, 418), (x + 14, w + 10, 368, 432)): [d.rectangle((q, y0 - 10, q + 15, y1 + 14), fill=(140, 96, 64), outline=INK, width=4) for q in range(int(a) + 8, int(b) - 10, 44)]; [d.line((a, y, b, y), fill=INK, width=13) or d.line((a, y, b, y), fill=(184, 190, 202), width=6) for y in (y0, y1)]
    k = ease(t / 1.4); X = -420 + 420 * k + (3 * math.sin(t * 20) if k < 1 else 0)
    for i in range(2): u = X + 20 + i * 212; d.rounded_rectangle((u, 236, u + 200, 380), 14, fill=(62, 104, 160), outline=INK, width=7); [d.rectangle((u + 18 + q * 58, 264, u + 62 + q * 58, 308), fill=(214, 232, 240), outline=INK, width=5) for q in range(3)]; d.rectangle((u + 2, 330, u + 198, 342), fill=(250, 220, 110)); [d.ellipse((u + q - 22, 366, u + q + 22, 410), fill=(60, 60, 72), outline=INK, width=6) for q in (44, 156)]
    d.rectangle((x - 4, 130, x + 12, 380), fill=(120, 126, 138), outline=INK, width=5); d.rounded_rectangle((x - 78, 66, x + 86, 136), 10, fill=RED, outline=INK, width=7); d.text((x + 4, 101), "FRONTERA", font=F(27, "Black"), fill=(255, 255, 255), anchor="mm"); g = _flag("fr", 90, 60); im.paste(g, (110, 40)); g = _flag("es", 90, 60); im.paste(g, (666, 40)); d = ImageDraw.Draw(im); [d.rectangle((q, 40, q + g.width, 40 + g.height), outline=INK, width=5) for q in (110, 666)]
    if k >= 1 and int(t * 3) % 2: d.text((x + 80, 250), "!", font=F(110, "Black"), fill=RED, stroke_width=6, stroke_fill=INK, anchor="mm")
    if it.get("text"): tag(im, w // 2, 454, it["text"], ease((t - .5) / .3))
    return im


es.SC.update(guano94=guano94, venecia94=venecia94, tijera94=tijera94, vias94=vias94, corte94=corte94)
