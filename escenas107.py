"""Centésima séptima tanda de escenas dibujadas para el motor v7; se registran solas en escenas.SC.

polo107      base antártica con pingüinos y una cuna con un bebé abrigado                                    {"flag", "text"}
palacio107   palacio en la playa y barcos de guerra enfrente, con un reloj que cuenta los minutos            {"min": int, "text"}
basilica107  basílica enorme en medio del campo, con cúpula, torres y un muro alto                           {"text"}
santo107     hornacina con un muñeco y una aureola dorada que gira                                           {"who", "text"}
"""
import math
from PIL import ImageDraw

import escenas as es
import munecos as mu
from engine3 import F, ease, RED
from escenas import INK, grad, tag
from escenas2 import _flag

PIEL = (240, 200, 168)
ORO = (250, 206, 100)


def _pinguino(d, x, y, k, a):
    d.ellipse((x - 26 * k + a, y - 74 * k, x + 26 * k + a, y), fill=(44, 46, 58), outline=INK, width=5); d.ellipse((x - 16 * k + a, y - 58 * k, x + 16 * k + a, y - 4 * k), fill=(250, 250, 250)); d.ellipse((x - 19 * k + a, y - 104 * k, x + 19 * k + a, y - 64 * k), fill=(44, 46, 58), outline=INK, width=5); [d.ellipse((x + q * k + a - 4, y - 92 * k, x + q * k + a + 4, y - 84 * k), fill=(250, 250, 250)) for q in (-7, 7)]; d.polygon([(x - 6 * k + a, y - 82 * k), (x + 6 * k + a, y - 82 * k), (x + a, y - 70 * k)], fill=(248, 176, 70), outline=INK, width=3); [d.ellipse((x + q * k - 10 * k, y - 8 * k, x + q * k + 10 * k, y + 4 * k), fill=(248, 176, 70), outline=INK, width=4) for q in (-11, 11)]


def polo107(it, t, w, h):
    im = grad(w, h, (140, 190, 224), (232, 242, 248)).copy(); d = ImageDraw.Draw(im); d.polygon([(-10, 300), (110, 170), (230, 270), (400, 130), (560, 260), (700, 160), (w + 10, 280), (w + 10, 400), (-10, 400)], fill=(214, 230, 242), outline=INK, width=6); d.rectangle((-5, 340, w + 5, h + 5), fill=(246, 250, 253), outline=INK, width=7)
    d.rectangle((70, 200, 340, 350), fill=(214, 78, 62), outline=INK, width=9); d.polygon([(46, 204), (364, 204), (320, 140), (90, 140)], fill=(170, 56, 48), outline=INK, width=9); d.rectangle((106, 236, 170, 292), fill=(255, 232, 160), outline=INK, width=7); d.rectangle((224, 236, 296, 350), fill=(120, 76, 54), outline=INK, width=7); [d.rectangle((60 + i * 74, 196, 100 + i * 74, 210), fill=(250, 252, 254), outline=INK, width=3) for i in range(4)]
    g = _flag(it.get("flag", "ar"), 116, 74); d.line((384, 350, 384, 110), fill=INK, width=10); im.paste(g, (386, 112), g if g.mode == "RGBA" else None); d = ImageDraw.Draw(im); d.rectangle((386, 112, 386 + g.width, 112 + g.height), outline=INK, width=6)
    a = 7 * math.sin(t * 2.6); X, Y = 600, 400; d.arc((X - 116 + a, Y - 24, X + 116 + a, Y + 46), 10, 170, fill=INK, width=12); d.rounded_rectangle((X - 96 + a, Y - 70, X + 96 + a, Y + 20), 18, fill=(206, 160, 106), outline=INK, width=9); [d.line((X + q + a, Y - 60, X + q + a, Y + 10), fill=(166, 120, 74), width=6) for q in (-60, -20, 20, 60)]; d.rounded_rectangle((X - 86 + a, Y - 104, X + 86 + a, Y - 48), 24, fill=(124, 182, 222), outline=INK, width=7); d.ellipse((X - 46 + a, Y - 176, X + 46 + a, Y - 88), fill=PIEL, outline=INK, width=7); d.pieslice((X - 52 + a, Y - 188, X + 52 + a, Y - 104), 180, 360, fill=(240, 220, 120), outline=INK, width=7); d.ellipse((X - 13 + a, Y - 206, X + 13 + a, Y - 180), fill=(250, 250, 250), outline=INK, width=5)
    if t % 2.4 < 1.9: [d.ellipse((X + q + a - 6, Y - 142, X + q + a + 6, Y - 128), fill=INK) for q in (-16, 16)]
    else: [d.arc((X + q + a - 9, Y - 142, X + q + a + 9, Y - 128), 0, 180, fill=INK, width=4) for q in (-16, 16)]
    d.arc((X - 14 + a, Y - 126, X + 14 + a, Y - 104), 20, 160, fill=RED, width=5)
    for i, (x, k) in enumerate(((450, .8), (740, .95), (800, .72))): _pinguino(d, x, 430 - 6 * abs(math.sin(t * 3 + i)), k, 3 * math.sin(t * 3 + i))
    for i in range(26): x, y = (i * 97 + t * 26) % 860 - 10, (i * 61 + t * 70) % 500; d.ellipse((x - 4, y - 4, x + 4, y + 4), fill=(255, 255, 255))
    if it.get("text"): tag(im, 270, 462, it["text"], ease((t - .5) / .3))
    return im


def palacio107(it, t, w, h):
    im = grad(w, h, (140, 200, 224), (250, 232, 196)).copy(); d = ImageDraw.Draw(im); d.rectangle((-5, 330, w + 5, h + 5), fill=(46, 130, 160), outline=INK, width=7); d.polygon([(-10, 300), (430, 320), (400, 380), (300, 420), (-10, 440)], fill=(242, 216, 160), outline=INK, width=8)
    b = 2 * math.sin(t * 40) if t > .8 else 0; d.rectangle((50 + b, 170, 330 + b, 330), fill=(250, 246, 234), outline=INK, width=9); d.rectangle((40 + b, 246, 340 + b, 258), fill=(206, 190, 160), outline=INK, width=4); d.polygon([(34 + b, 174), (346 + b, 174), (310 + b, 136), (70 + b, 136)], fill=(196, 92, 72), outline=INK, width=8); [d.rounded_rectangle((70 + i * 52 + b, y, 98 + i * 52 + b, y + 50), 12, fill=(92, 112, 132), outline=INK, width=5) for i in range(5) for y in (188, 270)]; d.line((190 + b, 136, 190 + b, 56), fill=INK, width=8); d.rectangle((192 + b, 58, 270 + b, 106), fill=(206, 52, 52), outline=INK, width=6)
    for i, (x, y, z) in enumerate(((560, 356, .8), (700, 404, 1))):
        y += 4 * math.sin(t * 2 + i); d.polygon([(x - 120 * z, y), (x + 120 * z, y), (x + 100 * z, y + 44 * z), (x - 90 * z, y + 44 * z)], fill=(92, 98, 112), outline=INK, width=7); d.rectangle((x - 30 * z, y - 40 * z, x + 60 * z, y), fill=(236, 226, 200), outline=INK, width=6); d.rectangle((x + 4 * z, y - 92 * z, x + 32 * z, y - 40 * z), fill=(226, 176, 90), outline=INK, width=6); d.line((x - 70 * z, y - 10 * z, x - 118 * z, y - 30 * z), fill=INK, width=int(15 * z))
        q = (t * .9 + i * .5) % 1
        if t > .6: X, Y = x - 124 * z - (x - 124 * z - 230) * q, y - 30 * z - 150 * math.sin(math.pi * q) * .9 - (y - 270) * q * .5; d.ellipse((X - 9, Y - 9, X + 9, Y + 9), fill=(50, 48, 56)); (d.ellipse((X - 30, Y - 26, X + 30, Y + 26), fill=(255, 190, 80), outline=INK, width=5) if q > .93 else None)
    if it.get("min"): n = int(it["min"] * ease((t - .4) / 2.2)); d.rounded_rectangle((590, 40, 810, 176), 18, fill=(252, 248, 238), outline=INK, width=8); d.text((700, 92), str(n), font=F(78, "Black"), fill=RED, anchor="mm"); d.text((700, 150), "MINUTOS", font=F(28, "Black"), fill=INK, anchor="mm")
    if it.get("text"): tag(im, w // 2, 466, it["text"], ease((t - .5) / .3))
    return im


def basilica107(it, t, w, h):
    im = grad(w, h, (246, 196, 140), (252, 232, 200)).copy(); d = ImageDraw.Draw(im); d.ellipse((60, 40, 150, 130), fill=(255, 240, 190), outline=INK, width=5); [d.ellipse((x + 12 * t - 40, y - 14, x + 12 * t + 40, y + 14), fill=(255, 250, 240)) for x, y in ((230, 80), (270, 66), (660, 60), (620, 74))]; d.rectangle((-5, 390, w + 5, h + 5), fill=(212, 178, 112), outline=INK, width=7)
    d.rectangle((230, 230, 610, 396), fill=(250, 244, 230), outline=INK, width=9); d.rectangle((330, 180, 510, 234), fill=(240, 230, 208), outline=INK, width=8); d.pieslice((320, 90, 520, 280), 180, 360, fill=(206, 150, 84), outline=INK, width=9); [d.arc((420 - r, 92, 420 + r, 278), 180, 360, fill=INK, width=4) for r in (34, 70)]; d.rectangle((408, 60, 432, 96), fill=(250, 244, 230), outline=INK, width=6); d.line((420, 60, 420, 20), fill=INK, width=8); d.line((406, 34, 434, 34), fill=INK, width=8)
    for x in (180, 256, 584, 660): d.rectangle((x - 24, 130, x + 24, 396), fill=(250, 244, 230), outline=INK, width=8); d.polygon([(x - 30, 132), (x + 30, 132), (x, 66)], fill=(206, 150, 84), outline=INK, width=8); [d.rounded_rectangle((x - 9, y, x + 9, y + 36), 8, fill=(96, 82, 92), outline=INK, width=4) for y in (156, 216, 276)]
    [d.rounded_rectangle((x - 20, 276, x + 20, 396), 18, fill=(110, 74, 56), outline=INK, width=7) for x in (350, 420, 490)]; d.rectangle((-5, 352, w + 5, 430), fill=(196, 186, 170), outline=INK, width=8); [d.line((x, 356, x, 426), fill=(172, 162, 148), width=4) for x in range(40, 840, 70)]; d.rectangle((372, 336, 468, 430), fill=(92, 74, 66), outline=INK, width=8); d.line((420, 340, 420, 428), fill=INK, width=5)
    if it.get("text"): tag(im, w // 2, 466, it["text"], ease((t - .5) / .3))
    return im


def santo107(it, t, w, h):
    im = grad(w, h, (92, 66, 92), (64, 46, 70)).copy(); d = ImageDraw.Draw(im); [d.rectangle((x, 0, x + 60, h), fill=(168, 132, 92), outline=INK, width=8) for x in (110, 670)]; d.rounded_rectangle((210, 24, 630, h + 60), 200, fill=(222, 186, 116), outline=INK, width=10); d.rounded_rectangle((244, 58, 596, h + 60), 168, fill=(120, 60, 78), outline=INK, width=8)
    cx, cy = 420, 190; k = ease((t - .4) / .6); [d.polygon([(cx + 120 * k * math.cos(a - .07), cy + 120 * k * math.sin(a - .07)), (cx + 160 * k * math.cos(a), cy + 160 * k * math.sin(a)), (cx + 120 * k * math.cos(a + .07), cy + 120 * k * math.sin(a + .07))], fill=ORO) for a in (i * math.pi / 8 + t * .3 for i in range(16))]
    if k > .05: d.ellipse((cx - 116 * k, cy - 116 * k, cx + 116 * k, cy + 116 * k), fill=(255, 232, 150), outline=INK, width=7)
    mu.draw(im, it["who"], 420, 500, 420, 1.0, gest="quieto", talk=False, seed=3)
    d = ImageDraw.Draw(im); [(d.rectangle((x - 12, 380, x + 12, 470), fill=(250, 246, 234), outline=INK, width=5), d.polygon([(x - 9, 372), (x + 9, 372), (x + 3 * math.sin(t * 9 + x), 340)], fill=(255, 190, 80), outline=INK, width=4)) for x in (60, 780)]
    if it.get("text"): tag(im, w // 2, 466, it["text"], ease((t - .5) / .3))
    return im


es.SC.update(polo107=polo107, palacio107=palacio107, basilica107=basilica107, santo107=santo107)
