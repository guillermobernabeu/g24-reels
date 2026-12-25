"""Trigésima tanda de escenas dibujadas para el motor v7; se registran solas en escenas.SC.

congreso   asamblea con tribuna, público y banderas                      {"who", "titulo", "text"}
destino    dos carteles para elegir y una maleta                         {"who", "a", "b", "elige": 0|1, "text"}
aldea_muro aldea rodeada por un muro; con «heli» aterriza un helicóptero {"heli": bool, "who", "text"}
pasillo    carretera entre dos muros por la que va un autobús            {"text"}
bar        bar de película con piano y dos bocadillos                    {"who", "antes", "ahora", "text"}
"""
import functools, math
from PIL import Image, ImageDraw

import escenas as es
import munecos as mu
from engine3 import F, ease, RED
from escenas import INK, S, grad, tag
from escenas2 import _flag
from escenas6 import _tr

PELO = [(58, 44, 40), (120, 112, 108), (92, 64, 44), (36, 34, 42), (170, 164, 158)]


@functools.lru_cache(None)
def _hall(w, h, titulo):
    im = grad(w, h, (92, 66, 52), (60, 42, 36)).copy(); d = ImageDraw.Draw(im)
    for x in range(0, w, 84): d.line((x, 0, x, 340), fill=(74, 52, 42), width=5)
    d.rounded_rectangle((170, 18, w - 170, 92), 10, fill=(244, 238, 222), outline=INK, width=7); d.text((w / 2, 55), titulo, font=F(38 if len(titulo) < 20 else 30, "Black"), fill=(38, 66, 130), anchor="mm")
    for i, f in enumerate(("fr", "it", "be", "nl", "de", "gb")):
        x = (40, 120, 200, 552, 632, 712)[i]; im.paste(_flag(f, 78, 48), (x, 116)); d.rectangle((x, 116, x + 77, 116 + 47), outline=INK, width=4)
    d.rectangle((-5, 330, w + 5, h + 5), fill=(126, 92, 66), outline=INK, width=6)
    return im


def congreso(it, t, w, h):
    im = _hall(w, h, it.get("titulo", "CONGRESO EUROPEO")).copy()
    mu.draw(im, it.get("who", "salvador_madariaga"), w / 2, 392, 290, t + .3, gest=it.get("gest", "explica"), talk=t % 3 < 2, seed=4); d = ImageDraw.Draw(im)
    d.polygon([(324, 312), (516, 312), (494, 400), (346, 400)], fill=(150, 104, 66)); d.line([(324, 312), (516, 312), (494, 400), (346, 400), (324, 312)], fill=INK, width=7, joint="curve")
    for x in (392, 448): d.line((x, 312, x + (420 - x) * .3, 284), fill=INK, width=6); d.ellipse((x - 9, 268, x + 9, 292), fill=(60, 62, 72), outline=INK, width=4)
    for fila, (y, r, n) in enumerate(((436, 24, 10), (486, 32, 8))):
        for i in range(n):
            x = (i + .5 + .25 * (fila % 2)) * w / n; m = 2 * math.sin(t * 1.9 + i * 1.7 + fila); z = 11 * abs(math.sin(t * 7 + i)) if it.get("aplaude") else 0
            d.ellipse((x - r, y - r - 14 + m, x + r, y + r - 14 + m), fill=PELO[(i * 3 + fila) % 5], outline=INK, width=5)
            d.rounded_rectangle((x - w / n * .42, y + 10, x + w / n * .42, h + 30), 14, fill=((62, 70, 96), (84, 78, 84))[(i + fila) % 2], outline=INK, width=5)
            if z: d.ellipse((x + r - 4, y - 34 - z, x + r + 16, y - 14 - z), fill=(236, 190, 160), outline=INK, width=4)
    if it.get("text"): tag(im, w // 2, 444, it["text"], ease((t - .6) / .3))
    return im


def destino(it, t, w, h):
    im = grad(w, h, (168, 200, 224), (232, 226, 204)).copy(); d = ImageDraw.Draw(im); d.rectangle((-5, 420, w + 5, h + 5), fill=(150, 146, 146), outline=INK, width=6)
    X = w * (1.15 - (t * .16) % 1.5); d.polygon([(X, 66), (X + 150, 56), (X + 176, 26), (X + 192, 26), (X + 184, 72), (X + 150, 84), (X + 10, 84)], fill=(244, 244, 246), outline=INK, width=5); d.polygon([(X + 70, 74), (X + 118, 74), (X + 138, 112), (X + 118, 112)], fill=(206, 210, 220), outline=INK, width=5)
    mu.draw(im, it.get("who", "gil_robles"), 176, h, h * .82, t + .3, gest="duda", talk=t % 3 < 1.6, seed=3); d = ImageDraw.Draw(im)
    d.rounded_rectangle((286, 404, 384, 478), 10, fill=(142, 92, 56), outline=INK, width=6); d.arc((314, 380, 356, 424), 180, 360, fill=INK, width=7); d.line((286, 436, 384, 436), fill=INK, width=4)
    d.rectangle((594, 128, 616, 480), fill=(122, 84, 54), outline=INK, width=6)
    for i, (k, y, s) in enumerate((("a", 150, -1), ("b", 262, 1))):
        z = ease((t - .5 - i * .7) / .35)
        if z <= 0: continue
        x0, x1 = 605 - 190 * z, 605 + 190 * z; on = it.get("elige") == i and t > 2.6; c = (250, 226, 120) if on else (250, 246, 232)
        p = [(x0 + 30, y), (x1, y), (x1, y + 86), (x0 + 30, y + 86), (x0, y + 43)] if s < 0 else [(x0, y), (x1 - 30, y), (x1, y + 43), (x1 - 30, y + 86), (x0, y + 86)]
        d.polygon(p, fill=c); d.line(p + [p[0]], fill=INK, width=7, joint="curve")
        if z > .9: tx = it.get(k, ""); d.text((605 - 8 * s, y + 43), tx, font=F(40 if len(tx) < 12 else 31, "Black"), fill=RED if on else INK, anchor="mm")
    if it.get("text"): tag(im, 590, 400, it["text"], ease((t - 1.6) / .3))
    return im


@functools.lru_cache(None)
def _aldea3(w, h):
    im = grad(w, h, (132, 158, 108), (104, 134, 88)).copy()

    def f(d, s):
        p, R, E = _tr(s, d)
        for i in range(46):                                     # bosque de fuera
            x, y = i * 197 % 860, i * 83 % 520
            if ((x - 420) / 372) ** 2 + ((y - 270) / 206) ** 2 > 1.02: E(x, y, 27, 23, (62, 100, 66), 5); E(x - 6, y - 7, 11, 8, (84, 126, 82), 0)
        O = [(420 + 330 * math.cos(a) * (1 + .06 * math.sin(3 * a)), 270 + 172 * math.sin(a)) for a in [q * math.pi / 24 for q in range(48)]]
        p([(x, y + 26) for x, y in O], (92, 92, 98), 8); p(O, (170, 194, 128), 8)
        q = [(x * s, y * s) for x, y in O + O[:2]]; d.line(q, fill=INK, width=30 * s, joint="curve"); d.line(q, fill=(208, 208, 212), width=18 * s, joint="curve")
        p([(160, 262), (410, 300), (690, 250), (694, 278), (412, 330), (156, 290)], (206, 196, 172), 5)
        for x, y, c in ((222, 178, (236, 226, 206)), (330, 158, (226, 206, 184)), (560, 164, (240, 232, 214)), (236, 336, (230, 214, 190)), (628, 324, (238, 226, 208))):
            R(x - 38, y, x + 38, y + 50, c, 6); p([(x - 50, y + 4), (x, y - 38), (x + 50, y + 4)], (176, 82, 62), 6); R(x - 10, y + 18, x + 10, y + 50, (110, 78, 56), 4); R(x + 16, y + 14, x + 30, y + 30, (120, 168, 192), 3)
    l = S(w, h, f); im.paste(l, (0, 0), l); return im


def aldea_muro(it, t, w, h):
    im = _aldea3(w, h).copy(); d = ImageDraw.Draw(im)
    if it.get("heli"):
        k = ease(t / 2.4); x, y = 690 - 250 * k, 60 + 316 * k - 6 * math.sin(t * 5) * (1 - k); r = 60 * k + 20
        d.ellipse((440 - r, 398 - r * .3, 440 + r, 398 + r * .3), fill=(120, 146, 92))
        d.line((x + 40, y - 6, x + 148, y - 22), fill=INK, width=24); d.line((x + 40, y - 6, x + 148, y - 22), fill=(92, 104, 72), width=12); d.ellipse((x + 132, y - 46, x + 164, y + 2), outline=INK, width=4)
        d.ellipse((x - 72, y - 46, x + 62, y + 34), fill=(108, 122, 82), outline=INK, width=8); d.pieslice((x - 66, y - 40, x + 26, y + 26), 150, 290, fill=(176, 214, 232), outline=INK, width=5)
        d.text((x + 24, y + 6), "U.S.", font=F(23, "Black"), fill="white", anchor="mm"); d.line((x - 60, y + 50, x + 56, y + 50), fill=INK, width=9)
        for q in (-34, 30): d.line((x + q, y + 30, x + q, y + 50), fill=INK, width=7)
        a = 130 * abs(math.cos(t * 19)) + 24; d.line((x, y - 46, x, y - 66), fill=INK, width=9); d.line((x - a, y - 66, x + a, y - 66), fill=(50, 52, 60), width=9)
    if it.get("who"): mu.draw(im, it["who"], 690, h, h * .6, t + .3, gest=it.get("gest", "saluda"), talk=t % 3 < 1.6, seed=3)
    if it.get("text"): tag(im, w // 2, 42, it["text"], ease((t - .5) / .3))
    return im


@functools.lru_cache(None)
def _pas(w, h):
    im = grad(w, h, (156, 182, 206), (216, 218, 210)).copy()

    def f(d, s):
        p, R, E = _tr(s, d)
        for i in range(16): x = i * 58; E(x, 186 + i * 37 % 26, 44, 48, (70, 104, 72), 6)
        R(-10, 214, w + 10, h + 10, (150, 164, 116), 0); p([(396, 214), (444, 214), (800, h + 10), (40, h + 10)], (98, 98, 106), 7)
        for g in (-1, 1):
            c = 420; p([(c + g * 34, 196), (c + g * 34, 218), (c + g * 420, h + 10), (c + g * 430, h + 10), (c + g * 430, 120)], (206, 206, 210), 8)
            d.line([((c + g * 34) * s, 196 * s), ((c + g * 430) * s, 120 * s)], fill=INK, width=26 * s); d.line([((c + g * 34) * s, 196 * s), ((c + g * 430) * s, 120 * s)], fill=(178, 178, 184), width=13 * s)
            for q in (.12, .26, .46, .72): x = c + g * (34 + 396 * q); d.line((x * s, (200 - 76 * q) * s, x * s, (218 + 300 * q) * s), fill=(140, 140, 148), width=5 * s)
    l = S(w, h, f); im.paste(l, (0, 0), l); return im


def pasillo(it, t, w, h):
    im = _pas(w, h).copy(); d = ImageDraw.Draw(im)
    for i in range(7): u = ((i / 7 + t * .16) % 1) ** 2; y = 220 + 300 * u; d.line((420, y, 420, y + 6 + 40 * u), fill=(244, 240, 224), width=int(3 + 9 * u))
    k = .34 + .66 * ease(t / 4.2); B = 118 * k; H = 218 * k; x = 420 - 12 * k; y = 236 + 236 * k + 2 * math.sin(t * 16)
    for q in (-.7, .7): d.rounded_rectangle((x + B * q - 17 * k, y - 26 * k, x + B * q + 17 * k, y + 14 * k), 6, fill=(34, 34, 40), outline=INK, width=4)
    d.rounded_rectangle((x - B, y - H, x + B, y - 6 * k), int(22 * k), fill=(246, 204, 74), outline=INK, width=8); d.rounded_rectangle((x - B * .84, y - H * .76, x + B * .84, y - H * .36), int(10 * k), fill=(168, 206, 226), outline=INK, width=6)
    d.rounded_rectangle((x - B * .66, y - H * .95, x + B * .66, y - H * .81), 5, fill=(26, 26, 32)); d.text((x, y - H * .88), "18 STEINSTÜCKEN", font=F(max(9, int(17 * k)), "Black"), fill=(255, 214, 90), anchor="mm")
    d.ellipse((x - 18 * k, y - H * .62, x + 18 * k, y - H * .44), fill=(236, 190, 160), outline=INK, width=4); d.rectangle((x - 24 * k, y - H * .45, x + 24 * k, y - H * .37), fill=(50, 70, 110))
    for q in (-.74, .74): d.ellipse((x + B * q - 15 * k, y - 62 * k, x + B * q + 15 * k, y - 32 * k), fill=(255, 250, 214), outline=INK, width=4)
    if it.get("text"): tag(im, w // 2, 46, it["text"], ease((t - .8) / .3))
    return im


@functools.lru_cache(None)
def _bar(w, h):
    im = grad(w, h, (92, 84, 92), (48, 44, 54)).copy()

    def f(d, s):
        p, R, E = _tr(s, d)
        for x in (70, 420, 770):                                # arcos moros
            R(x - 92, 150, x + 92, 400, (122, 114, 118), 7); E(x, 150, 92, 82, (122, 114, 118), 7); R(x - 88, 146, x + 88, 396, (122, 114, 118), 0); R(x - 60, 170, x + 60, 400, (70, 66, 80), 5); E(x, 170, 60, 54, (70, 66, 80), 5); R(x - 57, 168, x + 57, 398, (70, 66, 80), 0)
        for x in (246, 594): d.line((x * s, 0, x * s, 62 * s), fill=INK, width=5 * s); p([(x - 22, 62), (x + 22, 62), (x + 34, 100), (x, 124), (x - 34, 100)], (236, 206, 130), 5)
        R(-10, 398, w + 10, h + 10, (62, 54, 58), 6)
    l = S(w, h, f); im.paste(l, (0, 0), l); return im


def bar(it, t, w, h):
    im = _bar(w, h).copy(); d = ImageDraw.Draw(im)
    d.rounded_rectangle((610, 300, 806, h + 6), 10, fill=(222, 214, 196), outline=INK, width=7); d.rectangle((590, 384, 806, 416), fill=(250, 248, 240), outline=INK, width=5)
    for i in range(9): d.rectangle((604 + i * 22, 384, 614 + i * 22, 402 + (5 if int(t * 6) % 9 == i else 0)), fill=INK)
    mu.draw(im, it.get("who", "rick"), 176, h, h * .84, t + .3, gest=it.get("gest", "explica"), talk=t % 3 < 2, seed=3); d = ImageDraw.Draw(im)
    for i, (k, y, lab, c) in enumerate((("antes", 34, "EN INGLÉS", (252, 250, 242)), ("ahora", 172, "EN ESPAÑOL, 1946", (252, 226, 200)))):
        z = ease((t - .4 - i * 1.7) / .3)
        if not it.get(k) or z <= 0: continue
        x0, x1 = 322, 322 + 484 * z; d.rounded_rectangle((x0, y, x1, y + 118), 18, fill=c, outline=INK, width=7)
        if not i: d.polygon([(326, y + 58), (278, y + 92), (326, y + 88)], fill=c); d.line([(324, y + 58), (278, y + 92), (324, y + 88)], fill=INK, width=6)
        if z > .9:
            d.text((x0 + 24, y + 28), lab, font=F(21, "Black"), fill=RED if i else (96, 96, 108), anchor="lm"); tx = it[k]; d.text((564, y + 74), tx, font=F(38 if len(tx) < 20 else 31, "Black"), fill=INK, anchor="mm")
            if not i and it.get("ahora") and t > 2: m = ease((t - 2) / .3); n = d.textlength(tx, font=F(38 if len(tx) < 20 else 31, "Black")) / 2 + 8; d.line((564 - n, y + 76, 564 - n + 2 * n * m, y + 76), fill=RED, width=9)
    if it.get("text"): tag(im, 440, 40 if not it.get("antes") else 444, it["text"], ease((t - .5) / .3))
    return im


es.SC.update(congreso=congreso, destino=destino, aldea_muro=aldea_muro, pasillo=pasillo, bar=bar)
