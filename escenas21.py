"""Vigesimoprimera tanda de escenas dibujadas para el motor v7; se registran solas en escenas.SC.

tele       salón de 1956 con un televisor que muestra «peli» (otra escena) o la carta de ajuste  {"peli", "who", "text"}
enclaves   un terreno dentro de otro, como muñecas rusas                                        {"paises": [códigos], "paso", "text"}
"""
import functools, math
from PIL import Image, ImageDraw

import escenas as es
import munecos as mu
from engine3 import F, ease, RED
from escenas import INK, S, grad, tag
from escenas2 import bandera
from escenas6 import _tr


@functools.lru_cache(None)
def _salon(w, h):
    im = grad(w, h, (206, 176, 132), (184, 148, 108)).copy()

    def f(d, s):
        p, R, E = _tr(s, d)
        for x in range(0, w, 56):
            for y in range(20, 380, 62): E(x + (y // 62 % 2) * 28, y, 5, 9, (190, 152, 104), 0)
        R(-10, 392, w + 10, h + 10, (128, 84, 58), 6); R(64, 96, 184, 210, (120, 78, 50), 6); R(78, 110, 170, 196, (146, 190, 206), 4); p([(78, 196), (112, 150), (138, 176), (152, 162), (170, 196)], (104, 140, 98), 3)
        R(382, 402, 760, 426, (104, 66, 44), 6)
        for x in (404, 726): R(x, 426, x + 18, h - 8, (104, 66, 44), 5)
        R(396, 116, 746, 402, (150, 98, 60), 9); R(418, 138, 664, 380, (58, 48, 46), 8)
        for y in (170, 224): E(704, y, 20, 20, (230, 214, 178), 5); d.line((704 * s, y * s, 714 * s, (y - 13) * s), fill=INK, width=4 * s)
        for y in range(268, 372, 16): d.line((684 * s, y * s, 728 * s, y * s), fill=INK, width=5 * s)
        d.line((570 * s, 116 * s, 500 * s, 28 * s), fill=INK, width=6 * s); d.line((572 * s, 116 * s, 654 * s, 34 * s), fill=INK, width=6 * s); E(500, 28, 7, 7, (220, 220, 226), 3); E(654, 34, 7, 7, (220, 220, 226), 3)
    l = S(w, h, f); im.paste(l, (0, 0), l); return im


def _carta(t, W, H):
    im = Image.new("L", (W, H), 150); d = ImageDraw.Draw(im)
    for i in range(8): d.rectangle((i * W / 8, H * .78, (i + 1) * W / 8, H), fill=30 + i * 30)
    d.line((0, H / 2, W, H / 2), fill=60, width=2); d.line((W / 2, 0, W / 2, H), fill=60, width=2); r = H * .36; d.ellipse((W / 2 - r, H * .44 - r, W / 2 + r, H * .44 + r), fill=214, outline=30, width=5); d.text((W / 2, H * .44), "TVE", font=F(44, "Black"), fill=30, anchor="mm"); return im


def tele(it, t, w, h):
    im = _salon(w, h).copy(); W, H = 218, 214
    if it.get("peli"):
        p = es.scene(it["peli"], t, 840, 506).convert("L"); c = int(506 * W / H); x = (840 - c) // 2 + it.get("dx", 0); p = p.crop((x, 0, x + c, 506)).resize((W, H), Image.BILINEAR)
    else: p = _carta(t, W, H)
    d = ImageDraw.Draw(p); k = ease(t / .5)
    for y in range(0, H, 4): d.line((0, y, W, y), fill=0 if (y // 4) % 6 == 0 else 26, width=1)
    y = int(t * 90) % (H + 40) - 20; d.line((0, y, W, y), fill=236, width=2)
    if k < 1: q = max(1, int(H * k)); n = Image.new("L", (W, H), 12); n.paste(p.resize((W, q)), (0, (H - q) // 2)); p = n
    m = Image.new("L", (W, H)); ImageDraw.Draw(m).rounded_rectangle((0, 0, W - 1, H - 1), 34, fill=255); im.paste(Image.merge("RGB", (p.point(lambda v: v * .92), p, p.point(lambda v: min(255, v * 1.04)))), (432, 152), m)
    if it.get("who"): mu.draw(im, it["who"], 200, h, h * .84, t + .3, gest=it.get("gest", "brazos"), talk=True, seed=1)
    if it.get("text"): tag(im, 230 if not it.get("who") else 560, 60 if not it.get("who") else 430, it["text"], ease((t - .6) / .3))
    return im


def enclaves(it, t, w, h):
    P = it.get("paises", ["bd", "in", "bd", "in"]); C = {"in": (250, 176, 92), "bd": (70, 150, 110)}; im = Image.new("RGB", (w, h), C.get(P[0], (200, 200, 200))); d = ImageDraw.Draw(im); T = it.get("paso", [0, .8, 1.9, 3.0])
    B = [None, [(130, 90), (330, 50), (560, 80), (710, 150), (730, 320), (600, 440), (370, 462), (170, 410), (90, 260)], [(260, 150), (430, 130), (590, 180), (620, 290), (520, 380), (340, 390), (230, 300)], [(360, 224), (500, 216), (556, 270), (490, 338), (350, 322)]]
    cx, cy = 432, 266
    for i in range(1, len(P)):
        k = ease((t - T[i]) / .45)
        if k <= 0: continue
        q = [(cx + (x - cx) * k, cy + (y - cy) * k) for x, y in B[i]]; d.polygon(q, fill=C.get(P[i], (200, 200, 200))); d.line(q + q[:2], fill=INK, width=9, joint="curve")
        for a, b in zip(q, q[1:] + q[:1]):
            n = max(2, int(math.hypot(b[0] - a[0], b[1] - a[1]) / 16))
            for j in range(0, n, 2): d.line((a[0] + (b[0] - a[0]) * j / n, a[1] + (b[1] - a[1]) * j / n, a[0] + (b[0] - a[0]) * (j + 1) / n, a[1] + (b[1] - a[1]) * (j + 1) / n), fill="white", width=4)
    N = {"in": "India", "bd": "Bangladés"}; L = [(100, 36), (190, 330), (410, 178), (440, 276)]
    for i, c in enumerate(P): tag(im, *((110, 440) if i == 0 else L[i] if i > 1 else (180, 250)), N.get(c, c), ease((t - T[i] - .3) / .3))
    if it.get("text"): tag(im, w // 2, 34, it["text"], ease((t - .6) / .3))
    return im


es.SC.update(tele=tele, enclaves=enclaves)
