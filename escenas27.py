"""Vigesimoséptima tanda de escenas dibujadas para el motor v7; se registran solas en escenas.SC.

rotulo     letrero de calle al que le cambian el nombre               {"antes", "ahora", "who", "text"}
escudo     camiseta de fútbol con el nombre viejo tachado             {"antes", "ahora", "col", "who", "text"}
diamante   zona neutral en el desierto entre dos países               {"reparte": bool, "text"}
cuello     dos círculos de ocupación que no se tocan                  {"text"}
carreta    contrabando nocturno de vino junto al Rin                  {"text"}
"""
import functools, math
from PIL import Image, ImageDraw

import escenas as es
import munecos as mu
from engine3 import F, ease, RED
from escenas import INK, S, grad, tag
from escenas2 import _flag
from escenas6 import _tr


def _ajusta(d, txt, ancho, m):
    while d.textlength(txt, font=F(m, "Black")) > ancho: m -= 2
    return F(m, "Black")


def rotulo(it, t, w, h):
    im = grad(w, h, (214, 188, 150), (190, 160, 122)).copy(); d = ImageDraw.Draw(im)
    for y in range(0, h, 44):
        d.line((0, y, w, y), fill=(178, 146, 110), width=4)
        for x in range(-60 + y // 44 % 2 * 50, w, 100): d.line((x, y, x, y + 44), fill=(178, 146, 110), width=4)
    d.rectangle((330, 220, 800, h + 5), fill=(74, 96, 88), outline=INK, width=8); d.rectangle((356, 246, 600, 440), fill=(170, 206, 216), outline=INK, width=6); d.rectangle((630, 246, 774, h + 5), fill=(120, 78, 54), outline=INK, width=6); d.ellipse((744, 372, 764, 392), fill=(236, 190, 80), outline=INK, width=4)
    d.polygon([(322, 216), (808, 216), (830, 262), (300, 262)], fill=(196, 58, 54), outline=INK)
    for i in range(0, 10, 2): d.polygon([(322 + i * 48.6, 216), (370 + i * 48.6, 216), (353 + i * 53, 262), (300 + i * 53, 262)], fill=(250, 246, 236))
    d.line([(322, 216), (808, 216), (830, 262), (300, 262), (322, 216)], fill=INK, width=6)
    k = ease((t - 1.3) / .5); a, b = it.get("antes", "SNACK BAR"), it.get("ahora", "CAFETERÍA"); q = abs(math.cos(math.pi * k)); txt = a if k < .5 else b; hh = max(4, int(62 * q))
    d.rounded_rectangle((330, 118 - hh, 800, 118 + hh), 12, fill=(36, 60, 104) if k < .5 else (246, 226, 170), outline=INK, width=8)
    if q > .5: d.text((565, 118), txt, font=_ajusta(d, txt, 420, 62), fill="white" if k < .5 else INK, anchor="mm")
    mu.draw(im, it.get("who", "franco_1940"), 158, h, h * .86, t + .3, gest=it.get("gest", "explica"), talk=t % 3 < 1.6, seed=3)
    if it.get("text"): tag(im, 480, 474, it["text"], ease((t - .5) / .3))
    return im


def escudo(it, t, w, h):
    im = grad(w, h, (110, 184, 226), (214, 236, 240)).copy(); d = ImageDraw.Draw(im); d.rectangle((0, 380, w, h), fill=(92, 158, 82)); d.line((0, 380, w, 380), fill=INK, width=6)
    for i in range(0, w, 160): d.polygon([(i, 384), (i + 80, 384), (i + 50, h), (i - 60, h)], fill=(82, 146, 74))
    c = tuple(it.get("col", (206, 46, 50))); T = [(420, 96), (500, 64), (560, 92), (620, 92), (680, 64), (760, 96), (806, 190), (742, 220), (724, 186), (724, 420), (456, 420), (456, 186), (438, 220), (374, 190)]
    d.polygon(T, fill="white"); m = Image.new("L", (w, h)); ImageDraw.Draw(m).polygon(T, fill=255); f = Image.new("RGB", (w, h), "white"); e = ImageDraw.Draw(f)
    for x in range(366, 820, 66): e.rectangle((x, 0, x + 33, h), fill=c)
    im.paste(f, (0, 0), m); d = ImageDraw.Draw(im); d.line(T + [T[0]], fill=INK, width=9, joint="curve"); d.arc((548, 60, 632, 126), 10, 170, fill=INK, width=9)
    a, b = it.get("antes", "ATHLETIC"), it.get("ahora", "ATLÉTICO"); d.rounded_rectangle((420, 196, 760, 268), 10, fill=(250, 246, 232), outline=INK, width=6); d.text((590, 232), a, font=_ajusta(d, a, 310, 52), fill=INK, anchor="mm")
    k = ease((t - 1) / .4)
    if k > 0: d.line((436, 246, 436 + 308 * k, 246 - 28 * k), fill=RED, width=11)
    k = ease((t - 1.7) / .35)
    if k > 0: y = 330 + 40 * (1 - k); d.rounded_rectangle((420, y - 36, 760, y + 36), 10, fill=(250, 214, 96), outline=INK, width=6); d.text((590, y), b, font=_ajusta(d, b, 310, 52), fill=INK, anchor="mm")
    mu.draw(im, it.get("who", "jugador_es"), 180, h, h * .88, t + .3, gest=it.get("gest", "duda"), talk=t % 3 < 1.6, seed=4)
    if it.get("text"): tag(im, 590, 34, it["text"], ease((t - .5) / .3))
    return im


def _mancha(d, pts, fill): d.polygon(pts, fill=fill); d.line(list(pts) + [pts[0]], fill=INK, width=6, joint="curve")


def diamante(it, t, w, h):
    im = grad(w, h, (240, 214, 158), (226, 192, 130)).copy(); d = ImageDraw.Draw(im); k = ease((t - .4) / .8); r = ease((t - 1.4) / .7) if it.get("reparte") else 0
    d.polygon([(0, 0), (w, 0), (w, 200), (590, 250), (420, 160), (250, 250), (0, 190)], fill=(222, 186, 124))
    for i in range(16): x, y = (i * 137) % w, 30 + (i * 83) % 450; d.arc((x, y, x + 70, y + 18), 200, 340, fill=(206, 168, 104), width=4)
    A, B, C, D_ = (250, 250), (420, 160), (590, 250), (420, 340)
    d.line([(0, 190), A], fill=INK, width=9); d.line([C, (w, 200)], fill=INK, width=9)
    if k > 0:
        cx, cy = 420, 250; P = [(cx + (x - cx) * k, cy + (y - cy) * k) for x, y in (A, B, C, D_)]; d.polygon(P, fill=(250, 246, 232) if r < .05 else (236, 210, 156))
        n = len(P)
        for i in range(n):
            a, b = P[i], P[(i + 1) % n]
            for j in range(0, 12, 2): d.line((a[0] + (b[0] - a[0]) * j / 12, a[1] + (b[1] - a[1]) * j / 12, a[0] + (b[0] - a[0]) * (j + 1) / 12, a[1] + (b[1] - a[1]) * (j + 1) / 12), fill=RED if r < 1 else (190, 160, 120), width=9)
    if r > 0: d.line((A[0], A[1], A[0] + (C[0] - A[0]) * r, 250), fill=INK, width=10)
    elif k >= 1: d.text((420, 238), "DE LOS DOS", font=F(33, "Black"), fill=RED, anchor="mm"); d.text((420, 272), "Y DE NINGUNO", font=F(24, "Black"), fill=INK, anchor="mm")
    for f, n, x, y in (("iq", "IRAK", 420, 72), ("sa", "ARABIA SAUDÍ", 420, 424)): im.paste(_flag(f, 96, 58), (x - 48, y - 46)); d = ImageDraw.Draw(im); d.rectangle((x - 48, y - 46, x + 47, y + 19), outline=INK, width=4); d.text((x, y + 40), n, font=F(28, "Black"), fill=INK, anchor="mm")
    X = 90 + 34 * t; Y = 356; b = 2 * math.sin(t * 6); M = (178, 128, 78)
    for q, z in ((-34, 0), (-20, 1.6), (26, 3.1), (40, 4.7)): s = 9 * math.sin(t * 5 + z); d.line((X + q, Y + b, X + q + s, Y + 62), fill=INK, width=14); d.line((X + q, Y + b, X + q + s, Y + 60), fill=M, width=7)
    d.ellipse((X - 52, Y - 36 + b, X + 56, Y + 16 + b), fill=M, outline=INK, width=6); d.ellipse((X - 26, Y - 64 + b, X + 26, Y - 8 + b), fill=M, outline=INK, width=6); d.ellipse((X - 44, Y - 28 + b, X + 48, Y + 9 + b), fill=M)
    d.line([(X + 46, Y - 12 + b), (X + 76, Y - 24 + b), (X + 84, Y - 66 + b)], fill=INK, width=20, joint="curve"); d.line([(X + 46, Y - 12 + b), (X + 76, Y - 24 + b), (X + 84, Y - 66 + b)], fill=M, width=11, joint="curve"); d.ellipse((X + 68, Y - 86 + b, X + 116, Y - 56 + b), fill=M, outline=INK, width=5); d.ellipse((X + 90, Y - 78 + b, X + 96, Y - 72 + b), fill=INK)
    for x, y in ((676, 356), (756, 384)): _mancha(d, [(x - 52, y + 44), (x - 22, y - 16), (x, y - 26), (x + 22, y - 16), (x + 52, y + 44)], (92, 66, 54)); d.polygon([(x - 13, y + 44), (x, y - 6), (x + 13, y + 44)], fill=(48, 36, 34))
    if it.get("text"): tag(im, 680, 60, it["text"], ease((t - .8) / .3))
    return im


def cuello(it, t, w, h):
    im = Image.new("RGB", (w, h), (206, 214, 176)); d = ImageDraw.Draw(im)
    for i in range(22): x, y = (i * 173) % w, (i * 97) % h; d.polygon([(x - 13, y + 11), (x, y - 15), (x + 13, y + 11)], fill=(168, 190, 142))
    riv = [(-10, 60), (90, 96), (180, 176), (300, 226), (420, 300), (520, 336), (660, 400), (w + 10, 430)]
    lay = Image.new("RGBA", (w, h)); e = ImageDraw.Draw(lay); k = ease((t - .3) / .9)
    for cx, cy, c in ((196, 178, (60, 104, 190)), (650, 392, (196, 60, 66))): r = 196 * k; e.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(*c, 120), outline=(*INK, 255) if len(INK) == 3 else INK, width=7)
    im.paste(lay, (0, 0), lay); d = ImageDraw.Draw(im); d.line(riv, fill=INK, width=30, joint="curve"); d.line(riv, fill=(88, 160, 206), width=20, joint="curve")
    for x, y, n, s, fl in ((196, 178, "COBLENZA", "EE. UU.", "us"), (650, 392, "MAGUNCIA", "FRANCIA", "fr")):
        d.ellipse((x - 11, y - 11, x + 11, y + 11), fill="white", outline=INK, width=5); yy = y - 58; f = F(25, "Black"); b = d.textlength(n, font=f) / 2 + 12; d.rounded_rectangle((x - b, yy - 20, x + b, yy + 20), 8, fill=INK); d.text((x, yy), n, font=f, fill="white", anchor="mm"); im.paste(_flag(fl, 60, 34), (x - 30, y + 24)); d = ImageDraw.Draw(im)
    q = ease((t - 1.5) / .4)
    if q > 0:
        d.polygon([(388, 262), (446, 262), (468, 318), (428, 350), (372, 306)], fill=(250, 210, 80)); d.line([(388, 262), (446, 262), (468, 318), (428, 350), (372, 306), (388, 262)], fill=INK, width=6, joint="curve")
        d.line((500, 120, 430, 252), fill=RED, width=9); d.polygon([(424, 266), (418, 232), (446, 246)], fill=RED); d.rounded_rectangle((398, 60, 742, 124), 10, fill=(250, 246, 232), outline=INK, width=6); d.text((570, 92), "TIERRA DE NADIE", font=F(33, "Black"), fill=RED, anchor="mm")
    if it.get("text"): tag(im, 180, 444, it["text"], ease((t - .8) / .3))
    return im


@functools.lru_cache(None)
def _noche(w, h):
    im = grad(w, h, (30, 38, 72), (76, 88, 126)).copy()

    def f(d, s):
        p, R, E = _tr(s, d); E(700, 78, 38, 38, (246, 236, 196), 5)
        p([(-10, 260), (120, 150), (260, 220), (420, 120), (600, 226), (740, 160), (w + 10, 230), (w + 10, 340), (-10, 340)], (46, 62, 70), 7); R(392, 84, 446, 160, (92, 88, 100), 6); [R(392 + i * 20, 72, 404 + i * 20, 88, (92, 88, 100), 4) for i in range(3)]
        R(-10, 300, w + 10, 362, (58, 88, 134), 6)
        for i in range(9): x = 30 + i * 98; R(x, 318 + i % 2 * 14, x + 40, 322 + i % 2 * 14, (112, 142, 186), 0)
        R(-10, 362, w + 10, h + 10, (84, 78, 74), 7)
    l = S(w, h, f); im.paste(l, (0, 0), l); return im


def carreta(it, t, w, h):
    im = _noche(w, h).copy(); d = ImageDraw.Draw(im); X = -190 + 640 * ease(t / 4.5) + 8 * t; b = 2.5 * math.sin(t * 9); W = (142, 96, 62)
    for i, (q, y) in enumerate(((-96, 352), (-24, 352), (48, 352), (-60, 296), (12, 296))):
        d.ellipse((X + q - 34, y - 30 + b, X + q + 34, y + 30 + b), fill=(168, 112, 68), outline=INK, width=6); d.ellipse((X + q - 21, y - 18 + b, X + q + 21, y + 18 + b), fill=(188, 132, 84), outline=INK, width=4); d.ellipse((X + q - 5, y - 5 + b, X + q + 5, y + 5 + b), fill=(110, 40, 60))
    d.rectangle((X - 146, 378 + b, X + 100, 406 + b), fill=W, outline=INK, width=7); d.line((X + 100, 392 + b, X + 196, 372 + b), fill=INK, width=16); d.line((X + 100, 392 + b, X + 194, 372 + b), fill=W, width=8)
    for q in (-92, 46):
        d.ellipse((X + q - 42, 378, X + q + 42, 462), outline=INK, width=13)
        for i in range(4): a = t * 4 + i * math.pi / 4; d.line((X + q - 34 * math.cos(a), 420 - 34 * math.sin(a), X + q + 34 * math.cos(a), 420 + 34 * math.sin(a)), fill=INK, width=6)
    mu.draw(im, it.get("who", "burgues"), int(X + 262), h, h * .7, t + .3, gest=it.get("gest", "explica"), talk=t % 3 < 1.6, seed=2); d = ImageDraw.Draw(im)
    if it.get("text"): tag(im, 210, 42, it["text"], ease((t - .5) / .3))
    return im


es.SC.update(rotulo=rotulo, escudo=escudo, diamante=diamante, cuello=cuello, carreta=carreta)
