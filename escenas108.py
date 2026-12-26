"""Centésima octava tanda de escenas dibujadas para el motor v7; se registran solas en escenas.SC.

sadhill108   cementerio de película: círculo de piedra con tumbas alrededor; crece = se van clavando cruces     {"crece", "text"}
puente108    puente de madera sobre un río que salta por los aires                                            {"text"}
muelle108    muelle nevado con casas de colores y un barco cargando cajas de botellas                          {"text"}
sello108     sello de correos gigante con un volcán humeante; marca = matasellos                               {"marca", "text"}
"""
import math
import random
from PIL import ImageDraw

import escenas as es
from engine3 import F, ease, RED
from escenas import INK, grad, tag


def sadhill108(it, t, w, h):
    im = grad(w, h, (250, 200, 130), (252, 232, 190)).copy(); d = ImageDraw.Draw(im); d.ellipse((620, 40, 710, 130), fill=(255, 244, 200), outline=INK, width=5); d.polygon([(-10, 210), (150, 120), (330, 200), (520, 110), (700, 190), (w + 10, 130), (w + 10, 260), (-10, 260)], fill=(176, 130, 92), outline=INK, width=7); d.rectangle((-5, 226, w + 5, h + 5), fill=(206, 172, 104), outline=INK, width=7)
    pts = []
    for k, (rx, ry, n) in enumerate(((190, 62, 16), (280, 96, 24), (376, 136, 32), (470, 176, 40))): pts += [(415 + rx * math.cos(a), 350 + ry * math.sin(a), k) for a in (2 * math.pi * i / n + k * .11 for i in range(n))]
    pts = sorted([p for p in pts if 10 < p[0] < 830 and 244 < p[1] < 500], key=lambda p: p[1]); r = random.Random(4); orden = list(range(len(pts))); r.shuffle(orden)
    d.ellipse((295, 312, 535, 390), fill=(224, 200, 150), outline=INK, width=7); [d.ellipse((415 + 120 * math.cos(a) - 13, 351 + 39 * math.sin(a) - 9, 415 + 120 * math.cos(a) + 13, 351 + 39 * math.sin(a) + 9), fill=(186, 178, 166), outline=INK, width=4) for a in (i * math.pi / 9 for i in range(18))]
    for i, (x, y, k) in enumerate(pts):
        q = ease((t - .2 - 1.8 * orden[i] / len(pts)) / .25) if it.get("crece") else 1
        if q <= 0: continue
        z = .5 + (y - 244) / 330; H = 44 * z * q; d.ellipse((x - 17 * z, y - 5 * z, x + 17 * z, y + 7 * z), fill=(170, 132, 78)); d.rectangle((x - 4 * z, y - H, x + 4 * z, y), fill=(250, 244, 228), outline=INK, width=3 if z > .8 else 1); d.rectangle((x - 14 * z, y - H * .76, x + 14 * z, y - H * .76 + 8 * z), fill=(250, 244, 228), outline=INK, width=3 if z > .8 else 1)
    if it.get("text"): tag(im, w // 2, 462, it["text"], ease((t - .5) / .3))
    return im


def puente108(it, t, w, h):
    im = grad(w, h, (150, 204, 226), (240, 232, 204)).copy(); d = ImageDraw.Draw(im); d.polygon([(-10, 240), (160, 130), (330, 230), (540, 140), (w + 10, 250), (w + 10, 330), (-10, 330)], fill=(146, 160, 96), outline=INK, width=7); d.rectangle((-5, 300, w + 5, h + 5), fill=(76, 150, 180), outline=INK, width=6); [d.arc(((i * 120 + t * 40) % 960 - 80, 400 + (i % 3) * 30, (i * 120 + t * 40) % 960, 424 + (i % 3) * 30), 200, 340, fill=(230, 244, 250), width=5) for i in range(8)]; [d.polygon(p, fill=(198, 166, 104), outline=INK, width=8) for p in ([(-10, 270), (120, 270), (170, 510), (-10, 510)], [(w + 10, 270), (720, 270), (670, 510), (w + 10, 510)])]
    b = max(0, t - 1.1); r = random.Random(7)
    for i in range(24):
        x0 = 126 + i * 25; vx, vy = r.uniform(-160, 160), r.uniform(-420, -220); x, y = x0 + vx * b, 262 + vy * b + 420 * b * b; a = r.uniform(-6, 6) * b; c, s = math.cos(a), math.sin(a)
        d.polygon([(x + p * c - q * s, y + p * s + q * c) for p, q in ((-12, -9), (12, -9), (12, 9), (-12, 9))], fill=(176, 122, 72), outline=INK, width=4)
        if i % 4 == 2: yy = 270 + vy * .7 * b + 420 * b * b; d.polygon([(x - 8, yy), (x + 8, yy), (x + 12 + 60 * a, yy + 150), (x - 12 + 60 * a, yy + 150)], fill=(150, 100, 60), outline=INK, width=5)
    if 0 < b < 1.6: k = min(1, b * 3); f = max(0, 1 - b / 1.6); R = 190 * k; [(d.ellipse((420 + R * .8 * math.cos(a) - 70 * f, 270 + R * .5 * math.sin(a) - 70 * f, 420 + R * .8 * math.cos(a) + 70 * f, 270 + R * .5 * math.sin(a) + 70 * f), fill=c, outline=INK, width=5)) for c, q in (((150, 140, 136), 0), ((255, 176, 70), .5)) for a in (q + i * math.pi / 4 for i in range(8))]; d.ellipse((420 - 170 * k * f, 270 - 115 * k * f, 420 + 170 * k * f, 270 + 115 * k * f), fill=(255, 176, 70)); d.ellipse((420 - 110 * k * f, 270 - 76 * k * f, 420 + 110 * k * f, 270 + 76 * k * f), fill=(255, 236, 160))
    if it.get("text"): tag(im, w // 2, 462, it["text"], ease((t - .5) / .3))
    return im


def muelle108(it, t, w, h):
    im = grad(w, h, (130, 160, 196), (222, 232, 240)).copy(); d = ImageDraw.Draw(im); d.polygon([(-10, 230), (150, 120), (340, 210), (520, 130), (w + 10, 240), (w + 10, 320), (-10, 320)], fill=(214, 224, 232), outline=INK, width=7)
    for i, c in enumerate(((214, 84, 68), (246, 196, 84), (92, 148, 184), (120, 168, 104))): x = 20 + i * 108; d.rectangle((x, 200, x + 94, 340), fill=c, outline=INK, width=7); d.polygon([(x - 8, 204), (x + 102, 204), (x + 47, 150)], fill=(248, 250, 252), outline=INK, width=7); [d.rectangle((x + q, 224, x + q + 24, 254), fill=(255, 236, 170), outline=INK, width=4) for q in (14, 56)]; d.rectangle((x + 32, 284, x + 62, 340), fill=(92, 66, 54), outline=INK, width=5)
    d.rectangle((-5, 380, w + 5, h + 5), fill=(52, 104, 140), outline=INK, width=6); d.rectangle((-5, 336, 470, 400), fill=(170, 128, 86), outline=INK, width=8); [d.rectangle((x, 400, x + 22, 510), fill=(122, 88, 60), outline=INK, width=5) for x in (40, 190, 340, 440)]
    y = 5 * math.sin(t * 2); d.polygon([(500, 350 + y), (835, 350 + y), (800, 440 + y), (540, 440 + y)], fill=(60, 66, 82), outline=INK, width=9); d.rectangle((690, 268 + y, 790, 350 + y), fill=(246, 240, 226), outline=INK, width=7); d.rectangle((722, 212 + y, 756, 268 + y), fill=(206, 62, 56), outline=INK, width=6); [d.ellipse((740 + 26 * q - 16 - 16 * q, 196 - 90 * q - 14 * q + y, 740 + 26 * q + 16 + 16 * q, 220 - 90 * q + 14 * q + y), fill=(236, 238, 242)) for q in ((t * .5 + i / 3) % 1 for i in range(3))]

    def caja(x, y): d.rectangle((x - 34, y - 48, x + 34, y), fill=(216, 170, 106), outline=INK, width=6); [(d.rectangle((x + q - 7, y - 66, x + q + 7, y - 44), fill=(60, 120, 80), outline=INK, width=4)) for q in (-20, 0, 20)]; d.line((x - 30, y - 24, x + 30, y - 24), fill=(150, 108, 62), width=4)
    [caja(x, yy) for x, yy in ((56, 344), (130, 344), (93, 278))]; [caja(x, 352 + y) for x in (560, 634)]
    q = (t * .45) % 1; caja(230 + 370 * q, 340 - 150 * math.sin(math.pi * q) - 60 * q)
    for i in range(24): x, yy = (i * 91 + t * 20) % 850, (i * 67 + t * 60) % 500; d.ellipse((x - 4, yy - 4, x + 4, yy + 4), fill=(255, 255, 255))
    if it.get("text"): tag(im, 236, 462, it["text"], ease((t - .5) / .3))
    return im


def sello108(it, t, w, h):
    im = grad(w, h, (150, 110, 78), (118, 82, 58)).copy(); d = ImageDraw.Draw(im); [d.line((0, y, w, y + 20), fill=(134, 96, 66), width=5) for y in range(30, 520, 70)]; k = ease(t / .35); X0, Y0, X1, Y1 = 170, 34, 670, 432; d.rectangle((X0 + 12, Y0 + 14, X1 + 12, Y1 + 14), fill=(84, 56, 40)); d.rectangle((X0, Y0, X1, Y1), fill=(252, 246, 228), outline=INK, width=6)
    for x in range(X0 + 10, X1, 32): [d.ellipse((x - 9, y - 9, x + 9, y + 9), fill=(136, 98, 70)) for y in (Y0, Y1)]
    for y in range(Y0 + 14, Y1, 32): [d.ellipse((x - 9, y - 9, x + 9, y + 9), fill=(136, 98, 70)) for x in (X0, X1)]
    d.rectangle((X0 + 34, Y0 + 34, X1 - 34, Y1 - 34), fill=(176, 208, 214), outline=INK, width=6); d.rectangle((X0 + 37, 316, X1 - 37, Y1 - 37), fill=(92, 150, 166)); d.line((X0 + 34, 316, X1 - 34, 316), fill=INK, width=5); d.polygon([(250, 318), (390, 158), (452, 158), (590, 318)], fill=(150, 98, 82), outline=INK, width=8); d.polygon([(372, 180), (390, 158), (452, 158), (470, 178), (446, 196), (424, 178), (400, 198)], fill=(226, 92, 60), outline=INK, width=5)
    for i in range(5): q = (t * .35 + i / 5) % 1; r = 12 + 26 * q; x, y = 420 + 66 * q + 6 * math.sin(t * 3 + i), 150 - 66 * q; d.ellipse((x - r, max(y - r, Y0 + 40), x + r, y + r), fill=(226, 222, 218), outline=INK, width=4)
    d.text((420, 362), "NICARAGUA", font=F(44, "Black"), fill=(252, 246, 228), anchor="mm", stroke_width=4, stroke_fill=INK)
    if it.get("marca"):
        q = ease((t - 1.0) / .2)
        if q > 0: [d.ellipse((580 - r, 110 - r, 580 + r, 110 + r), outline=RED, width=7) for r in (int(70 * (1.6 - .6 * q)), int(48 * (1.6 - .6 * q)))]; d.text((580, 110), "1902", font=F(30, "Black"), fill=RED, anchor="mm")
    if it.get("text"): tag(im, w // 2, 466, it["text"], ease((t - .5) / .3))
    return im


es.SC.update(sadhill108=sadhill108, puente108=puente108, muelle108=muelle108, sello108=sello108)
