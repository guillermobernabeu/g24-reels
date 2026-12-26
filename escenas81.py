"""Octogésima primera tanda de escenas dibujadas para el motor v7; se registran solas en escenas.SC.

anillos81  dos alianzas unidas; con «rompe» se separan y con «pega» las vuelven a juntar a la fuerza  {"modo": "juntas"|"rompe"|"pega", "text"}
cerro81    monumento del Cerro de los Ángeles: el antiguo, sus ruinas o el nuevo                      {"modo": "viejo"|"balas"|"ruinas"|"nuevo", "text"}
isla81     isla en la unión de dos ríos; con «parte», una raya la divide entre dos países             {"parte": seg, "text"}
"""
import functools, math
from PIL import Image, ImageDraw

import escenas as es
from engine3 import F, ease, RED
from escenas import INK, S, grad, tag
from escenas2 import _flag
from escenas6 import _tr


@functools.lru_cache(None)
def _aro(n):
    def f(d, s):
        for q, c, w in ((8, INK, 44), (15, (234, 184, 72), 30), (22, (252, 220, 130), 8)): d.ellipse([v * s for v in (q, q, 232 - q, 232 - q)], outline=c, width=int(w * s))
    g = S(232, 232, f).copy(); d = ImageDraw.Draw(g); d.text((116, 116), n, font=F(34, "Black"), fill=INK, anchor="mm"); return g


def anillos81(it, t, w, h):
    m = it.get("modo", "juntas"); im = grad(w, h, (150, 84, 96), (104, 56, 74)).copy(); d = ImageDraw.Draw(im); c = w // 2; k = ease((t - .7) / .5); sep = {"juntas": 0, "rompe": 130 * k, "pega": 130 * (1 - k)}[m]; y = 104
    a, b = _aro("ELLA"), _aro("ÉL"); xa, xb = int(c - 196 - sep), int(c - 36 + sep); im.paste(a, (xa, y), a); im.paste(b, (xb, y), b)
    if sep < 4: q = a.crop((150, 116, 232, 232)); im.paste(q, (xa + 150, y + 116), q)
    if m == "rompe" and k > 0: d.line([(c, 80), (c - 16, 150), (c + 16, 215), (c - 16, 285), (c, 360)], fill=(252, 246, 234), width=11, joint="curve")
    if m == "pega" and t > 1.5:
        z = 1.7 - .7 * ease((t - 1.5) / .22); q = Image.new("RGBA", (560, 124), (0, 0, 0, 0)); o = ImageDraw.Draw(q); o.rounded_rectangle((5, 5, 555, 119), 16, fill=(252, 246, 234, 246), outline=RED, width=11); o.text((280, 63), "CASADOS OTRA VEZ", font=F(50, "Black"), fill=RED, anchor="mm")
        q = q.resize((int(560 * z), int(124 * z))).rotate(-5, expand=True, resample=Image.BICUBIC); im.paste(q, (c - q.width // 2, 330 - q.height // 2), q)
    if it.get("text"): tag(im, c, 456, it["text"], ease((t - .5) / .3))
    return im


@functools.lru_cache(None)
def _mon(m):
    P1, P2 = (224, 212, 192), (198, 184, 162)
    def f(d, s):
        p, R, E = _tr(s, d)
        if m == "ruinas":
            for x, H, a in ((60, 74, 58), (124, 128, 62), (196, 58, 66), (268, 100, 56)): p([(x, 384), (x, 384 - H), (x + a * .4, 384 - H - 18), (x + a * .6, 384 - H + 10), (x + a, 384 - H * .72), (x + a, 384)], P1 if x % 4 else P2, 6)
            [p([(x, 388), (x + 8, 366), (x + 34, 362), (x + 44, 388)], P2, 5) for x in (20, 110, 184, 252, 326)]
            return
        z = .84 if m != "nuevo" else 1.0; Y = lambda v: 388 - (388 - v) * z; X = lambda v: 200 + (v - 200) * z
        p([(X(50), 388), (X(66), Y(346)), (X(334), Y(346)), (X(350), 388)], P2, 6); p([(X(112), Y(348)), (X(124), Y(272)), (X(276), Y(272)), (X(288), Y(348))], P1, 6); p([(X(156), Y(274)), (X(164), Y(158)), (X(236), Y(158)), (X(244), Y(274))], P1, 6); R(X(148), Y(148), X(252), Y(162), P2, 5)
        C = (246, 242, 232); p([(X(120), Y(84)), (X(180), Y(70)), (X(220), Y(70)), (X(280), Y(84)), (X(278), Y(98)), (X(228), Y(98)), (X(234), Y(150)), (X(166), Y(150)), (X(172), Y(98)), (X(122), Y(98))], C, 6); d.line([v * s for v in (X(200), Y(100), X(196), Y(148))], fill=P2, width=int(5 * s)); E(X(200), Y(50), 15 * z, 19 * z, C, 6); p([(X(200), Y(92)), (X(192), Y(82)), (X(196), Y(77)), (X(200), Y(81)), (X(204), Y(77)), (X(208), Y(82))], (206, 66, 56), 2)
    return S(400, 392, f)


def cerro81(it, t, w, h):
    m = it.get("modo", "viejo"); im = grad(w, h, *(((236, 178, 130), (248, 222, 184)) if m in ("ruinas", "balas") else ((140, 194, 226), (226, 238, 238)))).copy(); d = ImageDraw.Draw(im); d.polygon([(0, 440), (w * .2, 392), (w * .8, 392), (w, 440), (w, h), (0, h)], fill=(180, 172, 116), outline=INK); d.line([(0, 440), (w * .2, 392), (w * .8, 392), (w, 440)], fill=INK, width=7, joint="curve")
    for x in (70, 128, w - 126, w - 66): d.rectangle((x - 5, 400, x + 5, 426), fill=(112, 76, 50), outline=INK, width=3); d.ellipse((x - 17, 320, x + 17, 410), fill=(84, 126, 74), outline=INK, width=5)
    g = _mon("ruinas" if m == "ruinas" else "nuevo" if m == "nuevo" else "viejo"); im.paste(g, (w // 2 - 200, 12), g)
    if m == "balas":
        for i, (x, y) in enumerate(((-52, 178), (22, 206), (-18, 246), (40, 292), (-44, 312), (6, 172), (60, 366), (-70, 372), (30, 250))):
            if t > .5 + .16 * i: X, Y = w // 2 + int(x * .84), 400 - int((388 - y) * .84); [d.line((X, Y, X + 13 * math.cos(a), Y + 13 * math.sin(a)), fill=INK, width=3) for a in (.4, 1.9, 3.3, 4.9)]; d.ellipse((X - 6, Y - 6, X + 6, Y + 6), fill=(70, 60, 60))
    if it.get("text"): tag(im, w // 2, 462, it["text"], ease((t - .5) / .3))
    return im


def isla81(it, t, w, h):
    im = grad(w, h, (206, 214, 158), (186, 200, 140)).copy(); d = ImageDraw.Draw(im); W = (92, 156, 194); up = [(-20, 236), (120, 214), (260, 122), (450, 84), (640, 150), (740, 236), (w + 20, 214)]; dn = [(-20, 250), (120, 276), (270, 366), (460, 392), (640, 334), (740, 252), (w + 20, 230)]
    for l, a in ((INK, 60), (W, 46)): d.line(up, fill=l, width=a, joint="curve"); d.line(dn, fill=l, width=a, joint="curve")
    I = [(156, 244), (290, 164), (450, 126), (610, 180), (690, 240), (610, 296), (456, 344), (290, 312)]; p = it.get("parte"); k = ease((t - p) / .7) if p is not None else 0
    d.polygon(I, fill=(222, 116, 104) if k <= 0 else (112, 150, 206), outline=INK); X = 452
    if p is None or k <= 0: d.polygon(I, fill=(112, 150, 206))
    else: q = Image.new("L", (w, h), 0); o = ImageDraw.Draw(q); o.polygon(I, fill=255); o.rectangle((156 + (X - 156) * k, 0, w, h), fill=0); im.paste((222, 104, 92), (0, 0), q); d = ImageDraw.Draw(im); [d.line((X, y, X, min(y + 18, 344)), fill=(252, 248, 236), width=9) for y in range(128, int(128 + 216 * k), 30)]
    d.line(I + I[:2], fill=INK, width=8, joint="curve")
    for x, y, cc, n in ((92, 52, "ru", "RUSIA"), (92, 410, "cn", "CHINA")): f = _flag(cc, 96, 64); im.paste(f, (x - 48, y - 32), f if f.mode == "RGBA" else None); d.rectangle((x - 48, y - 32, x + 48, y + 32), outline=INK, width=5); tag(im, x + 128, y, n, 1); d = ImageDraw.Draw(im)
    if k > .9:
        for x, cc in ((310, "cn"), (560, "ru")): f = _flag(cc, 78, 52); im.paste(f, (x - 39, 212), f if f.mode == "RGBA" else None); d.rectangle((x - 39, 212, x + 39, 264), outline=INK, width=4)
    elif k <= 0: f = _flag("ru", 96, 64); im.paste(f, (402, 206), f if f.mode == "RGBA" else None); d.rectangle((402, 206, 498, 270), outline=INK, width=5)
    if it.get("text"): tag(im, w // 2 + 90, 462, it["text"], ease((t - .5) / .3))
    return im


es.SC.update(anillos81=anillos81, cerro81=cerro81, isla81=isla81)
