"""Trigésima octava tanda de escenas dibujadas para el motor v7; se registran solas en escenas.SC.

empate   marcador con cuatro países a los mismos puntos           {"filas": [[país, bandera, puntos], ..], "sello", "text"}
migingo  roca llena de casetas de chapa en mitad de un lago       {"policia": bandera, "pesca": bool, "text"}
caja     caja fuerte del Estado que se vacía o se llena de dólares  {"llena": bool, "who", "text"}
maletas  andén con emigrantes que llevan su maleta                {"destino", "text"}
"""
import functools, math
from PIL import Image, ImageDraw

import escenas as es
import munecos as mu
from engine3 import F, ease, RED
from escenas import INK, S, grad, tag
from escenas2 import _flag
from escenas6 import _tr


def empate(it, t, w, h):
    im = grad(w, h, (52, 34, 92), (22, 18, 48)).copy(); lay = Image.new("RGBA", (w, h)); d = ImageDraw.Draw(lay)
    for i, c in enumerate(((255, 214, 96), (240, 110, 150), (110, 190, 250), (255, 214, 96))):
        a = .34 * math.sin(t * 1.3 + i * 1.4); x = 110 + i * 206; d.polygon([(x - 8, 0), (x + 8, 0), (x + 70 + 420 * a, h), (x - 70 + 420 * a, h)], fill=(*c, 56))
    im.paste(lay, (0, 0), lay); d = ImageDraw.Draw(im); d.rounded_rectangle((90, 26, w - 90, 418), 18, fill=(18, 20, 34), outline=(255, 214, 96), width=7)
    for i, (n, f, p) in enumerate(it["filas"]):
        y = 48 + i * 90; im.paste(_flag(f, 100, 60), (118, y + 4)); d = ImageDraw.Draw(im); d.text((244, y + 38), n, font=F(38, "Black"), fill="white", anchor="lm")
        k = ease((t - .4 - i * .25) / .7); d.text((w - 130, y + 38), str(int(round(p * k))), font=F(52, "Black"), fill=(255, 214, 96), anchor="rm")
        if i: d.line((118, y - 8, w - 118, y - 8), fill=(60, 62, 88), width=4)
    if it.get("sello"):
        k = ease((t - 1.7) / .25)
        if k > 0:
            f = F(56, "Black"); b = f.getbbox(it["sello"]); s = Image.new("RGBA", (b[2] + 60, 100)); q = ImageDraw.Draw(s); q.rounded_rectangle((4, 4, b[2] + 55, 95), 12, fill=(250, 244, 226), outline=RED, width=8); q.text(((b[2] + 60) / 2, 50), it["sello"], font=f, fill=RED, anchor="mm")
            z = 1.6 - .6 * k; s = s.resize((int(s.width * z), int(s.height * z))).rotate(8, expand=True, resample=Image.BICUBIC); im.paste(s, (int(w / 2 - s.width / 2 + 40), int(222 - s.height / 2)), s)
    if it.get("text"): tag(im, w // 2, 437, it["text"], ease((t - .5) / .3))
    return im


@functools.lru_cache(None)
def _roca(w, h):
    def f(d, s):
        p, R, E = _tr(s, d)
        p([(110, 350), (150, 290), (220, 250), (320, 226), (470, 220), (590, 246), (660, 292), (700, 350)], (126, 118, 112), 8); p([(150, 290), (220, 250), (300, 300), (250, 346), (112, 346)], (152, 144, 136), 5)
        C = ((176, 184, 192), (194, 122, 82), (120, 158, 178), (206, 178, 120), (150, 160, 150))
        n = 0
        for r, (y, a, b) in enumerate(((196, 330, 560), (236, 240, 640), (282, 180, 690), (326, 150, 700))):
            x = a
            while x + 44 < b:
                W = 46 + n * 7 % 22; H = 44 + n * 11 % 14; c = C[(n * 3 + r) % 5]; R(x, y - H + 22, x + W, y + 24, c, 5); p([(x - 5, y - H + 24), (x + W + 5, y - H + 16), (x + W + 5, y - H + 4), (x - 5, y - H + 12)], (108, 112, 122) if n % 2 else (168, 92, 66), 5)
                for q in range(1, 4): d.line(((x + q * W / 4) * s, (y - H + 28) * s, (x + q * W / 4) * s, (y + 20) * s), fill=tuple(v - 24 for v in c), width=3 * s)
                R(x + W * .3, y - 8, x + W * .3 + 16, y + 24, (64, 54, 54), 4); x += W + 3; n += 1
    return S(w, h, f)


def migingo(it, t, w, h):
    im = grad(w, h, (132, 198, 230), (226, 238, 230)).copy(); d = ImageDraw.Draw(im); d.rectangle((0, 296, w, h), fill=(74, 142, 160)); l = _roca(w, h); im.paste(l, (0, 0), l)
    d.rectangle((0, 350, w, h), fill=(74, 142, 160)); d.line([(x, 350 + 4 * math.sin(x / 24 + t * 3)) for x in range(0, w + 10, 10)], fill="white", width=6)
    for r in range(2):
        for i in range(6): x = (i * 150 + r * 70 + t * 16) % (w + 80) - 40; y = 384 + r * 46; d.arc((x - 24, y, x + 24, y + 18), 190, 350, fill=(160, 208, 216), width=5)
    for i, c in enumerate(((206, 70, 56), (240, 190, 70), (70, 110, 170))):
        x = 130 + i * 260 + 12 * math.sin(t * .8 + i); y = 408 + i % 2 * 22 + 4 * math.sin(t * 2.4 + i)
        d.ellipse((x - 14, y - 58, x + 14, y - 30), fill=(96, 62, 46), outline=INK, width=5); d.rounded_rectangle((x - 17, y - 34, x + 17, y + 2), 8, fill="white" if i else (250, 210, 90), outline=INK, width=5)
        d.polygon([(x - 80, y - 14), (x + 80, y - 14), (x + 56, y + 20), (x - 56, y + 20)], fill=c); d.line([(x - 80, y - 14), (x + 80, y - 14), (x + 56, y + 20), (x - 56, y + 20), (x - 80, y - 14)], fill=INK, width=6, joint="curve")
        if it.get("pesca"):
            q = (t * .55 + i / 3) % 1; X = x + 34 + 46 * q; Y = y - 20 - 110 * math.sin(q * math.pi); d.ellipse((X - 25, Y - 12, X + 20, Y + 12), fill=(190, 204, 210), outline=INK, width=5); d.polygon([(X - 22, Y), (X - 42, Y - 14), (X - 42, Y + 14)], fill=(190, 204, 210), outline=INK); d.ellipse((X + 6, Y - 6, X + 12, Y), fill=INK)
    if it.get("policia"):
        k = ease((t - .4) / .4)
        for i, f in enumerate(it["policia"]):
            X = 250 + i * 250; Y = int(186 - 100 * k) if i == 0 else int(186 - 100 * ease((t - 1.1) / .4)); d.line((X, Y, X, 214), fill=INK, width=8); im.paste(_flag(f, 92, 56), (X + 4, Y)); d = ImageDraw.Draw(im)
    if it.get("text"): tag(im, w // 2, 36, it["text"], ease((t - .5) / .3))
    return im


@functools.lru_cache(None)
def _cajaf(w, h):
    im = grad(w, h, (92, 100, 116), (54, 60, 76)).copy()

    def f(d, s):
        p, R, E = _tr(s, d); R(-10, 420, w + 10, h + 10, (74, 66, 66), 7)
        R(330, 60, 740, 430, (120, 130, 146), 10); R(366, 94, 704, 396, (40, 44, 56), 8); d.line((370 * s, 246 * s, 700 * s, 246 * s), fill=(120, 130, 146), width=14 * s)
        p([(740, 60), (w + 30, 24), (w + 30, 470), (740, 430)], (146, 156, 172), 9); E(w - 14, 246, 26, 34, (90, 98, 114), 7)
    l = S(w, h, f); im.paste(l, (0, 0), l); return im


def caja(it, t, w, h):
    im = _cajaf(w, h).copy(); d = ImageDraw.Draw(im); N = 16
    for i in range(N):
        r, c = divmod(i, 8); q = ease((t - .3 - i * .13) / .4); v = q if it.get("llena") else 1 - q
        if v <= .2: continue
        x = 380 + c % 4 * 80; y = 236 + r * 150 - (c // 4) * 36 - (1 - v) * 120; a = int(68 * min(1, v * 1.6)); d.rounded_rectangle((x + 34 - a / 2, y - 30, x + 34 + a / 2, y), 5, fill=(112, 172, 116), outline=INK, width=5)
        if a > 50: d.text((x + 34, y - 15), "$", font=F(24, "Black"), fill=(34, 74, 44), anchor="mm")
    if not it.get("llena") and t > 2.6:
        for y in (150, 330): d.text((535, y), "CASI VACÍA", font=F(int(46 * ease((t - 2.6) / .3)) + 1, "Black"), fill=RED, stroke_width=6, stroke_fill="white", anchor="mm") if y == 150 else None
        d.arc((560, 330, 640, 400), 0, 0, fill=INK); [d.line((666 - q, 104 + 26, 704, 104 + 26 - (26 - q)), fill=(210, 214, 220), width=2) for q in (0, 12, 24)]
    if it.get("who"): mu.draw(im, it["who"], 165, h + 10, 440, t, gest="duda" if not it.get("llena") else "explica", talk=True, seed=2)
    if it.get("text"): tag(im, w // 2 + 130, 437, it["text"], ease((t - .5) / .3))
    return im


@functools.lru_cache(None)
def _tren_e(w, h):
    im = grad(w, h, (170, 176, 186), (206, 204, 196)).copy()

    def f(d, s):
        p, R, E = _tr(s, d); R(-10, 20, w + 10, 56, (120, 78, 58), 7)
        for x in (60, 400, 740): R(x - 12, 56, x + 12, 396, (92, 96, 108), 6)
        R(-10, 130, w + 10, 360, (62, 96, 74), 9); R(-10, 130, w + 10, 158, (92, 84, 80), 6); R(-10, 286, w + 10, 304, (222, 190, 96), 4)
        for x in range(30, w, 130): R(x, 180, x + 84, 262, (190, 216, 226), 6); d.line(((x + 42) * s, 180 * s, (x + 42) * s, 262 * s), fill=INK, width=4 * s)
        R(-10, 386, w + 10, h + 10, (178, 170, 160), 7); d.line((0, 402 * s, w * s, 402 * s), fill=(244, 214, 92), width=7 * s)
    l = S(w, h, f); im.paste(l, (0, 0), l); return im


def maletas(it, t, w, h):
    im = _tren_e(w, h).copy(); d = ImageDraw.Draw(im)
    d.rounded_rectangle((w / 2 - 170, 62, w / 2 + 170, 118), 8, fill=(34, 58, 110), outline=INK, width=6); d.text((w / 2, 90), it.get("destino", "A ALEMANIA"), font=F(34, "Black"), fill="white", anchor="mm")
    for i in range(5):
        x = (i * 178 + t * 46) % (w + 160) - 80; y = 462 + i % 2 * 10; a = 11 * math.sin(t * 6 + i * 1.7); c = ((96, 74, 62), (60, 76, 112), (120, 58, 62), (84, 92, 72), (110, 96, 80))[i]
        for g in (-1, 1): d.line((x + g * 9, y - 44, x + g * 9 + g * a, y), fill=INK, width=19); d.line((x + g * 9, y - 44, x + g * 9 + g * a, y), fill=(52, 52, 62), width=10)
        d.rounded_rectangle((x - 29, y - 132, x + 29, y - 36), 15, fill=c, outline=INK, width=6); d.ellipse((x - 25, y - 188, x + 27, y - 130), fill=(238, 196, 166), outline=INK, width=6); d.ellipse((x + 10, y - 166, x + 16, y - 158), fill=INK)
        if i % 2: d.pieslice((x - 30, y - 196, x + 30, y - 130), 170, 330, fill=(70, 46, 38), outline=INK, width=5); d.ellipse((x - 40, y - 176, x - 16, y - 150), fill=(70, 46, 38), outline=INK, width=5)
        else: d.pieslice((x - 31, y - 200, x + 31, y - 140), 180, 360, fill=(74, 78, 90), outline=INK, width=5); d.line((x + 4, y - 169, x + 44, y - 167), fill=INK, width=9)
        X = x + 40; Y = y - 26 + a * .3; d.line((x + 12, y - 108, X, Y - 26), fill=INK, width=20); d.line((x + 12, y - 108, X, Y - 26), fill=c, width=11); d.arc((X - 14, Y - 38, X + 14, Y - 14), 180, 360, fill=INK, width=5); d.rounded_rectangle((X - 34, Y - 24, X + 34, Y + 22), 6, fill=(178, 124, 76), outline=INK, width=6)
        for g in (-18, 18): d.line((X + g, Y - 22, X + g, Y + 20), fill=(110, 70, 46), width=6)
    if it.get("text"): tag(im, w // 2, 437, it["text"], ease((t - .5) / .3))
    return im


es.SC.update(empate=empate, migingo=migingo, caja=caja, maletas=maletas)
