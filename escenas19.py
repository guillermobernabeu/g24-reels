"""Decimonovena tanda de escenas dibujadas para el motor v7; se registran solas en escenas.SC.

kowloon    bloques apiñados con un avión rozando los tejados; «parque» los cambia por un jardín  {"parque": bool, "who", "text"}
cabina     cabina de teléfono en mitad del bosque, junto a una carretera                          {"who", "flag", "text"}
maquina    alguien escribe a máquina; el folio muestra título y firma                             {"who", "titulo", "firma", "text"}
"""
import functools, math
from PIL import Image, ImageDraw

import escenas as es
import munecos as mu
from engine3 import F, ease, RED
from escenas import INK, S, grad, tag
from escenas2 import bandera
from escenas6 import _tr


@functools.lru_cache(None)
def _bloques(w, h):
    im = grad(w, h, (236, 178, 128), (190, 130, 124)).copy()

    def f(d, s):
        p, R, E = _tr(s, d); C = ((150, 140, 126), (172, 150, 120), (120, 126, 128), (164, 124, 108), (138, 146, 138)); L = ((255, 226, 130), (96, 110, 124), (70, 82, 96), (255, 200, 110))
        for i in range(12):
            x = 10 + i * 68; y = 150 + (i * 53) % 74; R(x, y, x + 74, h + 6, C[i * 3 % 5], 5); R(x + 24, y - 20, x + 48, y, (120, 110, 104), 4); d.line(((x + 12) * s, y * s, (x + 12) * s, (y - 40) * s), fill=INK, width=3 * s); d.line(((x + 2) * s, (y - 32) * s, (x + 24) * s, (y - 32) * s), fill=INK, width=3 * s)
            for r in range(9):
                yy = y + 14 + r * 38
                for c in range(2):
                    xx = x + 9 + c * 31; R(xx, yy, xx + 24, yy + 18, L[(i * 7 + r * 5 + c * 3) % 4], 3)
                    if (i + r + c) % 3 == 0: R(xx - 3, yy + 16, xx + 27, yy + 26, (110, 114, 116), 3)
                    elif (i * r + c) % 4 == 1:
                        for q in range(3): R(xx + q * 8, yy + 18, xx + 7 + q * 8, yy + 32, ((214, 80, 74), (240, 238, 228), (84, 128, 176))[q], 2)
    l = S(w, h, f); im.paste(l, (0, 0), l); return im


@functools.lru_cache(None)
def _avion():
    l = Image.new("RGBA", (680, 280)); d = ImageDraw.Draw(l); W = (246, 246, 242)
    d.polygon([(70, 130), (30, 20), (96, 20), (176, 118)], fill=(206, 60, 58), outline=INK); d.line([(70, 130), (30, 20), (96, 20), (176, 118)], fill=INK, width=9)
    d.rounded_rectangle((50, 104, 650, 186), 40, fill=W, outline=INK, width=10); d.line((70, 150, 636, 150), fill=(206, 60, 58), width=9)
    for i in range(13): d.ellipse((150 + i * 32, 122, 166 + i * 32, 138), fill=(90, 120, 150), outline=INK, width=3)
    d.polygon([(590, 112), (638, 124), (640, 138), (590, 138)], fill=(120, 170, 200), outline=INK); d.polygon([(300, 160), (400, 160), (250, 262), (200, 262)], fill=(214, 216, 220), outline=INK); d.line([(300, 160), (400, 160), (250, 262), (200, 262), (300, 160)], fill=INK, width=9); d.rounded_rectangle((290, 200, 370, 236), 16, fill=(190, 194, 202), outline=INK, width=7)
    return l.resize((340, 140), Image.LANCZOS)


def kowloon(it, t, w, h):
    if it.get("parque"):
        im = grad(w, h, (150, 206, 236), (232, 242, 226)).copy(); d = ImageDraw.Draw(im)
        for i in range(8): x = i * 116 - 20; y = 150 + (i * 47) % 70; d.rectangle((x, y, x + 84, 330), fill=(196, 206, 216), outline=(150, 160, 176), width=4)
        d.rectangle((-5, 326, w + 5, h + 5), fill=(126, 178, 96), outline=INK, width=6); d.polygon([(330, h + 5), (400, 380), (440, 380), (510, h + 5)], fill=(222, 208, 176), outline=INK)
        for x, y, k in ((90, 360, 1), (220, 344, .8), (640, 350, .9), (760, 366, 1.05)): b = 4 * math.sin(t + x); d.rectangle((x - 9, y - 40, x + 9, y + 34 * k), fill=(120, 82, 54), outline=INK, width=4); d.ellipse((x - 56 * k + b, y - 150 * k, x + 56 * k + b, y - 26 * k), fill=(74, 142, 84), outline=INK, width=6)
        for X in (354, 486): d.rectangle((X - 10, 270, X + 10, 380), fill=(178, 56, 48), outline=INK, width=5)
        d.polygon([(286, 276), (320, 230), (520, 230), (554, 276), (526, 266), (314, 266)], fill=(70, 124, 104), outline=INK); d.line([(286, 276), (320, 230), (520, 230), (554, 276), (526, 266), (314, 266), (286, 276)], fill=INK, width=6)
    else:
        im = _bloques(w, h).copy(); a = _avion().rotate(-5, Image.BICUBIC, expand=True); im.paste(a, (int(-380 + (t * 210) % (w + 760)), int(6 + (t * 12) % 40)), a); d = ImageDraw.Draw(im)
        for i in range(9):
            if math.sin(t * 3 + i * 2.1) > .3: x, y = 28 + i * 90, 232 + (i * 71) % 200; d.rectangle((x, y, x + 22, y + 16), fill=(255, 238, 160))
    if it.get("who"): mu.draw(im, it["who"], 690, h, h * .8, t + .3, gest=it.get("gest", "explica"), talk=True, seed=1)
    if it.get("text"): tag(im, w // 2 if not it.get("who") else 300, 40, it["text"], ease((t - .5) / .3))
    return im


@functools.lru_cache(None)
def _bosque(w, h):
    im = grad(w, h, (168, 212, 232), (234, 240, 226)).copy()

    def f(d, s):
        p, R, E = _tr(s, d)
        for f_, (y, n, k, c) in enumerate(((340, 14, .8, (92, 142, 116)), (368, 9, 1.15, (52, 104, 80)))):
            for i in range(n):
                x = i * w / (n - 1) + (f_ * 18); R(x - 6, y - 20, x + 6, y + 8, (104, 74, 52), 3)
                for q in range(3): yy = y - 14 - q * 44 * k; b = (52 - q * 12) * k; p([(x - b, yy), (x, yy - 72 * k), (x + b, yy)], c, 4)
        R(-10, 366, w + 10, h + 10, (150, 178, 104), 6); p([(-10, 446), (w + 10, 424), (w + 10, h + 10), (-10, h + 10)], (150, 146, 142), 6)
    l = S(w, h, f); im.paste(l, (0, 0), l); return im


def cabina(it, t, w, h):
    im = _bosque(w, h).copy(); d = ImageDraw.Draw(im); x = 220
    d.rectangle((x - 84, 110, x + 84, 440), fill=(48, 92, 152), outline=INK, width=9); d.rectangle((x - 66, 158, x + 66, 420), fill=(204, 226, 234), outline=INK, width=6); d.text((x, 134), "ADUANA", font=F(26, "Black"), fill="white", anchor="mm")
    d.rectangle((x - 34, 220, x + 34, 324), fill=(44, 46, 58), outline=INK, width=6)
    for r in range(3):
        for c in range(3): d.rectangle((x - 6 + c * 12, 260 + r * 16, x + 2 + c * 12, 270 + r * 16), fill=(230, 230, 224))
    r = 5 * math.sin(t * 34) if int(t * 1.1) % 2 == 0 else 0; d.rounded_rectangle((x - 30 + r, 226, x - 12 + r, 312), 8, fill=(206, 60, 58), outline=INK, width=5)
    if r:
        for q in (0, 1): d.arc((x - 78 - q * 18, 170 - q * 16, x - 20, 240), 180, 260, fill=RED, width=6); d.arc((x + 20, 170 - q * 16, x + 78 + q * 18, 240), 280, 360, fill=RED, width=6)
    if it.get("flag"): bandera(im, it["flag"], 380, 420, 88, t)
    if it.get("who"): mu.draw(im, it["who"], 640, h, h * .84, t + .3, gest=it.get("gest", "explica"), talk=True, seed=1)
    if it.get("text"): tag(im, w // 2, 40, it["text"], ease((t - .5) / .3))
    return im


def maquina(it, t, w, h):
    im = grad(w, h, (92, 66, 54), (58, 40, 36)).copy(); d = ImageDraw.Draw(im); d.ellipse((470, -120, 900, 260), fill=(122, 90, 66))
    if it.get("who"): mu.draw(im, it["who"], 190, h, h * .9, t + .3, gest="explica", talk=False, seed=1)
    d = ImageDraw.Draw(im); u = min(1, t / 1.6); y = 250 - 150 * u; ti = it.get("titulo", ""); fi = it.get("firma", ""); n = int(max(0, t - .3) * 14)
    d.rectangle((410, y, 730, 380), fill=(250, 246, 234), outline=INK, width=6); d.text((570, y + 46), ti[:n], font=F(40, "Black"), fill=INK, anchor="mm"); d.text((570, y + 90), fi[:max(0, n - len(ti))], font=F(25, "Bold"), fill=RED, anchor="mm")
    for i in range(3): d.line((440, y + 126 + i * 22, 440 + 260 * min(1, max(0, t - 2.0 - i * .5)), y + 126 + i * 22), fill=(170, 160, 146), width=5)
    d.rectangle((-5, 446, w + 5, h + 5), fill=(130, 86, 56), outline=INK, width=6); d.rounded_rectangle((380 + 8 * math.sin(t * 16), 306, 760 + 8 * math.sin(t * 16), 340), 14, fill=(40, 42, 50), outline=INK, width=6); d.polygon([(400, 336), (740, 336), (784, 460), (356, 460)], fill=(62, 84, 88), outline=INK); d.line([(400, 336), (740, 336), (784, 460), (356, 460), (400, 336)], fill=INK, width=8)
    for r in range(3):
        for c in range(9): k = 4 if (int(t * 11) * 7) % 27 == r * 9 + c else 0; X = 424 + c * 36 - r * 7 + (c - 4) * r * 3; Y = 364 + r * 30 + k; d.ellipse((X - 11, Y - 10, X + 11, Y + 10), fill=(240, 236, 222), outline=INK, width=4)
    if it.get("text"): tag(im, 570, 40, it["text"], ease((t - 1) / .3))
    return im


for _n in ("kowloon", "cabina", "maquina"):
    es.SC[_n] = globals()[_n]
