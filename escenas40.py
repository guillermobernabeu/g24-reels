"""Cuadragésima tanda de escenas dibujadas para el motor v7; se registran solas en escenas.SC.

recuento  dos montones de papeletas, uno enorme y otro diminuto           {"a": [texto, n], "b": [texto, n], "text"}
penon     el Peñón de Gibraltar con la bahía                               {"flag", "text"}
saatse    carretera estonia que atraviesa un trozo de Rusia                {"cierre": bool, "text"}
cartel    cartel turístico de época en la pared                            {"titulo", "ano", "who", "text"}
"""
import functools, math
from PIL import Image, ImageDraw

import escenas as es
import munecos as mu
from engine3 import F, ease, RED
from escenas import INK, S, grad, tag
from escenas2 import _flag
from escenas6 import _tr


def recuento(it, t, w, h):
    im = grad(w, h, (62, 84, 124), (34, 46, 76)).copy(); d = ImageDraw.Draw(im); d.rectangle((0, 392, w, h), fill=(150, 104, 70)); d.line((0, 392, w, 392), fill=INK, width=8)
    k = ease((t - .3) / 1.6)
    for c, rows, (tx, n), W, col in ((250, 15, it["a"], 260, (250, 246, 234)), (620, 1, it["b"], 90, (250, 246, 234))):
        m = max(1, round(rows * k)) if t > .3 else 0
        for i in range(m):
            y = 386 - i * 17; o = 7 * math.sin(i * 2.3 + c); d.rounded_rectangle((c - W / 2 + o, y - 16, c + W / 2 + o, y), 3, fill=col, outline=INK, width=4)
            for g in range(3): d.line((c - W / 3 + o + g * W / 4, y - 8, c - W / 3 + o + g * W / 4 + W / 7, y - 8), fill=(180, 176, 168), width=3)
        top = 386 - m * 17; d.text((c, top - 66), f"{int(n * k):,}".replace(",", "."), font=F(64, "Black"), fill=(255, 218, 96), stroke_width=7, stroke_fill=INK, anchor="mm"); d.text((c, 430), tx, font=F(30, "Black"), fill="white", stroke_width=5, stroke_fill=INK, anchor="mm")
    if it.get("text"): tag(im, 600, 60, it["text"], ease((t - .5) / .3))
    return im


@functools.lru_cache(None)
def _penon(w, h):
    im = grad(w, h, (134, 196, 232), (226, 240, 240)).copy()

    def f(d, s):
        p, R, E = _tr(s, d); E(130, 90, 40, 40, (252, 222, 120), 6)
        p([(180, 330), (230, 280), (330, 236), (420, 150), (480, 84), (520, 66), (560, 90), (600, 190), (640, 250), (700, 330)], (170, 164, 156), 9); p([(520, 66), (560, 90), (600, 190), (640, 250), (700, 330), (560, 330), (540, 200)], (144, 138, 134), 6)
        p([(200, 326), (330, 246), (420, 210), (500, 236), (470, 326)], (108, 146, 96), 6)
        for i in range(13): x = 206 + i * 34; H = 26 + i * 13 % 26; R(x, 334 - H, x + 30, 336, ((242, 226, 198), (232, 180, 140), (250, 244, 230), (214, 196, 214))[i % 4], 5); R(x + 9, 342 - H, x + 20, 354 - H, (96, 122, 150), 3)
        R(-10, 334, w + 10, h + 10, (58, 134, 178), 0)
    l = S(w, h, f); im.paste(l, (0, 0), l); return im


def penon(it, t, w, h):
    im = _penon(w, h).copy(); d = ImageDraw.Draw(im); d.line([(x, 336 + 4 * math.sin(x / 25 + t * 3)) for x in range(0, w + 10, 10)], fill="white", width=6)
    for r in range(3):
        for i in range(6): x = (i * 150 + r * 70 + t * 16) % (w + 80) - 40; y = 366 + r * 38; d.arc((x - 24, y, x + 24, y + 18), 190, 350, fill=(150, 204, 226), width=5)
    if it.get("flag"): Y = int(66 - 62 * ease((t - .3) / .5)); d.line((520, 4, 520, 70), fill=INK, width=8); im.paste(_flag(it["flag"], 88, 50), (524, max(2, Y)))
    if it.get("text"): tag(im, w // 2, 437, it["text"], ease((t - .5) / .3))
    return im


RUTA = [(-20, 150), (120, 170), (230, 250), (330, 286), (450, 280), (560, 240), (690, 270), (820, 250)]


@functools.lru_cache(None)
def _saat(w, h):
    im = Image.new("RGB", (w, h), (146, 186, 128))

    def f(d, s):
        p, R, E = _tr(s, d)
        p([(280, h + 10), (300, 400), (262, 330), (270, 214), (350, 170), (480, 184), (530, 260), (500, 350), (560, 410), (580, h + 10)], (226, 150, 132), 9)
        for i in range(34):
            x, y = i * 181 % w, 20 + i * 107 % 450
            if abs(y - 240) > 74: p([(x - 15, y + 12), (x, y - 26), (x + 15, y + 12)], (86, 136, 88), 4)
        L = [(x * s, y * s) for x, y in RUTA]; d.line(L, fill=INK, width=46 * s, joint="curve"); d.line(L, fill=(112, 114, 124), width=34 * s, joint="curve"); d.line(L, fill=(244, 238, 220), width=4 * s, joint="curve")
    l = S(w, h, f); im.paste(l, (0, 0), l); return im


def saatse(it, t, w, h):
    im = _saat(w, h).copy(); d = ImageDraw.Draw(im); T = []
    for a, b in zip(RUTA, RUTA[1:]):
        for j in range(16): T.append((a[0] + (b[0] - a[0]) * j / 16, a[1] + (b[1] - a[1]) * j / 16))
    q = (t * .2) % 1; q = min(q, .2) if it.get("cierre") else q; x, y = T[int(q * (len(T) - 1))]
    d.rounded_rectangle((x - 36, y - 28, x + 36, y + 4), 9, fill=(250, 200, 70), outline=INK, width=5); d.rounded_rectangle((x - 20, y - 48, x + 20, y - 24), 8, fill=(190, 224, 238), outline=INK, width=5)
    for g in (-19, 19): d.ellipse((x + g - 10, y - 6, x + g + 10, y + 14), fill=(40, 40, 48), outline=INK, width=3)
    for f_, X, Y, n in (("ee", 40, 330, "ESTONIA"), ("ru", 364, 350, "RUSIA"), ("ee", 660, 66, "ESTONIA")): d.rectangle((X - 5, Y - 5, X + 91, Y + 59), fill=INK); im.paste(_flag(f_, 86, 46), (X, Y)); d.text((X + 43, Y + 80), n, font=F(27, "Black"), fill="white", stroke_width=5, stroke_fill=INK, anchor="mm")
    X, Y = 400, 100; k = ease((t - .6) / .3); r = 50 * k
    if k > 0:
        if it.get("cierre"): d.ellipse((X - r, Y - r, X + r, Y + r), fill=RED, outline="white", width=6); d.rounded_rectangle((X - r * .62, Y - r * .18, X + r * .62, Y + r * .18), 4, fill="white")
        else:
            d.ellipse((X - r, Y - r, X + r, Y + r), fill=(48, 92, 170), outline=RED, width=11); d.line((X - r * .6, Y - r * .6, X + r * .6, Y + r * .6), fill=RED, width=11); d.line((X + r * .6, Y - r * .6, X - r * .6, Y + r * .6), fill=RED, width=11)
    if it.get("text"): tag(im, 640, 437, it["text"], ease((t - .5) / .3))
    return im


@functools.lru_cache(None)
def _cart(w, h):
    def f(d, s):
        p, R, E = _tr(s, d); R(0, 0, 330, 426, (250, 240, 214), 8); R(18, 18, 312, 300, (244, 172, 88), 5); E(236, 96, 50, 50, (252, 226, 120), 0)
        p([(18, 236), (120, 200), (220, 226), (312, 190), (312, 300), (18, 300)], (196, 112, 76), 5)
        R(40, 150, 104, 262, (240, 226, 196), 5); p([(32, 152), (72, 112), (112, 152)], (190, 74, 58), 5); R(60, 178, 84, 210, (92, 104, 122), 4)
        p([(196, 296), (170, 292), (190, 200), (232, 200), (268, 292), (240, 298)], (206, 44, 48), 6); p([(166, 296), (182, 262), (256, 262), (274, 296)], (236, 90, 86), 5); E(212, 168, 21, 25, (236, 190, 156), 5); p([(190, 166), (192, 138), (214, 132), (236, 142), (234, 160), (212, 150)], (44, 32, 34), 4)
        d.line((228 * s, 206 * s, 262 * s, 150 * s), fill=INK, width=19 * s); d.line((228 * s, 206 * s, 262 * s, 150 * s), fill=(236, 190, 156), width=10 * s); d.line((196 * s, 206 * s, 158 * s, 176 * s), fill=INK, width=19 * s); d.line((196 * s, 206 * s, 158 * s, 176 * s), fill=(236, 190, 156), width=10 * s)
    return S(330, 426, f)


def cartel(it, t, w, h):
    im = grad(w, h, (86, 118, 130), (54, 78, 92)).copy(); d = ImageDraw.Draw(im); L = bool(it.get("who")); x0 = 420 if L else 235; a = 1.4 * math.sin(t * 1.6)
    c = _cart(330, 426).copy(); q = ImageDraw.Draw(c); q.text((165, 336), it.get("titulo", "SPAIN IS"), font=F(48, "Black"), fill=(196, 44, 48), anchor="mm"); q.text((165, 384), it.get("sub", "DIFFERENT"), font=F(44, "Black"), fill=INK, anchor="mm")
    c = c.rotate(a, expand=True, resample=Image.BICUBIC); im.paste(c, (int(x0 + 165 - c.width / 2), int(232 - c.height / 2)), c); d = ImageDraw.Draw(im); d.ellipse((x0 + 153, 8, x0 + 177, 32), fill=RED, outline=INK, width=5)
    if it.get("ano"):
        k = ease((t - .9) / .25)
        if k > 0:
            f = F(50, "Black"); s = Image.new("RGBA", (250, 92)); z = ImageDraw.Draw(s); z.rounded_rectangle((4, 4, 245, 87), 12, fill=(250, 244, 226), outline=RED, width=8); z.text((125, 45), it["ano"], font=f, fill=RED, anchor="mm"); m = 1.6 - .6 * k; s = s.resize((int(250 * m), int(92 * m))).rotate(-10, expand=True, resample=Image.BICUBIC); im.paste(s, (int(x0 + 240 - s.width / 2), int(66 - s.height / 2 + 10)), s)
    if L: mu.draw(im, it["who"], 190, h + 10, 440, t, gest="senala", talk=True, seed=6)
    if it.get("text"): tag(im, w // 2 + (180 if L else 0), 440, it["text"], ease((t - .5) / .3))
    return im


es.SC.update(recuento=recuento, penon=penon, saatse=saatse, cartel=cartel)
