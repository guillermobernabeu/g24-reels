"""Trigésima primera tanda de escenas dibujadas para el motor v7; se registran solas en escenas.SC.

reparto   isla que recorren dos caminantes en sentidos opuestos hasta trazar la raya   {"anda": bool, "text"}
plato     plató de televisión de 1960; con «entra» alguien irrumpe por la derecha     {"who", "entra": muñeco, "text"}
tranvia   tranvía que pasa vacío y gente que va a pie por la acera                     {"cast": [3], "precio": str, "text"}
siesta    palmera, botella y alguien que echa la siesta                                {"who", "text"}
"""
import functools, math
from PIL import Image, ImageDraw

import escenas as es
import munecos as mu
from engine3 import F, ease, RED
from escenas import INK, S, grad, tag
from escenas2 import _flag
from escenas6 import _tr

AZ, NA = (52, 88, 168), (232, 128, 44)
COSTA = [(150, 330), (186, 236), (250, 178), (330, 150), (392, 96), (470, 82), (548, 110), (604, 160), (676, 196), (704, 262), (650, 318), (566, 346), (486, 398), (404, 424), (318, 396), (236, 400)]


@functools.lru_cache(None)
def _costa():
    n = len(COSTA); o = []                                      # costa suave y cerrada, empezando por la salida (oeste)
    for i in range(n):
        a, b, c, e = (COSTA[(i + q) % n] for q in (-1, 0, 1, 2))
        for j in range(12):
            u = j / 12
            o.append(tuple(.5 * (2 * b[k] + (c[k] - a[k]) * u + (2 * a[k] - 5 * b[k] + 4 * c[k] - e[k]) * u * u + (3 * b[k] - a[k] - 3 * c[k] + e[k]) * u ** 3) for k in (0, 1)))
    return o


@functools.lru_cache(None)
def _isla31(w, h, partida):
    im = grad(w, h, (60, 150, 186), (36, 108, 154)).copy(); O = _costa(); m = 122

    def f(d, s):
        p, R, E = _tr(s, d); p([(x, y + 14) for x, y in O], (228, 206, 150), 7); p(O, (150, 190, 116), 7)
        if partida: p(O[:m], (150, 172, 214), 6); p(O[m:] + O[:1], (244, 188, 132), 6)
        for x, y, r in ((300, 250, 30), (470, 190, 40), (560, 230, 28), (420, 330, 26)): p([(x - r * 1.5, y + r), (x, y - r), (x + r * 1.5, y + r)], (104, 146, 88), 5)
    l = S(w, h, f); im.paste(l, (0, 0), l); return im


def reparto(it, t, w, h):
    O = _costa(); m = 122; k = 1 if not it.get("anda") else ease(t / 3.6); fin = k > .985
    im = _isla31(w, h, fin).copy(); d = ImageDraw.Draw(im)
    for i in range(10):
        x = (i * 173 + t * 16) % (w + 80) - 40; y = 24 + i * 97 % 470
        if ((x + 22 - 427) / 330) ** 2 + ((y - 260) / 205) ** 2 > 1: d.arc((x, y, x + 44, y + 13), 200, 340, fill=(130, 196, 214), width=4)
    A = O[:max(2, int(m * k))]; B = (O[m:] + O[:1])[::-1]; B = B[:max(2, int(len(B) * k))]
    for q, c in ((A, AZ), (B, NA)): d.line(q, fill=INK, width=22, joint="curve"); d.line(q, fill=c, width=12, joint="curve")
    if fin:
        a, b = O[0], O[m]
        for i in range(0, 22, 2): d.line((a[0] + (b[0] - a[0]) * i / 22, a[1] + (b[1] - a[1]) * i / 22, a[0] + (b[0] - a[0]) * (i + 1) / 22, a[1] + (b[1] - a[1]) * (i + 1) / 22), fill=RED, width=11)
    for f, x, y in (("fr", 440, 128), ("nl", 350, 356)):
        im.paste(_flag(f, 84, 52), (x, y)); d = ImageDraw.Draw(im); d.rectangle((x, y, x + 83, y + 53), outline=INK, width=5)
    if not fin or t % 1 < 2:
        for q, c, n in ((A, AZ, "F"), (B, NA, "H")):
            x, y = q[-1]; z = 5 * abs(math.sin(t * 9)) if not fin else 0
            for g in (-8, 8): d.line((x, y - 14, x + g * (math.cos(t * 9) if not fin else 1), y + 10), fill=INK, width=8)
            d.rounded_rectangle((x - 17, y - 52 - z, x + 17, y - 10 - z), 9, fill=c, outline=INK, width=5); d.ellipse((x - 16, y - 82 - z, x + 16, y - 50 - z), fill=(240, 200, 170), outline=INK, width=5); d.rounded_rectangle((x - 22, y - 86 - z, x + 22, y - 76 - z), 4, fill=INK)
    if it.get("text"): tag(im, w // 2, 470 if it.get("abajo") else 40, it["text"], ease((t - .5) / .3))
    return im


@functools.lru_cache(None)
def _plato(w, h):
    im = grad(w, h, (72, 84, 104), (44, 50, 68)).copy()

    def f(d, s):
        p, R, E = _tr(s, d)
        for i in range(8): R(i * 112, -10, i * 112 + 56, 372, (64, 76, 96), 0)
        R(-10, 0, w + 10, 22, (30, 32, 40), 5)
        for x in (150, 430, 700): R(x - 6, 20, x + 6, 44, (40, 42, 50), 4); p([(x - 34, 44), (x + 34, 44), (x + 48, 92), (x - 48, 92)], (60, 62, 74), 6); p([(x - 48, 92), (x + 48, 92), (x + 40, 104), (x - 40, 104)], (255, 240, 180), 4)
        R(-10, 380, w + 10, h + 10, (96, 90, 92), 6)
    l = S(w, h, f); im.paste(l, (0, 0), l); return im


def plato(it, t, w, h):
    im = _plato(w, h).copy(); d = ImageDraw.Draw(im); e = it.get("entra"); k = ease((t - .9) / .7) if e else 0; X = 300 - (60 if e else -90) * 1
    mu.draw(im, it.get("who", "fidel_castro"), X, 420, 336, t + .3, gest="explica" if not e or k < .5 else "duda", talk=not e or k < .5 or t % 4 > 2.6, seed=2); d = ImageDraw.Draw(im)
    d.rectangle((X - 170, 392, X + 170, h + 8), fill=(134, 88, 56), outline=INK, width=8); d.line((X - 170, 420, X + 170, 420), fill=INK, width=4)
    d.line((X + 70, 392, X + 52, 352), fill=INK, width=7); d.ellipse((X + 38, 326, X + 66, 360), fill=(190, 194, 204), outline=INK, width=5)
    d.rounded_rectangle((X - 82, 436, X + 82, 486), 6, fill=(250, 246, 232), outline=INK, width=5); d.text((X, 461), it.get("rotulo", "EN DIRECTO"), font=F(23, "Black"), fill=RED, anchor="mm")
    if e: mu.draw(im, e, 660 + 330 * (1 - k), h, h * .84, t + .8, gest="brazos", talk=k > .9 and t % 4 <= 2.6, seed=5)
    else:
        x = 690; d = ImageDraw.Draw(im)                          # cámara
        for g in (-60, 0, 60): d.line((x, 330, x + g, h), fill=INK, width=11)
        d.rounded_rectangle((x - 80, 214, x + 84, 334), 12, fill=(92, 98, 112), outline=INK, width=8); d.polygon([(x - 80, 246), (x - 134, 226), (x - 134, 318), (x - 80, 300)], fill=(52, 56, 68), outline=INK, width=6)
        for g in (-34, 40): d.ellipse((x + g - 34, 150, x + g + 34, 218), fill=(70, 76, 90), outline=INK, width=7); d.ellipse((x + g - 8, 176, x + g + 8, 192), fill=INK)
        if t % 1 < .6: d.ellipse((x + 52, 226, x + 72, 246), fill=(255, 60, 50), outline=INK, width=4)
    if it.get("text"): tag(im, w // 2, 470 if not e else 40, it["text"], ease((t - .5) / .3))
    return im


@functools.lru_cache(None)
def _ramblas(w, h):
    im = grad(w, h, (178, 196, 208), (222, 218, 204)).copy()

    def f(d, s):
        p, R, E = _tr(s, d); C = ((214, 190, 156), (196, 168, 148), (226, 206, 170), (188, 176, 164), (218, 184, 150))
        for i in range(5):
            x = i * 172 - 10; y = 26 + i * 37 % 44; R(x, y, x + 172, 330, C[i], 7); R(x - 4, y - 12, x + 176, y + 4, (150, 128, 112), 5)
            for a in (24, 74, 124):
                for b in (y + 24, y + 112): R(x + a, b, x + a + 28, b + 54, (112, 142, 158), 4); R(x + a - 6, b + 54, x + a + 34, b + 62, (92, 82, 80), 3)
        R(-10, 330, w + 10, h + 10, (132, 130, 134), 6)
        for y in (392, 408): d.line((0, y * s, w * s, y * s), fill=(86, 84, 92), width=6 * s)
        R(-10, 424, w + 10, h + 10, (190, 182, 170), 6)
    l = S(w, h, f); im.paste(l, (0, 0), l); return im


@functools.lru_cache(None)
def _tranv(n):
    def f(d, s):
        p, R, E = _tr(s, d); R(150, 10, 158, 46, INK, 0); d.line((154 * s, 30 * s, 226 * s, 2 * s), fill=INK, width=7 * s)
        R(20, 40, 400, 62, (240, 232, 210), 7); R(30, 62, 390, 168, (240, 232, 210), 7); R(22, 160, 398, 236, (196, 50, 46), 7); R(22, 196, 398, 204, (240, 200, 110), 0)
        for i in range(6): R(44 + i * 57, 76, 90 + i * 57, 148, (150, 188, 204), 5)
        for x in (110, 310): E(x, 244, 26, 26, (60, 60, 70), 7); E(x, 244, 8, 8, (190, 190, 200), 3)
        E(390, 184, 12, 12, (255, 240, 180), 5)
    l = S(420, 280, f); d = ImageDraw.Draw(l); d.rounded_rectangle((176, 42, 244, 62), 3, fill=(26, 26, 32)); d.text((210, 52), str(n), font=F(18, "Black"), fill=(255, 220, 120), anchor="mm"); d.ellipse((330, 88, 352, 112), fill=(236, 190, 160), outline=INK, width=4); d.rounded_rectangle((326, 80, 356, 92), 4, fill=(40, 48, 80), outline=INK, width=3); d.rectangle((324, 112, 358, 146), fill=(40, 48, 80))
    return l


def tranvia(it, t, w, h):
    im = _ramblas(w, h).copy(); x = int(-430 + (t * 150 + 300) % (w + 470)); l = _tranv(it.get("linea", 29)); im.paste(l, (x, 142 + int(2 * math.sin(t * 11))), l); d = ImageDraw.Draw(im); d.line((0, 143, w, 143), fill=INK, width=4)
    for i, q in enumerate(it.get("cast", ("pensionista", "conductora", "chulapo"))):
        X = (90 + i * 250 + t * 34) % (w + 160) - 60; mu.draw(im, q, X, h + 50 - 8 * abs(math.sin(t * 5 + i)), h * .58, t + i * .6, gest=("explica", "saluda", "brazos")[i % 3], talk=(t + i) % 3 < 1.2, seed=i + 2)
    if it.get("precio"):
        k = ease((t - .7) / .35); d = ImageDraw.Draw(im)
        if k > 0: y = 92 - 130 * (1 - k); d.rounded_rectangle((216, y - 54, 624, y + 54), 12, fill=(250, 240, 206), outline=INK, width=7); d.text((420, y - 24), "BILLETE", font=F(25, "Black"), fill=INK, anchor="mm"); d.text((420, y + 20), it["precio"], font=F(37, "Black"), fill=RED, anchor="mm")
    if it.get("text"): tag(im, w // 2, 40, it["text"], ease((t - .5) / .3))
    return im


@functools.lru_cache(None)
def _palmera(w, h):
    im = grad(w, h, (120, 200, 226), (226, 240, 226)).copy()

    def f(d, s):
        p, R, E = _tr(s, d); E(700, 90, 44, 44, (255, 222, 110), 6); R(-10, 300, w + 10, 380, (56, 150, 180), 5); p([(-10, 372), (300, 346), (w + 10, 366), (w + 10, h + 10), (-10, h + 10)], (238, 214, 156), 7)
        d.line([(520 * s, 460 * s), (536 * s, 330 * s), (580 * s, 170 * s)], fill=INK, width=40 * s, joint="curve"); d.line([(520 * s, 460 * s), (536 * s, 330 * s), (580 * s, 170 * s)], fill=(158, 114, 74), width=27 * s, joint="curve")
        for q in (-170, -140, -100, -60, -25, 10): r = math.radians(q); x, y = 580, 166; p([(x, y), (x + 80 * math.cos(r) + 14, y + 70 * math.sin(r) - 14), (x + 170 * math.cos(r), y + 90 * math.sin(r) + 46), (x + 74 * math.cos(r), y + 50 * math.sin(r) + 22)], (70, 146, 84), 6)
    l = S(w, h, f); im.paste(l, (0, 0), l); return im


def siesta(it, t, w, h):
    im = _palmera(w, h).copy(); l = Image.new("RGBA", (w, h)); mu.draw(l, it.get("who", "holandes_1648"), w // 2, h - 40, 380, .2, gest="saluda", talk=False, seed=4)
    l = l.rotate(62, Image.BICUBIC, center=(w // 2, h - 40), translate=(170, 0)); im.paste(l, (0, 14 + int(3 * math.sin(t * 2))), l); d = ImageDraw.Draw(im)
    d.polygon([(404, h + 10), (420, 470), (500, 404), (590, 376), (650, 420), (690, h + 10)], fill=(238, 214, 156)); d.line([(404, h + 10), (420, 470), (500, 404), (590, 376), (650, 420), (690, h + 10)], fill=INK, width=7, joint="curve")
    d.rounded_rectangle((676, 372, 720, 480), 12, fill=(92, 130, 92), outline=INK, width=6); d.rectangle((688, 334, 708, 376), fill=(92, 130, 92), outline=INK, width=5); d.rounded_rectangle((680, 410, 716, 446), 3, fill=(250, 244, 220)); d.text((698, 428), "GIN", font=F(16, "Black"), fill=INK, anchor="mm")
    for i in range(3):
        u = (t * .4 + i / 3) % 1; d.text((110 + 80 * u, 190 - 130 * u), "Z", font=F(int(28 + 44 * u), "Black"), fill="white", stroke_width=5, stroke_fill=INK, anchor="mm")
    if it.get("text"): tag(im, w // 2, 40, it["text"], ease((t - .5) / .3))
    return im


es.SC.update(reparto=reparto, plato=plato, tranvia=tranvia, siesta=siesta)
