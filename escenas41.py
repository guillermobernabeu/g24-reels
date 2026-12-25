"""Cuadragésima primera tanda de escenas dibujadas para el motor v7; se registran solas en escenas.SC.

debod      templo egipcio reflejado en un estanque, con Madrid al fondo   {"egipto": bool, "agua": bool, "text"}
cajas      barco cargado con bloques de piedra numerados                   {"text"}
playasep   playa partida con una cuerda, hombres a un lado y mujeres al otro   {"text"}
lesoto     mapa de un país metido dentro de otro                           {"agua": bool, "text"}
"""
import functools, math
from PIL import Image, ImageDraw

import escenas as es
from engine3 import F, ease, RED
from escenas import INK, S, grad, tag
from escenas2 import _flag
from escenas6 import _tr


@functools.lru_cache(None)
def _debod(w, h, eg):
    im = (grad(w, h, (120, 180, 226), (250, 226, 170)) if eg else grad(w, h, (246, 150, 96), (252, 222, 150))).copy()

    def f(d, s):
        p, R, E = _tr(s, d); E(640 if eg else 120, 110 if eg else 190, 48, 48, (255, 232, 130), 0)
        if eg:
            p([(-10, 320), (160, 250), (360, 300), (560, 240), (w + 10, 310), (w + 10, h), (-10, h)], (226, 178, 110), 7); R(-10, 336, w + 10, h + 10, (232, 192, 126), 7)
        else:
            for i in range(12): x = i * 72 - 10; H = (50, 86, 64, 110, 74, 58)[i % 6]; R(x, 300 - H, x + 66, 330, (176, 108, 104), 5)
            R(-10, 326, w + 10, h + 10, (112, 142, 96), 7); R(60, 382, 740, 452, (96, 150, 184), 8)
        T = (222, 184, 124); L = (240, 208, 152)
        for x, k in ((110, .74), (250, .86)): W = 90 * k; H = 190 * k; R(x, 366 - H, x + W, 366, T, 7); R(x - 8, 366 - H - 16, x + W + 8, 366 - H + 4, L, 6); R(x + W * .26, 366 - H * .72, x + W * .74, 366, (92, 72, 66), 5)
        R(400, 206, 690, 366, T, 8); R(386, 178, 704, 212, L, 7); R(440, 232, 650, 366, (96, 74, 68), 6)
        for x in (452, 516, 596): p([(x, 366), (x + 4, 262), (x + 38, 262), (x + 42, 366)], L, 6); p([(x - 6, 262), (x + 4, 238), (x + 38, 238), (x + 48, 262)], (206, 160, 100), 6)
        for i in range(6): d.line(((410 + i * 6) * s, (228 + i * 22) * s, (430 + i % 2 * 4) * s, (228 + i * 22) * s), fill=(176, 134, 84), width=4 * s)
    l = S(w, h, f); im.paste(l, (0, 0), l); return im


def debod(it, t, w, h):
    im = _debod(w, h, bool(it.get("egipto"))).copy(); d = ImageDraw.Draw(im)
    if it.get("egipto"):
        if it.get("agua"):
            Y = 470 - 150 * ease((t - .5) / 3.2); o = Image.new("RGBA", (w, h)); q = ImageDraw.Draw(o); q.rectangle((0, Y, w, h), fill=(56, 132, 178, 215)); im.paste(o, (0, 0), o); d = ImageDraw.Draw(im); d.line([(x, Y + 5 * math.sin(x / 24 + t * 3)) for x in range(0, w + 10, 10)], fill="white", width=7)
    else:
        for r in range(2):
            for i in range(6): x = 90 + (i * 120 + r * 60 + t * 14) % 610; y = 398 + r * 26; d.arc((x - 20, y, x + 20, y + 12), 190, 350, fill=(206, 230, 236), width=4)
    if it.get("text"): tag(im, w // 2, 36, it["text"], ease((t - .5) / .3))
    return im


def cajas(it, t, w, h):
    im = grad(w, h, (134, 196, 232), (230, 240, 236)).copy(); d = ImageDraw.Draw(im); y = 8 * math.sin(t * 1.5); d.ellipse((60, 40, 140, 120), fill=(255, 228, 120), outline=INK, width=5)
    B = [(150, 390 + y), (690, 370 + y), (640, 300 + y), (112, 300 + y)]
    n = 0
    for r in range(3):
        for i in range(5 - r):
            k = ease((t - .2 - n * .12) / .3); n += 1
            if k <= 0: continue
            X = 160 + i * 62 + r * 30; Y = 258 - r * 46 + y - 90 * (1 - k); d.rectangle((X, Y, X + 56, Y + 44), fill=(226, 188, 128), outline=INK, width=5); d.text((X + 28, Y + 22), str(n), font=F(24, "Black"), fill=(120, 84, 54), anchor="mm")
    d.rectangle((510, 200 + y, 640, 304 + y), fill=(246, 242, 232), outline=INK, width=7); d.rectangle((530, 160 + y, 610, 204 + y), fill=(246, 242, 232), outline=INK, width=6)
    for X in (528, 568, 606): d.ellipse((X - 12, 232 + y, X + 12, 256 + y), fill=(110, 164, 192), outline=INK, width=5)
    d.rectangle((556, 100 + y, 594, 162 + y), fill=RED, outline=INK, width=6)
    for i in range(4): q = (t * .4 + i / 4) % 1; r = 12 + 22 * q; X = 575 - 90 * q; Y = 92 + y - 60 * q; d.ellipse((X - r, Y - r, X + r, Y + r), fill=(226, 228, 232))
    d.polygon([(90, 300 + y), (720, 300 + y), (660, 420 + y), (150, 420 + y)], fill=(48, 78, 118)); d.line([(90, 300 + y), (720, 300 + y), (660, 420 + y), (150, 420 + y), (90, 300 + y)], fill=INK, width=8, joint="curve"); d.line((104, 330 + y, 704, 330 + y), fill="white", width=6)
    d.rectangle((0, 392, w, h), fill=(52, 128, 172)); d.line([(x, 392 + 6 * math.sin(x / 28 + t * 3)) for x in range(0, w + 10, 10)], fill="white", width=7)
    if it.get("text"): tag(im, w // 2, 440, it["text"], ease((t - .5) / .3))
    return im


def playasep(it, t, w, h):
    im = grad(w, h, (118, 192, 232), (236, 240, 220)).copy(); d = ImageDraw.Draw(im); d.rectangle((0, 170, w, 280), fill=(58, 142, 184)); d.line([(x, 280 + 6 * math.sin(x / 30 + t * 2.4)) for x in range(0, w + 10, 10)], fill="white", width=9); d.rectangle((0, 288, w, h), fill=(242, 214, 150))
    for i in range(6): x = (i * 150 + t * 16) % (w + 60) - 30; d.arc((x - 24, 200 + i % 2 * 34, x + 24, 216 + i % 2 * 34), 190, 350, fill=(160, 210, 226), width=5)
    for j, y in enumerate((180, 240, 310, 390, 470)): d.line((400, y - 40, 400, y + 14), fill=INK, width=12); d.line((400, y - 38, 400, y + 12), fill=(150, 104, 66), width=6)
    d.line([(400 + 6 * math.sin(y / 20 + t * 2), y) for y in range(150, h, 8)], fill=(250, 240, 214), width=6)
    for X, n, c in ((190, "HOMBRES", (44, 92, 160)), (610, "MUJERES", (190, 56, 84))): d.rounded_rectangle((X - 110, 52, X + 110, 106), 9, fill=c, outline=INK, width=6); d.text((X, 79), n, font=F(34, "Black"), fill="white", anchor="mm"); d.line((X, 106, X, 140), fill=INK, width=9)
    for g in (0, 1):
        for i in range(3):
            x = (74 if not g else 494) + i * 116; y = 452 - i % 2 * 48 + 3 * math.sin(t * 2.6 + i); s_ = (238, 196, 166)
            for q in (-13, 13): d.rounded_rectangle((x + q - 9, y - 48, x + q + 9, y + 4), 7, fill=s_, outline=INK, width=5)
            if g: d.polygon([(x - 27, y - 122), (x + 27, y - 122), (x + 42, y - 26), (x - 42, y - 26)], fill=((36, 56, 100), (120, 44, 60), (46, 88, 78))[i]); d.line([(x - 27, y - 122), (x + 27, y - 122), (x + 42, y - 26), (x - 42, y - 26), (x - 27, y - 122)], fill=INK, width=6, joint="curve")
            else:
                d.rounded_rectangle((x - 30, y - 124, x + 30, y - 28), 14, fill=(246, 242, 232), outline=INK, width=6)
                for q in range(3): d.line((x - 26, y - 104 + q * 24, x + 26, y - 104 + q * 24), fill=((36, 56, 100), (120, 44, 60), (46, 88, 78))[i], width=9)
            d.ellipse((x - 26, y - 178, x + 26, y - 122), fill=s_, outline=INK, width=6)
            if g: d.pieslice((x - 31, y - 188, x + 31, y - 122), 180, 360, fill=(250, 246, 236), outline=INK, width=5); d.line((x - 31, y - 155, x + 31, y - 155), fill=INK, width=5)
            else: d.pieslice((x - 28, y - 184, x + 28, y - 126), 180, 360, fill=((60, 44, 38), (34, 28, 30), (120, 78, 48))[i], outline=INK, width=5)
            l = 4 * math.sin(t * 1.4 + i)
            for q in (-9, 9): d.ellipse((x + q + l - 3, y - 148, x + q + l + 3, y - 141), fill=INK)
    if it.get("text"): tag(im, w // 2, 26, it["text"], ease((t - .5) / .3))
    return im


@functools.lru_cache(None)
def _leso(w, h):
    im = Image.new("RGB", (w, h), (70, 144, 186))

    def f(d, s):
        p, R, E = _tr(s, d)
        p([(60, 90), (220, 40), (430, 70), (560, 20), (720, 70), (730, 190), (660, 320), (520, 420), (330, 454), (160, 430), (110, 300)], (226, 186, 116), 9)
        for x, y in ((180, 120), (290, 90), (200, 250), (260, 360), (640, 110), (600, 330), (170, 340), (680, 210)): p([(x - 18, y + 12), (x, y - 14), (x + 18, y + 12)], (196, 150, 92), 4)
        p([(400, 210), (450, 172), (520, 176), (570, 220), (552, 282), (490, 316), (426, 296), (390, 254)], (96, 160, 100), 9)
        for x, y in ((440, 232), (486, 212), (526, 236), (456, 276), (510, 276)): p([(x - 20, y + 14), (x, y - 16), (x + 20, y + 14)], (134, 126, 124), 4); p([(x - 7, y - 5), (x, y - 16), (x + 7, y - 5)], (250, 250, 250), 2)
    l = S(w, h, f); im.paste(l, (0, 0), l); return im


def lesoto(it, t, w, h):
    im = _leso(w, h).copy(); d = ImageDraw.Draw(im)
    if it.get("agua"):
        k = ease((t - .5) / 1.2); P = [(450, 200), (420, 170), (396, 140), (350, 126)]; m = int(1 + 3 * k)
        d.line(P[:max(2, m + 0)] if m > 1 else P[:2], fill=INK, width=20, joint="curve"); d.line(P[:max(2, m)], fill=(80, 170, 226), width=11, joint="curve")
        for i in range(4): q = (t * .5 + i / 4) % 1 * 3 * k; a = int(min(2, q)); u = q - a; X = P[a][0] + (P[a + 1][0] - P[a][0]) * u; Y = P[a][1] + (P[a + 1][1] - P[a][1]) * u; d.ellipse((X - 8, Y - 8, X + 8, Y + 8), fill="white", outline=INK, width=4)
        if k > .9: d.ellipse((338, 114, 362, 138), fill=RED, outline="white", width=5); d.text((330, 100), "JOHANNESBURGO", font=F(25, "Black"), fill="white", stroke_width=5, stroke_fill=INK, anchor="rm" if False else "mm")
    for f_, X, Y, n in (("za", 196, 176, "SUDÁFRICA"), ("ls", 588, 236, "LESOTO")): d.rectangle((X - 5, Y - 5, X + 91, Y + 59), fill=INK); im.paste(_flag(f_, 86, 46), (X, Y)); d.text((X + 43, Y + 80), n, font=F(29, "Black"), fill="white", stroke_width=5, stroke_fill=INK, anchor="mm")
    if it.get("text"): tag(im, w // 2, 440, it["text"], ease((t - .5) / .3))
    return im


es.SC.update(debod=debod, cajas=cajas, playasep=playasep, lesoto=lesoto)
