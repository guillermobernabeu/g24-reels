"""Septuagésima octava tanda de escenas dibujadas para el motor v7; se registran solas en escenas.SC.

sobre78    sobre con la paga; con «extra», cae otro sobre encima                                   {"extra": bool, "mes", "text"}
linea78    línea del tiempo con años que se van encendiendo                                        {"hitos": [[año, texto, seg], ...], "marca": índice, "text"}
trueque78  balanza: una islita con nuez moscada a un lado y Manhattan al otro                      {"modo": "ayer"|"hoy", "text"}
"""
import functools, math
from PIL import Image, ImageDraw

import escenas as es
from engine3 import F, ease, RED
from escenas import INK, S, grad, tag
from escenas2 import _flag
from escenas6 import _tr


@functools.lru_cache(None)
def _sobre(t1, t2, c):
    def f(d, s):
        p, R, E = _tr(s, d)
        for i, (x, k) in enumerate(((58, (120, 168, 128)), (112, (196, 146, 110)), (166, (128, 150, 184)))): R(x, 10 + i * 8, x + 128, 90, k, 5); E(x + 64, 42 + i * 8, 17, 17, (244, 236, 214), 4)
        R(8, 62, 340, 236, c, 8); p([(8, 62), (174, 160), (340, 62)], tuple(v - 18 for v in c), 7)
    g = S(350, 246, f).copy(); d = ImageDraw.Draw(g); d.rounded_rectangle((62, 156, 288, 226), 10, fill=(252, 248, 236), outline=INK, width=5); d.text((175, 178), t1, font=F(26, "Black"), fill=INK, anchor="mm"); d.text((175, 207), t2, font=F(24, "Black"), fill=RED, anchor="mm"); return g


def sobre78(it, t, w, h):
    im = grad(w, h, (96, 132, 128), (62, 92, 94)).copy(); d = ImageDraw.Draw(im); d.rectangle((-10, 372, w + 10, h + 10), fill=(146, 100, 66), outline=INK, width=7); e = it.get("extra")
    k = ease(t / .6); g = _sobre("LA PAGA", it.get("mes", "JULIO"), (236, 214, 170)); x = w // 2 - 175 - (150 if e else 0); im.paste(g, (x, int(140 + 60 * (1 - k))), g)
    if e:
        u = max(0, t - 1); y = 126 - 420 * (1 - ease(u / .5)); g = _sobre("PAGA EXTRA", it.get("mes", "18 DE JULIO"), (248, 200, 92)).rotate(-5, expand=True, resample=Image.BICUBIC); im.paste(g, (w // 2 - 28, int(y)), g)
    if it.get("text"): tag(im, w // 2, 446, it["text"], ease((t - .5) / .3))
    return im


def linea78(it, t, w, h):
    im = grad(w, h, (244, 234, 210), (226, 208, 172)).copy(); d = ImageDraw.Draw(im); H = it["hitos"]; n = len(H); X = [w * (i + .5) / n for i in range(n)]; y = 250
    d.line((30, y, w - 30, y), fill=INK, width=14); K = max([X[i] for i in range(n) if t > H[i][2]] or [30]); d.line((34, y, K, y), fill=RED, width=7)
    for i, (a, tx, s) in enumerate(H):
        k = ease((t - s) / .35); m = i == it.get("marca"); r = 10 + 20 * k; d.ellipse((X[i] - r, y - r, X[i] + r, y + r), fill=(250, 206, 84) if m else (252, 248, 236), outline=INK, width=6)
        if k <= 0: continue
        d.text((X[i], y - 74), str(a), font=F(max(8, int(52 * k)), "Black"), fill=RED if m else INK, anchor="mm")
        for j, l in enumerate(tx.split("|")): d.text((X[i], y + 62 + j * 32), l, font=F(26, "Black"), fill=INK, anchor="mm")
    if it.get("text"): tag(im, w // 2, 440, it["text"], ease((t - .5) / .3))
    return im


@functools.lru_cache(None)
def _run():
    def f(d, s):
        p, R, E = _tr(s, d); E(110, 118, 104, 26, (70, 148, 184), 6); p([(24, 112), (60, 78), (112, 60), (160, 80), (198, 112)], (108, 160, 92), 6)
        for x, y in ((66, 76), (110, 58), (152, 78)): d.line([v * s for v in (x, y + 6, x, y - 22)], fill=(110, 76, 50), width=int(7 * s)); E(x, y - 30, 22, 17, (66, 126, 72), 5); E(x - 8, y - 26, 6, 7, (222, 160, 72), 3); E(x + 9, y - 32, 6, 7, (222, 160, 72), 3)
    return S(222, 150, f)


@functools.lru_cache(None)
def _manh(hoy):
    def f(d, s):
        p, R, E = _tr(s, d); E(110, 168, 104, 24, (70, 148, 184), 6); p([(16, 164), (34, 150), (190, 150), (206, 164)], (150, 160, 130), 6)
        if hoy:
            for x, y, c in ((24, 80, (120, 146, 176)), (54, 40, (176, 190, 204)), (86, 64, (140, 120, 130)), (112, 14, (196, 206, 214)), (146, 52, (120, 146, 176)), (174, 92, (176, 160, 150))): R(x, y, x + 28, 154, c, 5); [R(x + 6, v, x + 22, v + 6, (252, 236, 170), 0) for v in range(y + 14, 146, 16)]
            d.line([v * s for v in (126, 14, 126, 0)], fill=INK, width=int(5 * s))
        else:
            for x, c in ((30, (196, 110, 80)), (76, (222, 190, 130)), (122, (196, 110, 80))): R(x, 116, x + 36, 154, c, 5); p([(x - 4, 118), (x + 18, 90), (x + 40, 118)], (108, 72, 58), 5)
            p([(170, 154), (176, 100), (194, 100), (200, 154)], (222, 206, 176), 5); [d.line([v * s for v in (185, 98, 185 + a, 98 + b)], fill=INK, width=int(6 * s)) for a, b in ((26, 22), (-26, -22), (22, -26), (-22, 26))]
    return S(222, 196, f)


def trueque78(it, t, w, h):
    hoy = it.get("modo") == "hoy"; im = grad(w, h, (236, 214, 168), (206, 172, 122)).copy(); d = ImageDraw.Draw(im); a = (.17 if hoy else -.1) * ease((t - .4) / 1.1) + .012 * math.sin(t * 2); c = w / 2, 116
    d.polygon([(c[0] - 12, 116), (c[0] + 12, 116), (c[0] + 22, 420), (c[0] - 22, 420)], fill=(150, 104, 64), outline=INK); d.rounded_rectangle((c[0] - 100, 414, c[0] + 100, 440), 8, fill=(150, 104, 64), outline=INK, width=6)
    P = [(c[0] - 216 * math.cos(a), c[1] - 216 * math.sin(a)), (c[0] + 216 * math.cos(a), c[1] + 216 * math.sin(a))]; d.line(P, fill=INK, width=22); d.line(P, fill=(214, 168, 86), width=11); d.ellipse((c[0] - 20, 96, c[0] + 20, 136), fill=(214, 168, 86), outline=INK, width=6)
    for (x, y), g, n in zip(P, (_run(), _manh(hoy)), ("RUN", "MANHATTAN")):
        b = y + 224; [d.line((x, y, x + k * 104, b), fill=INK, width=4) for k in (-1, 1)]; d.pieslice((x - 118, b - 34, x + 118, b + 40), 0, 180, fill=(214, 168, 86), outline=INK, width=6); im.paste(g, (int(x - 111), int(b - g.height + 24)), g); tag(im, int(x), int(b + 56), n, 1); d = ImageDraw.Draw(im)
    if it.get("text"): tag(im, w // 2, 36, it["text"], ease((t - .5) / .3))
    return im


es.SC.update(sobre78=sobre78, linea78=linea78, trueque78=trueque78)
