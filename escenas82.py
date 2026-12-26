"""Octogésima segunda tanda de escenas dibujadas para el motor v7; se registran solas en escenas.SC.

chalets82  ciudad sindical: filas de casitas blancas entre pinos, junto a la playa                    {"text"}
ellis82    isla de Ellis con su edificio y Manhattan detrás; con «parte», se pinta de quién es         {"parte": seg, "text"}
banca82    parque con un hombre dormido en un banco; con «guardia», llega un guardia                   {"guardia": seg, "text"}
relleno82  la isla vista desde arriba: el trocito original y el relleno que crece alrededor           {"text"}
"""
import functools, math, sys
from PIL import Image, ImageDraw

sys.path.insert(0, "tools")
import escenas as es
import munecos as mu
from engine3 import F, ease, RED
from escenas import INK, S, grad, tag
from escenas6 import _tr


@functools.lru_cache(None)
def _chal(w, h):
    base = grad(w, h, (134, 196, 230), (226, 240, 240)).copy()
    def f(d, s):
        p, R, E = _tr(s, d); E(w - 96, 70, 36, 36, (252, 216, 96), 6); R(-10, 178, w + 10, 226, (74, 146, 180), 0); p([(-10, 216), (w * .5, 206), (w + 10, 222), (w + 10, h + 10), (-10, h + 10)], (238, 216, 164), 6); p([(-10, 268), (w + 10, 262), (w + 10, h + 10), (-10, h + 10)], (150, 184, 110), 6)
        for y, z, xs in ((300, .8, (70, 214, 358, 502, 646, 790)), (398, 1.08, (20, 214, 408, 602, 796))):
            for i, x in enumerate(xs):
                a, b = 100 * z, 58 * z; R(x - a / 2, y - b, x + a / 2, y, (250, 248, 240), 6); p([(x - a / 2 - 9, y - b + 2), (x - a * .1, y - b - 34 * z), (x + a / 2 + 9, y - b + 2)], (204, 98, 72), 6); R(x - 12 * z, y - 38 * z, x + 10 * z, y, (72, 122, 168), 4); R(x + 20 * z, y - 38 * z, x + 40 * z, y - 18 * z, (150, 196, 216), 4)
                u = x + 74 * z * (1 if z < 1 else 1.28); R(u - 4, y - 44 * z, u + 4, y + 4, (120, 82, 54), 3); E(u, y - 60 * z, 26 * z, 20 * z, (78, 134, 76), 5)
    g = S(w, h, f); base.paste(g, (0, 0), g); return base


def chalets82(it, t, w, h):
    im = _chal(w, h).copy(); d = ImageDraw.Draw(im)
    for i, c in enumerate(((214, 84, 70), (80, 130, 186), (236, 186, 78), (96, 156, 110))):
        x = 90 + i * 176 + 10 * math.sin(t + i); y = 250; d.line((x, y, x, y - 40), fill=INK, width=5); d.pieslice((x - 34, y - 66, x + 34, y - 14), 180, 360, fill=c, outline=INK, width=5)
        X = x + 50; b = 3 * abs(math.sin(t * 3 + i)); d.rounded_rectangle((X - 8, y - 22 - b, X + 8, y - b), 5, fill=(236, 190, 152), outline=INK, width=3); d.rectangle((X - 8, y - 9 - b, X + 8, y - b), fill=c, outline=INK, width=2); d.ellipse((X - 8, y - 38 - b, X + 8, y - 21 - b), fill=(236, 190, 152), outline=INK, width=3)
    if it.get("text"): tag(im, w // 2, 460, it["text"], ease((t - .5) / .3))
    return im


@functools.lru_cache(None)
def _ellis(w, h, p1):
    base = grad(w, h, (246, 206, 162), (238, 232, 214)).copy()
    def f(d, s):
        p, R, E = _tr(s, d)
        for x, H, a in ((500, 90, 40), (546, 136, 34), (586, 200, 40), (632, 120, 42), (680, 168, 36), (722, 104, 44), (772, 144, 38)): R(x, 262 - H, x + a, 266, (150, 164, 184), 5)
        p([(604, 64), (606, 28), (608, 64)], (150, 164, 184), 4); R(-10, 262, w + 10, h + 10, (72, 134, 168), 6)
        A, B = ((112, 158, 104), (222, 168, 92)) if p1 else ((112, 158, 104),) * 2; p([(70, 404), (110, 352), (w - 150, 352), (w - 92, 404), (w - 150, 430), (120, 430)], A, 7)
        if p1: p([(352, 352), (492, 352), (512, 392), (340, 392)], B, 6)
        R(210, 246, 600, 356, (206, 104, 80), 7); R(346, 224, 464, 356, (232, 214, 184), 6)
        for x in (222, 300, 474, 552): R(x, 196, x + 44, 356, (232, 214, 184), 6); d.pieslice([v * s for v in (x - 4, 158, x + 48, 230)], 180, 360, fill=(108, 168, 150), outline=INK, width=int(6 * s)); R(x + 13, 262, x + 31, 300, (92, 120, 146), 4)
        for x in (360, 394, 428): d.pieslice([v * s for v in (x - 3, 250, x + 25, 306)], 180, 360, fill=(92, 120, 146), outline=INK, width=int(4 * s)); R(x - 3, 278, x + 25, 356, (92, 120, 146), 4)
    g = S(w, h, f); base.paste(g, (0, 0), g); return base


def ellis82(it, t, w, h):
    q = it.get("parte"); on = q is not None and t > q; im = _ellis(w, h, on).copy(); d = ImageDraw.Draw(im); [d.arc((x + 12 * math.sin(t + x), y, x + 60 + 12 * math.sin(t + x), y + 14), 200, 340, fill=(166, 206, 220), width=5) for x, y in ((20, 320), (730, 330), (300, 452), (620, 446))]
    if on: k = ease((t - q) / .4); tag(im, 206, 410, "NUEVA JERSEY: 83 %", k); tag(im, 580, 410, "NUEVA YORK: 17 %", ease((t - q - .5) / .4))
    if it.get("text"): tag(im, w // 2, 464, it["text"], ease((t - .5) / .3))
    return im


@functools.lru_cache(None)
def _parque(w, h):
    base = grad(w, h, (156, 206, 226), (232, 238, 220)).copy()
    def f(d, s):
        p, R, E = _tr(s, d); [R(x, 60 + (i % 3) * 34, x + 108, 270, c, 5) for i, (x, c) in enumerate(((-20, (222, 196, 160)), (96, (206, 170, 140)), (212, (230, 212, 180)), (328, (212, 182, 150)), (444, (226, 200, 164)), (560, (206, 170, 140)), (676, (230, 212, 180)), (770, (212, 182, 150))))]
        [R(x + 20 + 40 * k, y, x + 40 + 40 * k, y + 28, (120, 146, 168), 3) for x in range(-20, 780, 116) for k in (0, 1) for y in (150, 206)]; R(-10, 266, w + 10, h + 10, (164, 190, 124), 6); R(-10, 404, w + 10, h + 10, (214, 198, 170), 6)
        R(70, 180, 88, 400, (112, 76, 50), 6); E(80, 140, 78, 76, (88, 146, 82), 7)
        for y in (292, 318, 344): R(166, y, 540, y + 17, (160, 108, 66), 5)
        [R(x, 288, x + 14, 420, (66, 62, 72), 5) for x in (190, 504)]
        R(196, 306, 372, 346, (98, 112, 136), 7); R(360, 312, 500, 342, (120, 92, 74), 7); E(516, 334, 26, 14, (70, 52, 44), 5); E(186, 316, 32, 30, (232, 186, 148), 7); p([(150, 304), (168, 280), (210, 282), (222, 304)], (92, 76, 64), 6); d.arc([v * s for v in (168, 308, 184, 322)], 10, 170, fill=INK, width=int(4 * s))
    g = S(w, h, f); base.paste(g, (0, 0), g); return base


def banca82(it, t, w, h):
    im = _parque(w, h).copy(); d = ImageDraw.Draw(im); g = it.get("guardia")
    for i in range(3): u = (t * .5 + i / 3) % 1; d.text((196 + 46 * u + 12 * i, 262 - 118 * u), "Z", font=F(int(20 + 26 * u), "Black"), fill=INK, anchor="mm")
    if g is not None and t > g: mu.draw(im, "guardia_civil", int(w - 150 + 340 * (1 - ease((t - g) / .8))), h + 6, h * .8, t, gest="senala_izq", talk=False, seed=1)
    if it.get("text"): tag(im, w // 2 - 40, 462, it["text"], ease((t - .5) / .3))
    return im


def relleno82(it, t, w, h):
    im = grad(w, h, (86, 150, 184), (66, 124, 160)).copy(); d = ImageDraw.Draw(im); k = .3 + .7 * ease((t - .7) / 2.2); c = w / 2, 226
    P = [(-250, -90), (-40, -110), (20, -60), (60, -112), (250, -96), (262, 40), (60, 50), (30, 96), (240, 104), (232, 160), (-240, 160), (-256, 20)]
    d.polygon([(c[0] + x * k, c[1] + y * k) for x, y in P], fill=(222, 168, 92), outline=INK); d.line([(c[0] + x * k, c[1] + y * k) for x, y in P + P[:2]], fill=INK, width=8, joint="curve")
    Q = [(-76, -20), (-20, -42), (44, -30), (62, 8), (8, 34), (-60, 26)]; d.polygon([(c[0] + x, c[1] + y) for x, y in Q], fill=(112, 158, 104), outline=INK); d.line([(c[0] + x, c[1] + y) for x, y in Q + Q[:2]], fill=INK, width=7, joint="curve")
    if t > 2.4: tag(im, int(c[0] - 150), 330, "TIERRA NUEVA", ease((t - 2.4) / .3))
    tag(im, int(c[0]), 222, "ISLA", 1); d = ImageDraw.Draw(im); [d.arc((x + 12 * math.sin(t + x), y, x + 60 + 12 * math.sin(t + x), y + 14), 200, 340, fill=(166, 206, 220), width=5) for x, y in ((40, 90), (740, 120), (60, 400), (720, 380))]
    if it.get("text"): tag(im, w // 2, 460, it["text"], ease((t - .5) / .3))
    return im


es.SC.update(relleno82=relleno82, chalets82=chalets82, ellis82=ellis82, banca82=banca82)
