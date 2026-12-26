"""Octogésima sexta tanda de escenas dibujadas para el motor v7; se registran solas en escenas.SC.

telar86    nave con telares nuevos apilados y sin vender; con «dinero», caen billetes                   {"dinero": bool, "text"}
cayos86    carretera única de los Cayos con el control y la cola de coches; con «libre», sin control     {"libre": bool, "text"}
pan86      el alcalde rompe una barra de pan en la cabeza de un marinero                                 {"text"}
penis86    castillo de Peñíscola sobre la roca, con las murallas de escayola que se levantan             {"falsas": seg, "text"}
"""
import functools, math
from PIL import Image, ImageDraw

import escenas as es
from engine3 import F, ease, RED
from escenas import INK, S, grad, tag
from escenas2 import _flag
from escenas6 import _tr


@functools.lru_cache(None)
def _telar():
    def f(d, s):
        p, R, E = _tr(s, d); R(10, 40, 190, 62, (74, 112, 168), 6); R(16, 62, 36, 130, (56, 84, 130), 5); R(164, 62, 184, 130, (56, 84, 130), 5); R(36, 88, 164, 108, (236, 226, 204), 5)
        [d.line([v * s for v in (x, 62, x, 88)], fill=(236, 226, 204), width=int(4 * s)) for x in range(46, 164, 14)]; E(100, 24, 34, 18, (214, 180, 96), 6)
    return S(200, 138, f)


def telar86(it, t, w, h):
    im = grad(w, h, (196, 204, 212), (160, 168, 180)).copy(); d = ImageDraw.Draw(im); [d.polygon([(x, 90), (x + 140, 20), (x + 140, 90)], fill=(214, 226, 232), outline=INK, width=6) for x in range(-20, w, 140)]; d.rectangle((-5, 424, w + 5, h + 5), fill=(118, 122, 134), outline=INK, width=6); g = _telar(); n = 0
    for f, y in ((3, 296), (3, 168)):
        for i in range(f):
            k = ease((t - .1 * n) / .3); n += 1
            if k > 0: im.paste(g, (int(80 + i * 236), int(y - 200 * (1 - k))), g)
    d = ImageDraw.Draw(im)
    if it.get("dinero"):
        for i in range(12): x = (i * 137) % (w - 60) + 10; y = (t * 150 + i * 97) % (h + 80) - 60; a = 10 * math.sin(t * 4 + i); d.polygon([(x, y + a), (x + 66, y - a), (x + 66, y + 34 - a), (x, y + 34 + a)], fill=(150, 190, 140), outline=INK); d.ellipse((x + 22, y + 6, x + 44, y + 28), outline=INK, width=4)
    if it.get("text"): tag(im, w // 2, 462, it["text"], ease((t - .5) / .3))
    return im


@functools.lru_cache(None)
def _auto(c):
    def f(d, s):
        p, R, E = _tr(s, d); p([(26, 34), (40, 8), (86, 8), (102, 34)], (176, 214, 228), 6); d.rounded_rectangle([v * s for v in (4, 32, 122, 62)], 10 * s, fill=c, outline=INK, width=int(6 * s)); E(32, 62, 13, 13, (52, 46, 60), 5); E(94, 62, 13, 13, (52, 46, 60), 5)
    return S(126, 80, f)


def _palm(d, x, y):
    d.line((x, y, x + 8, y - 110), fill=INK, width=18); d.line((x, y, x + 8, y - 110), fill=(168, 122, 78), width=9)
    for a in (-160, -120, -60, -20, 20, 160): q = (x + 8 + 62 * math.cos(math.radians(a)), y - 110 + 40 * math.sin(math.radians(a))); d.line((x + 8, y - 110, *q), fill=INK, width=17); d.line((x + 8, y - 110, *q), fill=(86, 152, 92), width=9)


def cayos86(it, t, w, h):
    im = grad(w, h, (142, 206, 232), (206, 234, 240)).copy(); d = ImageDraw.Draw(im); d.rectangle((-5, 210, w + 5, h + 5), fill=(62, 162, 178), outline=INK, width=6); d.ellipse((-160, 180, 220, 300), fill=(238, 220, 166), outline=INK, width=6); _palm(d, 70, 210); _palm(d, 150, 216)
    d.rectangle((-5, 316, w + 5, 392), fill=(104, 108, 120), outline=INK, width=7); [d.line((x, 354, x + 34, 354), fill=(250, 240, 214), width=5) for x in range(0, w, 70)]; [d.rectangle((x, 392, x + 28, 440), fill=(150, 154, 166), outline=INK, width=5) for x in range(40, w, 190)]
    C = ((206, 66, 56), (244, 196, 70), (74, 112, 168), (240, 240, 244)); L = it.get("libre")
    for i in range(4):
        x = (w - (t * 210 + i * 220) % (w + 260)) if L else 20 + i * 142 + 3 * math.sin(t * 6 + i); g = _auto(C[i]); g = g if not L else g.transpose(Image.FLIP_LEFT_RIGHT); im.paste(g, (int(x), 272), g)
    d = ImageDraw.Draw(im)
    if not L: d.rectangle((668, 236, 742, 338), fill=(92, 128, 104), outline=INK, width=7); d.rectangle((682, 252, 728, 286), fill=(190, 224, 232), outline=INK, width=5); d.line((664, 326, 590, 326), fill=INK, width=20); d.line((664, 326, 592, 326), fill=(250, 246, 240), width=11); [d.line((x, 326, x + 12, 326), fill=RED, width=11) for x in (600, 628)]; tag(im, 700, 204, "CONTROL", 1)
    if it.get("text"): tag(im, w // 2, 464, it["text"], ease((t - .5) / .3))
    return im


@functools.lru_cache(None)
def _mari():
    def f(d, s):
        p, R, E = _tr(s, d); R(62, 250, 88, 330, (246, 248, 250), 6); R(112, 250, 138, 330, (246, 248, 250), 6); p([(52, 150), (148, 150), (142, 262), (58, 262)], (246, 248, 250), 7); p([(72, 150), (128, 150), (100, 196)], (52, 76, 122), 5); R(34, 156, 56, 236, (246, 248, 250), 6); R(144, 156, 166, 236, (246, 248, 250), 6)
        E(100, 104, 46, 48, (236, 190, 152), 7); p([(58, 78), (64, 48), (136, 48), (142, 78)], (250, 250, 252), 6); E(84, 106, 5, 6, INK, 0); E(116, 106, 5, 6, INK, 0); d.arc([v * s for v in (84, 118, 116, 140)], 200, 340, fill=INK, width=int(5 * s))
    return S(200, 336, f)


@functools.lru_cache(None)
def _alc():
    def f(d, s):
        p, R, E = _tr(s, d); R(62, 250, 88, 330, (92, 84, 98), 6); R(112, 250, 138, 330, (92, 84, 98), 6); p([(52, 150), (148, 150), (142, 262), (58, 262)], (244, 196, 110), 7); R(34, 156, 56, 236, (244, 196, 110), 6); E(100, 104, 46, 48, (236, 190, 152), 7); p([(52, 96), (62, 52), (138, 50), (148, 96), (122, 74), (70, 78)], (138, 96, 64), 6); E(88, 106, 5, 6, INK, 0); E(120, 106, 5, 6, INK, 0); p([(84, 124), (124, 124), (116, 134), (92, 134)], (138, 96, 64), 4)
    return S(200, 336, f)


def pan86(it, t, w, h):
    im = grad(w, h, (142, 206, 232), (214, 238, 242)).copy(); d = ImageDraw.Draw(im); _palm(d, 60, 400); _palm(d, 760, 400); d.rectangle((-5, 396, w + 5, h + 5), fill=(224, 206, 166), outline=INK, width=6); c = (t % 2.4); k = ease(max(0, c - .7) / .25) if c < 1.9 else 1 - ease((c - 1.9) / .4); im.paste(_alc(), (200, 96), _alc()); im.paste(_mari(), (436, int(96 + 8 * k)), _mari())
    d = ImageDraw.Draw(im); a = math.radians(-80 + 62 * k); o = (346, 262); m = (o[0] + 74 * math.cos(a), o[1] + 74 * math.sin(a)); d.line((*o, *m), fill=INK, width=30); d.line((*o, *m), fill=(244, 196, 110), width=18); q = (m[0] + 170 * math.cos(a + .05), m[1] + 170 * math.sin(a + .05)); d.line((*m, *q), fill=INK, width=42); d.line((*m, *q), fill=(222, 164, 92), width=28); d.ellipse((m[0] - 15, m[1] - 15, m[0] + 15, m[1] + 15), fill=(236, 190, 152), outline=INK, width=5)
    if k > .8: [d.ellipse((x - 7, y - 7, x + 7, y + 7), fill=(222, 164, 92), outline=INK, width=3) for x, y in ((470, 110), (520, 92), (590, 96), (630, 130), (450, 148))]
    if it.get("text"): tag(im, w // 2, 464, it["text"], ease((t - .5) / .3))
    return im


@functools.lru_cache(None)
def _roca():
    def f(d, s):
        p, R, E = _tr(s, d); p([(0, 330), (40, 250), (90, 230), (120, 180), (440, 176), (486, 236), (540, 256), (580, 330)], (176, 158, 130), 7)
        for i, (x, y, c) in enumerate(((60, 236, (250, 246, 238)), (112, 212, (240, 230, 212)), (420, 204, (250, 246, 238)), (470, 238, (240, 230, 212)), (370, 196, (246, 236, 220)))): R(x, y, x + 54, y + 62, c, 5); R(x + 18, y + 18, x + 34, y + 38, (92, 122, 150), 4)
        R(150, 70, 390, 196, (214, 190, 150), 7); R(150, 40, 214, 196, (224, 202, 164), 7); R(326, 54, 390, 196, (204, 180, 140), 7); [R(x, 58, x + 20, 74, (214, 190, 150), 5) for x in range(220, 320, 34)]; R(252, 128, 290, 196, (92, 66, 52), 6)
    return S(580, 336, f)


def penis86(it, t, w, h):
    im = grad(w, h, (246, 206, 150), (250, 232, 200)).copy(); d = ImageDraw.Draw(im); d.rectangle((-5, 340, w + 5, h + 5), fill=(74, 142, 176), outline=INK, width=6); g = _roca(); im.paste(g, (130, 56), g); d = ImageDraw.Draw(im); d.rectangle((-5, 386, w + 5, h + 5), fill=(234, 212, 160), outline=INK, width=6); s = it.get("falsas")
    if s is not None:
        for i in range(5):
            k = ease((t - s - .16 * i) / .35); x = 60 + i * 146
            if k > 0:
                y = 392 - 104 * k; d.rectangle((x, y, x + 144, 396), fill=(232, 222, 200), outline=INK, width=6); [d.rectangle((x + 6 + j * 36, y - 20, x + 26 + j * 36, y + 3), fill=(232, 222, 200), outline=INK, width=5) for j in range(4)]; d.line((x + 20, 396, x + 60, y + 30), fill=(158, 112, 70), width=9); d.line((x + 124, 396, x + 84, y + 30), fill=(158, 112, 70), width=9)
    [d.arc((x + 6 * math.sin(t * 2 + x), 352, x + 50 + 6 * math.sin(t * 2 + x), 372), 200, 340, fill=(206, 232, 240), width=4) for x in (30, 720, 790)]
    if it.get("text"): tag(im, w // 2, 458, it["text"], ease((t - .5) / .3))
    return im


es.SC.update(telar86=telar86, cayos86=cayos86, pan86=pan86, penis86=penis86)
