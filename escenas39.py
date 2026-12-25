"""Trigésima novena tanda de escenas dibujadas para el motor v7; se registran solas en escenas.SC.

montserrat  montaña de agujas con el monasterio                       {"who", "copa": bool, "text"}
congo       dos ciudades frente a frente con el río en medio          {"puente": bool, "text"}
colacine    fachada de un cine francés con cola de gente              {"titulo", "sub", "text"}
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
def _montse(w, h):
    im = grad(w, h, (150, 190, 214), (240, 226, 200)).copy()

    def f(d, s):
        p, R, E = _tr(s, d); T = [(-10, 330)]
        for i, (x, y) in enumerate(((40, 210), (100, 130), (160, 150), (216, 70), (280, 110), (340, 44), (404, 92), (466, 30), (530, 84), (596, 56), (656, 130), (716, 104), (776, 190))): T += [(x - 26, y + 34), (x - 14, y + 4), (x, y - 8), (x + 16, y + 6), (x + 28, y + 40)]
        p(T + [(w + 10, 330), (w + 10, h), (-10, h)], (172, 156, 142), 8)
        for x, y in ((100, 180), (216, 130), (340, 110), (466, 96), (596, 120), (716, 170), (280, 180), (530, 160)): d.line((x * s, y * s, (x - 6) * s, (y + 90) * s), fill=(136, 120, 110), width=6 * s)
        p([(-10, 372), (180, 330), (420, 350), (640, 326), (w + 10, 366), (w + 10, h + 10), (-10, h + 10)], (104, 142, 92), 8)
        R(380, 232, 720, 372, (226, 204, 168), 8); R(380, 214, 720, 236, (164, 92, 66), 6)
        for r in range(3):
            for i in range(8): R(396 + i * 40, 248 + r * 40, 416 + i * 40, 272 + r * 40, (92, 104, 122), 4)
        R(560, 150, 616, 236, (232, 212, 178), 7); p([(552, 152), (588, 112), (624, 152)], (164, 92, 66), 7); R(576, 172, 600, 206, (92, 104, 122), 5)
        for x, y in ((60, 410), (150, 384), (300, 400), (760, 400), (340, 440)): E(x, y, 34, 24, (72, 112, 72), 6)
    l = S(w, h, f); im.paste(l, (0, 0), l); return im


def montserrat(it, t, w, h):
    im = _montse(w, h).copy(); d = ImageDraw.Draw(im)
    if it.get("copa"):
        k = ease((t - .6) / .4); X, Y = 296, 112 + 7 * math.sin(t * 2)
        if k > 0:
            r = 92 * k; d.ellipse((X - r, Y - r, X + r, Y + r), fill=(252, 250, 242), outline=INK, width=6); z = k
            for q, (dx, dy, rr) in enumerate(((54, 96, 14), (84, 128, 9))): d.ellipse((X - dx - rr, Y + dy - rr, X - dx + rr, Y + dy + rr), fill=(252, 250, 242), outline=INK, width=5)
            if k > .9:
                d.pieslice((X - 44, Y - 74, X + 44, Y + 24), 0, 180, fill=(240, 194, 68), outline=INK, width=6); d.rectangle((X - 44, Y - 34, X + 44, Y - 24), fill=(252, 220, 120), outline=INK, width=5); d.rectangle((X - 7, Y + 20, X + 7, Y + 48), fill=(240, 194, 68), outline=INK, width=5); d.rounded_rectangle((X - 32, Y + 44, X + 32, Y + 58), 6, fill=(240, 194, 68), outline=INK, width=5)
    if it.get("who"): mu.draw(im, it["who"], 150, h + 10, 380, t, gest="explica", talk=True, seed=4)
    if it.get("text"): tag(im, w // 2 + (110 if it.get("who") else 0), 437, it["text"], ease((t - .5) / .3))
    return im


@functools.lru_cache(None)
def _congo(w, h):
    im = grad(w, h, (246, 190, 120), (252, 228, 180)).copy()

    def f(d, s):
        p, R, E = _tr(s, d); R(-10, 250, w + 10, h + 10, (112, 134, 128), 0)
        p([(-10, 210), (250, 226), (286, 290), (240, h + 10), (-10, h + 10)], (110, 152, 92), 8); p([(w + 10, 210), (550, 226), (514, 290), (560, h + 10), (w + 10, h + 10)], (110, 152, 92), 8)
        C = ((214, 196, 170), (180, 190, 204), (226, 160, 112), (196, 176, 206), (238, 220, 176))
        for g, X in ((0, 6), (1, 556)):
            for i in range(6):
                W = 38; x = X + i * 40; H = (70, 120, 90, 164, 104, 60)[i if g else 5 - i]; R(x, 236 - H, x + W, 262, C[(i * 2 + g) % 5], 6)
                for r in range(int(H / 26)): R(x + 7, 246 - H + r * 26, x + 15, 258 - H + r * 26, (92, 112, 134), 2); R(x + 22, 246 - H + r * 26, x + 30, 258 - H + r * 26, (92, 112, 134), 2)
        for x, y in ((40, 330), (150, 300), (90, 420), (700, 300), (630, 340), (740, 420)): E(x, y, 34, 26, (72, 118, 76), 6)
    l = S(w, h, f); im.paste(l, (0, 0), l); return im


def congo(it, t, w, h):
    im = _congo(w, h).copy(); d = ImageDraw.Draw(im)
    for r in range(4):
        for i in range(3): x = 290 + (i * 90 + r * 40 + t * 18) % 210; y = 268 + r * 50; d.arc((x - 18, y, x + 18, y + 14), 190, 350, fill=(168, 186, 176), width=5)
    if it.get("puente"):
        k = ease((t - .6) / 1.2); a, b = 240, 560
        for x in range(a, int(a + (b - a) * k), 26): d.rectangle((x, 236, x + 16, 250), fill=(250, 246, 232), outline=INK, width=4)
        if k > .95: d.text((400, 176), "¿?", font=F(74, "Black"), fill=RED, stroke_width=7, stroke_fill="white", anchor="mm")
    q = (math.sin(t * .7 - 1.2) + 1) / 2; x = 340 + 120 * q; y = 350 + 4 * math.sin(t * 2.3)
    d.polygon([(x - 78, y - 12), (x + 78, y - 12), (x + 60, y + 22), (x - 60, y + 22)], fill=(206, 70, 56)); d.line([(x - 78, y - 12), (x + 78, y - 12), (x + 60, y + 22), (x - 60, y + 22), (x - 78, y - 12)], fill=INK, width=6, joint="curve"); d.rounded_rectangle((x - 48, y - 46, x + 30, y - 12), 6, fill=(246, 240, 226), outline=INK, width=5)
    for g in (-32, -8, 16): d.rectangle((x + g - 7, y - 38, x + g + 7, y - 24), fill=(120, 168, 190), outline=INK, width=3)
    for f, X, n in (("cg", 62, "BRAZZAVILLE"), ("cd", 644, "KINSASA")):
        d.rectangle((X - 5, 325, X + 99, 389), fill=INK); im.paste(_flag(f, 94, 50), (X, 328)); d = ImageDraw.Draw(im); d.text((X + 47, 414), n, font=F(27, "Black"), fill="white", stroke_width=5, stroke_fill=INK, anchor="mm")
    if it.get("text"): tag(im, w // 2, 36, it["text"], ease((t - .5) / .3))
    return im


@functools.lru_cache(None)
def _cinef(w, h):
    im = grad(w, h, (38, 44, 86), (96, 84, 120)).copy()

    def f(d, s):
        p, R, E = _tr(s, d); R(150, 20, 650, 400, (198, 160, 128), 8); R(-10, 90, 150, 400, (150, 122, 116), 7); R(650, 70, w + 10, 400, (164, 134, 120), 7)
        for x in (20, 84): R(x, 130, x + 42, 190, (250, 224, 140), 5); R(x, 230, x + 42, 290, (90, 96, 120), 5)
        for x in (676, 744): R(x, 120, x + 42, 180, (90, 96, 120), 5); R(x, 220, x + 42, 280, (250, 224, 140), 5)
        R(300, 262, 500, 400, (84, 44, 48), 7); R(318, 280, 392, 398, (250, 232, 170), 5); R(408, 280, 482, 398, (250, 232, 170), 5)
        R(130, 104, 670, 246, (250, 246, 236), 9); R(-10, 398, w + 10, h + 10, (110, 108, 118), 7)
    l = S(w, h, f); im.paste(l, (0, 0), l); return im


def colacine(it, t, w, h):
    im = _cinef(w, h).copy(); d = ImageDraw.Draw(im); d.rounded_rectangle((290, 34, 510, 94), 10, fill=RED, outline=INK, width=7); d.text((400, 64), "CINEMA", font=F(40, "Black"), fill="white", anchor="mm")
    for i in range(27):
        x = 142 + i * 19.8
        for y in (108, 242): on = (i + int(t * 5)) % 3; d.ellipse((x - 6, y - 6, x + 6, y + 6), fill=(255, 224, 110) if on else (196, 120, 60), outline=INK, width=2)
    d.text((400, 160), it.get("titulo", "PROHIBIDA EN ESPAÑA"), font=F(38, "Black"), fill=INK, anchor="mm"); d.text((400, 206), it.get("sub", "En versión original"), font=F(27, "Bold"), fill=(120, 60, 58), anchor="mm")
    P = ((238, 196, 166), (226, 180, 146), (244, 206, 178)); H = ((60, 44, 38), (120, 74, 46), (40, 32, 34), (190, 150, 90)); C = ((70, 104, 150), (178, 72, 62), (222, 172, 78), (92, 132, 92), (126, 92, 134))
    for i in range(9):
        x = -40 + i * 104 + (t * 14) % 104; y = 470 + i % 2 * 8; m = 5 * math.sin(t * 5 + i * 1.3)
        for g in (-11, 11): d.rounded_rectangle((x + g - 9, y - 46, x + g + 9, y + 4 + (m if g > 0 else -m)), 6, fill=(56, 58, 76), outline=INK, width=5)
        d.rounded_rectangle((x - 29, y - 122, x + 29, y - 38), 15, fill=C[i % 5], outline=INK, width=6); d.ellipse((x - 26, y - 178, x + 26, y - 122), fill=P[i % 3], outline=INK, width=6)
        if i % 2: d.pieslice((x - 32, y - 186, x + 32, y - 112), 160, 380, fill=H[i % 4], outline=INK, width=5); d.ellipse((x - 19, y - 164, x + 21, y - 126), fill=P[i % 3])
        else: d.pieslice((x - 29, y - 184, x + 29, y - 126), 180, 360, fill=H[i % 4], outline=INK, width=5)
        for g in (-7, 10): d.ellipse((x + g - 3, y - 153, x + g + 3, y - 146), fill=INK)
    if it.get("text"): tag(im, w // 2, 30, it["text"], ease((t - .5) / .3))
    return im


es.SC.update(montserrat=montserrat, congo=congo, colacine=colacine)
