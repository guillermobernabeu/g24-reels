"""Quincuagésima primera tanda de escenas dibujadas para el motor v7; se registran solas en escenas.SC.

antenas   playa con torres de radio altísimas; emiten o se derrumban        {"ondas": bool, "caen": bool, "text"}
emisora   radio de los años 50 en una mesa, con cartas y ondas opcionales   {"dial", "ondas": bool, "cartas": bool, "tapa": bool, "text"}
cascada   río que acaba en una catarata enorme; barco opcional              {"barco": bool, "text"}
"""
import functools, math, random
from PIL import Image, ImageDraw

import escenas as es
from engine3 import F, ease, RED
from escenas import INK, S, grad, tag
from escenas6 import _tr


@functools.lru_cache(None)
def _playa(w, h):
    im = grad(w, h, (120, 194, 232), (248, 236, 206)).copy()

    def f(d, s):
        p, R, E = _tr(s, d); p([(560, 330), (640, 262), (704, 284), (w + 10, 236), (w + 10, 330)], (126, 148, 122), 6); R(-10, 322, w + 10, 392, (48, 146, 180), 7); R(-10, 384, w + 10, h + 10, (242, 220, 164), 7)
        for x in (70, 182): R(x - 4, 414, x + 4, 474, (200, 200, 206), 4); d.pieslice([v * s for v in (x - 46, 382, x + 46, 452)], 180, 360, fill=(222, 84, 74) if x < 100 else (70, 130, 186), outline=INK, width=int(6 * s))
    l = S(w, h, f); im.paste(l, (0, 0), l); return im


@functools.lru_cache(None)
def _torre(H):
    def f(d, s):
        p, R, E = _tr(s, d); n = 9; q = lambda i: (50 - 30 + 22 * i / n, H - 8 - (H - 40) * i / n)
        for i in range(n):
            (x0, y0), (x1, y1) = q(i), q(i + 1); c = (214, 58, 58) if i % 2 == 0 else (246, 246, 248); X0, X1 = 100 - x0, 100 - x1
            for a, b in (((x0, y0), (x1, y1)), ((X0, y0), (X1, y1)), ((x0, y0), (X1, y1)), ((X0, y0), (x1, y1)), ((x1, y1), (X1, y1))):
                l = [v * s for v in a + b]; d.line(l, fill=INK, width=int(10 * s)); d.line(l, fill=c, width=int(5 * s))
        d.line([v * s for v in (50, 40, 50, 12)], fill=INK, width=int(6 * s)); E(50, 10, 7, 7, RED, 4)
    return S(100, H, f)


def antenas(it, t, w, h):
    im = _playa(w, h).copy(); cae = it.get("caen")
    for i, (x, H) in enumerate(((270, 330), (390, 372), (510, 350), (630, 316))):
        g = _torre(H)
        if cae:
            a = min(1, max(0, (t - .9 - i * .35) / 1.1)) ** 2 * 84
            if a > 0:
                c = Image.new("RGBA", (H * 2 + 60, H + 60), (0, 0, 0, 0)); c.paste(g, (H - 20, 30), g); c = c.rotate(-a, Image.BICUBIC, center=(H + 30, H + 24)); im.paste(c, (x - H - 30, 392 - H - 24), c); continue
        im.paste(g, (x - 50, 398 - H), g)
    d = ImageDraw.Draw(im)
    if it.get("ondas"):
        lay = Image.new("RGBA", (w, h), (0, 0, 0, 0)); q = ImageDraw.Draw(lay)
        for i in range(5):
            u = (t * .55 + i / 5) % 1; r = 40 + 420 * u; q.arc((480 - r, 40 - r * .7, 480 + r, 40 + r * .7), -70, 50, fill=(255, 236, 120, int(255 * (1 - u))), width=9)
        im.paste(lay, (0, 0), lay)
    if cae and t > 1.6:
        d = ImageDraw.Draw(im)
        for i in range(9): u = min(1, (t - 1.6) / 1.6); r = 18 + 40 * u + (i % 3) * 8; X = 330 + i * 52; Y = 396 - 18 * u - (i % 2) * 14; d.ellipse((X - r, Y - r * .6, X + r, Y + r * .6), fill=(232, 220, 192))
    if it.get("text"): tag(im, w // 2, 462, it["text"], ease((t - .5) / .3))
    return im


@functools.lru_cache(None)
def _cuarto(w, h):
    im = grad(w, h, (88, 74, 92), (54, 44, 60)).copy()

    def f(d, s):
        p, R, E = _tr(s, d)
        for x in range(40, w, 92): R(x, -10, x + 5, 380, (98, 84, 102), 0)
        R(74, 46, 226, 214, (32, 40, 74), 8); E(182, 88, 20, 20, (250, 240, 200), 4); R(146, 46, 154, 214, (150, 108, 76), 4); R(74, 126, 226, 134, (150, 108, 76), 4)
        R(-10, 384, w + 10, h + 10, (132, 86, 58), 8); R(-10, 384, w + 10, 402, (156, 104, 70), 5)
    l = S(w, h, f); im.paste(l, (0, 0), l); return im


@functools.lru_cache(None)
def _aparato():
    def f(d, s):
        p, R, E = _tr(s, d); r = lambda b, q, c, k: d.rounded_rectangle([v * s for v in b], int(q * s), fill=c, outline=INK, width=int(k * s))
        r((10, 14, 410, 268), 58, (150, 92, 54), 9); r((32, 36, 388, 246), 40, (178, 114, 68), 5); r((50, 54, 222, 228), 30, (222, 194, 142), 6)
        for i in range(7): d.line([v * s for v in (64, 76 + i * 22, 208, 76 + i * 22)], fill=(170, 134, 88), width=int(7 * s))
        r((242, 60, 372, 132), 12, (252, 232, 164), 6)
        for x in (270, 344): E(x, 188, 28, 28, (92, 60, 44), 7); E(x, 188, 10, 10, (222, 194, 142), 4)
        R(56, 264, 92, 282, (72, 48, 38), 6); R(328, 264, 364, 282, (72, 48, 38), 6)
    return S(420, 288, f)


def emisora(it, t, w, h):
    im = _cuarto(w, h).copy(); g = _aparato(); y = 112 + int(2 * math.sin(t * 16)) if it.get("ondas") else 112; im.paste(g, (216, y), g); d = ImageDraw.Draw(im)
    for i in range(9): d.line((468 + i * 13, y + 72, 468 + i * 13, y + (86 if i % 2 else 92)), fill=INK, width=3)
    X = 524 + 40 * math.sin(t * 1.1); d.line((X, y + 66, X, y + 126), fill=RED, width=5); d.text((523, y + 110), it.get("dial", "ONDA CORTA"), font=F(17, "Black"), fill=INK, anchor="mm")
    if it.get("ondas"):
        for z in (-1, 1):
            for i in range(4):
                u = (t * .8 + i / 4) % 1; r = 40 + 120 * u; cx = 426 + z * 196; c = tuple(int(a + (b - a) * u) for a, b in zip((255, 222, 110), (72, 60, 76))); d.arc((cx - r, 250 - r, cx + r, 250 + r), -38 if z > 0 else 142, 38 if z > 0 else 218, fill=c, width=8)
    if it.get("cartas"):
        rn = random.Random(4)
        for i in range(12):
            u = min(1, max(0, t * .9 - i * .17)); x = rn.uniform(40, 690); Y = -60 + (rn.uniform(404, 446) + 60) * u * u; a = (rn.uniform(-26, 26)) * u
            c = Image.new("RGBA", (96, 76), (0, 0, 0, 0)); q = ImageDraw.Draw(c); q.rectangle((8, 12, 86, 62), fill=(250, 244, 226), outline=INK, width=5); q.line((8, 12, 47, 40, 86, 12), fill=INK, width=4, joint="curve"); q.rectangle((68, 46, 80, 58), fill=RED); c = c.rotate(a, Image.BICUBIC); im.paste(c, (int(x), int(Y)), c)
        d = ImageDraw.Draw(im)
    if it.get("tapa"):
        k = ease((t - .8) / .7); Y = int(-330 + 330 * k); d.polygon([(196, Y + 96), (426, Y + 76), (656, Y + 96), (690, Y + 404), (640, Y + 390), (560, Y + 408), (470, Y + 392), (380, Y + 408), (290, Y + 390), (214, Y + 408), (160, Y + 398)], fill=(122, 60, 74)); d.line([(196, Y + 96), (426, Y + 76), (656, Y + 96), (690, Y + 404), (640, Y + 390), (560, Y + 408), (470, Y + 392), (380, Y + 408), (290, Y + 390), (214, Y + 408), (160, Y + 398), (196, Y + 96)], fill=INK, width=8, joint="curve")
        for i in range(5): d.line((270 + i * 78, Y + 110, 256 + i * 84, Y + 376), fill=(96, 44, 58), width=6)
    if it.get("text"): tag(im, w // 2, 40 if it.get("cartas") else 460, it["text"], ease((t - .5) / .3))
    return im


@functools.lru_cache(None)
def _salto(w, h):
    im = grad(w, h, (142, 200, 228), (240, 240, 218)).copy()

    def f(d, s):
        p, R, E = _tr(s, d)
        for i in range(10): E(i * 92 - 10, 134 + (i * 29) % 18, 60, 40, ((92, 142, 82), (108, 158, 90), (78, 126, 72))[i % 3], 6)
        p([(-10, 166), (470, 166), (470, 210), (-10, 210)], (62, 150, 186), 6); p([(470, 160), (w + 10, 150), (w + 10, h + 10), (640, h + 10), (640, 300)], (122, 104, 82), 0)
        p([(-10, 206), (470, 206), (520, 230), (520, h + 10), (-10, h + 10)], (140, 118, 92), 7); p([(612, 176), (w + 10, 150), (w + 10, h + 10), (640, h + 10)], (122, 104, 82), 7); p([(612, 176), (w + 10, 150), (w + 10, 176), (618, 200)], (108, 158, 90), 6)
    l = S(w, h, f); im.paste(l, (0, 0), l); return im


def cascada(it, t, w, h):
    im = _salto(w, h).copy(); d = ImageDraw.Draw(im)
    d.polygon([(440, 170), (500, 178), (574, 230), (592, 470), (524, 470), (500, 236), (440, 208)], fill=(196, 232, 244)); d.line((440, 170, 500, 178, 574, 230, 592, 470), fill=INK, width=6, joint="curve")
    for i in range(16):
        u = (t * 1.3 + i * .137) % 1; x = 512 + (i * 23) % 62 + 14 * u; y = 214 + 250 * u; d.line((x, y, x + 3, y + 40), fill=(255, 255, 255), width=6)
    for i in range(7): X = (i * 82 + t * 90) % 450; d.line((X, 184 + (i % 3) * 7, X + 34, 184 + (i % 3) * 7), fill=(196, 232, 244), width=5)
    for i in range(9): r = 34 + 9 * math.sin(t * 3 + i * 1.4); X = 486 + i * 22; d.ellipse((X - r, 474 - r, X + r, 474 + r), fill=(240, 248, 250))
    if it.get("barco"):
        k = ease(t / 1.6); x = -190 + 470 * k; y = 170 + 3 * math.sin(t * 4); a = 0
        d.polygon([(x, y - 14), (x + 176, y - 14), (x + 152, y + 22), (x + 18, y + 22)], fill=(122, 68, 50)); d.line((x, y - 14, x + 176, y - 14, x + 152, y + 22, x + 18, y + 22, x, y - 14), fill=INK, width=7, joint="curve"); d.rectangle((x + 44, y - 50, x + 120, y - 14), fill=(246, 240, 226), outline=INK, width=6); d.rectangle((x + 74, y - 92, x + 98, y - 50), fill=(60, 60, 72), outline=INK, width=6)
        for i in range(4): u = (t * .7 + i / 4) % 1; r = 9 + 20 * u; d.ellipse((x + 86 - 60 * u - r, y - 104 - 60 * u - r, x + 86 - 60 * u + r, y - 104 - 60 * u + r), fill=(206, 206, 212))
        if t > 1.5: q = ease((t - 1.5) / .25); d.text((x + 196, y - 88), "¡!", font=F(int(74 * q) + 1, "Black"), fill=RED, anchor="mm", stroke_width=6, stroke_fill=(255, 255, 255))
    if it.get("text"): tag(im, 250, 440, it["text"], ease((t - .5) / .3))
    return im


es.SC.update(antenas=antenas, emisora=emisora, cascada=cascada)
