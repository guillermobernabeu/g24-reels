"""Septuagésima segunda tanda de escenas dibujadas para el motor v7; se registran solas en escenas.SC.

fuga72      coche americano de noche por la carretera, con las obras de Cuelgamuros detrás       {"para": bool, "text"}
winnipeg72  carguero viejo repleto de gente con maletas; con «llega», el puerto de Valparaíso    {"llega": bool, "text"}
cauce72     mapa del río fronterizo que cambia de sitio y deja un barrio al otro lado            {"mueve": bool, "canal": bool, "text"}
"""
import functools, math
from PIL import Image, ImageDraw

import escenas as es
from engine3 import F, ease, RED
from escenas import INK, S, grad, tag
from escenas2 import _flag
from escenas6 import _tr


@functools.lru_cache(None)
def _sierra(w, h):
    im = grad(w, h, (24, 34, 66), (64, 78, 118)).copy()

    def f(d, s):
        p, R, E = _tr(s, d); E(580, 78, 32, 32, (246, 238, 206), 5)
        for x, y in ((60, 60), (170, 100), (300, 44), (410, 96), (640, 150), (250, 130), (490, 40)): E(x, y, 3, 3, (240, 240, 230), 0)
        p([(-10, 290), (110, 170), (220, 226), (360, 120), (500, 220), (610, 170), (w + 10, 260), (w + 10, 330), (-10, 330)], (56, 70, 84), 6)
        for x in (30, 66, 102, 138): R(x, 236, x + 7, 316, (150, 120, 84), 4)
        R(20, 250, 156, 258, (150, 120, 84), 4); R(20, 284, 156, 292, (150, 120, 84), 4)
        R(-10, 314, w + 10, h + 10, (44, 58, 60), 6); R(-10, 356, w + 10, 450, (66, 68, 78), 6)
    l = S(w, h, f); im.paste(l, (0, 0), l); return im


@functools.lru_cache(None)
def _auto():
    def f(d, s):
        p, R, E = _tr(s, d); p([(70, 60), (104, 14), (206, 14), (244, 60)], (170, 208, 220), 7); d.line([v * s for v in (156, 14, 156, 60)], fill=INK, width=int(6 * s))
        p([(10, 66), (24, 56), (270, 56), (296, 74), (296, 106), (10, 106)], (178, 60, 62), 7); R(16, 80, 292, 88, (236, 226, 200), 4)
        for x in (74, 232): E(x, 108, 27, 27, (34, 34, 40), 6); E(x, 108, 11, 11, (220, 220, 214), 4)
        E(288, 80, 9, 11, (255, 232, 150), 4)
        for x in (118, 188): E(x, 40, 13, 15, (232, 186, 150), 4)
    return S(306, 142, f)


def fuga72(it, t, w, h):
    im = _sierra(w, h).copy(); d = ImageDraw.Draw(im); v = 0 if it.get("para") else 230
    for i in range(7): x = (i * 130 - t * v) % (w + 130) - 90; d.rectangle((x, 400, x + 66, 407), fill=(232, 224, 190))
    x = int(-300 + 500 * ease(t / 1.1)); y = 300 + int(2 * math.sin(t * 20)) * (not it.get("para")); L = Image.new("RGBA", (w, h), (0, 0, 0, 0)); ImageDraw.Draw(L).polygon([(x + 290, y + 78), (x + 520, y + 40), (x + 520, y + 134)], fill=(255, 236, 160, 90)); im.paste(L, (0, 0), L)
    g = _auto(); im.paste(g, (x, y), g)
    if it.get("text"): tag(im, w // 2, 462, it["text"], ease((t - .5) / .3))
    return im


@functools.lru_cache(None)
def _carguero():
    def f(d, s):
        p, R, E = _tr(s, d); R(238, 20, 288, 96, (206, 74, 60), 6); R(238, 20, 288, 38, (44, 44, 52), 5); R(180, 92, 350, 144, (238, 232, 214), 6)
        for x in (200, 236, 272, 308): R(x, 106, x + 20, 126, (120, 170, 190), 4)
        for x in (96, 440): R(x, 40, x + 8, 146, (120, 92, 66), 4); d.line([v * s for v in (x + 4, 46, x + (-56 if x < 200 else 64), 140)], fill=INK, width=int(4 * s))
        C = [(196, 72, 62), (72, 118, 170), (222, 176, 78), (96, 146, 98), (150, 104, 156)]
        for i in range(17):
            x = 42 + i * 28
            if 172 < x < 356: continue
            R(x - 9, 126, x + 9, 152, C[i % 5], 4); E(x, 116, 9, 10, (232, 190, 156), 4)
        p([(4, 146), (536, 146), (498, 226), (44, 226)], (62, 66, 80), 7); p([(26, 192), (514, 192), (498, 226), (44, 226)], (166, 60, 54), 6)
    g = S(540, 234, f).copy(); ImageDraw.Draw(g).text((270, 169), "WINNIPEG", font=F(26, "Black"), fill=(244, 240, 226), anchor="mm"); return g


@functools.lru_cache(None)
def _cerros(w, h):
    im = grad(w, h, (150, 200, 226), (246, 228, 196)).copy()

    def f(d, s):
        p, R, E = _tr(s, d); p([(-10, 330), (-10, 170), (130, 96), (300, 160), (460, 84), (640, 140), (w + 10, 110), (w + 10, 330)], (176, 148, 104), 7); C = [(214, 92, 74), (92, 150, 176), (236, 190, 92), (120, 168, 120), (226, 150, 160)]
        for i in range(26): x = 14 + i * 27; y = 196 + (i * 37 % 86); R(x, y, x + 34, y + 30, C[i % 5], 4); R(x + 11, y + 9, x + 21, y + 21, (250, 244, 226), 3)
    l = S(w, h, f); im.paste(l, (0, 0), l); return im


def winnipeg72(it, t, w, h):
    ll = it.get("llega"); im = (_cerros(w, h) if ll else grad(w, h, (150, 196, 222), (232, 232, 214))).copy(); d = ImageDraw.Draw(im); g = _carguero(); x = int(-400 + 480 * ease(t / 2.2)) if ll else int(80 + 14 * math.sin(t * .6)); y = 176 + int(5 * math.sin(t * 1.7))
    for i in range(4): k = (t * .35 + i / 4) % 1; r = 12 + 22 * k; cx, cy = x + 262 - 90 * k, y + 8 - 80 * k; d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(204, 206, 208))
    im.paste(g, (x, y), g); P = [(a, 378 + 6 * math.sin(a / 40 + t * 2)) for a in range(-10, w + 20, 14)]; d.polygon(P + [(w + 10, h + 10), (-10, h + 10)], fill=(52, 116, 158)); d.line(P, fill=INK, width=7)
    if ll: im.paste(_flag("cl", 104, 66), (w - 140, 30)); d.rectangle((w - 142, 28, w - 34, 98), outline=INK, width=5)
    if it.get("text"): tag(im, w // 2, 452, it["text"], ease((t - .5) / .3))
    return im


def cauce72(it, t, w, h):
    k = ease((t - .8) / 1.8) if it.get("mueve") else (0 if it.get("canal") else 1); im = Image.new("RGB", (w, h), (226, 202, 150)); d = ImageDraw.Draw(im)
    a = [(-20, 250), (120, 236), (230, 160), (360, 120), (490, 160), (600, 236), (w + 20, 250)]; b = [(-20, 250), (120, 256), (230, 320), (360, 350), (490, 320), (600, 256), (w + 20, 250)]
    c = [(p[0], p[1] + (q[1] - p[1]) * k) for p, q in zip(a, b)]; n = 60; Q = []
    for i in range(n + 1):
        u = i / n * (len(c) - 1); j = min(int(u), len(c) - 2); f = u - j; f = f * f * (3 - 2 * f); Q.append((c[j][0] + (c[j + 1][0] - c[j][0]) * (u - j), c[j][1] + (c[j + 1][1] - c[j][1]) * f))
    d.polygon(Q + [(w + 20, h + 20), (-20, h + 20)], fill=(168, 196, 132))
    for x, y in ((300, 214), (366, 196), (432, 214), (330, 256), (400, 256)):
        d.rectangle((x - 20, y - 8, x + 20, y + 20), fill=(240, 228, 200), outline=INK, width=4); d.polygon([(x - 26, y - 6), (x, y - 28), (x + 26, y - 6)], fill=(196, 88, 66), outline=INK)
    d.line(Q, fill=INK, width=44, joint="curve"); d.line(Q, fill=(176, 178, 180) if it.get("canal") else (70, 140, 186), width=32, joint="curve")
    if it.get("canal"): d.line(Q, fill=(70, 140, 186), width=16, joint="curve")
    for cc, tt, y in (("us", "ESTADOS UNIDOS", 34), ("mx", "MÉXICO", 392)): d.rectangle((29, y - 5, 133, y + 65), fill=INK); im.paste(_flag(cc, 94, 60), (34, y)); tag(im, 250 if cc == "us" else 200, y + 30, tt, 1)
    if it.get("text"): tag(im, 500, 424, it["text"], ease((t - .5) / .3))
    return im


es.SC.update(fuga72=fuga72, winnipeg72=winnipeg72, cauce72=cauce72)
