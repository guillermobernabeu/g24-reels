"""Nonagésima sexta tanda de escenas dibujadas para el motor v7; se registran solas en escenas.SC.

lago96     lago del desierto con cargueros parados que se van cubriendo de arena                     {"arena": bool, "text"}
sello96    sobre con un sello inventado de barco y matasellos                                        {"text"}
juegos96   cubierta de barco: marineros que compiten, con podio y medallas                           {"text"}
paseo96    calle de Madrid de 1959: un hombre de uniforme y boina pasea ante los escaparates         {"text"}
maleta96   mapa antiguo con una maleta que viaja de un punto a otro                                  {"a", "b", "text"}
"""
import functools, math
from PIL import Image, ImageDraw

import escenas as es
from engine3 import F, ease, RED
from escenas import INK, S, grad, tag
from escenas2 import _flag
from escenas6 import _tr

PIEL = (238, 194, 158)


@functools.lru_cache(None)
def _carguero(col, ar):
    m = lambda c: tuple(int(a + (b - a) * ar * .72) for a, b in zip(c, (232, 196, 116)))
    def f(d, s):
        p, R, E = _tr(s, d); p([(4, 88), (300, 88), (316, 72), (290, 136), (30, 136)], m(col), 6); R(24, 34, 84, 90, m((248, 246, 238)), 6); R(38, 8, 62, 36, m((206, 66, 56)), 6); [R(x, 48, x + 13, 62, m((110, 150, 176)), 3) for x in (32, 56)]; [R(x, 66, x + 46, 90, m(c), 5) for x, c in ((100, (206, 120, 70)), (150, (92, 140, 120)), (200, (226, 190, 100)))]; d.line([v * s for v in (126, 66, 126, 14, 168, 40)], fill=INK, width=int(6 * s)); d.line([v * s for v in (222, 66, 222, 14, 262, 42)], fill=INK, width=int(6 * s))
        if ar: d.pieslice([v * s for v in (92, 60, 252, 110)], 180, 360, fill=(240, 210, 136), outline=INK, width=int(4 * s))
    return S(322, 142, f)


def lago96(it, t, w, h):
    im = grad(w, h, (250, 214, 146), (252, 236, 196)).copy(); d = ImageDraw.Draw(im); d.polygon([(-5, 210), (120, 160), (260, 206), (420, 150), (610, 204), (760, 164), (w + 5, 200), (w + 5, 260), (-5, 260)], fill=(226, 184, 110), outline=INK, width=6); d.rectangle((-5, 238, w + 5, h + 5), fill=(70, 150, 170), outline=INK, width=6); d.polygon([(-5, 440), (200, 456), (520, 440), (w + 5, 462), (w + 5, h + 5), (-5, h + 5)], fill=(226, 184, 110), outline=INK, width=6); ar = 1 if it.get("arena") else 0
    for i, (x, y, z, c) in enumerate(((60, 186, .62, (74, 112, 168)), (320, 176, .6, (190, 72, 62)), (590, 190, .64, (92, 128, 88)), (10, 262, 1.0, (190, 72, 62)), (440, 270, 1.08, (62, 78, 120)))):
        g = _carguero(c, ar); g = g.resize((int(322 * z), int(142 * z))); im.paste(g, (x, int(y + 3 * math.sin(t * 1.6 + i))), g)
    d = ImageDraw.Draw(im); [d.arc((x + 10 * math.sin(t * 2 + x), y, x + 64 + 10 * math.sin(t * 2 + x), y + 16), 200, 340, fill=(184, 222, 226), width=5) for x, y in ((360, 262), (350, 414), (770, 300), (150, 422), (620, 432))]
    if ar: [d.line((((i * 137 + t * 420) % 1000) - 100, 40 + (i * 53) % 380, ((i * 137 + t * 420) % 1000) - 30, 40 + (i * 53) % 380), fill=(240, 206, 130), width=6) for i in range(16)]
    if it.get("text"): tag(im, w // 2, 456, it["text"], ease((t - .5) / .3))
    return im


def sello96(it, t, w, h):
    im = grad(w, h, (120, 84, 72), (94, 66, 62)).copy(); d = ImageDraw.Draw(im); d.polygon([(110, 84), (740, 60), (752, 420), (122, 444)], fill=(248, 240, 220), outline=INK, width=8); [d.line((170, 300 + i * 40, 420 - i * 50, 291 + i * 40), fill=(120, 116, 128), width=9) for i in range(3)]
    k = ease((t - .3) / .35); z = 1 + .8 * (1 - k)
    if k > 0:
        g = Image.new("RGBA", (260, 210)); q = ImageDraw.Draw(g); [q.ellipse((x - 9, y - 9, x + 9, y + 9), fill=(255, 255, 255)) for x in range(10, 256, 20) for y in (12, 198)]; [q.ellipse((x - 9, y - 9, x + 9, y + 9), fill=(255, 255, 255)) for y in range(12, 200, 20) for x in (10, 250)]; q.rectangle((10, 12, 250, 198), fill=(255, 255, 255)); q.rectangle((24, 26, 236, 184), fill=(250, 206, 110), outline=INK, width=4); c = _carguero((62, 78, 120), 0).resize((178, 78)); q.rectangle((26, 132, 234, 182), fill=(70, 150, 170)); g.paste(c, (42, 76), c); q.text((130, 48), "GRAN LAGO AMARGO", font=F(18, "Black"), fill=INK, anchor="mm"); q.text((130, 166), "1968", font=F(24, "Black"), fill=(255, 255, 255), anchor="mm"); g = g.resize((int(260 * z), int(210 * z))).rotate(-4, expand=True, resample=Image.BICUBIC); im.paste(g, (int(576 - g.width / 2), int(196 - g.height / 2)), g); d = ImageDraw.Draw(im)
    if t > 1.3: r = 62; X, Y = 452, 262; [d.ellipse((X - a, Y - a, X + a, Y + a), outline=(196, 52, 60), width=6) for a in (r, r - 16)]; d.text((X, Y), "SUEZ", font=F(24, "Black"), fill=(196, 52, 60), anchor="mm"); [d.arc((X + 50, Y - 50 + i * 24, X + 150, Y - 26 + i * 24), 180, 360, fill=(196, 52, 60), width=5) for i in range(4)]
    if it.get("text"): tag(im, w // 2, 454, it["text"], ease((t - .5) / .3))
    return im


def _mono(d, x, y, c, pelo, salto=0, br=0):
    y -= salto; [d.rectangle((x + q - 10, y - 50, x + q + 10, y), fill=(52, 60, 90), outline=INK, width=4) for q in (-14, 14)]; d.rounded_rectangle((x - 34, y - 132, x + 34, y - 40), 14, fill=c, outline=INK, width=6)
    for v in (-1, 1): d.line((x + 28 * v, y - 118, x + 58 * v, y - 118 - 50 * br + 40 * (1 - br)), fill=INK, width=21); d.line((x + 28 * v, y - 118, x + 58 * v, y - 118 - 50 * br + 40 * (1 - br)), fill=PIEL, width=11)
    d.ellipse((x - 31, y - 200, x + 31, y - 130), fill=PIEL, outline=INK, width=6); d.pieslice((x - 33, y - 205, x + 33, y - 140), 180, 360, fill=pelo, outline=INK, width=4); [d.ellipse((x + q - 4, y - 168, x + q + 4, y - 158), fill=INK) for q in (-11, 11)]; d.arc((x - 13, y - 162, x + 13, y - 144), 20, 160, fill=INK, width=4)


def juegos96(it, t, w, h):
    im = grad(w, h, (250, 214, 146), (252, 236, 196)).copy(); d = ImageDraw.Draw(im); d.rectangle((-5, 230, w + 5, 380), fill=(70, 150, 170), outline=INK, width=6); d.rectangle((-5, 366, w + 5, h + 5), fill=(176, 124, 84), outline=INK, width=7); [d.line((x, 370, x - 60, h), fill=(140, 94, 62), width=4) for x in range(40, w + 120, 80)]; [d.line((x, 250, x, 366), fill=(248, 246, 238), width=9) for x in range(20, w, 100)]; [d.line((0, y, w, y), fill=(248, 246, 238), width=7) for y in (256, 306)]
    for x, a, n, c in ((420, 110, "1", (250, 214, 90)), (300, 76, "2", (206, 212, 222)), (540, 54, "3", (206, 142, 92))): d.rectangle((x - 60, 436 - a, x + 60, 436), fill=(248, 244, 232), outline=INK, width=7); d.text((x, 436 - a / 2), n, font=F(40, "Black"), fill=RED, anchor="mm")
    for i, (x, y, c, p) in enumerate(((420, 326, (206, 66, 56), (92, 60, 42)), (300, 360, (74, 112, 168), (190, 140, 74)), (540, 382, (92, 140, 96), (40, 34, 38)))): _mono(d, x, y, c, p, 12 * abs(math.sin(t * 5 + i)), .5 + .5 * math.sin(t * 5 + i)); s = 12 * abs(math.sin(t * 5 + i)); d.line((x - 14, y - 132 - s, x, y - 96 - s, x + 14, y - 132 - s), fill=RED, width=6); d.ellipse((x - 14, y - 104 - s, x + 14, y - 76 - s), fill=((250, 214, 90), (206, 212, 222), (206, 142, 92))[i], outline=INK, width=4)
    for i, c in enumerate(("gb", "se", "pl", "us", "de")): x = 96 + i * 160; g = _flag(c, 78, 52); im.paste(g, (x - 39, 24)); d = ImageDraw.Draw(im); d.rectangle((x - 39, 24, x - 39 + g.width, 24 + g.height), outline=INK, width=5)
    d.line((0, 22, w, 22), fill=INK, width=6)
    if it.get("text"): tag(im, w // 2, 456, it["text"], ease((t - .5) / .3))
    return im


def paseo96(it, t, w, h):
    im = grad(w, h, (176, 206, 224), (226, 232, 226)).copy(); d = ImageDraw.Draw(im); o = -t * 44
    for i in range(5):
        x = ((i * 280 + o) % 1400) - 280; d.rectangle((x, 30, x + 272, 392), fill=((226, 196, 154), (206, 150, 122), (236, 220, 190), (196, 176, 160), (216, 186, 140))[i], outline=INK, width=7); [d.rectangle((x + 24 + q * 80, 56, x + 68 + q * 80, 126), fill=(112, 138, 156), outline=INK, width=5) for q in range(3)]; d.rectangle((x + 20, 216, x + 252, 368), fill=(150, 186, 200), outline=INK, width=6); [d.polygon([(x + 14 + q * 41, 180), (x + 55 + q * 41, 180), (x + 55 + q * 41, 222), (x + 14 + q * 41, 222)], fill=RED if q % 2 else (250, 246, 234), outline=INK, width=4) for q in range(6)]
        if i % 2: [d.rectangle((x + 40 + q * 66, 312, x + 88 + q * 66, 362), fill=((206, 66, 56), (74, 112, 168), (222, 164, 72))[q], outline=INK, width=4) for q in range(3)]
        else: [d.polygon([(x + 60 + q * 74, 268), (x + 82 + q * 74, 268), (x + 96 + q * 74, 360), (x + 46 + q * 74, 360)], fill=((150, 104, 160), (92, 140, 96), (206, 120, 70))[q], outline=INK, width=4) for q in range(3)]
    d.rectangle((-5, 388, w + 5, h + 5), fill=(166, 160, 160), outline=INK, width=6); [d.line((((q * 120 + o * 1.0) % 1080) - 120, 392, ((q * 120 + o) % 1080) - 160, h), fill=(140, 134, 136), width=4) for q in range(9)]
    x, y = 400, 448; a = math.sin(t * 6)
    for v in (-1, 1): d.line((x, y - 120, x + 34 * a * v, y - 8), fill=INK, width=42); d.line((x, y - 120, x + 34 * a * v, y - 8), fill=(92, 106, 72), width=29); d.rectangle((x + 34 * a * v - 20, y - 18, x + 34 * a * v + 30, y + 4), fill=(44, 40, 44), outline=INK, width=5)
    d.rounded_rectangle((x - 54, y - 270, x + 54, y - 100), 24, fill=(102, 118, 78), outline=INK, width=8); [d.rectangle((x + q, y - 230, x + q + 32, y - 196), fill=(92, 106, 72), outline=INK, width=4) for q in (-42, 10)]; d.rectangle((x - 54, y - 132, x + 54, y - 114), fill=(62, 50, 44), outline=INK, width=4); d.line((x - 20, y - 236, x - 64 * a - 10, y - 150), fill=INK, width=34); d.line((x - 20, y - 236, x - 64 * a - 10, y - 150), fill=(102, 118, 78), width=22); d.ellipse((x - 64 * a - 26, y - 162, x - 64 * a + 6, y - 130), fill=PIEL, outline=INK, width=5)
    d.ellipse((x - 48, y - 366, x + 48, y - 256), fill=(44, 34, 34), outline=INK, width=6); d.ellipse((x - 38, y - 362, x + 44, y - 268), fill=PIEL, outline=INK, width=6); d.pieslice((x - 36, y - 322, x + 44, y - 254), 0, 180, fill=(52, 40, 38), outline=INK, width=4); [d.ellipse((x + q - 5, y - 326, x + q + 5, y - 313), fill=INK) for q in (0, 26)]; d.arc((x + 2, y - 310, x + 28, y - 294), 20, 160, fill=INK, width=4); d.ellipse((x - 60, y - 398, x + 56, y - 336), fill=(38, 38, 46), outline=INK, width=7); d.text((x + 16, y - 360), "★", font=F(30, "Black"), fill=(250, 214, 90), anchor="mm")
    if it.get("text"): tag(im, w // 2 + 190, 456, it["text"], ease((t - .5) / .3))
    return im


def maleta96(it, t, w, h):
    im = grad(w, h, (240, 222, 178), (226, 202, 152)).copy(); d = ImageDraw.Draw(im); [d.line((x, 0, x, h), fill=(214, 192, 144), width=3) for x in range(0, w, 70)]; [d.line((0, y, w, y), fill=(214, 192, 144), width=3) for y in range(0, h, 70)]; A, B = (686, 170), (190, 350); P = [(A[0] + (B[0] - A[0]) * u, A[1] + (B[1] - A[1]) * u - 60 * math.sin(math.pi * u)) for u in (i / 30 for i in range(31))]; k = ease((t - .3) / 2.0); n = int(30 * k)
    [d.line((*P[i], *P[i + 1]), fill=RED, width=9) for i in range(0, n, 2)]; [(d.ellipse((x - 17, y - 17, x + 17, y + 17), fill=RED, outline=INK, width=6), tag(im, x, y + 28, s, 1)) for (x, y), s in ((A, it.get("a", "Alemania")), (B, it.get("b", "Madrid")))]; d = ImageDraw.Draw(im); x, y = P[n]; y -= 46 + 6 * abs(math.sin(t * 8)) * (k < 1)
    d.arc((x - 28, y - 74, x + 28, y - 22), 180, 360, fill=INK, width=12); d.rounded_rectangle((x - 78, y - 50, x + 78, y + 50), 14, fill=(150, 96, 62), outline=INK, width=8); [d.rectangle((x + q - 9, y - 48, x + q + 9, y + 48), fill=(214, 170, 96), outline=INK, width=4) for q in (-46, 46)]
    if it.get("text"): tag(im, w // 2 + 110, 440, it["text"], ease((t - .5) / .3))
    return im


es.SC.update(lago96=lago96, sello96=sello96, juegos96=juegos96, paseo96=paseo96, maleta96=maleta96)
