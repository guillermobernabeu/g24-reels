"""Octogésima cuarta tanda de escenas dibujadas para el motor v7; se registran solas en escenas.SC.

tebeo84    viñeta con dos caballeros que luchan; con «borra», una goma les quita las espadas          {"borra": seg, "text"}
nudo84     carretera vista desde arriba: los carriles se cruzan y los coches cambian de lado          {"text"}
raya84     mapa del desierto donde una pluma dibuja la frontera, con el pico raro                     {"desde": seg, "text"}
"""
import functools, math
from PIL import Image, ImageDraw

import escenas as es
from engine3 import F, ease, RED
from escenas import INK, S, grad, tag
from escenas2 import _flag
from escenas6 import _tr


@functools.lru_cache(None)
def _cab(c, pelo, esp):
    def f(d, s):
        p, R, E = _tr(s, d); L = lambda q, k, w: (d.line([v * s for v in q], fill=INK, width=int((w + 9) * s), joint="curve"), d.line([v * s for v in q], fill=k, width=int(w * s), joint="curve"))
        if esp: p([(226, 96), (330, 12), (340, 18), (238, 110)], (214, 222, 232), 5); L((214, 84, 242, 118), (196, 150, 50), 8)
        L((104, 230, 78, 280, 70, 316), (92, 76, 70), 22); L((142, 230, 172, 272, 186, 316), (92, 76, 70), 22); E(82, 320, 22, 11, (70, 50, 44), 5); E(198, 320, 22, 11, (70, 50, 44), 5)
        L((92, 140, 60, 176, 82, 200), (150, 158, 170), 20); p([(84, 116), (162, 116), (172, 238), (74, 238)], c, 7); R(74, 188, 170, 204, (92, 62, 44), 5); p([(123, 132), (141, 152), (123, 176), (105, 152)], (250, 246, 234), 4)
        L((156, 136, 196, 146, 224, 104), (150, 158, 170), 20); E(226, 102, 15, 15, (236, 190, 152), 5); E(124, 76, 36, 40, (236, 190, 152), 7); p([(84, 82), (86, 34), (124, 22), (164, 36), (166, 84), (154, 58), (100, 58)], pelo, 6); E(134, 74, 4, 5, INK, 0); E(150, 74, 4, 5, INK, 0); d.line([v * s for v in (132, 96, 152, 94)], fill=INK, width=int(5 * s))
    return S(350, 336, f)


def tebeo84(it, t, w, h):
    im = grad(w, h, (252, 232, 170), (246, 206, 120)).copy(); d = ImageDraw.Draw(im)
    for k in range(16): a = k * math.pi / 8 + .1; d.polygon([(w / 2, 210), (w / 2 + 700 * math.cos(a), 210 + 700 * math.sin(a)), (w / 2 + 700 * math.cos(a + .19), 210 + 700 * math.sin(a + .19))], fill=(250, 220, 146))
    d.rectangle((-5, 392, w + 5, h + 5), fill=(136, 170, 98), outline=INK, width=7); d.polygon([(330, 392), (330, 250), (356, 250), (356, 272), (384, 272), (384, 250), (456, 250), (456, 272), (484, 272), (484, 250), (510, 250), (510, 392)], fill=(212, 196, 170), outline=INK); s = it.get("borra"); on = s is None or t < s + .5; b = 5 * math.sin(t * 5)
    a = _cab((198, 62, 54), (36, 30, 34), on); im.paste(a, (int(66 + b), 70), a); g = _cab((74, 112, 168), (150, 92, 48), on).transpose(Image.FLIP_LEFT_RIGHT); im.paste(g, (int(w - 416 - b), 70), g); d = ImageDraw.Draw(im)
    if on and s is None or on and t < (s or 9):
        r = 40 + 8 * math.sin(t * 9); d.polygon([(w / 2 + (r if i % 2 else r * .45) * math.cos(i * math.pi / 8), 84 + (r if i % 2 else r * .45) * math.sin(i * math.pi / 8)) for i in range(16)], fill=(252, 250, 244), outline=INK)
    if s is not None and s <= t < s + .9: x = 240 + 420 * ease((t - s) / .8); d.rounded_rectangle((x - 60, 56, x + 60, 122), 10, fill=(240, 150, 160), outline=INK, width=7); d.rectangle((x - 60, 78, x + 60, 100), fill=(96, 140, 190), outline=INK, width=4)
    d.rectangle((3, 3, w - 4, h - 4), outline=INK, width=10)
    if it.get("text"): tag(im, w // 2, 446, it["text"], ease((t - .5) / .3))
    return im


def _ruta(x, w, arr):                                            # altura del carril: se cruza en el centro
    k = min(1, max(0, (x - w * .3) / (w * .4))); k = k * k * (3 - 2 * k); return 158 + 150 * k if arr else 308 - 150 * k


@functools.lru_cache(None)
def _nudo(w, h):
    im = grad(w, h, (112, 172, 196), (90, 150, 178)).copy(); d = ImageDraw.Draw(im); d.rectangle((0, 0, w * .2, h), fill=(166, 188, 126)); d.rectangle((w * .8, 0, w, h), fill=(166, 188, 126)); [d.line((x, 0, x, h), fill=INK, width=7) for x in (w * .2, w * .8)]
    for arr in (0, 1):
        q = [(x, _ruta(x, w, arr)) for x in range(-20, w + 30, 10)]
        for c, a in ((INK, 92), ((98, 102, 114), 78)): d.line(q, fill=c, width=a, joint="curve")
        [d.line((x, _ruta(x, w, arr), x + 22, _ruta(x + 22, w, arr)), fill=(246, 240, 226), width=5) for x in range(0, w, 52)]
    return im


def nudo84(it, t, w, h):
    im = _nudo(w, h).copy(); C = ((206, 66, 56), (244, 196, 70), (250, 250, 252))
    def coches(arr):
        for i in range(3):
            u = (t * 120 + i * 300) % (w + 120) - 60; x = u if arr else w - u; y = _ruta(x, w, arr); y2 = _ruta(x + (8 if arr else -8), w, arr); a = math.degrees(math.atan2(y2 - y, 8 if arr else -8)); g = _coche(C[(i + arr) % 3]).rotate(-a, expand=True, resample=Image.BICUBIC); im.paste(g, (int(x - g.width / 2), int(y - g.height / 2)), g)
    coches(0); q = [(x, _ruta(x, w, 1)) for x in range(int(w * .34), int(w * .66), 8)]; d = ImageDraw.Draw(im); [d.line(q, fill=c, width=a, joint="curve") for c, a in ((INK, 92), ((98, 102, 114), 78))]; [d.line((x, _ruta(x, w, 1), x + 22, _ruta(x + 22, w, 1)), fill=(246, 240, 226), width=5) for x in range(312, int(w * .65), 52)]; coches(1)
    tag(im, int(w * .1), 40, "MACAO", 1); tag(im, int(w * .9), 40, "CHINA", 1); tag(im, int(w * .13), 440, "POR LA IZQUIERDA", 1) if w > 900 else None
    if it.get("text"): tag(im, w // 2, 446, it["text"], ease((t - .5) / .3))
    return im


@functools.lru_cache(None)
def _coche(c):
    def f(d, s):
        d.rounded_rectangle([v * s for v in (4, 4, 82, 42)], 12 * s, fill=c, outline=INK, width=int(5 * s)); d.rounded_rectangle([v * s for v in (50, 10, 64, 36)], 4 * s, fill=(150, 196, 216), outline=INK, width=int(3 * s)); d.rounded_rectangle([v * s for v in (16, 10, 28, 36)], 4 * s, fill=(150, 196, 216), outline=INK, width=int(3 * s))
    return S(86, 46, f)


@functools.lru_cache(None)
def _plum():
    def f(d, s):
        p, R, E = _tr(s, d); p([(6, 154), (22, 112), (44, 132)], (196, 150, 50), 5); p([(22, 112), (118, 8), (146, 34), (44, 132)], (44, 52, 86), 6); p([(100, 28), (126, 54), (134, 46), (108, 20)], (196, 150, 50), 4)
    return S(154, 162, f)


def raya84(it, t, w, h):
    im = grad(w, h, (240, 216, 160), (226, 194, 132)).copy(); d = ImageDraw.Draw(im); P = [(120, 447), (323, 471), (400, 428), (580, 358), (610, 310), (670, 288), (490, 148), (850, 78), (w + 10, 40)]
    [d.arc((x, y, x + 66, y + 24), 190, 350, fill=(208, 172, 112), width=5) for x, y in ((60, 90), (190, 210), (300, 120), (520, 60), (700, 260), (620, 420), (90, 360))]
    s = it.get("desde", .3); L = [math.dist(a, b) for a, b in zip(P, P[1:])]; k = sum(L) * ease((t - s) / 2.4); q = [P[0]]; r = k
    for a, b, l in zip(P, P[1:], L):
        u = min(1, r / l); q.append((a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u)); r -= l
        if r <= 0: break
    if k > 0: d.line(q, fill=INK, width=17, joint="curve"); d.line(q, fill=RED, width=9, joint="curve")
    tag(im, 230, 210, "JORDANIA", 1); tag(im, 810, 178, "ARABIA SAUDÍ", 1)
    if k < sum(L) and k > 0: g = _plum(); im.paste(g, (int(q[-1][0] - 6), int(q[-1][1] - 154)), g)
    elif k > 0: d = ImageDraw.Draw(im); z = ease((t - s - 2.4) / .3); d.ellipse((490 - 56 * z, 148 - 50 * z, 490 + 56 * z, 148 + 50 * z), outline=RED, width=8)
    if it.get("text"): tag(im, 230, 330, it["text"], ease((t - .5) / .3))
    return im


es.SC.update(tebeo84=tebeo84, nudo84=nudo84, raya84=raya84)
