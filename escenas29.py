"""Vigesimonovena tanda de escenas dibujadas para el motor v7; se registran solas en escenas.SC.

linea      islas del Pacífico y la línea que cambia el día            {"mueve": bool, "text"}
fiesta     Año Nuevo en la playa, con cuenta de reloj y cohetes       {"who", "text"}
puerta     puerta de la CEE con sus seis banderas                     {"who", "cartel", "text"}
dospaises  aldea partida por una raya, con un reloj a cada lado       {"relojes": bool, "who", "text"}
"""
import functools, math
from PIL import Image, ImageDraw

import escenas as es
import munecos as mu
from engine3 import F, ease, RED
from escenas import INK, S, grad, tag
from escenas2 import _flag, bandera
from escenas6 import _tr


def linea(it, t, w, h):
    im = grad(w, h, (52, 132, 178), (40, 104, 150)).copy(); d = ImageDraw.Draw(im); k = ease((t - 1.2) / 1.2) if it.get("mueve") else 0
    for i in range(20): x = (i * 131 + t * 14) % (w + 80) - 40; y = 20 + i * 67 % 470; d.arc((x, y, x + 48, y + 14), 200, 340, fill=(110, 178, 210), width=4)
    X = 330; B = X + 400 * k; P = [(X, -10), (X, 130), (B, 160), (B, 380), (X, 410), (X, h + 10)]
    l = Image.new("RGBA", (w, h)); e = ImageDraw.Draw(l); e.polygon([(-10, -10)] + P + [(-10, h + 10)], fill=(255, 214, 90, 86)); im.paste(l, (0, 0), l); d = ImageDraw.Draw(im)
    for (a, b), (c, f) in zip(P, P[1:]):
        n = max(1, int(math.hypot(c - a, f - b) / 22))
        for j in range(0, n, 2): d.line((a + (c - a) * j / n, b + (f - b) * j / n, a + (c - a) * (j + 1) / n, b + (f - b) * (j + 1) / n), fill=RED, width=11)
    for x, y, r in ((110, 236, 21), (150, 290, 15), (92, 316, 13), (404, 246, 14), (446, 300, 17), (612, 224, 26), (652, 304, 17), (580, 332, 13)):
        d.ellipse((x - r * 1.7, y - r * .85, x + r * 1.7, y + r * .85), fill=(244, 222, 160), outline=INK, width=5); d.ellipse((x - r, y - r * .5, x + r, y + r * .3), fill=(96, 164, 92))
    d.text((612, 268), "KIRITIMATI", font=F(26, "Black"), fill="white", stroke_width=4, stroke_fill=INK, anchor="mm")
    for x, a, b, on in ((150, "MAÑANA", "1 de enero", 1), (640, "MAÑANA" if k > .6 else "HOY", "1 de enero" if k > .6 else "31 de diciembre", k > .6)):
        d.rounded_rectangle((x - 122, 40, x + 122, 128), 12, fill=(250, 246, 232), outline=INK, width=6); d.text((x, 70), a, font=F(36, "Black"), fill=RED if on else (60, 96, 160), anchor="mm"); d.text((x, 106), b, font=F(23, "Bold"), fill=INK, anchor="mm")
    if it.get("text"): tag(im, w // 2, 444, it["text"], ease((t - .8) / .3))
    return im


@functools.lru_cache(None)
def _playa(w, h):
    im = grad(w, h, (22, 24, 62), (92, 70, 120)).copy()

    def f(d, s):
        p, R, E = _tr(s, d)
        for i in range(38): x, y = i * 173 % w, i * 71 % 250; E(x, y, 2, 2, (240, 236, 210), 0)
        R(-10, 316, w + 10, 390, (44, 76, 128), 5); p([(-10, 392), (260, 366), (560, 376), (w + 10, 358), (w + 10, h + 10), (-10, h + 10)], (214, 188, 134), 7)
        for x, a in ((700, -34), (770, 22)):
            d.line((x * s, 420 * s, (x + a) * s, 226 * s), fill=INK, width=20 * s); d.line((x * s, 420 * s, (x + a) * s, 226 * s), fill=(126, 90, 64), width=11 * s)
            for q in (-165, -130, -90, -50, -15): r = math.radians(q); p([(x + a, 226), (x + a + 48 * math.cos(r), 206 + 40 * math.sin(r)), (x + a + 82 * math.cos(r), 246 + 28 * math.sin(r))], (46, 106, 78), 4)
    l = S(w, h, f); im.paste(l, (0, 0), l); return im


def fiesta(it, t, w, h):
    im = _playa(w, h).copy(); d = ImageDraw.Draw(im); C = ((250, 208, 84), (236, 84, 92), (116, 208, 230), (170, 226, 130))
    for i in range(5):
        u = (t * .55 + i * .21) % 1; x, y = 330 + i * 137 % 430, 84 + i * 53 % 110
        if u < .3: d.line((x, 330 - (330 - y) * u / .3, x, 352 - (330 - y) * u / .3), fill=C[i % 4], width=6)
        else:
            q = (u - .3) / .7; r = 78 * ease(q * 1.6)
            for j in range(12): a = j * math.pi / 6; d.line((x + r * .55 * math.cos(a), y + r * .55 * math.sin(a) + 22 * q * q, x + r * math.cos(a), y + r * math.sin(a) + 34 * q * q), fill=C[(i + j % 2) % 4], width=max(1, int(7 * (1 - q))))
    d.rounded_rectangle((336, 250, 604, 338), 14, fill=(24, 26, 34), outline=INK, width=7); on = t > 1.2; d.text((470, 294), "00:00" if on else "23:59", font=F(62, "Black"), fill=(255, 92, 84), anchor="mm")
    mu.draw(im, it.get("who", "nauruano"), 180, h, h * .84, t + .3, gest="brazos", talk=t % 3 < 1.8, seed=3)
    if it.get("text"): tag(im, 500, 446, it["text"], ease((t - .6) / .3))
    return im


def puerta(it, t, w, h):
    im = grad(w, h, (188, 202, 220), (156, 172, 194)).copy(); d = ImageDraw.Draw(im); d.rectangle((0, 440, w, h), fill=(126, 122, 118), outline=INK, width=6); d.polygon([(330, 96), (575, 20), (820, 96)], fill=(236, 232, 222)); d.line([(330, 96), (575, 20), (820, 96), (330, 96)], fill=INK, width=8, joint="curve"); d.rectangle((344, 96, 806, 442), fill=(222, 216, 204), outline=INK, width=8)
    d.text((575, 72), "CEE", font=F(40, "Black"), fill=(40, 70, 140), anchor="mm"); d.rectangle((476, 176, 674, 442), fill=(40, 70, 140), outline=INK, width=8); d.line((575, 176, 575, 442), fill=INK, width=6)
    for x in (490, 588): d.rectangle((x, 196, x + 72, 296), outline=(90, 120, 190), width=6); d.rectangle((x, 316, x + 72, 420), outline=(90, 120, 190), width=6)
    for x in (558, 592): d.ellipse((x - 9, 300, x + 9, 318), fill=(240, 200, 90), outline=INK, width=4)
    for i, f in enumerate(("fr", "de", "it", "be", "nl", "lu")): x, y = (366, 700)[i % 2], 178 + i // 2 * 76; im.paste(_flag(f, 88, 50), (x, y)); d = ImageDraw.Draw(im); d.rectangle((x, y, x + 87, y + 57), outline=INK, width=4)
    k = ease((t - 1.4) / .35); c = it.get("cartel")
    if c and k > 0: y = 246 - 40 * (1 - k); d.rounded_rectangle((410, y - 36, 740, y + 36), 9, fill=(250, 246, 232), outline=INK, width=6); d.text((575, y), c, font=F(28 if len(c) > 12 else 36, "Black"), fill=RED, anchor="mm")
    mu.draw(im, it.get("who", "franco_mayor"), 178, h, h * .86, t + .3, gest=it.get("gest", "saluda"), talk=t % 3 < 1.6, seed=3); d = ImageDraw.Draw(im)
    if not c:
        q = 4 * math.sin(t * 9) if t % 2 < 1 else 0; x, y = 330 + q, 330; d.polygon([(x, y), (x + 92, y), (x + 92, y + 60), (x, y + 60)], fill=(252, 250, 240)); d.line([(x, y), (x + 92, y), (x + 92, y + 60), (x, y + 60), (x, y)], fill=INK, width=5); d.line([(x, y), (x + 46, y + 34), (x + 92, y)], fill=INK, width=5)
    if it.get("text"): tag(im, 575, 128, it["text"], ease((t - .5) / .3))
    return im


@functools.lru_cache(None)
def _aldea2(w, h):
    im = grad(w, h, (140, 198, 230), (238, 240, 222)).copy()

    def f(d, s):
        p, R, E = _tr(s, d); p([(-10, 260), (150, 160), (330, 230), (520, 140), (700, 216), (w + 10, 170), (w + 10, 340), (-10, 340)], (122, 156, 108), 7); R(-10, 330, w + 10, h + 10, (196, 182, 156), 6)
        for x, y, a, c in ((26, 226, 128, (206, 196, 180)), (196, 244, 130, (190, 180, 166)), (508, 240, 130, (240, 236, 226)), (682, 222, 128, (232, 226, 212))):
            R(x, y, x + a, 372, c, 7); p([(x - 13, y + 4), (x + a / 2, y - 50), (x + a + 13, y + 4)], (92, 88, 92) if x < 400 else (196, 92, 64), 7); R(x + 20, y + 74, x + 58, 372, (112, 76, 52), 5); R(x + 76, y + 34, x + 108, y + 72, (120, 170, 196), 5)
            for q in range(4): R(x + 14 + q * 27, y + 18 + q % 2 * 8, x + 26 + q * 27, y + 25 + q % 2 * 8, tuple(v - 22 for v in c), 0)
    l = S(w, h, f); im.paste(l, (0, 0), l); return im


def _reloj(d, x, y, r, hh, mm):
    d.ellipse((x - r, y - r, x + r, y + r), fill=(252, 250, 242), outline=INK, width=8)
    for i in range(12): a = i * math.pi / 6; d.line((x + r * .74 * math.cos(a), y + r * .74 * math.sin(a), x + r * .86 * math.cos(a), y + r * .86 * math.sin(a)), fill=INK, width=4)
    for a, q, g in (((hh + mm / 60) * math.pi / 6, .48, 9), (mm * math.pi / 30, .7, 6)): d.line((x, y, x + r * q * math.sin(a), y - r * q * math.cos(a)), fill=INK, width=g)
    d.ellipse((x - 6, y - 6, x + 6, y + 6), fill=RED)


def dospaises(it, t, w, h):
    im = _aldea2(w, h).copy(); d = ImageDraw.Draw(im); k = ease((t - .3) / .7)
    for i in range(12):
        if i / 12 < k: y = 340 + i * 15; d.line((420, y, 420, y + 8), fill=RED, width=13)
    bandera(im, "es", 366, 372, 74, t); bandera(im, "pt", 440, 372, 74, t + .4); d = ImageDraw.Draw(im)
    if it.get("relojes"):
        z = ease((t - .6) / .4)
        if z > 0:
            for x, hh in ((150, 1), (690, 12)): _reloj(d, x, 108, 78 * z, hh, (t * 5) % 60)
            tag(im, 150, 214, "LA UNA", z); tag(im, 690, 214, "LAS DOCE", z)
    if it.get("who"): mu.draw(im, it["who"], 200, h, h * .58, t + .3, gest=it.get("gest", "saluda"), talk=t % 3 < 1.6, seed=3); mu.draw(im, it.get("who2", "chulapo"), 650, h, h * .58, t + .8, gest="saluda", talk=t % 3 >= 1.6, seed=6)
    if it.get("text"): tag(im, w // 2, 40, it["text"], ease((t - .5) / .3))
    return im


es.SC.update(linea=linea, fiesta=fiesta, puerta=puerta, dospaises=dospaises)
