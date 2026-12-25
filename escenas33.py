"""Trigésima tercera tanda de escenas dibujadas para el motor v7; se registran solas en escenas.SC.

toro      silueta del toro en una loma junto a la carretera; con «sin» pierde las letras   {"sin": bool, "grua": bool, "text"}
trozo     una provincia con un hueco que es de otra                                        {"fuera", "dentro", "quien", "text"}
redonda   peñón con cabras y pájaros; con «who», el rey con su corona de papel              {"who", "text"}
libro     libro abierto que crece y escribe                                                {"titulo", "sub", "text"}
"""
import functools, math
from PIL import Image, ImageDraw

import escenas as es
import munecos as mu
from engine3 import F, ease, RED
from escenas import INK, S, grad, tag
from escenas6 import _tr


@functools.lru_cache(None)
def _loma(w, h):
    im = grad(w, h, (244, 170, 104), (252, 226, 170)).copy()

    def f(d, s):
        p, R, E = _tr(s, d); E(690, 120, 52, 52, (255, 238, 180), 0); p([(-10, 400), (140, 340), (380, 306), (600, 340), (w + 10, 392), (w + 10, h + 10), (-10, h + 10)], (196, 156, 88), 7)
        for i in range(16): x = i * 57 + 10; y = 404 + i * 41 % 26; E(x, y, 20, 12, (132, 136, 78), 4)
        p([(-10, 452), (w + 10, 440), (w + 10, h + 10), (-10, h + 10)], (92, 90, 98), 6)
    l = S(w, h, f); im.paste(l, (0, 0), l); return im


@functools.lru_cache(None)
def _toro():
    T = [(20, 128), (34, 84), (70, 70), (140, 76), (206, 56), (262, 34), (292, 44), (318, 40), (330, 46), (366, 50), (376, 66), (392, 100), (384, 116), (362, 114), (336, 122), (316, 150), (306, 176), (300, 214), (304, 262), (276, 262), (272, 214), (258, 178), (190, 176), (134, 168), (112, 196), (102, 262), (74, 262), (72, 210), (60, 172), (44, 150), (30, 196), (26, 236), (14, 230), (18, 186)]

    def f(d, s):
        for x in (110, 200, 290): d.line((x * s, 150 * s, (x - 26) * s, 300 * s), fill=(110, 104, 104), width=6 * s)
        d.polygon([(x * s, y * s) for x, y in T], fill=(24, 22, 28)); d.line([(x * s, y * s) for x, y in T + T[:1]], fill=(24, 22, 28), width=8 * s, joint="curve")
        for a, b, c in (((322, 46), (312, 22), (334, -2)), ((360, 52), (386, 30), (380, 2))): d.polygon([((a[0] - 9) * s, a[1] * s), ((b[0] - 7) * s, b[1] * s), (c[0] * s, c[1] * s), ((b[0] + 7) * s, (b[1] + 4) * s), ((a[0] + 9) * s, (a[1] + 6) * s)], fill=(24, 22, 28))
        d.polygon([(318 * s, 52 * s), (290 * s, 62 * s), (314 * s, 72 * s)], fill=(24, 22, 28))
    return S(410, 300, f)


def toro(it, t, w, h):
    im = _loma(w, h).copy(); a = _toro(); im.paste(a, (200, 62), a); d = ImageDraw.Draw(im); k = ease((t - 1.6) / .6) if it.get("sin") else 0
    if k < 1:                                                    # rótulo de marca, sin logotipo
        l = Image.new("RGBA", (w, h)); e = ImageDraw.Draw(l); e.text((372, 178 + 170 * k), it.get("marca", "BRANDY"), font=F(44, "Black"), fill=(255, 255, 255, int(255 * (1 - k))), anchor="mm"); im.paste(l, (0, 0), l); d = ImageDraw.Draw(im)
    for i in range(2):                                           # coches
        x = (t * (190 + 60 * i) + i * 420) % (w + 260) - 130; y = 474 + i * 8; c = ((196, 60, 54), (74, 126, 168))[i]
        d.rounded_rectangle((x - 62, y - 30, x + 62, y + 6), 12, fill=c, outline=INK, width=5); d.polygon([(x - 38, y - 28), (x - 24, y - 56), (x + 24, y - 56), (x + 42, y - 28)], fill=(196, 224, 234), outline=INK, width=5)
        for g in (-34, 36): d.ellipse((x + g - 14, y - 6, x + g + 14, y + 22), fill=(44, 44, 52), outline=INK, width=4)
    if it.get("grua"):
        z = ease((t - .8) / .8); X = 760 + 300 * (1 - z); d.rectangle((X - 60, 372, X + 60, 420), fill=(244, 190, 60), outline=INK, width=6); d.line((X - 20, 372, X - 170, 90), fill=INK, width=20); d.line((X - 20, 372, X - 170, 90), fill=(244, 190, 60), width=10); y = 90 + 16 * math.sin(t * 3); d.line((X - 170, 90, X - 170, y + 60), fill=INK, width=5); d.arc((X - 184, y + 56, X - 156, y + 88), 0, 250, fill=INK, width=7)
        for g in (-36, 0, 36): d.ellipse((X + g - 18, 404, X + g + 18, 440), fill=(50, 50, 58), outline=INK, width=5)
    if it.get("text"): tag(im, w // 2, 40, it["text"], ease((t - .5) / .3))
    return im


def trozo(it, t, w, h):
    im = grad(w, h, (206, 214, 206), (184, 196, 190)).copy(); k = ease((t - .7) / .6)

    def f(d, s):
        p, R, E = _tr(s, d)
        A = [(150, 250), (196, 130), (300, 66), (440, 50), (560, 90), (666, 130), (700, 240), (650, 340), (560, 420), (430, 452), (300, 426), (196, 360)]
        p([(x, y + 14) for x, y in A], (120, 128, 128), 0); p(A, (118, 172, 128), 9)
        B = [(330, 262), (374, 214), (450, 220), (520, 206), (556, 262), (520, 318), (440, 330), (372, 318)]; c = (443, 268); z = 1 + .05 * math.sin(t * 4)
        if k > 0: p([(c[0] + (x - c[0]) * z * k, c[1] + (y - c[1]) * z * k) for x, y in B], (232, 170, 84), 9)
    l = S(w, h, f); im.paste(l, (0, 0), l); d = ImageDraw.Draw(im)
    d.text((430, 140), it.get("fuera", "ÁLAVA"), font=F(56, "Black"), fill="white", stroke_width=6, stroke_fill=INK, anchor="mm")
    if k > .9: d.text((443, 256), it.get("dentro", "TREVIÑO"), font=F(34, "Black"), fill="white", stroke_width=5, stroke_fill=INK, anchor="mm"); d.text((443, 292), it.get("quien", "ES DE BURGOS"), font=F(20, "Black"), fill=INK, anchor="mm")
    if it.get("who"): mu.draw(im, it["who"], 128, h, h * .7, t + .3, gest=it.get("gest", "duda"), talk=t % 3 < 1.6, seed=3)
    if it.get("text"): tag(im, w // 2 + (70 if it.get("who") else 0), 440 if not it.get("arriba") else 36, it["text"], ease((t - 1.2) / .3))
    return im


@functools.lru_cache(None)
def _penon(w, h):
    im = grad(w, h, (128, 200, 230), (222, 240, 240)).copy()

    def f(d, s):
        p, R, E = _tr(s, d); R(-10, 372, w + 10, h + 10, (40, 128, 170), 6)
        p([(330, 400), (356, 300), (420, 210), (500, 160), (590, 146), (660, 190), (716, 280), (752, 400)], (150, 142, 126), 8); p([(420, 212), (500, 160), (590, 146), (660, 190), (690, 236), (610, 214), (540, 232), (470, 222)], (124, 164, 100), 6)
        for q in ((400, 380, 440, 260), (520, 390, 540, 270), (640, 390, 620, 260)): d.line([v * s for v in q], fill=(112, 104, 94), width=6 * s)
    l = S(w, h, f); im.paste(l, (0, 0), l); return im


def redonda(it, t, w, h):
    im = _penon(w, h).copy(); d = ImageDraw.Draw(im)
    for i in range(14): x = (i * 131 + t * 14) % (w + 80) - 40; y = 392 + i * 47 % 100; d.arc((x, y, x + 46, y + 14), 200, 340, fill=(150, 206, 220), width=4)
    for i in range(5):                                           # alcatraces
        a = t * .8 + i * 1.3; x, y = 560 + 230 * math.cos(a), 96 + 46 * math.sin(a * 1.3); q = 12 * math.sin(t * 9 + i); d.line([(x - 24, y - q), (x, y), (x + 24, y - q)], fill=INK, width=6, joint="curve")
    for x, y in ((520, 170), (612, 160)):                        # cabras
        d.ellipse((x - 22, y - 30, x + 20, y - 6), fill="white", outline=INK, width=5); d.ellipse((x + 12, y - 46, x + 34, y - 24), fill="white", outline=INK, width=5); d.line((x + 22, y - 44, x + 16, y - 58), fill=INK, width=5)
        for g in (-12, 10): d.line((x + g, y - 8, x + g, y + 8), fill=INK, width=5)
    if it.get("who"):
        mu.draw(im, it["who"], 170, h, h * .8, t + .3, gest=it.get("gest", "explica"), talk=t % 3 < 1.8, seed=3)
    if it.get("text"): tag(im, 540, 444, it["text"], ease((t - .6) / .3))
    return im


def libro(it, t, w, h):
    im = grad(w, h, (96, 66, 48), (62, 42, 34)).copy(); d = ImageDraw.Draw(im); k = ease(t / .5); c = 420; W = 330 * k + 20
    d.polygon([(c, 70), (c - W, 46), (c - W, 420), (c, 452)], fill=(252, 246, 230)); d.polygon([(c, 70), (c + W, 46), (c + W, 420), (c, 452)], fill=(246, 238, 218)); d.line([(c, 70), (c - W, 46), (c - W, 420), (c, 452), (c + W, 420), (c + W, 46), (c, 70), (c, 452)], fill=INK, width=8, joint="curve")
    if k > .95:
        n = it.get("titulo", "").split("\n")
        for i, x in enumerate(n): d.text((c - 168, 168 + 52 * i), x, font=F(38 if len(x) < 13 else 29, "Black"), fill=RED, anchor="mm")
        if it.get("sub"): d.text((c - 168, 190 + 52 * len(n)), it["sub"], font=F(24, "Bold"), fill=INK, anchor="mm")
        for i in range(8):
            q = ease((t - .5 - i * .32) / .32)
            if q > 0: y = 112 + i * 37; d.line((c + 40, y, c + 40 + (240 if i % 4 != 3 else 150) * q, y - 6 * q), fill=(120, 112, 104), width=8)
            if 0 < q < 1: x = c + 40 + 240 * q; d.line((x, y - 4, x + 46, y - 76), fill=INK, width=12); d.line((x, y - 4, x + 46, y - 76), fill=(70, 110, 170), width=6)
    if it.get("text"): tag(im, w // 2, 446, it["text"], ease((t - .6) / .3))
    return im


es.SC.update(toro=toro, trozo=trozo, redonda=redonda, libro=libro)
