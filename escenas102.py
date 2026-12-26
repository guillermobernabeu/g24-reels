"""Centésima segunda tanda de escenas dibujadas para el motor v7; se registran solas en escenas.SC.

cupon102    vendedor con bastón y gafas oscuras que ofrece una tira de cupones; el número del cupón se puede fijar    {"num", "text"}
monte102    montaña nevada partida por la frontera entre Noruega y Finlandia; con «mueve», la línea pasa la cumbre     {"mueve": bool, "lazo": bool, "text"}
relojes102  tres relojes: el de pilas va en hora y el horno y el despertador se retrasan                               {"text"}
red102      torres eléctricas unidas por cables, con la luz que pasa y una bombilla que baja de fuerza                 {"text"}
"""
import math
from PIL import ImageDraw

import escenas as es
from engine3 import F, ease, RED
from escenas import INK, grad, tag
from escenas2 import _flag

PIEL = (238, 194, 158)


def cupon102(it, t, w, h):
    im = grad(w, h, (206, 220, 226), (236, 230, 216)).copy(); d = ImageDraw.Draw(im); d.rectangle((-5, 60, w + 5, 400), fill=(222, 206, 180)); [d.line((x, y, x + 60, y), fill=(202, 184, 158), width=5) for x, y in ((30, 110), (560, 90), (700, 340), (60, 330), (420, 80))]; d.rectangle((-5, 398, w + 5, h + 5), fill=(156, 150, 148), outline=INK, width=7)
    d.rectangle((40, 130, 190, 300), fill=(120, 168, 190), outline=INK, width=8); d.line((115, 130, 115, 300), fill=INK, width=6); d.line((40, 215, 190, 215), fill=INK, width=6)
    x, y = 330, 440; b = 3 * math.sin(t * 2.2); d.rounded_rectangle((x - 74, y - 220 + b, x + 74, y), 26, fill=(74, 82, 104), outline=INK, width=8); d.polygon([(x - 26, y - 220 + b), (x + 26, y - 220 + b), (x, y - 150 + b)], fill=(244, 240, 232), outline=INK, width=5); d.ellipse((x - 58, y - 352 + b, x + 58, y - 214 + b), fill=PIEL, outline=INK, width=8); d.pieslice((x - 66, y - 372 + b, x + 66, y - 246 + b), 180, 360, fill=(96, 84, 78), outline=INK, width=7); d.rounded_rectangle((x - 70, y - 316 + b, x + 84, y - 300 + b), 8, fill=(76, 66, 62), outline=INK, width=5)
    [d.ellipse((x + q - 22, y - 298 + b, x + q + 22, y - 262 + b), fill=(34, 34, 42), outline=INK, width=4) for q in (-24, 24)]; d.line((x - 4, y - 282 + b, x + 4, y - 282 + b), fill=INK, width=5); d.arc((x - 20, y - 256 + b, x + 20, y - 230 + b), 20, 160, fill=INK, width=5)
    d.line((x - 62, y - 180 + b, x - 112, y - 116, x - 100, y - 96), fill=INK, width=34, joint="curve"); d.line((x - 62, y - 180 + b, x - 112, y - 116, x - 100, y - 96), fill=(74, 82, 104), width=20, joint="curve"); d.line((x - 104, y - 96, x - 140, y + 20), fill=INK, width=14); d.line((x - 104, y - 96, x - 140, y + 20), fill=(250, 250, 250), width=6); d.ellipse((x - 120, y - 112, x - 86, y - 78), fill=PIEL, outline=INK, width=5)
    d.line((x + 62, y - 180 + b, x + 116, y - 150 + b, x + 150, y - 196 + b), fill=INK, width=34, joint="curve"); d.line((x + 62, y - 180 + b, x + 116, y - 150 + b, x + 150, y - 196 + b), fill=(74, 82, 104), width=20, joint="curve")
    n = str(it.get("num") or "922"); f = F(46, "Black")
    for i in range(3): X, Y = 496, 96 + i * 100 + b + 4 * math.sin(t * 2 + i); d.rectangle((X, Y, X + 250, Y + 94), fill=((252, 244, 222), (236, 246, 226), (250, 228, 224))[i], outline=INK, width=7); d.text((X + 125, Y + 34), n, font=f, fill=INK, anchor="mm"); d.text((X + 125, Y + 72), "PROCIEGOS", font=F(20, "Black"), fill=RED, anchor="mm")
    d.ellipse((x + 134, y - 220 + b, x + 174, y - 180 + b), fill=PIEL, outline=INK, width=5)
    if it.get("text"): tag(im, w // 2, 460, it["text"], ease((t - .5) / .3))
    return im


def monte102(it, t, w, h):
    im = grad(w, h, (150, 196, 228), (232, 242, 246)).copy(); d = ImageDraw.Draw(im); d.polygon([(-10, 330), (120, 230), (250, 320), (640, 330), (760, 220), (w + 10, 300), (w + 10, h + 5), (-10, h + 5)], fill=(150, 170, 178), outline=INK, width=6)
    m = [(60, 430), (170, 300), (270, 190), (370, 92), (420, 66), (480, 104), (590, 230), (700, 340), (790, 430)]; d.polygon(m, fill=(128, 132, 142)); d.polygon([(270, 190), (370, 92), (420, 66), (480, 104), (560, 196), (520, 214), (484, 190), (440, 226), (400, 190), (350, 224), (314, 192)], fill=(250, 252, 254)); d.line(m, fill=INK, width=10, joint="curve"); d.rectangle((-5, 426, w + 5, h + 5), fill=(120, 154, 112), outline=INK, width=7)
    k = ease((t - 1.0) / 1.4) if it.get("mueve") else 0; X = 540 - 200 * k; yy = lambda q: next((a[1] + (b[1] - a[1]) * (q - a[0]) / (b[0] - a[0]) for a, b in zip(m, m[1:]) if a[0] <= q <= b[0]), 426)
    Y = yy(X); q = Y
    while q < 426: d.line((X, q, X, min(426, q + 18)), fill=RED, width=9); q += 30
    for c, x in (("no", 170), ("fi", 700)): g = _flag(c, 130, 88); d.line((x - 65, 150, x - 65, 300), fill=INK, width=9); im.paste(g, (x - 65, 150), g if g.mode == "RGBA" else None); d = ImageDraw.Draw(im); d.rectangle((x - 65, 150, x - 65 + g.width, 150 + g.height), outline=INK, width=6)
    if it.get("lazo"): j = ease((t - .8) / .5); a = 58 * j; (d.polygon([(420, 58), (420 - a, 58 - a * .6), (420 - a, 58 + a * .5)], fill=RED, outline=INK, width=5), d.polygon([(420, 58), (420 + a, 58 - a * .6), (420 + a, 58 + a * .5)], fill=RED, outline=INK, width=5), d.ellipse((406, 44, 434, 72), fill=RED, outline=INK, width=5)) if j > .05 else None
    else: d.line((420, 66, 420, 26), fill=INK, width=7); d.ellipse((410, 16, 430, 36), fill=(250, 206, 100), outline=INK, width=4)
    if it.get("text"): tag(im, w // 2, 460, it["text"], ease((t - .5) / .3))
    return im


def relojes102(it, t, w, h):
    im = grad(w, h, (232, 214, 190), (214, 190, 164)).copy(); d = ImageDraw.Draw(im); d.rectangle((-5, 390, w + 5, h + 5), fill=(156, 112, 82), outline=INK, width=8); k = ease((t - .6) / 1.6); m = int(round(6 * k)); f = F(58, "Black")
    x, y = 170, 190; d.ellipse((x - 104, y - 104, x + 104, y + 104), fill=(252, 250, 244), outline=INK, width=11); [d.line((x + 82 * math.cos(a), y + 82 * math.sin(a), x + 94 * math.cos(a), y + 94 * math.sin(a)), fill=INK, width=6) for a in (i * math.pi / 6 for i in range(12))]; d.line((x, y, x - 52 * math.sin(math.pi / 3), y - 52 * .5), fill=INK, width=12); d.line((x, y, x, y - 78), fill=INK, width=8); a = t * math.pi / 30 * 6; d.line((x, y, x + 76 * math.sin(a), y - 76 * math.cos(a)), fill=RED, width=4); d.ellipse((x - 9, y - 9, x + 9, y + 9), fill=INK); tag(im, x, 336, "De pilas", 1); d = ImageDraw.Draw(im)
    s = "10:00" if m == 0 else "09:%02d" % (60 - m)
    d.rounded_rectangle((310, 70, 560, 392), 16, fill=(196, 202, 210), outline=INK, width=9); d.rectangle((336, 92, 534, 162), fill=(30, 40, 44), outline=INK, width=6); d.text((435, 127), s, font=f, fill=(120, 246, 150), anchor="mm"); d.rounded_rectangle((336, 192, 534, 366), 12, fill=(72, 66, 74), outline=INK, width=8); d.line((352, 214, 518, 214), fill=(236, 240, 244), width=10); d.ellipse((394, 262, 476, 334), fill=(222, 160, 84), outline=INK, width=6)
    d.rounded_rectangle((610, 262, 810, 392), 22, fill=(84, 92, 130), outline=INK, width=9); d.rectangle((632, 286, 788, 352), fill=(34, 24, 28), outline=INK, width=6); d.text((710, 320), s, font=F(50, "Black"), fill=(255, 100, 84), anchor="mm"); d.line((806, 366, 832, 366, 832, 230), fill=INK, width=8); [d.rectangle((q, 374, q + 24, 384), fill=(210, 214, 230)) for q in (650, 698, 746)]
    if m: tag(im, 710, 224, "-%d min" % m, 1)
    if it.get("text"): tag(im, w // 2, 460, it["text"], ease((t - .5) / .3))
    return im


def red102(it, t, w, h):
    im = grad(w, h, (70, 86, 128), (220, 176, 150)).copy(); d = ImageDraw.Draw(im); d.polygon([(-10, 400), (200, 340), (430, 396), (640, 344), (w + 10, 390), (w + 10, h + 5), (-10, h + 5)], fill=(74, 96, 84), outline=INK, width=7); T = [(90, 392, 1), (330, 392, .9), (560, 384, .8)]
    for x, y, z in T: H = 300 * z; d.line((x - 44 * z, y, x, y - H, x + 44 * z, y), fill=INK, width=10, joint="curve"); [d.line((x - 44 * z * (1 - q), y - H * q, x + 44 * z * (1 - q - .18), y - H * (q + .18)), fill=INK, width=5) for q in (.1, .3, .5)]; [d.line((x - r * z, y - H * q, x + r * z, y - H * q), fill=INK, width=9) for r, q in ((70, .66), (54, .84))]
    P = [[(x + v * 66 * z, y - 300 * z * .66) for x, y, z in T] + [(720, 214)] for v in (-1, 1)]
    for L in P:
        for (a, b), (c, e) in zip(L, L[1:]): d.line([(a + (c - a) * q / 12, b + (e - b) * q / 12 + 36 * math.sin(math.pi * q / 12)) for q in range(13)], fill=INK, width=5)
    for i in range(5): q = (t * .32 + i / 5) % 1 * 3; j = int(q); u = q - j; L = P[i % 2]; (a, b), (c, e) = L[min(j, 2)], L[min(j, 2) + 1]; X, Y = a + (c - a) * u, b + (e - b) * u + 36 * math.sin(math.pi * u); d.ellipse((X - 9, Y - 9, X + 9, Y + 9), fill=(255, 226, 110), outline=INK, width=4)
    k = .72 + .28 * math.cos(t * 1.8); R = int(88 * k); d.ellipse((720 - R, 262 - R, 720 + R, 262 + R), fill=(236, 200, 140)); d.ellipse((672, 214, 768, 310), fill=(255, int(210 + 30 * k), int(80 + 60 * k)), outline=INK, width=8); d.rectangle((696, 304, 744, 344), fill=(180, 186, 196), outline=INK, width=6); d.line((696, 322, 744, 322), fill=INK, width=4); d.line((702, 262, 712, 282, 720, 258, 728, 282, 738, 262), fill=INK, width=5, joint="curve")
    if it.get("text"): tag(im, w // 2, 460, it["text"], ease((t - .5) / .3))
    return im


es.SC.update(cupon102=cupon102, monte102=monte102, relojes102=relojes102, red102=red102)
