"""Trigésima séptima tanda de escenas dibujadas para el motor v7; se registran solas en escenas.SC.

registro    libro del Registro Civil: un nombre tachado y otro escrito encima   {"pares": [[malo, bueno], ..], "who", "ok": bool, "text"}
biblioteca  sala de lectura con la línea de la frontera en el suelo             {"cierre": bool, "text"}
opera       teatro con el público en un país y el escenario en otro             {"text"}
alboran     islote plano con faro en medio del mar                              {"barco": bandera, "guardia": bool, "text"}
"""
import functools, math
from PIL import Image, ImageDraw

import escenas as es
import munecos as mu
from engine3 import F, ease, RED
from escenas import INK, S, grad, tag
from escenas2 import _flag
from escenas6 import _tr


def registro(it, t, w, h):
    im = grad(w, h, (122, 86, 62), (70, 46, 38)).copy(); d = ImageDraw.Draw(im); x0 = 300 if it.get("who") else 90
    d.rounded_rectangle((x0, 34, w - 36, 424), 14, fill=(250, 244, 226), outline=INK, width=8); W = w - 36 - x0; cx = x0 + W / 2
    d.text((cx, 76), "REGISTRO CIVIL", font=F(34, "Black"), fill=(70, 50, 46), anchor="mm"); d.line((x0 + 30, 104, w - 66, 104), fill=(70, 50, 46), width=5)
    for i, (a, b) in enumerate(it["pares"]):
        y = 156 + i * 92; t0 = .3 + i * .9; k = ease((t - t0) / .25)
        if k <= 0: continue
        d.line((x0 + 30, y + 36, w - 66, y + 36), fill=(206, 190, 162), width=4)
        d.text((x0 + W * .27, y), a, font=F(40, "Black"), fill=INK, anchor="mm")
        q = ease((t - t0 - .7) / .25); r = d.textlength(a, font=F(40, "Black")) / 2 + 12; c = x0 + W * .27
        if q > 0 and not it.get("ok"): d.line((c - r, y + 6, c - r + 2 * r * q, y - 6), fill=INK, width=13); d.line((c - r, y + 6, c - r + 2 * r * q, y - 6), fill=RED, width=7)
        z = ease((t - t0 - .9) / .25)
        if z > 0:
            if it.get("ok"): X = x0 + W * .74; d.line([(X - 20, y), (X - 5, y + 16), (X + 26, y - 20)], fill=INK, width=19, joint="curve"); d.line([(X - 20, y), (X - 5, y + 16), (X + 26, y - 20)], fill=(52, 150, 86), width=11, joint="curve")
            else: d.text((x0 + W * .74, y), b, font=F(int(40 * z) + 1, "Black"), fill=(40, 82, 150), anchor="mm"); d.polygon([(x0 + W * .5 - 12, y - 13), (x0 + W * .5 + 12, y), (x0 + W * .5 - 12, y + 13)], fill=INK)
    if it.get("who"): mu.draw(im, it["who"], 158, h + 10, 440, t, gest="senala", talk=True, seed=5)
    if it.get("text"): tag(im, w // 2 + (110 if it.get("who") else 0), 440, it["text"], ease((t - .5) / .3))
    return im


@functools.lru_cache(None)
def _sala(w, h):
    im = grad(w, h, (196, 150, 104), (222, 184, 138)).copy()

    def f(d, s):
        p, R, E = _tr(s, d)
        for x0 in (20, 250, 480, 700):
            R(x0, 30, x0 + 200, 290, (112, 72, 48), 8)
            for r in range(3):
                R(x0 + 12, 44 + r * 82, x0 + 188, 116 + r * 82, (74, 46, 34), 4); x = x0 + 18; i = 0
                while x < x0 + 172:
                    b = 12 + (i * 7 + r * 5 + x0) % 9; H = 44 + (i * 11 + r * 7) % 20; R(x, 114 + r * 82 - H, x + b, 114 + r * 82, ((190, 60, 54), (60, 104, 150), (222, 176, 78), (88, 134, 92), (134, 84, 132))[(i + r + x0) % 5], 3); x += b + 1; i += 1
        R(-10, 296, w + 10, h + 10, (176, 122, 78), 7)
        for i in range(4): d.line((0, (336 + i * 40) * s, w * s, (336 + i * 40) * s), fill=(152, 100, 64), width=4 * s)
        d.line((250 * s, (h + 10) * s, 500 * s, 298 * s), fill=INK, width=20 * s)
    l = S(w, h, f); im.paste(l, (0, 0), l); return im


def _band(im, d, f, x, y, n):
    d.rectangle((x - 5, y - 5, x + 99, y + 69), fill=INK); im.paste(_flag(f, 94, 56), (x, y)); d.text((x + 47, y + 92), n, font=F(27, "Black"), fill="white", stroke_width=5, stroke_fill=INK, anchor="mm")


def biblioteca(it, t, w, h):
    im = _sala(w, h).copy(); d = ImageDraw.Draw(im)
    _band(im, d, "ca", 70, 316, "CANADÁ"); _band(im, d, "us", 640, 316, "EE. UU.")
    q = (math.sin(t * .9 - 1.4) + 1) / 2; x = 280 + 250 * q; y = 440; m = abs(math.sin(t * 7)) * 6
    for g in (-11, 11): d.rounded_rectangle((x + g - 9, y - 40, x + g + 9, y + 10 - (m if g > 0 else 6 - m)), 6, fill=(60, 74, 116), outline=INK, width=5)
    d.rounded_rectangle((x - 30, y - 112, x + 30, y - 30), 15, fill=(246, 196, 70), outline=INK, width=6); d.ellipse((x - 27, y - 170, x + 27, y - 112), fill=(240, 200, 170), outline=INK, width=6); d.pieslice((x - 30, y - 176, x + 30, y - 114), 180, 360, fill=(120, 66, 40), outline=INK, width=5)
    for g in (-9, 10): d.ellipse((x + g - 3, y - 142, x + g + 3, y - 135), fill=INK)
    d.rectangle((x - 25, y - 88, x + 25, y - 54), fill=(196, 56, 50), outline=INK, width=5); d.line((x, y - 88, x, y - 54), fill=INK, width=4)
    if it.get("cierre"):
        k = ease((t - .8) / .35); r = 62 * k
        if k > 0: d.ellipse((690 - r, 170 - r, 690 + r, 170 + r), fill=RED, outline="white", width=7); d.rounded_rectangle((690 - r * .62, 170 - r * .18, 690 + r * .62, 170 + r * .18), 5, fill="white")
    if it.get("text"): tag(im, w // 2, 36, it["text"], ease((t - .5) / .3))
    return im


@functools.lru_cache(None)
def _teatro(w, h):
    im = grad(w, h, (92, 30, 40), (54, 18, 30)).copy()

    def f(d, s):
        p, R, E = _tr(s, d)
        R(90, 20, 710, 300, (222, 176, 78), 9); R(122, 50, 678, 296, (250, 226, 170), 6); R(122, 250, 678, 296, (150, 98, 62), 6)
        for i in range(4):
            c = (188, 40, 48) if i % 2 else (212, 56, 60); p([(122 + i * 30, 50), (152 + i * 30, 50), (140 + i * 22, 250), (122 + i * 22, 250)], c, 5); p([(678 - i * 30, 50), (648 - i * 30, 50), (660 - i * 22, 250), (678 - i * 22, 250)], c, 5)
        for i in range(9): E(156 + i * 61, 58, 32, 26, (212, 56, 60), 5)
    l = S(w, h, f); im.paste(l, (0, 0), l); return im


def opera(it, t, w, h):
    im = _teatro(w, h).copy(); d = ImageDraw.Draw(im); x, y = 400 + 12 * math.sin(t * 1.4), 270; a = 6 * math.sin(t * 5)
    d.polygon([(x - 26, y - 110), (x + 26, y - 110), (x + 58, y), (x - 58, y)], fill=(70, 104, 176)); d.line([(x - 26, y - 110), (x + 26, y - 110), (x + 58, y), (x - 58, y), (x - 26, y - 110)], fill=INK, width=6, joint="curve")
    for g in (-1, 1): d.line((x + g * 24, y - 100, x + g * 74, y - 126 - a), fill=INK, width=22); d.line((x + g * 24, y - 100, x + g * 74, y - 126 - a), fill=(240, 200, 170), width=12)
    d.ellipse((x - 27, y - 168, x + 27, y - 108), fill=(240, 200, 170), outline=INK, width=6); d.pieslice((x - 30, y - 176, x + 30, y - 116), 180, 360, fill=(222, 170, 80), outline=INK, width=5); r = 5 + 6 * abs(math.sin(t * 6)); d.ellipse((x - 8, y - 126 - r, x + 8, y - 126 + r), fill=(120, 34, 44), outline=INK, width=4)
    for g in (-9, 9): d.ellipse((x + g - 3, y - 148, x + g + 3, y - 141), fill=INK)
    for i in range(3):
        q = (t * .5 + i / 3) % 1; X, Y = x + 60 + 90 * q, y - 150 - 50 * q + 8 * math.sin(t * 5 + i); d.ellipse((X - 9, Y - 7, X + 9, Y + 7), fill=INK); d.line((X + 7, Y, X + 7, Y - 32), fill=INK, width=5)
    for k in range(0, w, 56): d.line((k, 322, k + 32, 322), fill=INK, width=17); d.line((k + 2, 322, k + 30, 322), fill=(250, 220, 90), width=9)
    for r in range(2):
        for i in range(9):
            X = 44 + i * 92 + r * 44; Y = 402 + r * 62 + 2 * math.sin(t * 3 + i * 2 + r); d.ellipse((X - 25, Y - 48, X + 25, Y + 4), fill=((70, 48, 40), (36, 28, 32), (168, 116, 62), (120, 66, 40), (196, 190, 184))[(i * 3 + r) % 5], outline=INK, width=6); d.rounded_rectangle((X - 40, Y - 4, X + 40, Y + 90), 14, fill=(150, 40, 48), outline=INK, width=6)
    _band(im, d, "ca", 26, 210, "CANADÁ"); _band(im, d, "us", 690, 344, "EE. UU.")
    if it.get("text"): tag(im, w // 2, 300, it["text"], ease((t - .5) / .3))
    return im


@functools.lru_cache(None)
def _mar(w, h):
    return grad(w, h, (128, 200, 236), (222, 240, 240)).copy()


@functools.lru_cache(None)
def _isla_al(w, h):
    def f(d, s):
        p, R, E = _tr(s, d)
        p([(150, 330), (170, 262), (230, 244), (610, 240), (664, 264), (690, 330)], (188, 142, 98), 8); p([(168, 266), (230, 244), (610, 240), (662, 262), (600, 268), (240, 272)], (214, 178, 124), 5)
        for a, b, c in ((250, 280, 320), (340, 284, 326), (470, 282, 324), (580, 284, 320)): d.line((a * s, b * s, (a - 8) * s, c * s), fill=(146, 104, 72), width=6 * s)
        R(410, 186, 560, 250, (246, 242, 232), 7); R(430, 208, 454, 232, (96, 138, 168), 4); R(520, 208, 544, 232, (96, 138, 168), 4); R(474, 206, 502, 250, (124, 84, 58), 5)
        p([(464, 186), (472, 84), (504, 84), (512, 186)], (250, 248, 242), 7); R(466, 66, 510, 86, (214, 58, 52), 6); R(472, 38, 504, 66, (252, 226, 130), 6); p([(466, 40), (488, 16), (510, 40)], (214, 58, 52), 6)
    return S(800, 480, f)


def alboran(it, t, w, h):
    im = _mar(w, h).copy(); d = ImageDraw.Draw(im, "RGBA")
    a = t * 1.1
    for g in (-1, 1): d.polygon([(488, 52), (488 + g * 560, 52 + 90 * math.sin(a) - 44), (488 + g * 560, 52 + 90 * math.sin(a) + 44)], fill=(255, 244, 170, 80))
    d = ImageDraw.Draw(im); d.rectangle((0, 306, w, h), fill=(56, 132, 176)); l = _isla_al(w, h); im.paste(l, (0, 0), l)
    d.rectangle((0, 326, w, h), fill=(56, 132, 176)); d.line([(x, 326 + 4 * math.sin(x / 26 + t * 3)) for x in range(0, w + 10, 10)], fill="white", width=6)
    for r in range(3):
        for i in range(6): x = (i * 150 + r * 70 + t * 16) % (w + 80) - 40; y = 356 + r * 40; d.arc((x - 24, y, x + 24, y + 18), 190, 350, fill=(150, 204, 226), width=5)
    if it.get("guardia"):
        for i in range(3):
            x, y = 258 + i * 54, 262; d.rounded_rectangle((x - 13, y - 48, x + 13, y), 8, fill=(74, 88, 70), outline=INK, width=5); d.ellipse((x - 13, y - 76, x + 13, y - 46), fill=(236, 194, 164), outline=INK, width=5); d.pieslice((x - 16, y - 82, x + 16, y - 50), 180, 360, fill=(54, 66, 52), outline=INK, width=4)
        d.line((590, 246, 590, 120), fill=INK, width=8); im.paste(_flag("es", 82, 50), (594, 122)); d = ImageDraw.Draw(im)
    if it.get("barco"):
        k = ease((t - .2) / 1.6); x = -120 + 260 * k; y = 372 + 5 * math.sin(t * 2.4)
        d.polygon([(x - 100, y - 26), (x + 104, y - 26), (x + 78, y + 26), (x - 82, y + 26)], fill=(70, 78, 92)); d.line([(x - 100, y - 26), (x + 104, y - 26), (x + 78, y + 26), (x - 82, y + 26), (x - 100, y - 26)], fill=INK, width=7, joint="curve"); d.rounded_rectangle((x - 64, y - 74, x + 4, y - 26), 6, fill=(238, 234, 224), outline=INK, width=6)
        for g in (-46, -20): d.ellipse((x + g - 8, y - 60, x + g + 8, y - 44), fill=(120, 170, 198), outline=INK, width=4)
        d.line((x + 40, y - 26, x + 40, y - 128), fill=INK, width=7); d.line((x + 40, y - 120, x + 94, y - 30), fill=INK, width=4); im.paste(_flag(it["barco"], 72, 44), (int(x - 34), int(y - 128)))
    if it.get("text"): tag(im, w // 2, 432, it["text"], ease((t - .5) / .3))
    return im


es.SC.update(registro=registro, biblioteca=biblioteca, opera=opera, alboran=alboran)
