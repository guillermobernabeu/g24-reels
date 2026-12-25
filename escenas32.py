"""Trigésima segunda tanda de escenas dibujadas para el motor v7; se registran solas en escenas.SC.

arbol     árbol que tapa la vista entre dos puestos; con «cae» lo talan        {"cae": bool, "text"}
fuerza    todo lo que mandaron para cortar un árbol: aviones, helicópteros…     {"text"}
regalo    isla con un lazo que se quita al llegar la bandera                    {"flag", "quita": bool, "text"}
mesa      mesa puesta; a la izquierda lo del pueblo y a la derecha lo del Pardo {"who", "platos": [..], "text"}
"""
import functools, math
from PIL import Image, ImageDraw

import escenas as es
import munecos as mu
from engine3 import F, ease, RED
from escenas import INK, S, grad, tag
from escenas2 import _flag, bandera
from escenas6 import _tr


@functools.lru_cache(None)
def _dmz(w, h):
    im = grad(w, h, (168, 200, 220), (228, 226, 204)).copy()

    def f(d, s):
        p, R, E = _tr(s, d); p([(-10, 300), (120, 214), (260, 270), (430, 190), (600, 264), (740, 204), (w + 10, 270), (w + 10, 360), (-10, 360)], (134, 158, 118), 7); R(-10, 348, w + 10, h + 10, (178, 186, 122), 6)
        p([(-10, 440), (w + 10, 418), (w + 10, 462), (-10, 486)], (206, 192, 154), 5)
        for x, c in ((110, (92, 132, 178)), (730, (92, 132, 178))):   # puestos de control
            for g in (-34, 34): d.line(((x + g) * s, 300 * s, (x + g * 1.3) * s, 420 * s), fill=INK, width=12 * s)
            R(x - 58, 226, x + 58, 306, c, 7); R(x - 42, 240, x + 42, 272, (206, 226, 234), 5); p([(x - 74, 230), (x, 192), (x + 74, 230)], (74, 74, 84), 7)
    l = S(w, h, f); im.paste(l, (0, 0), l); return im


@functools.lru_cache(None)
def _alamo():
    def f(d, s):
        p, R, E = _tr(s, d); p([(118, 380), (128, 190), (152, 190), (164, 380)], (128, 94, 66), 7); d.line([(140 * s, 250 * s), (98 * s, 180 * s)], fill=INK, width=15 * s); d.line([(142 * s, 230 * s), (188 * s, 160 * s)], fill=INK, width=15 * s)
        B = ((140, 84, 66), (84, 140, 58), (198, 134, 60), (112, 190, 50), (174, 196, 50), (140, 150, 70))
        for x, y, r in B: E(x, y, r, r, (76, 128, 74), 7)
        for x, y, r in B: E(x, y, r - 5, r - 5, (76, 128, 74), 0)
        for x, y in ((116, 66), (76, 130), (190, 118), (146, 160), (166, 70)): E(x, y, 17, 12, (112, 162, 96), 0)
    return S(280, 390, f)


def arbol(it, t, w, h):
    im = _dmz(w, h).copy(); a = _alamo(); k = min(1, max(0, (t - 1.7) / .9)) ** 2 if it.get("cae") else 0
    if k > 0:                                                    # cae girando sobre la base
        l = Image.new("RGBA", (w, h)); l.paste(a, (280, 40), a); l = l.rotate(-82 * k, Image.BICUBIC, center=(420, 416)); im.paste(l, (0, 0), l); d = ImageDraw.Draw(im); d.rounded_rectangle((396, 390, 444, 424), 5, fill=(150, 112, 78), outline=INK, width=6); d.ellipse((398, 382, 442, 400), fill=(226, 196, 146), outline=INK, width=5)
        if t < 3.4 and k >= 1:
            for i in range(6): u = (t - 2.6) * 1.2; x = 560 + (i - 2.5) * 70 * (1 + u); r = 22 * (1 - min(1, u)) + 4; d.ellipse((x - r, 414 - 30 * u - r, x + r, 414 - 30 * u + r), fill=(222, 212, 184), outline=INK, width=4)
    else: im.paste(a, (280 + int(3 * math.sin(t * 2)), 40), a)
    d = ImageDraw.Draw(im)
    if not it.get("cae") or k >= 1:                              # línea de visión entre puestos
        fin = 660 if k >= 1 else 330; z = ease((t - (2.8 if k >= 1 else .6)) / .6)
        for i in range(24):
            x = 172 + i * 21
            if x < 172 + (fin - 172) * z: d.line((x, 256, x + 11, 256), fill=(60, 160, 90) if k >= 1 else RED, width=8)
        if k < 1 and z >= 1: d.line((318, 238, 354, 274), fill=RED, width=12); d.line((354, 238, 318, 274), fill=RED, width=12)
    else:
        for i in (0, 1):                                         # hacha
            q = -30 + 50 * abs(math.sin(t * 6)); r = math.radians(q); x, y = 500, 400; X, Y = x - 92 * math.cos(r), y - 92 * math.sin(r) - 20
            d.line((x, y, X, Y), fill=INK, width=16); d.line((x, y, X, Y), fill=(176, 126, 80), width=8); d.polygon([(X - 24, Y - 20), (X + 12, Y - 14), (X + 12, Y + 14), (X - 24, Y + 24)], fill=(196, 202, 212), outline=INK, width=5)
    if it.get("text"): tag(im, w // 2, 440, it["text"], ease((t - .5) / .3))
    return im


def _heli(d, x, y, t, z=1.):
    d.line((x + 24 * z, y - 4 * z, x + 92 * z, y - 14 * z), fill=INK, width=int(15 * z)); d.line((x + 24 * z, y - 4 * z, x + 92 * z, y - 14 * z), fill=(92, 104, 72), width=int(7 * z)); d.ellipse((x - 44 * z, y - 28 * z, x + 38 * z, y + 21 * z), fill=(108, 122, 82), outline=INK, width=6); d.pieslice((x - 40 * z, y - 24 * z, x + 16 * z, y + 16 * z), 150, 290, fill=(176, 214, 232), outline=INK, width=4)
    a = (76 * abs(math.cos(t * 19)) + 16) * z; d.line((x, y - 28 * z, x, y - 40 * z), fill=INK, width=6); d.line((x - a, y - 40 * z, x + a, y - 40 * z), fill=(50, 52, 60), width=6)


def fuerza(it, t, w, h):
    im = _dmz(w, h).copy(); a = _alamo().resize((168, 234)); im.paste(a, (336, 186), a); d = ImageDraw.Draw(im)
    for i in range(3):                                           # bombarderos
        x = -200 + (t * 120 + i * 330) % (w + 380); y = 44 + i % 2 * 36; d.polygon([(x - 78, y), (x + 62, y - 8), (x + 86, y), (x + 62, y + 8)], fill=(120, 128, 138), outline=INK, width=4); d.polygon([(x + 20, y), (x - 40, y - 46), (x - 56, y - 46), (x - 22, y)], fill=(146, 154, 164), outline=INK, width=4); d.polygon([(x + 20, y), (x - 40, y + 46), (x - 56, y + 46), (x - 22, y)], fill=(146, 154, 164), outline=INK, width=4); d.polygon([(x - 78, y), (x - 96, y - 22), (x - 82, y - 22), (x - 60, y - 4)], fill=(146, 154, 164), outline=INK, width=4)
    k = ease(t / 1.4)
    for i, (x, y) in enumerate(((220, 150), (560, 132), (690, 180), (90, 196))): _heli(d, x + 300 * (1 - k) * (1 if x > 400 else -1), y + 5 * math.sin(t * 4 + i), t + i * .13, .9)
    for i in range(7):                                           # soldados
        x = 60 + i * 120 + (0 if i < 3 else 30); y = 418 + 5 * abs(math.sin(t * 6 + i)); d.rounded_rectangle((x - 20, y, x + 20, h + 8), 10, fill=(98, 112, 76), outline=INK, width=5); d.ellipse((x - 17, y - 32, x + 17, y + 4), fill=(236, 190, 160), outline=INK, width=5); d.pieslice((x - 21, y - 42, x + 21, y + 4), 180, 360, fill=(84, 98, 66), outline=INK, width=5)
    if it.get("text"): tag(im, w // 2, 300, it["text"], ease((t - 1) / .3))
    return im


@functools.lru_cache(None)
def _cayo(w, h):
    im = grad(w, h, (72, 178, 206), (30, 116, 168)).copy()

    def f(d, s):
        p, R, E = _tr(s, d); q = [(130, 330), (220, 280), (350, 262), (480, 268), (600, 246), (720, 280), (736, 322), (640, 356), (500, 362), (380, 386), (240, 380)]
        p([(x + (x - 430) * .1, y + (y - 320) * .4) for x, y in q], (130, 212, 220), 0); p([(x, y + 12) for x, y in q], (236, 218, 166), 7); p([(x * .84 + 68, y * .7 + 94) for x, y in q], (112, 170, 98), 6)
        for x, y in ((250, 300), (350, 288), (610, 278), (560, 300)):
            d.line((x * s, y * s, (x + 8) * s, (y - 62) * s), fill=INK, width=15 * s); d.line((x * s, y * s, (x + 8) * s, (y - 62) * s), fill=(158, 114, 74), width=8 * s)
            for g in (-160, -125, -90, -50, -15): r = math.radians(g); p([(x + 8, y - 62), (x + 8 + 26 * math.cos(r), y - 74 + 20 * math.sin(r)), (x + 8 + 50 * math.cos(r), y - 50 + 22 * math.sin(r))], (62, 134, 78), 4)
    l = S(w, h, f); im.paste(l, (0, 0), l); return im


def regalo(it, t, w, h):
    im = _cayo(w, h).copy(); d = ImageDraw.Draw(im); q = ease((t - 1.6) / .7) if it.get("quita") else 0
    for i in range(9):
        x = (i * 173 + t * 16) % (w + 80) - 40; y = (30, 90, 150, 440, 478)[i % 5]; d.arc((x, y, x + 44, y + 13), 200, 340, fill=(170, 224, 232), width=4)
    if it.get("flag"):
        k = ease((t - .5) / .5) if not it.get("quita") else 1 - q
        if k > 0: bandera(im, it["flag"], 470, 318, int(92 * k) + 18, t); d = ImageDraw.Draw(im)
    if q < 1:                                                    # lazo de regalo
        z = 1 + .04 * math.sin(t * 5); y = 196 - 330 * q
        l = Image.new("RGBA", (w, h)); e = ImageDraw.Draw(l); x = 210
        for g in (-1, 1): e.polygon([(x, y), (x + g * 84 * z, y - 46), (x + g * 96 * z, y + 26)], fill=(216, 48, 56)); e.line([(x, y), (x + g * 84 * z, y - 46), (x + g * 96 * z, y + 26), (x, y)], fill=INK, width=7, joint="curve"); e.polygon([(x, y), (x + g * 46, y + 84), (x + g * 16, y + 90)], fill=(190, 36, 46), outline=INK, width=6)
        e.ellipse((x - 21, y - 21, x + 21, y + 21), fill=(236, 74, 78), outline=INK, width=7); im.paste(l, (0, 0), l)
    if it.get("text"): tag(im, w // 2, 440, it["text"], ease((t - .5) / .3))
    return im


@functools.lru_cache(None)
def _comedor(w, h):
    im = grad(w, h, (128, 54, 56), (92, 36, 42)).copy()

    def f(d, s):
        p, R, E = _tr(s, d)
        for x in range(30, w, 84): p([(x, 60), (x + 14, 84), (x, 108), (x - 14, 84)], (146, 70, 68), 0); p([(x + 42, 160), (x + 56, 184), (x + 42, 208), (x + 28, 184)], (146, 70, 68), 0)
        R(-10, 356, w + 10, h + 10, (248, 244, 234), 7)
        for x in range(0, w + 60, 60): p([(x, 440), (x + 30, 470), (x + 60, 440)], (232, 224, 206), 4)
    l = S(w, h, f); im.paste(l, (0, 0), l); return im


def mesa(it, t, w, h):
    im = _comedor(w, h).copy(); mu.draw(im, it.get("who", "franco_1940"), 170, 410, 330, t + .3, gest=it.get("gest", "explica"), talk=t % 3 < 1.5, seed=3)
    im.paste(_comedor(w, h).crop((0, 353, w, h)), (0, 353)); d = ImageDraw.Draw(im); P = it.get("platos", ["Fabada", "Merluza", "Quesos y fruta"])
    d.rounded_rectangle((420, 26, 800, 86 + 58 * len(P)), 10, fill=(252, 248, 236), outline=INK, width=7); d.text((610, 58), it.get("titulo", "MENÚ"), font=F(31, "Black"), fill=RED, anchor="mm")
    C = {0: ((206, 116, 58), (244, 226, 190)), 1: ((240, 236, 226), (150, 190, 110)), 2: ((246, 208, 96), (214, 70, 70))}
    for i, n in enumerate(P):
        k = ease((t - .5 - i * .6) / .3)
        if k <= 0: continue
        d.text((610, 104 + 58 * i), n, font=F(int(31 * k) + 1, "Black"), fill=INK, anchor="mm"); x = 330 + i * 176; y = 392 - 60 * (1 - k)
        d.ellipse((x - 78, y - 26, x + 78, y + 30), fill="white", outline=INK, width=6); d.ellipse((x - 54, y - 20, x + 54, y + 16), fill=C[i % 3][0], outline=INK, width=5)
        for j in range(5): a = j * 1.26; d.ellipse((x + 30 * math.cos(a) - 9, y - 2 + 9 * math.sin(a) - 6, x + 30 * math.cos(a) + 9, y - 2 + 9 * math.sin(a) + 6), fill=C[i % 3][1], outline=INK, width=3)
        for j in (-1, 1): u = (t * .8 + j * .25) % 1; d.arc((x + j * 18 - 8, y - 62 - 26 * u, x + j * 18 + 8, y - 30 - 26 * u), 90, 270, fill=(236, 226, 220), width=4)
    if it.get("text"): tag(im, w // 2, 440, it["text"], ease((t - .8) / .3))
    return im


es.SC.update(arbol=arbol, fuerza=fuerza, regalo=regalo, mesa=mesa)
