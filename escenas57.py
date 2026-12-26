"""Quincuagésima séptima tanda de escenas dibujadas para el motor v7; se registran solas en escenas.SC.

estudio   alguien pintando ante un caballete; el cuadro se va llenando                    {"who", "cuadro": "postal"|"mezquita"|"buho"|"caza", "sello", "text"}
rombos    tele de los sesenta en un salón, con uno o dos rombos en la esquina             {"n": 1|2, "edad": texto, "cama": bool (niños que se van), "text"}
meandro   croquis de un río que da la vuelta a un trozo de tierra; línea recta opcional   {"raya": segundo, "coche": bool, "casas": n, "text"}
"""
import functools, math
from PIL import Image, ImageDraw

import escenas as es
import munecos as mu
from engine3 import F, ease, RED
from escenas import INK, S, grad, tag
from escenas6 import _tr
from escenas56 import _coche


@functools.lru_cache(None)
def _taller(w, h):
    im = grad(w, h, (214, 200, 176), (190, 170, 142)).copy()

    def f(d, s):
        p, R, E = _tr(s, d); R(-10, 420, w + 10, h + 10, (140, 98, 68), 8); R(40, 40, 190, 210, (156, 202, 224), 9); R(108, 40, 120, 210, (244, 240, 230), 0); R(40, 118, 190, 130, (244, 240, 230), 0)
        p([(470, 60), (482, 60), (440, h), (424, h)], (120, 80, 52), 6); p([(668, 60), (680, 60), (726, h), (710, h)], (120, 80, 52), 6); R(400, 372, 752, 392, (140, 94, 60), 7)
        R(420, 84, 732, 374, (250, 246, 234), 10)
    l = S(w, h, f); im.paste(l, (0, 0), l); return im


@functools.lru_cache(None)
def _cuadro(q):
    def f(d, s):
        p, R, E = _tr(s, d)
        if q == "postal":
            R(0, 0, 292, 270, (206, 218, 222), 0); R(0, 210, 292, 270, (178, 166, 146), 0)
            for x, a, c in ((14, 96, (214, 188, 146)), (84, 70, (196, 160, 132)), (196, 88, (220, 200, 164))): R(x, a, x + 66, 214, c, 5); p([(x - 5, a), (x + 33, a - 34), (x + 71, a)], (142, 84, 66), 5); [R(x + 10 + i * 26, a + 18 + j * 40, x + 26 + i * 26, a + 42 + j * 40, (92, 100, 116), 3) for i in range(2) for j in range(3 if a < 90 else 2)]
            R(156, 60, 190, 214, (186, 176, 160), 5); p([(152, 62), (173, 2), (194, 62)], (86, 116, 106), 5)
        elif q == "mezquita":
            R(0, 0, 292, 270, (238, 182, 140), 0); p([(0, 150), (60, 104), (120, 136), (190, 92), (292, 146), (292, 190), (0, 190)], (170, 128, 160), 0); R(0, 184, 292, 270, (206, 128, 92), 0); R(0, 168, 292, 196, (188, 104, 78), 5); R(156, 40, 206, 200, (218, 150, 104), 6); R(168, 14, 194, 42, (218, 150, 104), 5); E(181, 10, 7, 7, (240, 206, 110), 3)
            for x in (30, 84, 240): R(x, 120, x + 8, 200, (128, 88, 62), 3); [p([(x + 4, 122), (x + 4 + 34 * math.cos(a), 122 + 24 * math.sin(a)), (x + 4 + 20 * math.cos(a + .4), 122 + 10 * math.sin(a + .4))], (86, 128, 82), 2) for a in (-2.9, -2, -1.1, -.2, .5, 2.6)]
            for x in (40, 110, 230): E(x, 236, 8, 14, (240, 236, 224), 3)
        elif q == "caza":
            R(0, 0, 292, 270, (150, 164, 160), 0); p([(0, 170), (90, 110), (180, 150), (292, 100), (292, 270), (0, 270)], (112, 128, 84), 5); E(150, 178, 62, 34, (124, 84, 58), 6); E(218, 140, 24, 18, (124, 84, 58), 6)
            for x in (108, 128, 172, 192): R(x, 200, x + 9, 248, (104, 68, 46), 4)
            for a in ((214, 124, 200, 84), (206, 104, 188, 98), (226, 124, 244, 86), (236, 104, 254, 98)): d.line([v * s for v in a], fill=INK, width=int(6 * s))
        else:
            R(0, 0, 292, 270, (42, 52, 84), 0); E(236, 48, 26, 26, (248, 238, 196), 0); R(0, 220, 292, 244, (104, 74, 52), 5); E(142, 150, 62, 80, (146, 108, 72), 7); p([(92, 96), (88, 52), (126, 78)], (146, 108, 72), 6); p([(192, 96), (196, 52), (158, 78)], (146, 108, 72), 6); E(116, 114, 25, 25, (250, 236, 190), 6); E(168, 114, 25, 25, (250, 236, 190), 6); E(116, 114, 10, 10, INK, 0); E(168, 114, 10, 10, INK, 0); p([(134, 128), (150, 128), (142, 148)], (238, 176, 72), 4)
            for y in (168, 188): [d.arc([v * s for v in (x, y, x + 22, y + 18)], 0, 180, fill=(92, 64, 44), width=int(5 * s)) for x in (108, 132, 156)]
    return S(292, 270, f)


def estudio(it, t, w, h):
    im = _taller(w, h).copy(); q = _cuadro(it.get("cuadro", "buho")); k = ease((t - .3) / 1.7); M = Image.new("L", q.size, 0); m = ImageDraw.Draw(M)
    for i in range(9): f = min(1, max(0, k * 9 - i)); m.rectangle((0, i * 30, int(292 * f), i * 30 + 30), fill=255)
    im.paste(q.convert("RGB"), (430, 94), M); c = Image.new("RGBA", (w, h), (0, 0, 0, 0)); mu.draw(c, it.get("who", "franco_mayor"), 236, h + 50, 430, t, gest="senala", talk=True, seed=5); im.paste(c, (0, 0), c); d = ImageDraw.Draw(im)
    if it.get("sello"):
        z = ease((t - 2.0) / .25)
        if z > .05: g = Image.new("RGBA", (330, 96), (0, 0, 0, 0)); D = ImageDraw.Draw(g); D.rounded_rectangle((5, 5, 324, 90), 12, fill=(255, 255, 255, 235), outline=RED, width=8); D.text((165, 48), it["sello"], font=F(46, "Black"), fill=RED, anchor="mm"); g = g.rotate(10, expand=True); r = 1 + .6 * (1 - z); g = g.resize((int(g.width * r), int(g.height * r))); im.paste(g, (576 - g.width // 2, 230 - g.height // 2), g)
    if it.get("text"): tag(im, w // 2 + 170, 440, it["text"], ease((t - .5) / .3))
    return im


@functools.lru_cache(None)
def _salita(w, h):
    im = grad(w, h, (178, 132, 92), (150, 104, 74)).copy()

    def f(d, s):
        p, R, E = _tr(s, d)
        for x in range(0, w, 80): R(x, -10, x + 36, 420, (166, 120, 84), 0)
        R(-10, 416, w + 10, h + 10, (96, 62, 46), 8); R(120, 380, 640, 440, (112, 70, 46), 8); d.rounded_rectangle([v * s for v in (150, 40, 610, 384)], int(26 * s), fill=(92, 58, 42), outline=INK, width=int(10 * s)); d.rounded_rectangle([v * s for v in (176, 64, 516, 358)], int(36 * s), fill=(74, 82, 84), outline=INK, width=int(8 * s))
        for y in (108, 176): E(562, y, 24, 24, (214, 200, 170), 6)
        d.line([v * s for v in (380, 40, 300, -20)], fill=INK, width=int(7 * s)); d.line([v * s for v in (380, 40, 470, -20)], fill=INK, width=int(7 * s))
    l = S(w, h, f); im.paste(l, (0, 0), l); return im


@functools.lru_cache(None)
def _nino(c, pelo, paso):
    def f(d, s):
        p, R, E = _tr(s, d); R(34, 170, 54, 214 - paso, c, 5); R(66, 170, 86, 214 - (12 - paso), c, 5); d.rounded_rectangle([v * s for v in (22, 92, 98, 184)], int(18 * s), fill=c, outline=INK, width=int(7 * s))
        for y in (112, 134, 156): E(60, y, 4, 4, (250, 250, 250), 0)
        E(60, 52, 42, 42, (244, 204, 168), 7); d.pieslice([v * s for v in (16, 6, 104, 92)], 180, 360, fill=pelo, outline=INK, width=int(6 * s)); E(42, 58, 5, 6, INK, 0); E(66, 58, 5, 6, INK, 0); d.arc([v * s for v in (44, 70, 66, 84)], 180, 360, fill=INK, width=int(4 * s))
    return S(120, 220, f)


def rombos(it, t, w, h):
    im = _salita(w, h).copy(); d = ImageDraw.Draw(im); n = it.get("n", 2)
    for y in range(int(t * 50) % 26 + 70, 352, 26): d.line((184, y, 508, y), fill=(84, 94, 96), width=2)
    for i in range(3): x = 250 + i * 80; d.ellipse((x - 26, 214, x + 26, 266), fill=(122, 132, 134)); d.rounded_rectangle((x - 38, 262, x + 38, 346), 20, fill=(122, 132, 134))
    for i in range(n):
        k = ease((t - .3 - i * .3) / .25); r = 32 * k; x, y = 472 - (n - 1 - i) * 66, 116
        if r > 2: d.polygon([(x, y - r * 1.25), (x + r * .82, y), (x, y + r * 1.25), (x - r * .82, y)], fill=(255, 255, 255), outline=INK, width=4)
    if it.get("cama"):
        for i, (c, p) in enumerate((((96, 148, 206), (92, 58, 40)), ((236, 128, 142), (216, 168, 82)), ((120, 184, 126), (50, 40, 40)))): g = _nino(c, p, 12 if int(t * 4 + i) % 2 else 0); im.paste(g, (int(20 + i * 110 + 150 * max(0, t - .8)), 270 + int(4 * math.sin(t * 8 + i))), g)
        d = ImageDraw.Draw(im)
    elif it.get("edad"):
        k = ease((t - .9) / .3)
        if k > .05: d.ellipse((676 - 80 * k, 210 - 80 * k, 676 + 80 * k, 210 + 80 * k), fill=(255, 255, 255), outline=RED, width=12); d.text((676, 210), it["edad"], font=F(int(66 * k) + 1, "Black"), fill=INK, anchor="mm")
    if it.get("text"): tag(im, w // 2, 460, it["text"], ease((t - .5) / .3))
    return im


RIO = [(-20, 120), (110, 150), (190, 236), (200, 350), (270, 432), (400, 456), (530, 430), (600, 346), (580, 236), (500, 166), (480, 90), (560, 30), (700, 10), (840, 20)]
RIO = [(x, 490 - y) for x, y in RIO]                            # la curva se abre hacia el sur, a Tennessee


@functools.lru_cache(None)
def _campo(w, h):
    im = Image.new("RGB", (w, h), (172, 200, 132))

    def f(d, s):
        p, R, E = _tr(s, d)
        for a, c in (((20, 90, 140, 170), (150, 186, 118)), ((30, 200, 130, 280), (198, 206, 118)), ((660, 90, 780, 170), (150, 186, 118)), ((650, 330, 770, 410), (198, 206, 118)), ((290, 110, 370, 170), (206, 210, 124)), ((440, 120, 520, 180), (150, 186, 118)), ((250, 400, 360, 470), (206, 210, 124))): R(*a, c, 4)
        P = [RIO[0]]
        for i in range(len(RIO) - 1):
            a, b, c, e = RIO[max(0, i - 1)], RIO[i], RIO[i + 1], RIO[min(len(RIO) - 1, i + 2)]
            for j in range(1, 13): u = j / 12; P.append(tuple(.5 * (2 * b[m] + (c[m] - a[m]) * u + (2 * a[m] - 5 * b[m] + 4 * c[m] - e[m]) * u * u + (3 * b[m] - a[m] - 3 * c[m] + e[m]) * u ** 3) for m in (0, 1)))
        for q, c in ((62, INK), (48, (86, 148, 190)), (10, (150, 196, 220))):
            for x, y in P: E(x, y, q / 2, q / 2, c, 0)
            d.line([(x * s, y * s) for x, y in P], fill=c, width=int(q * s), joint="curve")
    l = S(w, h, f); im.paste(l, (0, 0), l); return im


@functools.lru_cache(None)
def _casa():
    def f(d, s): p, R, E = _tr(s, d); R(10, 30, 56, 64, (250, 246, 236), 5); p([(2, 34), (33, 6), (64, 34)], (170, 66, 54), 5); R(26, 42, 40, 64, (112, 74, 50), 4)
    return S(66, 70, f)


def meandro(it, t, w, h):
    im = _campo(w, h).copy(); d = ImageDraw.Draw(im); T = it.get("raya", 0); k = ease((t - T) / .9) if T else 1
    if k > 0:
        X = -10 + (w + 20) * k; x = -10
        while x < X: d.line((x, 296, min(x + 26, X), 296), fill=RED, width=9); x += 42
    for x, y, s in ((400, 334, "TENNESSEE"), (90, 60, "MISURI"), (402, 256, "KENTUCKY")): d.text((x, y), s, font=F(30, "Black"), fill=(255, 255, 255), anchor="mm", stroke_width=5, stroke_fill=INK)
    g = _casa(); n = it.get("casas", 3)
    for i, (x, y) in enumerate(((300, 150), (394, 84), (480, 160), (340, 90), (420, 150))[:n]): im.paste(g, (x, y), g)
    if it.get("coche"): c = _coche((58, 108, 172)); u = (t * .32) % 1; im.paste(c, (int(390 - 60 * math.sin(u * 3)), int(150 + 330 * u)), c)
    d = ImageDraw.Draw(im)
    if it.get("text"): tag(im, 640 if it.get("coche") else w // 2, 456 if it.get("coche") else 34, it["text"], ease((t - .5) / .3))
    return im


es.SC.update(estudio=estudio, rombos=rombos, meandro=meandro)
