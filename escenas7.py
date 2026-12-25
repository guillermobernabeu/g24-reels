"""Séptima tanda de escenas dibujadas para el motor v7; se registran solas en escenas.SC.

seiscientos  coche pequeño en la carretera, o en fila    {"fase": "carretera|cola", "who", "text"}
refugio      casa con búnker debajo                      {"flag", "text", "gente": bool}
coplas       calle con farolillos y copleros             {"who", "sello", "text"}
maletin      playa con barca y maletín con documentos    {"abre": segundo, "text"}
sacos        barco que descarga sacos de trigo           {"flag", "n", "text"}
"""
import functools, math
from PIL import Image, ImageDraw

import escenas as es
import munecos as mu
from engine3 import F, ease, RED
from escenas import INK, S, grad, sello, tag, waves
from escenas2 import bandera
from escenas6 import _tr


@functools.lru_cache(None)
def _coche(col):
    def f(d, s):
        p, R, E = _tr(s, d)
        p([(14, 120), (20, 88), (56, 74), (92, 26), (116, 16), (206, 16), (240, 40), (262, 76), (292, 90), (298, 124), (292, 140), (18, 140)], col)
        p([(72, 74), (102, 34), (146, 30), (146, 74)], (196, 226, 238), 5); p([(158, 30), (204, 32), (236, 74), (158, 74)], (196, 226, 238), 5)
        d.line((152 * s, 80 * s, 152 * s, 134 * s), fill=INK, width=int(4 * s)); d.line((164 * s, 92 * s, 184 * s, 92 * s), fill=INK, width=int(5 * s))
        E(286, 104, 9, 12, (255, 236, 160), 4); R(4, 126, 34, 138, (206, 212, 218), 4); R(276, 126, 306, 138, (206, 212, 218), 4)
    return S(310, 150, f)


def _auto(im, x, y, t, col, e=1.0, v=1):
    c = _coche(col); b = 2 * math.sin(t * 12 + x) * v
    if e != 1: c = c.resize((int(310 * e), int(150 * e)))
    im.paste(c, (int(x), int(y + b)), c); d = ImageDraw.Draw(im)
    for wx in (72, 236):
        cx, cy, r = x + wx * e, y + 140 * e, 27 * e
        d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(44, 42, 50), outline=INK, width=4); d.ellipse((cx - r * .5, cy - r * .5, cx + r * .5, cy + r * .5), fill=(214, 220, 226), outline=INK, width=3)
        a = t * 9 * v; d.line((cx - r * .45 * math.cos(a), cy - r * .45 * math.sin(a), cx + r * .45 * math.cos(a), cy + r * .45 * math.sin(a)), fill=INK, width=3)


COL = ((236, 226, 196), (124, 172, 190), (204, 84, 70), (150, 178, 130), (240, 240, 236))


def seiscientos(it, t, w, h):
    cola = it.get("fase") == "cola"
    im = grad(w, h, (138, 196, 232), (244, 232, 202)).copy(); d = ImageDraw.Draw(im)
    d.ellipse((650, 40, 740, 130), fill=(255, 222, 110), outline=INK, width=5)
    o = 0 if cola else t * 40
    for i in range(6):
        x = (i * 230 - o) % 1380 - 260; d.polygon([(x, 330), (x + 130, 190 + 30 * (i % 3)), (x + 280, 330)], fill=(176 - 8 * (i % 3), 168, 116), outline=INK, width=5)
    d.rectangle((-10, 326, w + 10, h + 10), fill=(206, 184, 126), outline=INK, width=5); d.rectangle((-10, 390, w + 10, h + 10), fill=(98, 98, 108), outline=INK, width=5)
    if cola:
        for i in range(5): _auto(im, 40 + i * 168 - t * 6, 286, t, COL[i], .52, .3)
        d = ImageDraw.Draw(im)
        for i in range(9): d.rectangle(((i * 110 - t * 0) % 990 - 60, 446, (i * 110) % 990, 456), fill=(246, 240, 220))
        if it.get("who"): mu.draw(im, it["who"], 690, h + 6, h * .8, t, gest="duda", talk=t % 3 < 1.6, seed=1)
    else:
        for i in range(9): x = (i * 130 - t * 320) % 1170 - 130; d.rectangle((x, 462, x + 70, 474), fill=(246, 240, 220))
        x = 250 + 40 * math.sin(t * .8)
        d.rectangle((x + 100, 236, x + 196, 262), fill=(150, 94, 58), outline=INK, width=5); d.rectangle((x + 118, 214, x + 180, 238), fill=(204, 84, 70), outline=INK, width=5)
        _auto(im, x, 258, t, COL[0])
    if it.get("text"): tag(im, w / 2 - (90 if cola and it.get("who") else 0), 44, it["text"], ease((t - .7) / .3))
    return im


@functools.lru_cache(None)
def _ref(w, h):
    im = grad(w, h, (140, 190, 226), (228, 238, 236)).copy()

    def f(d, s):
        p, R, E = _tr(s, d)
        p([(-10, 200), (130, 40), (250, 170), (560, 20), (720, 160), (w + 10, 90), (w + 10, 230), (-10, 230)], (150, 168, 184), 5)
        p([(86, 92), (130, 40), (172, 86), (140, 78), (124, 96)], (255, 255, 255), 3); p([(500, 50), (560, 20), (612, 66), (570, 56), (540, 70)], (255, 255, 255), 3)
        R(-10, 210, w + 10, h + 10, (122, 92, 68)); R(-10, 200, w + 10, 222, (108, 156, 86))
        for x, y in ((40, 300), (90, 420), (760, 280), (800, 440), (50, 480)): E(x, y, 16, 10, (150, 122, 96), 4)
        p([(264, 110), (420, 30), (576, 110)], (168, 82, 58)); R(290, 108, 550, 204, (246, 234, 208)); R(392, 140, 448, 204, (150, 94, 58)); R(316, 130, 368, 170, (150, 204, 226), 5); R(472, 130, 524, 170, (150, 204, 226), 5)
        R(392, 204, 448, 270, (90, 92, 100), 5)
        for i in range(4): d.line((396 * s, (216 + i * 14) * s, 444 * s, (216 + i * 14) * s), fill=(200, 204, 210), width=int(5 * s))
        R(130, 262, 710, 470, (128, 132, 140), 12); R(152, 284, 688, 450, (216, 218, 212), 5)
        for y in (330, 392):
            R(170, y, 300, y + 14, (90, 110, 130), 4); R(540, y, 670, y + 14, (90, 110, 130), 4); R(172, y - 16, 204, y, (250, 250, 246), 3); R(636, y - 16, 668, y, (250, 250, 246), 3)
        E(420, 306, 13, 13, (255, 236, 150), 4)
    l = S(w, h, f); im.paste(l, (0, 0), l)
    return im


def refugio(it, t, w, h):
    from escenas2 import _persona, _esc
    im = _ref(w, h).copy()
    bandera(im, it.get("flag", "ch"), 600, 200, 66, t)
    n = 5 if it.get("gente", True) else 0
    for i in range(n):
        k = ease((t - .5 - i * .45) / .7)
        if k <= 0: continue
        fr = int(t * 5 + i) % 2 if k < 1 else 0; p = _esc(i, fr, .8)
        im.paste(p, (int(400 + (i - 2) * 48 * k - p.width / 2 + 20), int(450 - p.height + 6 - 150 * (1 - k))), p)
    if not n:                                                 # cajas y botellas de vino
        d = ImageDraw.Draw(im)
        for i, (x, y, a) in enumerate(((320, 396, 54), (384, 396, 54), (350, 344, 52), (450, 390, 60), (180, 346, 46), (236, 346, 46), (560, 346, 46))):
            if t > .3 + i * .22: d.rectangle((x, y, x + a, y + (54 if y > 343 and y != 346 else 46)), fill=(196, 148, 94), outline=INK, width=5); d.line((x + a / 2, y, x + a / 2, y + 44), fill=(236, 216, 170), width=6)
        for i in range(5):
            x = 556 + i * 22
            if t > 1.6 + i * .15: d.rounded_rectangle((x, 414, x + 15, 448), 4, fill=(84, 30, 52), outline=INK, width=3); d.rectangle((x + 5, 402, x + 10, 416), fill=(84, 30, 52), outline=INK, width=2)
    if it.get("text"): tag(im, w / 2, 40, it["text"], ease((t - .8) / .3))
    return im


def coplas(it, t, w, h):
    from escenas4 import _plaza
    im = _plaza(w, h).copy(); d = ImageDraw.Draw(im)
    for y0, sg in ((36, 26), (96, 30)):
        P = [(x, y0 + sg * math.sin(math.pi * ((x % 280) / 280)) + 3 * math.sin(t * 2 + x)) for x in range(-10, w + 20, 20)]
        d.line(P, fill=INK, width=4)
        for i, (x, y) in enumerate(P[2::4]): d.ellipse((x - 14, y, x + 14, y + 34), fill=((232, 84, 70), (250, 206, 90), (90, 170, 150), (110, 130, 210))[i % 4], outline=INK, width=4)
    if not it.get("solo"):
        for x, e, s_ in ((250, .7, 1), (590, .7, 2)): mu.draw(im, it.get("who", "chirigotero"), x, h + 6, h * e, t + s_ * .2, gest="brazos", talk=t % 2 < 1.3, seed=s_ + 2)
    mu.draw(im, it.get("who", "chirigotero"), 420, h + 8, h * .8, t + .4, gest="brazos" if t % 3 < 1.5 else "saluda", talk=t % 2.4 < 1.7, seed=1)
    if it.get("sello"): sello(im, it["sello"], w / 2, 330, (t - it.get("sello_t", 1.4)) / .2, (206, 26, 34), -8, 58, 420)
    if it.get("text"): tag(im, w / 2, h - 58, it["text"], ease((t - .7) / .3))
    return im


def maletin(it, t, w, h):
    im = grad(w, h, (150, 200, 226), (248, 226, 188)).copy(); d = ImageDraw.Draw(im)
    d.ellipse((90, 60, 180, 150), fill=(255, 226, 130), outline=INK, width=5); waves(im, 214, t, (70, 144, 180, 255), 7, 1.1, 180)
    y = 210 + 5 * math.sin(t * 1.6); d = ImageDraw.Draw(im)
    d.polygon([(560, y), (770, y), (736, y + 46), (594, y + 46)], fill=(196, 84, 66), outline=INK, width=6); d.line((664, y, 664, y - 110), fill=INK, width=9); d.polygon([(672, y - 104), (672, y - 14), (752, y - 14)], fill=(250, 244, 226), outline=INK, width=5)
    waves(im, 268, t, (92, 168, 196, 245), 5, 1.4, 160, 1); d = ImageDraw.Draw(im)
    d.polygon([(-10, 340), (260, 316), (560, 334), (w + 10, 306), (w + 10, h + 10), (-10, h + 10)], fill=(236, 208, 148), outline=INK, width=6)
    a = it.get("abre"); k = ease((t - a) / .6) if a is not None else 0
    if k > 0:                                                 # salen los papeles
        for i, (n, x, r) in enumerate((("GRECIA", 260, -8), ("CERDEÑA", 540, 7))):
            l = Image.new("RGBA", (190, 150)); e = ImageDraw.Draw(l); e.rectangle((6, 6, 184, 144), fill=(252, 246, 226), outline=INK, width=6)
            for j in range(3): e.line((24, 78 + j * 20, 164 - 30 * (j == 2), 78 + j * 20), fill=(176, 168, 152), width=6)
            e.text((95, 42), n, font=F(30, "Black"), fill=RED, anchor="mm"); l = l.rotate(r, Image.BICUBIC, expand=True)
            im.paste(l, (int(420 + (x - 420) * k * 1.2 - l.width / 2), int(360 - 160 * k - l.height / 2 + 6 * math.sin(t * 2 + i))), l)
        d = ImageDraw.Draw(im)
    d.rounded_rectangle((374, 352, 466, 392), 14, outline=INK, width=22); d.rounded_rectangle((378, 356, 462, 392), 12, outline=(96, 60, 40), width=10)
    d.rounded_rectangle((286, 382, 554, 484), 14, fill=(142, 90, 56), outline=INK, width=8); d.rectangle((290, 414, 550, 426), fill=(108, 66, 42)); d.rectangle((402, 406, 438, 438), fill=(230, 190, 90), outline=INK, width=5)
    d.line([(554, 440), (600, 452), (640, 436), (690, 456)], fill=(120, 124, 132), width=7)
    if it.get("text"): tag(im, w / 2, 40, it["text"], ease((t - .7) / .3))
    return im


def sacos(it, t, w, h):
    im = es.bg("mar", w, h).copy(); d = ImageDraw.Draw(im); waves(im, 300, t, (78, 160, 206, 255), 6, 1.2, 180); d = ImageDraw.Draw(im)
    y = 4 * math.sin(t * 1.6)
    d.polygon([(-20, 210 + y), (470, 210 + y), (426, 360 + y), (-20, 360 + y)], fill=(38, 48, 76), outline=INK, width=7); d.rectangle((-20, 212 + y, 466, 228 + y), fill=(116, 172, 214)); d.rectangle((60, 120 + y, 280, 210 + y), fill=(248, 246, 240), outline=INK, width=6); d.rectangle((140, 50 + y, 200, 122 + y), fill=(116, 172, 214), outline=INK, width=6)
    for i in range(4): d.ellipse((82 + i * 48, 148 + y, 108 + i * 48, 174 + y), fill=(110, 170, 200), outline=INK, width=4)
    bandera(im, it.get("flag", "ar"), 350, 212 + y, 80, t); waves(im, 350, t, (46, 138, 188, 245), 8, 1.5, 150, 1); d = ImageDraw.Draw(im)
    d.rectangle((490, 372, w + 10, h + 10), fill=(168, 160, 148), outline=INK, width=6)
    def saco(x, yy):
        d.rounded_rectangle((x, yy, x + 84, yy + 52), 18, fill=(224, 190, 124), outline=INK, width=5); d.text((x + 42, yy + 27), "TRIGO", font=F(20, "Black"), fill=(120, 84, 40), anchor="mm")
    n = int(min(9, max(0, t * 2.2)))
    G = [(516, 320), (606, 320), (696, 320), (786, 320), (560, 268), (650, 268), (740, 268), (606, 216), (696, 216)]
    for g in G[:n]: saco(*g)
    if n < 9:
        u = (t * 2.2) % 1; X, Y = G[n]; saco(400 + (X - 400) * u, 200 + (Y - 200) * u - 120 * math.sin(math.pi * u))
    if it.get("text"): tag(im, w / 2 + 60, 40, it["text"], ease((t - .7) / .3))
    return im


for _n in ("seiscientos", "refugio", "coplas", "maletin", "sacos"):
    es.SC[_n] = globals()[_n]
