"""Quincuagésima tanda de escenas dibujadas para el motor v7; se registran solas en escenas.SC.

caza      dehesa con encinas y perdices; muñecos con escopeta        {"who": [..], "arma": bool, "pum": bool, "venda": bool, "text"}
cuartel   fuerte de piedra; un mazo rompe el muro, o ya es un museo  {"who", "mazo": bool, "museo": bool, "text"}
oyapoque  puente atirantado entre dos orillas de selva               {"cerrado": bool, "coche": bool, "text"}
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
def _dehesa(w, h):
    im = grad(w, h, (160, 206, 230), (246, 232, 200)).copy()

    def f(d, s):
        p, R, E = _tr(s, d); E(150, 392, 330, 120, (178, 176, 108), 7); E(640, 398, 380, 130, (164, 166, 96), 7); R(-10, 384, w + 10, h + 10, (196, 178, 104), 7); R(-10, 392, w + 10, 420, (196, 178, 104), 0)
        for x, y, k in ((80, 330, .8), (690, 340, 1), (560, 304, .55)):
            R(x - 10 * k, y - 20, x + 10 * k, y + 52 * k, (108, 78, 58), 6)
            for a, b in ((-46, -36), (46, -36), (0, -62), (0, -26)): E(x + a * k, y + b * k, 52 * k, 40 * k, (84, 116, 68), 6)
        for i in range(16):
            x = (i * 53 + 12) % w; y = 432 + (i * 31) % 60
            for a in (-9, 0, 9): p([(x - 4, y), (x + a, y - 20), (x + 4, y)], (150, 134, 70), 3)
    l = S(w, h, f); im.paste(l, (0, 0), l); return im


@functools.lru_cache(None)
def _escopeta():
    def f(d, s):
        p, R, E = _tr(s, d); p([(6, 66), (92, 40), (104, 62), (22, 104)], (146, 92, 56), 7); R(88, 36, 330, 48, (92, 96, 110), 6); R(88, 48, 330, 60, (92, 96, 110), 6); R(120, 58, 200, 74, (146, 92, 56), 6); d.arc([v * s for v in (84, 54, 112, 84)], 0, 180, fill=INK, width=int(6 * s))
    return S(340, 112, f)


@functools.lru_cache(None)
def _perdiz(up):
    def f(d, s):
        p, R, E = _tr(s, d); E(62, 62, 40, 26, (178, 134, 100), 6); E(104, 42, 18, 17, (178, 134, 100), 6); p([(118, 38), (138, 46), (118, 50)], RED, 4); E(109, 38, 4, 4, INK, 0); p([(28, 58), (2, 44), (6, 74)], (150, 104, 76), 5); p([(48, 58), (24, 8) if up else (26, 112), (86, 56)], (150, 104, 76), 6)
    return S(144, 120, f)


def caza(it, t, w, h):
    im = _dehesa(w, h).copy(); who = it.get("who") or []; v = it.get("venda")
    for i in range(5):
        x = int(900 - (t * 150 + i * 178) % 1080); y = int(60 + (i * 47) % 116 + 12 * math.sin(t * 3 + i)); b = _perdiz(int(t * 7 + i) % 2 == 0).resize((92, 77)).transpose(Image.FLIP_LEFT_RIGHT); im.paste(b, (x, y), b)
    n = len(who)
    for i, m in enumerate(who):
        X = (250, 590)[i] if n > 1 else 250
        c = Image.new("RGBA", (w, h), (0, 0, 0, 0)); mu.draw(c, m, X, h + 60, 400, t, gest="duda" if v or i else "quieto", talk=True, seed=i * 3 + 2); im.paste(c, (0, 0), c)
    if n and not v and it.get("arma", True):
        k = max(0, 1 - ((t - 1.1) % 2.6) * 5) if it.get("pum") and t > 1.1 else 0
        g = _escopeta().rotate(34 + 7 * k, Image.BICUBIC, expand=True); im.paste(g, (int(236 - 18 * k), 236), g); d = ImageDraw.Draw(im)
        if k > .05:
            X, Y, r = 560, 226, 74 * k + 14; d.polygon([(X + (r if j % 2 == 0 else r * .5) * math.cos(j * math.pi / 9), Y + (r if j % 2 == 0 else r * .5) * math.sin(j * math.pi / 9)) for j in range(18)], fill=(255, 214, 92), outline=INK); d.text((X, Y), "¡PUM!", font=F(int(20 + 14 * k), "Black"), fill=RED, anchor="mm")
    if v:
        d = ImageDraw.Draw(im); k = ease((t - .3) / .4); X, Y = 600, int(250 + 6 * math.sin(t * 2.4)); r = int(118 * k)
        if r > 20:
            d.ellipse((X - r, Y - r, X + r, Y + r), fill=(255, 255, 255), outline=INK, width=8)
            for a in (-44, -16, 12, 40): d.rounded_rectangle((X + (a - 12) * k, Y - 74 * k, X + (a + 12) * k, Y), 11, fill=(240, 236, 226), outline=INK, width=5)
            d.rounded_rectangle((X - 60 * k, Y - 22 * k, X + 56 * k, Y + 76 * k), 22, fill=(240, 236, 226), outline=INK, width=6)
            for j in range(4): d.line((X - 54 * k, Y + (4 + j * 18) * k, X + 50 * k, Y + (-10 + j * 18) * k), fill=(190, 184, 172), width=5)
            d.rectangle((X - 9 * k, Y + 14 * k, X + 9 * k, Y + 58 * k), fill=RED); d.rectangle((X - 24 * k, Y + 28 * k, X + 22 * k, Y + 45 * k), fill=RED)
    if it.get("text"): tag(im, w // 2 if not v else 600, 34 if not v else 440, it["text"], ease((t - .5) / .3))
    return im


@functools.lru_cache(None)
def _fuerte(w, h, roto, museo):
    im = grad(w, h, (122, 188, 226), (232, 240, 226)).copy()

    def f(d, s):
        p, R, E = _tr(s, d); C, D = ((236, 206, 140), (214, 180, 112)) if museo else ((204, 194, 178), (176, 166, 152)); E(120, 380, 260, 120, (92, 146, 98), 6); E(700, 380, 260, 130, (92, 146, 98), 6); R(-10, 392, w + 10, h + 10, (140, 176, 104), 7)
        R(250, 190, 740, 400, C, 8)
        for x in range(250, 740, 62): R(x, 160, x + 38, 194, C, 7)
        for x in (222, 690): R(x, 110, x + 92, 400, D, 8); [R(x - 6 + i * 38, 82, x + 22 + i * 38, 116, D, 6) for i in range(3)]; R(x + 36, 180, x + 56, 230, (60, 56, 66), 5)
        for y in range(226, 392, 34):
            for x in range(330 + (y // 34 % 2) * 30, 680, 62): R(x, y, x + 34, y + 12, D, 0)
        d.pieslice([v * s for v in (446, 266, 556, 390)], 180, 360, fill=(74, 58, 54), outline=INK, width=int(7 * s)); R(446, 326, 556, 400, (74, 58, 54), 0); d.line([v * s for v in (446, 326, 446, 400)], fill=INK, width=int(7 * s)); d.line([v * s for v in (556, 326, 556, 400)], fill=INK, width=int(7 * s))
        if museo: R(380, 214, 622, 256, (120, 66, 52), 6); d.text((501 * s, 235 * s), "MUSEO", font=F(int(30 * s), "Black"), fill=(255, 246, 224), anchor="mm")
        if roto: p([(330, 158), (356, 206), (340, 238), (376, 262), (402, 230), (398, 196), (430, 158)], (150, 208, 230), 7)
    l = S(w, h, f); im.paste(l, (0, 0), l); return im


def cuartel(it, t, w, h):
    mz = it.get("mazo"); hit = .9; im = _fuerte(w, h, bool(mz and t > hit), bool(it.get("museo"))).copy(); d = ImageDraw.Draw(im); who = it.get("who")
    if it.get("museo"):
        d.line((501, 30, 501, 160), fill=INK, width=9); im.paste(_flag("cr", 118, 70), (505, 32 + int(3 * math.sin(t * 2)))); d = ImageDraw.Draw(im)
    if who:
        c = Image.new("RGBA", (w, h), (0, 0, 0, 0)); mu.draw(c, who, 150, h + 50, 390, t, gest="senala" if mz else "saluda", talk=True, seed=4); im.paste(c, (0, 0), c); d = ImageDraw.Draw(im)
    if mz:
        if t < hit: a = -70 + 40 * math.sin(t * 5) * .3
        else: a = -8 - 18 * ease((t - hit) / .6)
        g = Image.new("RGBA", (420, 420), (0, 0, 0, 0)); q = ImageDraw.Draw(g); q.rounded_rectangle((203, 60, 219, 216), 7, fill=(168, 116, 70), outline=INK, width=5); q.rounded_rectangle((160, 24, 262, 84), 10, fill=(120, 124, 136), outline=INK, width=7); g = g.rotate(-52 - a, Image.BICUBIC); im.paste(g, (34, 78), g); d = ImageDraw.Draw(im)
        if t > hit:
            for i in range(10):
                u = t - hit; x = 372 + (i - 4.5) * 34 * u; y = 206 - (150 + (i * 37) % 90) * u + 300 * u * u
                if y > 430: y = 430 + (i % 3) * 8; x = 372 + (i - 4.5) * 34 * 1.1
                r = 11 + i % 3 * 4; d.polygon([(x - r, y - r * .6), (x + r * .8, y - r), (x + r, y + r * .7), (x - r * .6, y + r)], fill=(190, 180, 164), outline=INK)
    if it.get("text"): tag(im, w // 2 + (90 if who else 0), 456 if not who else 36, it["text"], ease((t - .5) / .3))
    return im


@functools.lru_cache(None)
def _rio(w, h):
    im = grad(w, h, (134, 196, 224), (240, 238, 214)).copy()

    def f(d, s):
        p, R, E = _tr(s, d)
        for i in range(16): E(-10 + i * 56, 262 + (i * 23) % 26, 48, 44, ((52, 114, 72), (66, 134, 80), (42, 98, 62))[i % 3], 6)
        R(-10, 300, w + 10, h + 10, (150, 126, 88), 7); p([(-10, 300), (120, 300), (60, h + 10), (-10, h + 10)], (86, 142, 82), 6); p([(w + 10, 300), (680, 300), (740, h + 10), (w + 10, h + 10)], (86, 142, 82), 6)
        for x in (262, 530):
            R(x - 13, 330, x + 13, 440, (196, 196, 204), 6); p([(x - 10, 330), (x - 5, 84), (x + 5, 84), (x + 10, 330)], (226, 226, 234), 7)
            for i in range(1, 6):
                for z in (-1, 1): d.line([v * s for v in (x, 92 + i * 9, x + z * i * 25, 312)], fill=(90, 94, 110), width=int(4 * s))
        R(-10, 310, w + 10, 340, (206, 206, 214), 7)
    l = S(w, h, f); im.paste(l, (0, 0), l); return im


def oyapoque(it, t, w, h):
    from escenas49 import _coche
    im = _rio(w, h).copy()
    if it.get("coche"):
        c = Image.new("RGBA", (200, 130), (0, 0, 0, 0)); _coche(ImageDraw.Draw(c), 8, 46, (222, 92, 62)); c = c.resize((120, 78)); im.paste(c, (int(-130 + 170 * t), 242), c)
    d = ImageDraw.Draw(im)
    for i in range(7): X = (i * 140 + t * 40) % (w - 220) + 100; Y = 372 + (i * 37) % 90; d.line((X, Y, X + 40, Y), fill=(192, 168, 124), width=5)
    for x, c, n in ((52, "br", "BRASIL"), (w - 148, "fr", "FRANCIA")):
        d.line((x, 96, x, 300), fill=INK, width=9); im.paste(_flag(c, 104, 68), (x + 4, 98 + int(3 * math.sin(t * 2 + x)))); d = ImageDraw.Draw(im); tag(im, x + 44, 210, n, 1)
    if it.get("cerrado"):
        k = ease((t - .5) / .35)
        if k > .1:
            X, Y = 396, 230; a = int(52 * k); d.arc((X - a * .7, Y - a * 1.7, X + a * .7, Y), 180, 360, fill=INK, width=int(20 * k)); d.line((X - a * .6, Y - a * .85, X - a * .6, Y), fill=INK, width=int(18 * k)); d.line((X + a * .6, Y - a * .85, X + a * .6, Y), fill=INK, width=int(18 * k)); d.rounded_rectangle((X - a, Y - 8, X + a, Y + a * 1.5), 12, fill=(246, 196, 72), outline=INK, width=7); d.ellipse((X - 9, Y + a * .4, X + 9, Y + a * .4 + 18), fill=INK); d.rectangle((X - 4, Y + a * .6, X + 4, Y + a * 1.05), fill=INK)
    if it.get("text"): tag(im, w // 2, 460, it["text"], ease((t - .5) / .3))
    return im


es.SC.update(caza=caza, cuartel=cuartel, oyapoque=oyapoque)
