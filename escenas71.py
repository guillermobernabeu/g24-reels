"""Septuagésima primera tanda de escenas dibujadas para el motor v7; se registran solas en escenas.SC.

campo71     campo partido por la raya entre dos países; el tractor empuja el mojón            {"mueve": bool, "who", "text"}
torre71     campanario que asoma del agua de un embalse; con «sube», el agua sube              {"sube": bool, "text"}
disco71     vinilo que sale de su funda, con un sello encima                                   {"sello", "sello_t", "nombre", "text"}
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
def _campo(w, h):
    im = grad(w, h, (140, 198, 230), (238, 238, 214)).copy()

    def f(d, s):
        p, R, E = _tr(s, d); p([(-10, 220), (150, 180), (330, 214), (560, 170), (w + 10, 212), (w + 10, 250), (-10, 250)], (112, 156, 104), 6)
        R(-10, 236, w + 10, h + 10, (164, 196, 98), 7)
        for i in range(9): x = -60 + i * 110; d.line([v * s for v in (x + 60, 246, x, h)], fill=(140, 172, 80), width=int(6 * s))
        for x in (120, 190, 640, 716): R(x - 5, 200, x + 5, 240, (108, 78, 56), 4); E(x, 186, 26, 24, (84, 134, 78), 5)
    l = S(w, h, f); im.paste(l, (0, 0), l); return im


@functools.lru_cache(None)
def _tractor():
    def f(d, s):
        p, R, E = _tr(s, d); R(20, 66, 150, 116, (206, 62, 54), 7); R(16, 10, 96, 70, (190, 222, 236), 7); R(8, 0, 104, 14, (206, 62, 54), 6); R(126, 34, 136, 68, (90, 90, 96), 4)
        E(52, 122, 44, 44, (48, 48, 54), 8); E(52, 122, 18, 18, (240, 200, 80), 5); E(146, 138, 27, 27, (48, 48, 54), 7); E(146, 138, 10, 10, (240, 200, 80), 4)
    return S(180, 172, f)


@functools.lru_cache(None)
def _mojon():
    def f(d, s): p, R, E = _tr(s, d); p([(8, 96), (12, 24), (34, 6), (56, 24), (60, 96)], (178, 176, 170), 7)
    g = S(68, 100, f).copy(); ImageDraw.Draw(g).text((34, 54), "1819", font=F(18, "Black"), fill=(60, 60, 66), anchor="mm"); return g


def campo71(it, t, w, h):
    im = _campo(w, h).copy(); d = ImageDraw.Draw(im); m = it.get("mueve"); k = ease((t - .7) / 1.6) if m else 0
    for y in range(250, h, 34): d.line((400, y, 400, y + 18), fill=RED, width=8)
    x = int(366 + 130 * k); g = _mojon(); im.paste(g, (x, 306), g)
    if m:
        q = _tractor(); im.paste(q, (x - 172 - int(60 * (1 - ease(t / .7))), 262 + int(2 * math.sin(t * 22))), q)
        if k > .95: d.line((404, 424, 526, 424), fill=INK, width=8); [d.polygon([(a, 424), (a + b, 410), (a + b, 438)], fill=INK) for a, b in ((398, 18), (534, -18))]; tag(im, 466, 456, "2,29 m", 1)
    for n, c, xx in (("BÉLGICA", "be", 70), ("FRANCIA", "fr", w - 174)): d.rectangle((xx - 5, 27, xx + 109, 97), fill=INK); im.paste(_flag(c, 104, 60), (xx, 32)); tag(im, xx + 52, 124, n, 1)
    if it.get("text"): tag(im, w // 2, 160, it["text"], ease((t - .5) / .3))
    return im


@functools.lru_cache(None)
def _torre(w, h):
    im = grad(w, h, (154, 196, 214), (240, 228, 200)).copy()

    def f(d, s):
        p, R, E = _tr(s, d); p([(-10, 260), (140, 130), (290, 230), (470, 110), (660, 220), (w + 10, 150), (w + 10, 400), (-10, 400)], (178, 154, 112), 7); R(-10, 384, w + 10, h + 10, (150, 126, 92), 7)
        for x, y in ((120, 330), (216, 344), (520, 336), (612, 322)): R(x, y, x + 74, y + 66, (232, 214, 184), 6); p([(x - 8, y + 4), (x + 37, y - 30), (x + 82, y + 4)], (176, 88, 66), 6); R(x + 26, y + 26, x + 46, y + 48, (90, 80, 76), 4)
        R(330, 290, 460, 400, (222, 200, 164), 7); R(362, 80, 432, 400, (232, 212, 176), 8); p([(352, 84), (397, 26), (442, 84)], (176, 88, 66), 7); d.pieslice([v * s for v in (380, 110, 414, 160)], 180, 360, fill=(84, 72, 70), outline=INK, width=int(5 * s)); R(380, 134, 414, 170, (84, 72, 70), 5); E(397, 212, 17, 17, (250, 246, 236), 5)
    l = S(w, h, f); im.paste(l, (0, 0), l); return im


def torre71(it, t, w, h):
    im = _torre(w, h).convert("RGB"); y = h + 20 - (h + 20 - 236) * (ease((t - .3) / 2.4) if it.get("sube") else 1); W = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(W)
    P = [(x, y + 5 * math.sin(x / 44 + t * 1.8)) for x in range(-10, w + 20, 14)]; d.polygon(P + [(w + 10, h + 10), (-10, h + 10)], fill=(56, 122, 160, 226)); d.line(P, fill=INK, width=7); im.paste(W, (0, 0), W); d = ImageDraw.Draw(im)
    for i in range(6): x = (i * 151 + t * 16) % (w + 60) - 30; yy = y + 46 + (i % 3) * 46; d.line((x, yy, x + 40, yy), fill=(150, 200, 222), width=5)
    if it.get("text"): tag(im, w // 2, 456, it["text"], ease((t - .5) / .3))
    return im


@functools.lru_cache(None)
def _vinilo():
    def f(d, s):
        p, R, E = _tr(s, d); E(150, 150, 144, 144, (34, 34, 40), 7)
        for r in (124, 104, 84): d.ellipse([v * s for v in (150 - r, 150 - r, 150 + r, 150 + r)], outline=(66, 66, 74), width=int(3 * s))
        E(150, 150, 52, 52, (214, 70, 62), 6); E(150, 150, 8, 8, (240, 232, 214), 4); R(112, 128, 134, 134, (250, 240, 220), 2)
    return S(300, 300, f)


def disco71(it, t, w, h):
    im = grad(w, h, (112, 74, 62), (74, 50, 48)).copy(); d = ImageDraw.Draw(im); k = ease((t - .2) / .7)
    v = _vinilo().rotate(-t * 70 % 360, resample=Image.BICUBIC); im.paste(v, (int(170 + 220 * k), 86), v); d.rounded_rectangle((130, 80, 440, 392), 10, fill=(240, 196, 84), outline=INK, width=9)
    d.ellipse((196, 170, 374, 348), fill=(90, 160, 158), outline=INK, width=7); d.polygon([(262, 214), (262, 304), (334, 259)], fill=(250, 244, 230), outline=INK, width=6); d.text((285, 128), it.get("nombre", "POP"), font=F(42, "Black"), fill=INK, anchor="mm")
    c = it.get("sello_t", 1.0)
    if it.get("sello") and t > c:
        m = 1.5 - .5 * ease((t - c) / .2); f = F(48, "Black"); a = int(d.textlength(it["sello"], font=f)) + 50; q = Image.new("RGBA", (a, 92)); e = ImageDraw.Draw(q); e.rounded_rectangle((5, 5, a - 5, 87), 12, fill=(252, 248, 236), outline=RED, width=9); e.text((a // 2, 46), it["sello"], font=f, fill=RED, anchor="mm"); q = q.resize((int(a * m), int(92 * m))).rotate(8, expand=True, resample=Image.BICUBIC); im.paste(q, (int(400 - q.width / 2), int(262 - q.height / 2)), q)
    if it.get("text"): tag(im, w // 2, 442, it["text"], ease((t - .5) / .3))
    return im


es.SC.update(campo71=campo71, torre71=torre71, disco71=disco71)
