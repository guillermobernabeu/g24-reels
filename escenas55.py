"""Quincuagésima quinta tanda de escenas dibujadas para el motor v7; se registran solas en escenas.SC.

helgoland  isla de roca roja en el mar del Norte; búnkeres, gran explosión, banderas o pueblo  {"bunker", "boom", "banderas", "pueblo": bool, "text"}
parte      parte del tiempo en un televisor en blanco y negro, con el viento que baja de Galicia  {"viento": bool, "text"}
neones     pasaje de bares de noche; los letreros se encienden o se van apagando               {"apaga": bool, "luces": bool (coche patrulla), "placa", "who", "text"}
"""
import functools, math
from PIL import Image, ImageDraw

import escenas as es
import munecos as mu
from engine3 import F, ease, RED
from escenas import INK, S, grad, tag
from escenas2 import _flag
from escenas6 import _tr


@functools.lru_cache(None)
def _roca(w, h, corte, bunker, pueblo):
    im = grad(w, h, (150, 178, 198), (222, 228, 226)).copy()

    def f(d, s):
        p, R, E = _tr(s, d); R(-10, 392, w + 10, h + 10, (52, 96, 122), 0)
        x1 = 560 if corte else 676
        p([(116, 420), (134, 236), (176, 214), (x1 - 40, 196), (x1 - 8, 220), (x1 + 6, 420)], (188, 84, 62), 9)
        for y, c in ((276, (222, 152, 126)), (322, (156, 62, 48)), (364, (222, 152, 126))): p([(131, y), (x1, y - 10), (x1 + 2, y + 6), (129, y + 14)], c, 0)
        p([(128, 246), (150, 214), (240, 206), (x1 - 40, 188), (x1 + 2, 218), (x1 - 40, 226), (230, 236)], (112, 156, 84), 7)
        if corte: p([(548, 420), (566, 356), (606, 372), (640, 340), (688, 392), (730, 420)], (170, 78, 60), 8)
        p([(66, 420), (78, 262), (98, 250), (108, 420)], (188, 84, 62), 8)          # la aguja «Lange Anna»
        if bunker:
            for x in (212, 336, 460): p([(x, 212), (x + 8, 168), (x + 72, 168), (x + 80, 208)], (142, 144, 146), 7); R(x + 20, 182, x + 60, 192, (40, 42, 48), 0)
        if pueblo:
            for i, x in enumerate((206, 268, 330, 392, 454)): R(x, 168, x + 46, 212, ((240, 226, 196), (214, 120, 92), (170, 200, 214), (246, 240, 226), (232, 190, 110))[i], 6); p([(x - 6, 170), (x + 23, 138), (x + 52, 170)], (120, 62, 52), 6); R(x + 16, 184, x + 30, 200, (96, 120, 140), 4)
        if pueblo or corte: R(508, 116, 532, 206, (196, 78, 62), 6); R(504, 96, 536, 118, (250, 236, 160), 6)
    l = S(w, h, f); im.paste(l, (0, 0), l); return im


@functools.lru_cache(None)
def _nube(n):
    def f(d, s):
        p, R, E = _tr(s, d)
        for q, c in ((0, INK), (9, (92, 82, 82)), (30, (134, 120, 114))):
            for x, y, r in ((200, 90, 84), (120, 130, 70), (282, 128, 72), (200, 180, 78), (160, 260, 54), (238, 262, 54), (200, 330, 62)): E(x - q * .3, y - q * .4, r - q, r - q, c, 0)
    return S(400, 400, f)


def _verde(w, h):                                                 # bandera de Helgoland: verde, roja y blanca
    im = Image.new("RGB", (w, h), (250, 250, 250)); d = ImageDraw.Draw(im); d.rectangle((0, 0, w, h // 3), fill=(46, 132, 76)); d.rectangle((0, h // 3, w, 2 * h // 3), fill=(204, 48, 44)); d.rectangle((0, 0, w - 1, h - 1), outline=INK, width=4); return im


def helgoland(it, t, w, h):
    b = it.get("boom"); T = 1.0; im = _roca(w, h, bool((b and t > T + .35) or it.get("corte")), bool(it.get("bunker")), bool(it.get("pueblo"))).copy(); d = ImageDraw.Draw(im)
    for r in range(3):
        y = 414 + r * 26; d.line([(x, y + 5 * math.sin(x / 34 + t * 2.4 + r * 2)) for x in range(-10, w + 12, 10)], fill=(150, 192, 208), width=4)
    if b and t > T:
        k = ease((t - T) / 1.1); g = _nube(0); z = int(60 + 470 * k); g = g.resize((z, z)); im.paste(g, (int(480 - z / 2), int(424 - z)), g); d = ImageDraw.Draw(im)
        for i in range(12):
            a = -math.pi * (i + .5) / 12; q = 380 * (1 - (1 - min(1, (t - T) / 1.4)) ** 2); x, y = 500 + q * math.cos(a), 330 + q * .9 * math.sin(a) + 150 * min(1.6, t - T) ** 2; d.polygon([(x - 13, y), (x, y - 12), (x + 13, y + 3), (x + 2, y + 13)], fill=(188, 84, 62), outline=INK, width=4)
        if t < T + .16: im = Image.blend(im, Image.new("RGB", (w, h), (255, 246, 220)), .75); d = ImageDraw.Draw(im)
    if it.get("banderas"):
        for i, (x, c) in enumerate(((240, "de"), (366, None))): k = ease((t - .5 - i * .4) / .4); d.line((x, 216, x, 216 - 150 * k), fill=INK, width=8); im.paste(_flag(c, 96, 60) if c else _verde(96, 60), (x + 4, int(216 - 148 * k) + int(3 * math.sin(t * 3 + i)))) if k > .1 else None; d = ImageDraw.Draw(im)
    if it.get("text"): tag(im, w // 2, 36, it["text"], ease((t - .5) / .3))
    return im


@functools.lru_cache(None)
def _tele(w, h):
    im = grad(w, h, (110, 84, 66), (76, 56, 46)).copy()

    def f(d, s):
        p, R, E = _tr(s, d); R(-10, 432, w + 10, h + 10, (58, 40, 34), 8); d.rounded_rectangle([v * s for v in (96, 24, 704, 440)], int(34 * s), fill=(152, 104, 66), outline=INK, width=int(10 * s)); d.rounded_rectangle([v * s for v in (124, 50, 592, 412)], int(40 * s), fill=(206, 208, 206), outline=INK, width=int(9 * s))
        for y in (112, 190): E(648, y, 27, 27, (70, 60, 56), 7)
        for y in range(256, 400, 22): R(620, y, 678, y + 9, (92, 62, 44), 0)
        # la peninsula en grises
        p([(214, 150), (232, 122), (300, 128), (394, 134), (474, 150), (546, 170), (536, 196), (482, 224), (462, 262), (470, 292), (434, 336), (372, 352), (330, 380), (296, 350), (250, 350), (228, 330), (232, 250), (222, 200)], (138, 142, 142), 7)
        d.line([v * s for v in (240, 170, 268, 176, 262, 250, 274, 286, 262, 346)], fill=INK, width=int(4 * s))
    l = S(w, h, f); im.paste(l, (0, 0), l); return im


def parte(it, t, w, h):
    im = _tele(w, h).copy(); d = ImageDraw.Draw(im)
    if it.get("viento", 1):
        for i, (ax, ay) in enumerate(((250, 150), (232, 176), (276, 140))):
            k = ease((t - .4 - i * .35) / 1.0)
            if k <= 0: continue
            P = [(ax + 270 * u, ay + (120 + 34 * i) * u + 14 * math.sin(u * 7 + t * 3 + i)) for u in [k * j / 30 for j in range(31)]]; d.line(P, fill=INK, width=17, joint="curve"); d.line(P, fill=(246, 246, 242), width=9, joint="curve")
            (x, y), (u, v) = P[-1], P[-4]; a = math.atan2(y - v, x - u); d.polygon([(x + 26 * math.cos(a + q), y + 26 * math.sin(a + q)) for q in (0, 2.3, -2.3)], fill=(246, 246, 242), outline=INK, width=5)
    for y in range(int(t * 60) % 40 + 60, 404, 40): d.line((134, y, 582, y), fill=(188, 190, 190), width=1)
    k = ease((t - .3) / .3)
    if k > 0: d.rounded_rectangle((236, 60, 480, 100), 9, fill=(40, 42, 44)); d.text((358, 80), "EL TIEMPO", font=F(int(28 * k) + 1, "Black"), fill=(246, 246, 242), anchor="mm")
    if it.get("text"): tag(im, w // 2 - 40, 392, it["text"], ease((t - 1.2) / .3))
    return im


@functools.lru_cache(None)
def _calleja(w, h):
    im = grad(w, h, (26, 24, 52), (62, 44, 84)).copy()

    def f(d, s):
        p, R, E = _tr(s, d)
        p([(-10, -10), (250, 70), (250, 372), (-10, h + 10)], (74, 62, 96), 9); p([(w + 10, -10), (550, 70), (550, 372), (w + 10, h + 10)], (66, 54, 88), 9)
        R(250, 96, 550, 372, (50, 42, 74), 8); p([(-10, h + 10), (250, 372), (550, 372), (w + 10, h + 10)], (104, 92, 116), 8)
        for a in ((44, 230, 116, 452), (160, 236, 214, 396)): x, y, X, Y = a; p([(x, y), (X, y + 8), (X, Y - (X - x) * .3), (x, Y)], (34, 28, 48), 7)
        for a in ((756, 230, 684, 452), (640, 236, 586, 396)): x, y, X, Y = a; p([(x, y), (X, y + 8), (X, Y - (x - X) * .3), (x, Y)], (34, 28, 48), 7)
        d.pieslice([v * s for v in (350, 220, 450, 330)], 180, 360, fill=(34, 28, 48), outline=INK, width=int(7 * s)); R(350, 274, 450, 368, (34, 28, 48), 0)
        for x, y in ((60, 40), (330, 30), (470, 52), (560, 24), (400, 70)): E(x, y, 3, 3, (240, 236, 210), 0)
    l = S(w, h, f); im.paste(l, (0, 0), l); return im


NEON = ((74, 176, "BAR", (255, 92, 152)), (196, 196, "CLUB", (96, 220, 240)), (400, 178, "MÚSICA", (255, 206, 84)), (606, 196, "PUB", (150, 240, 130)), (726, 176, "BAR", (190, 130, 255)))


def neones(it, t, w, h):
    im = _calleja(w, h).copy(); d = ImageDraw.Draw(im); ap = it.get("apaga")
    for i, (x, y, s, c) in enumerate(NEON):
        on = (t < .7 + i * .42 or (t < 1.0 + i * .42 and int(t * 18) % 2)) if ap else t > .12 * i; z = 34 if len(s) < 5 else 38; f = F(z, "Black"); W = d.textlength(s, font=f) / 2 + 14
        d.rounded_rectangle((x - W, y - 28, x + W, y + 28), 12, fill=(30, 24, 44), outline=c if on else (86, 80, 98), width=6); d.text((x, y), s, font=f, fill=c if on else (86, 80, 98), anchor="mm")
        if on: d.ellipse((x - 44, 432 - abs(x - 400) * .02, x + 44, 446), fill=tuple(int(v * .45 + 50) for v in c))
    if it.get("luces"):
        q = int(t * 5) % 2; g = Image.new("RGB", (w, h), (60, 90, 240) if q else (30, 30, 60)); im = Image.blend(im, g, .22); d = ImageDraw.Draw(im); X = int(-300 + 500 * ease(t / 1.0))
        d.rounded_rectangle((X + 66, 318, X + 250, 392), 22, fill=(120, 126, 134), outline=INK, width=8); d.rounded_rectangle((X, 366, X + 320, 440), 20, fill=(120, 126, 134), outline=INK, width=8); d.rectangle((X + 88, 334, X + 150, 366), fill=(176, 206, 220), outline=INK, width=5); d.rectangle((X + 164, 334, X + 230, 366), fill=(176, 206, 220), outline=INK, width=5); d.rounded_rectangle((X + 138, 296, X + 178, 320), 8, fill=(90, 130, 255) if q else (40, 60, 150), outline=INK, width=6); d.text((X + 160, 402), "POLICÍA", font=F(30, "Black"), fill=(250, 250, 250), anchor="mm")
        for x in (X + 70, X + 250): d.ellipse((x - 32, 412, x + 32, 474), fill=(34, 34, 40), outline=INK, width=6); d.ellipse((x - 12, 432, x + 12, 456), fill=(170, 174, 180))
    if it.get("placa"):
        k = ease((t - .5) / .35)
        if k > .05: H = int(52 * k); d.rounded_rectangle((210, 300 - H, 590, 300 + H), 14, fill=(36, 82, 158), outline=(250, 250, 250), width=7); d.text((400, 300), it["placa"], font=F(int(36 * k) + 1, "Black"), fill=(255, 255, 255), anchor="mm")
    if it.get("who"): c = Image.new("RGBA", (w, h), (0, 0, 0, 0)); mu.draw(c, it["who"], 400, h + 60, 400, t, gest=it.get("gest", "saluda"), talk=True, seed=4); im.paste(c, (0, 0), c)
    if it.get("text"): tag(im, w // 2, 36, it["text"], ease((t - .5) / .3))
    return im


es.SC.update(helgoland=helgoland, parte=parte, neones=neones)
