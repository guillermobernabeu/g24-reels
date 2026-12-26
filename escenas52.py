"""Quincuagésima segunda tanda de escenas dibujadas para el motor v7; se registran solas en escenas.SC.

ovni      platillo sobre un pueblo de noche; avión que lo sigue o carpeta secreta   {"avion": bool, "carpeta": texto, "text"}
fuga      tren que cruza junto a un lago; un muñeco salta o se va en moto           {"who", "salta": bool, "moto": bool, "text"}
faro      islote con faro y frailecillos; barcos langosteros de dos países          {"barcos": bool, "a", "b", "text"}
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
def _noche(w, h):
    im = grad(w, h, (22, 26, 62), (76, 74, 122)).copy()

    def f(d, s):
        p, R, E = _tr(s, d)
        for i in range(34): x = (i * 97 + 20) % w; y = (i * 53 + 14) % 250; r = 1.6 + i % 3; E(x, y, r, r, (250, 246, 214), 0)
        E(120, 396, 330, 96, (46, 66, 72), 7); E(660, 402, 360, 110, (40, 58, 66), 7); R(-10, 404, w + 10, h + 10, (52, 76, 70), 7)
        for i, (x, a) in enumerate(((226, 60), (292, 46), (470, 54), (536, 66), (612, 46))): R(x, 440 - a, x + 58, 442, (222, 214, 206), 6); p([(x - 8, 442 - a), (x + 29, 412 - a), (x + 66, 442 - a)], (164, 84, 66), 6); R(x + 18, 458 - a, x + 36, 476 - a, (252, 214, 110), 4)
        R(364, 330, 414, 442, (222, 214, 206), 7); p([(356, 332), (389, 280), (422, 332)], (164, 84, 66), 7); E(389, 358, 11, 11, (252, 214, 110), 4)
    l = S(w, h, f); im.paste(l, (0, 0), l); return im


@functools.lru_cache(None)
def _platillo():
    def f(d, s):
        p, R, E = _tr(s, d); d.pieslice([v * s for v in (78, 6, 202, 130)], 180, 360, fill=(150, 226, 226), outline=INK, width=int(7 * s)); E(140, 82, 132, 36, (186, 194, 210), 8); E(140, 74, 92, 18, (214, 220, 232), 0)
    return S(280, 126, f)


def ovni(it, t, w, h):
    im = _noche(w, h).copy(); x = 400 + 190 * math.sin(t * .8 - .6); y = 118 + 26 * math.sin(t * 2.1)
    if it.get("avion"): x = -100 + 330 * t + 260; y = 120 - 30 * math.sin(t * 1.6); x = min(x, 620 + 24 * math.sin(t * 3))
    lay = Image.new("RGBA", (w, h), (0, 0, 0, 0)); q = ImageDraw.Draw(lay); q.polygon([(x - 46, y + 30), (x + 46, y + 30), (x + 130, 442), (x - 130, 442)], fill=(190, 255, 214, int(74 + 24 * math.sin(t * 7)))); im.paste(lay, (0, 0), lay)
    g = _platillo(); im.paste(g, (int(x - 140), int(y - 62)), g); d = ImageDraw.Draw(im)
    for i in range(6): X = x - 95 + i * 38; Y = y + 24 + 9 * math.sin(i / 5 * math.pi); d.ellipse((X - 8, Y - 8, X + 8, Y + 8), fill=((255, 226, 110), (255, 104, 96), (120, 232, 150))[(i + int(t * 6)) % 3], outline=INK, width=3)
    if it.get("avion"):
        X = x - 390 + 12 * math.sin(t * 2); Y = y + 60; P = [(X, Y), (X + 40, Y - 14), (X + 130, Y - 16), (X + 190, Y + 2), (X + 130, Y + 14), (X + 30, Y + 14)]; d.polygon([(X + 60, Y - 14), (X + 26, Y - 58), (X + 6, Y - 58), (X + 18, Y - 8)], fill=(150, 160, 176), outline=INK); d.polygon(P, fill=(188, 196, 210)); d.line(P + [P[0]], fill=INK, width=6, joint="curve"); d.polygon([(X + 110, Y + 6), (X + 50, Y + 46), (X + 28, Y + 46), (X + 62, Y + 6)], fill=(150, 160, 176), outline=INK); d.ellipse((X + 118, Y - 24, X + 156, Y - 4), fill=(150, 226, 226), outline=INK, width=4); r = 26 + 8 * math.sin(t * 40); d.polygon([(X, Y - 6), (X - r, Y + 1), (X, Y + 9)], fill=(255, 176, 70))
    if it.get("carpeta"):
        k = ease((t - .4) / .5); c = Image.new("RGBA", (380, 290), (0, 0, 0, 0)); q = ImageDraw.Draw(c); q.polygon([(16, 40), (140, 40), (164, 66), (364, 66), (364, 274), (16, 274)], fill=(222, 178, 106)); q.line([(16, 40), (140, 40), (164, 66), (364, 66), (364, 274), (16, 274), (16, 40)], fill=INK, width=8, joint="curve"); q.rectangle((44, 92, 336, 140), fill=(250, 244, 226), outline=INK, width=5); q.text((190, 116), "EXPEDIENTE OVNI", font=F(28, "Black"), fill=INK, anchor="mm")
        if t > 1.3: z = ease((t - 1.3) / .2); q.rounded_rectangle((60, 172, 320, 236), 10, outline=RED, width=8); q.text((190, 204), it["carpeta"], font=F(int(34 * min(1, 8 / max(8, len(it["carpeta"])) * 1.05)) + 1, "Black"), fill=RED, anchor="mm")
        c = c.rotate(-5, Image.BICUBIC, expand=True); im.paste(c, (200, int(h - (h - 104) * k)), c)
    if it.get("text"): tag(im, w // 2, 452, it["text"], ease((t - .5) / .3))
    return im


@functools.lru_cache(None)
def _lago(w, h):
    im = grad(w, h, (150, 206, 232), (246, 234, 204)).copy()

    def f(d, s):
        p, R, E = _tr(s, d); p([(-10, 250), (150, 140), (280, 220), (430, 120), (600, 226), (w + 10, 160), (w + 10, 300), (-10, 300)], (158, 160, 146), 6); R(-10, 262, w + 10, h + 10, (176, 170, 104), 7); E(560, 446, 360, 84, (68, 156, 196), 7); R(-10, 268, w + 10, 292, (122, 104, 88), 5)
        for x in range(-6, w, 34): R(x, 264, x + 14, 298, (110, 78, 58), 3)
    l = S(w, h, f); im.paste(l, (0, 0), l); return im


def fuga(it, t, w, h):
    im = _lago(w, h).copy(); d = ImageDraw.Draw(im); who = it.get("who")
    if not it.get("moto"):
        X = 560 - 150 * t
        for i in range(5):
            x = X + i * 236
            if i == 0: d.rounded_rectangle((x + 20, 176, x + 226, 264), 16, fill=(58, 112, 86), outline=INK, width=8); d.rectangle((x + 40, 192, x + 92, 226), fill=(204, 230, 240), outline=INK, width=5)
            else:
                d.rounded_rectangle((x, 168, x + 226, 264), 12, fill=(150, 62, 56), outline=INK, width=8)
                for j in range(4): d.rectangle((x + 20 + j * 50, 188, x + 54 + j * 50, 222), fill=(204, 230, 240), outline=INK, width=5)
            for j in (46, 180): d.ellipse((x + j - 19, 248, x + j + 19, 286), fill=(52, 52, 62), outline=INK, width=6)
    if who and it.get("salta"):
        u = min(1, max(0, (t - .7) / 1.3)); x = 330 + 160 * u; y = 250 - 330 * u * (1 - u) + 150 * u; c = Image.new("RGBA", (360, 360), (0, 0, 0, 0)); mu.draw(c, who, 180, 330, 290, t, gest="brazos", seed=2); c = c.rotate(-26 * math.sin(u * math.pi), Image.BICUBIC).resize((250, 250)); H = 250 if u < 1 else 196; c = c.crop((0, 0, 250, H)); im.paste(c, (int(x - 125), int(y - 110 + (10 * math.sin(t * 5) if u >= 1 else 0))), c)
        if u >= 1:
            d = ImageDraw.Draw(im)
            for i in range(3): r = 60 + 34 * i + 18 * ((t * 1.4) % 1); d.arc((490 - r, 466 - r * .26, 490 + r, 466 + r * .26), 0, 360, fill=(236, 248, 252), width=5)
    if who and it.get("moto"):
        x = -150 + 330 * ease(t / 1.6) + 26 * t; y = 392 + 3 * math.sin(t * 22); c = Image.new("RGBA", (360, 360), (0, 0, 0, 0)); mu.draw(c, who, 180, 350, 300, t, gest="quieto", talk=True, seed=2); c = c.crop((0, 0, 360, 300)); im.paste(c, (int(x - 60), int(y - 296)), c); d = ImageDraw.Draw(im)
        for a in (20, 220): d.ellipse((x + a - 44, y - 6, x + a + 44, y + 82), fill=(44, 44, 52), outline=INK, width=9); d.ellipse((x + a - 18, y + 20, x + a + 18, y + 56), fill=(206, 206, 214), outline=INK, width=5)
        d.polygon([(x + 14, y - 14), (x + 170, y - 26), (x + 206, y + 30), (x + 110, y + 52), (x + 40, y + 30)], fill=(206, 58, 52)); d.line((x + 14, y - 14, x + 170, y - 26, x + 206, y + 30, x + 110, y + 52, x + 40, y + 30, x + 14, y - 14), fill=INK, width=8, joint="curve"); d.line((x + 176, y - 20, x + 196, y - 72, x + 172, y - 82), fill=INK, width=10); d.line((x + 180, y - 20, x + 220, y + 34), fill=INK, width=10)
        for i in range(4): u = (t * 1.5 + i / 4) % 1; r = 10 + 18 * u; d.ellipse((x - 50 - 110 * u - r, y + 44 - 20 * u - r, x - 50 - 110 * u + r, y + 44 - 20 * u + r), fill=(214, 210, 200))
    if it.get("text"): tag(im, w // 2, 40, it["text"], ease((t - .5) / .3))
    return im


@functools.lru_cache(None)
def _islote(w, h):
    im = grad(w, h, (140, 190, 214), (232, 238, 232)).copy()

    def f(d, s):
        p, R, E = _tr(s, d); R(-10, 332, w + 10, h + 10, (44, 104, 140), 7); p([(214, 372), (264, 316), (352, 292), (486, 290), (568, 320), (606, 372), (520, 392), (300, 392)], (146, 142, 136), 8); p([(262, 318), (352, 292), (486, 290), (566, 318), (480, 330), (340, 330)], (124, 160, 94), 6)
        p([(372, 306), (382, 120), (428, 120), (438, 306)], (248, 248, 250), 8); R(379, 176, 432, 204, RED, 5); R(376, 240, 435, 268, RED, 5); R(366, 104, 444, 122, (60, 60, 72), 6); R(382, 62, 428, 104, (255, 232, 140), 6); d.pieslice([v * s for v in (372, 30, 438, 92)], 180, 360, fill=RED, outline=INK, width=int(6 * s))
        R(470, 262, 542, 312, (248, 248, 250), 6); p([(462, 264), (506, 230), (550, 264)], RED, 6)
        for x, y in ((290, 312), (322, 304), (566, 334), (336, 340)): E(x, y - 14, 10, 16, (38, 38, 46), 4); E(x + 2, y - 11, 6, 11, (250, 250, 250), 0); E(x, y - 32, 9, 9, (250, 250, 250), 4); p([(x + 6, y - 38), (x + 22, y - 30), (x + 6, y - 26)], (240, 130, 50), 3)
    l = S(w, h, f); im.paste(l, (0, 0), l); return im


def faro(it, t, w, h):
    im = _islote(w, h).copy(); a = t * 1.5
    lay = Image.new("RGBA", (w, h), (0, 0, 0, 0)); q = ImageDraw.Draw(lay); L = 620 * math.cos(a); q.polygon([(405, 82), (405 + L, 40), (405 + L, 128)], fill=(255, 246, 170, 120)); im.paste(lay, (0, 0), lay)
    if it.get("barcos"):
        for x0, z, c, fl in ((-190, 1, (62, 110, 168), it.get("a", "ca")), (w + 20, -1, (186, 66, 58), it.get("b", "us"))):
            x = x0 + z * 260 * ease(t / 1.6) if z > 0 else x0 - 250 * ease(t / 1.6); y = 404 + 5 * math.sin(t * 2.4 + z); d = ImageDraw.Draw(im); d.polygon([(x, y), (x + 176, y), (x + 150, y + 46), (x + 22, y + 46)], fill=c); d.line((x, y, x + 176, y, x + 150, y + 46, x + 22, y + 46, x, y), fill=INK, width=7, joint="curve"); d.rectangle((x + 58, y - 44, x + 112, y), fill=(246, 244, 236), outline=INK, width=6); d.line((x + 86, y - 128, x + 86, y - 44), fill=INK, width=6); im.paste(_flag(fl, 74, 46), (int(x + 88), int(y - 128 + 2 * math.sin(t * 4))))
            d = ImageDraw.Draw(im); d.rectangle((x + 122, y - 22, x + 156, y), fill=(210, 160, 96), outline=INK, width=5); d.ellipse((x + 128, y - 34, x + 150, y - 16), fill=(222, 74, 52), outline=INK, width=4)
    if it.get("text"): tag(im, w // 2, 452, it["text"], ease((t - .5) / .3))
    return im


es.SC.update(ovni=ovni, fuga=fuga, faro=faro)
