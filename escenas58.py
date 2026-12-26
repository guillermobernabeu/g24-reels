"""Quincuagésima octava tanda de escenas dibujadas para el motor v7; se registran solas en escenas.SC.

pista58    avión parado de noche con la escalerilla puesta, esperando a alguien          {"espera": bool, "text"}
sobre58    sobre lacrado con una cruz que se queda sin entregar                           {"no": bool, "titulo", "text"}
isla58     isla verde con acantilados, cartel clavado y banco; el invasor opcional        {"who", "cartel": [líneas], "banco": bool, "text"}
cabinda    croquis de costa: trozo suelto, franja del Congo y Angola; plataformas         {"franja": segundo, "petroleo": bool, "text"}
"""
import functools, math
from PIL import Image, ImageDraw

import escenas as es
import munecos as mu
from engine3 import F, ease, RED
from escenas import INK, S, grad, tag
from escenas6 import _tr


@functools.lru_cache(None)
def _noche(w, h):
    im = grad(w, h, (20, 26, 52), (58, 66, 104)).copy()

    def f(d, s):
        p, R, E = _tr(s, d); R(-10, 402, w + 10, h + 10, (62, 64, 74), 8)
        for x in range(20, w, 120): R(x, 450, x + 60, 460, (232, 226, 190), 0)
        for x, y in ((80, 50), (190, 100), (330, 40), (460, 86), (620, 44), (740, 110)): E(x, y, 3, 3, (240, 238, 214), 0)
        p([(720, 196), (764, 90), (796, 90), (786, 230)], (176, 48, 48), 8); d.rounded_rectangle([v * s for v in (150, 190, 800, 320)], int(64 * s), fill=(236, 238, 240), outline=INK, width=int(10 * s)); R(170, 262, 790, 274, (176, 48, 48), 0); p([(170, 226), (212, 204), (236, 204), (236, 232), (166, 240)], (120, 176, 206), 6)
        for x in range(376, 730, 52): d.rounded_rectangle([v * s for v in (x, 214, x + 26, 248)], int(9 * s), fill=(250, 226, 140), outline=INK, width=int(5 * s))
        R(276, 206, 332, 312, (58, 54, 66), 7); p([(420, 300), (640, 300), (560, 372), (380, 372)], (196, 200, 206), 8)
        for x in (300, 600): R(x + 60, 316, x + 70, 396, (90, 92, 100), 4); E(x + 65, 398, 17, 17, (40, 40, 46), 5)
        for i in range(5): R(262 - i * 34, 312 + i * 20, 332 - i * 30, 330 + i * 20, (172, 176, 184), 5)
    l = S(w, h, f); im.paste(l, (0, 0), l); return im


def pista58(it, t, w, h):
    im = _noche(w, h).copy(); d = ImageDraw.Draw(im); q = int(t * 2.5) % 2; d.ellipse((742, 78, 766, 102), fill=(255, 90, 80) if q else (120, 40, 40), outline=INK, width=4)
    if it.get("espera"):
        k = ease((t - .6) / .3)
        if k > .05: d.ellipse((110 - 58 * k, 170 - 58 * k, 110 + 58 * k, 170 + 58 * k), fill=(255, 255, 255), outline=INK, width=7); a = t * 2.2; d.line((110, 170, 110 + 40 * k * math.sin(a), 170 - 40 * k * math.cos(a)), fill=RED, width=7); d.line((110, 170, 110 + 26 * k, 170), fill=INK, width=8)
    if it.get("text"): tag(im, w // 2, 40, it["text"], ease((t - .5) / .3))
    return im


@functools.lru_cache(None)
def _mesa58(w, h):
    im = grad(w, h, (118, 44, 48), (84, 30, 36)).copy()

    def f(d, s):
        p, R, E = _tr(s, d); [R(x, -10, x + 34, 330, (104, 36, 42), 0) for x in range(10, w, 90)]; R(-10, 330, w + 10, h + 10, (112, 72, 48), 9)
        p([(196, 414), (244, 118), (604, 118), (560, 414)], (250, 244, 226), 10); p([(244, 118), (412, 274), (604, 118)], (238, 228, 202), 8)
        E(410, 268, 46, 46, (178, 36, 40), 9); R(403, 240, 417, 296, (250, 226, 180), 0); R(390, 254, 430, 266, (250, 226, 180), 0)
    l = S(w, h, f); im.paste(l, (0, 0), l); return im


def sobre58(it, t, w, h):
    im = _mesa58(w, h).copy(); d = ImageDraw.Draw(im); k = ease((t - .3) / .3)
    if it.get("titulo") and k > .05: d.text((380, 364), it["titulo"], font=F(int(38 * k), "Black"), fill=INK, anchor="mm")
    if it.get("no"):
        z = ease((t - 1.0) / .25)
        if z > .05: g = Image.new("RGBA", (460, 116), (0, 0, 0, 0)); D = ImageDraw.Draw(g); D.rounded_rectangle((6, 6, 452, 108), 14, fill=(255, 255, 255, 240), outline=RED, width=10); D.text((229, 57), "NO SE ENTREGÓ", font=F(50, "Black"), fill=RED, anchor="mm"); g = g.rotate(9, expand=True); r = 1 + .6 * (1 - z); g = g.resize((int(g.width * r), int(g.height * r))); im.paste(g, (400 - g.width // 2, 200 - g.height // 2), g)
    if it.get("text"): tag(im, w // 2, 40, it["text"], ease((t - .5) / .3))
    return im


@functools.lru_cache(None)
def _sark(w, h):
    im = grad(w, h, (140, 198, 230), (222, 238, 240)).copy()

    def f(d, s):
        p, R, E = _tr(s, d); R(-10, 330, w + 10, h + 10, (56, 122, 158), 0); p([(-10, 400), (-10, 232), (90, 216), (260, 230), (420, 206), (620, 224), (700, 250), (730, 330), (780, 420)], (150, 128, 108), 9); p([(-10, 246), (90, 214), (260, 228), (420, 204), (620, 222), (706, 252), (690, 300), (520, 280), (300, 300), (-10, 286)], (112, 170, 90), 8)
        p([(-10, 300), (300, 288), (540, 280), (690, 330), (760, 500), (-10, 500)], (134, 190, 100), 8)
        for x, y in ((40, 200), (560, 200)): R(x + 26, y, x + 36, y + 34, (112, 78, 54), 4); E(x + 31, y - 14, 34, 30, (72, 134, 74), 6)
    l = S(w, h, f); im.paste(l, (0, 0), l); return im


def isla58(it, t, w, h):
    im = _sark(w, h).copy(); d = ImageDraw.Draw(im)
    for r in range(2): d.line([(x, 352 + r * 30 + 4 * math.sin(x / 26 + t * 2.5 + r)) for x in range(748 + r * 16, w + 8, 8)], fill=(170, 212, 226), width=4)
    c = it.get("cartel")
    if c:
        k = ease((t - .3) / .4); H = 60 + 44 * len(c); X = 560 if it.get("who") else 400; d.rectangle((X - 9, 130, X + 9, 440), fill=(128, 88, 58), outline=INK, width=6)
        if k > .05:
            d.rounded_rectangle((X - 200 * k, 90, X + 200 * k, 90 + H * k), 10, fill=(252, 248, 234), outline=INK, width=8)
            if k > .9: [d.text((X, 142 + i * 46), l, font=F(36 if len(l) < 15 else 29, "Black"), fill=RED if i == 0 else INK, anchor="mm") for i, l in enumerate(c)]
    if it.get("banco"): d.rectangle((90, 330, 420, 350), fill=(150, 98, 60), outline=INK, width=6); [d.rectangle((x, 350, x + 16, 470), fill=(110, 70, 46), outline=INK, width=5) for x in (112, 382)]
    if it.get("who"): m = Image.new("RGBA", (w, h), (0, 0, 0, 0)); mu.draw(m, it["who"], 240, h + 50, 420, t, gest=it.get("gest", "quieto"), talk=not it.get("banco"), seed=7); im.paste(m, (0, 0), m); d = ImageDraw.Draw(im)
    if it.get("banco"):
        d.rectangle((84, 400, 428, 426), fill=(164, 108, 66), outline=INK, width=7); k = ease((t - .5) / .3)
        if k > .05: x, y, r = 600, 180, 92 * k; d.ellipse((x - r, y - r, x + r, y + r), fill=(255, 255, 255), outline=INK, width=9); a = -.9 + .9 * min(1, t / 3.2); d.line((x, y, x + r * .8 * math.sin(a), y - r * .8 * math.cos(a)), fill=RED, width=8); d.line((x, y, x + r * .5 * math.sin(a / 12), y - r * .5 * math.cos(a / 12)), fill=INK, width=10); d.text((x, y - r - 26), "12:00", font=F(int(38 * k), "Black"), fill=INK, anchor="mm")
    if it.get("text"): tag(im, w // 2, 40, it["text"], ease((t - .5) / .3))
    return im


@functools.lru_cache(None)
def _costa(w, h, franja):
    im = Image.new("RGB", (w, h), (64, 134, 172))

    def f(d, s):
        p, R, E = _tr(s, d); V, A = (150, 176, 120), (206, 62, 56)
        p([(300, -10), (330, 60), (356, 120), (380, 190), (392, 250), (420, 330), (390, 400), (376, h + 10), (w + 10, h + 10), (w + 10, -10)], V, 9)
        p([(334, 66), (356, 120), (380, 188), (452, 196), (520, 170), (560, 110), (520, 60), (430, 50)], A, 8)
        p([(420, 330), (390, 400), (376, h + 10), (w + 10, h + 10), (w + 10, 330), (690, 318), (560, 346)], A, 8)
        if franja: p([(380, 188), (392, 250), (420, 330), (560, 346), (690, 318), (w + 10, 330), (w + 10, 120), (640, 130), (560, 110), (520, 170), (452, 196)], (240, 200, 88), 8)
        d.line([v * s for v in (410, 292, 500, 280, 580, 262, 680, 276, w + 10, 240)], fill=(64, 134, 172), width=int(13 * s), joint="curve")
    l = S(w, h, f); im.paste(l, (0, 0), l); return im


@functools.lru_cache(None)
def _plata():
    def f(d, s):
        p, R, E = _tr(s, d)
        for x in (20, 88): R(x, 74, x + 10, 128, (70, 72, 80), 4)
        R(8, 58, 112, 78, (240, 190, 70), 6); p([(44, 58), (58, 8), (72, 58)], (90, 92, 102), 5); d.line([v * s for v in (48, 42, 68, 42)], fill=INK, width=int(4 * s)); R(82, 36, 104, 58, (220, 226, 230), 5)
    return S(120, 134, f)


def cabinda(it, t, w, h):
    T = it.get("franja"); im = _costa(w, h, False)
    if T is not None: k = ease((t - T) / .5); im = Image.blend(im, _costa(w, h, True), k)
    else: im = _costa(w, h, True).copy() if not it.get("sola") else im.copy()
    if it.get("petroleo"):
        for i, (x, y) in enumerate(((80, 40), (190, 130), (60, 220))): k = ease((t - .3 - i * .35) / .3); g = _plata(); k > .05 and im.paste(g, (x, int(y + 6 * math.sin(t * 2 + i) + 40 * (1 - k))), g)
        d = ImageDraw.Draw(im)
        for i, (x, y) in enumerate(((138, 46), (248, 136), (118, 226))): r = 9 + 3 * math.sin(t * 9 + i); t > .6 + i * .35 and d.ellipse((x - r, y - r * 1.5 - 8, x + r, y + r * .6 - 8), fill=(250, 150, 50), outline=INK, width=3)
    d = ImageDraw.Draw(im)
    for x, y, s, z in ((448, 122, "CABINDA", 32), (600, 420, "ANGOLA", 46)) + (((610, 216, "CONGO", 32),) if T is None or t > T + .4 else ()): d.text((x, y), s, font=F(z, "Black"), fill=(255, 255, 255), anchor="mm", stroke_width=5, stroke_fill=INK)
    if it.get("text"): tag(im, 190, 456, it["text"], ease((t - .5) / .3))
    return im


es.SC.update(pista58=pista58, sobre58=sobre58, isla58=isla58, cabinda=cabinda)
