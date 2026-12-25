"""Trigésima cuarta tanda de escenas dibujadas para el motor v7; se registran solas en escenas.SC.

escondite  casa en corte con un hueco tras la pared; pasan los años     {"who", "sale": bool, "a", "b", "text"}
protegida  edificio de Budapest con carteles y bandera de España        {"who", "text"}
cartas     mesa con papeles sellados que se van apilando                {"who", "sello", "text"}
despacho   despacho de un gobierno sin país, con mapa y bandera         {"who", "cierra": bool, "flag", "text"}
"""
import functools, math
from PIL import Image, ImageDraw

import escenas as es
import munecos as mu
from engine3 import F, ease, RED
from escenas import INK, S, grad, tag
from escenas2 import _flag, bandera
from escenas6 import _tr


@functools.lru_cache(None)
def _casa(w, h):
    im = grad(w, h, (238, 226, 200), (222, 204, 172)).copy()

    def f(d, s):
        p, R, E = _tr(s, d); R(-10, 418, w + 10, h + 10, (176, 118, 82), 7)
        for x in range(0, w, 70): d.line((x * s, 418 * s, (x - 34) * s, (h + 10) * s), fill=(148, 96, 66), width=4 * s)
        R(36, 90, 156, 222, (150, 200, 226), 8); d.line((96 * s, 90 * s, 96 * s, 222 * s), fill=INK, width=6 * s); d.line((36 * s, 156 * s, 156 * s, 156 * s), fill=INK, width=6 * s)
        R(30, 300, 186, 326, (142, 96, 62), 6); R(44, 326, 58, 420, (120, 80, 52), 5); R(158, 326, 172, 420, (120, 80, 52), 5); E(108, 290, 26, 12, (190, 92, 62), 5)
        R(440, 40, 812, 418, (186, 160, 126), 9); R(470, 70, 782, 414, (84, 68, 62), 7)          # hueco tras la pared
        for y in range(56, 410, 34): d.line((442 * s, y * s, 468 * s, y * s), fill=(150, 124, 96), width=4 * s); d.line((784 * s, y * s, 810 * s, y * s), fill=(150, 124, 96), width=4 * s)
        R(664, 330, 770, 350, (126, 86, 58), 5); R(676, 284, 758, 330, (158, 96, 56), 5); E(700, 306, 14, 14, (240, 214, 150), 4); R(724, 294, 748, 318, (90, 58, 44), 3)
        d.line((626 * s, 70 * s, 626 * s, 104 * s), fill=INK, width=5 * s); E(626, 116, 13, 15, (255, 236, 150), 5)
    l = S(w, h, f); im.paste(l, (0, 0), l); return im


def escondite(it, t, w, h):
    im = _casa(w, h).copy(); d = ImageDraw.Draw(im); q = ease((t - 1.2) / 1) if it.get("sale") else 0; a, b = it.get("a", 1939), it.get("b", 1969)
    x = 566 - 270 * q; mu.draw(im, it.get("who", "manuel_cortes"), x, 424, 300 - 62 * q, t + .3, gest="brazos" if q > .9 else "saluda" if q else "explica", talk=bool(q > .9 and t % 2 < 1.2), seed=3); d = ImageDraw.Draw(im)
    if not q:                                                    # la radio suena y el armario tapa
        for i in range(2): u = (t * .7 + i / 2) % 1; r = 20 + 34 * u; d.arc((716 - r, 262 - r, 716 + r, 262 + r), 215, 325, fill=(250, 226, 150), width=5)
    k = ease((t - .4) / 2.8) if not it.get("sale") else 1; y = int(a + (b - a) * k)
    d.rounded_rectangle((226, 40, 408, 170), 8, fill=(252, 248, 236), outline=INK, width=7); d.rectangle((226, 40, 408, 76), fill=RED, outline=INK, width=6)
    for g in (262, 372): d.ellipse((g - 8, 30, g + 8, 52), fill=(90, 90, 98), outline=INK, width=4)
    d.text((317, 124), str(y), font=F(58, "Black"), fill=INK, anchor="mm")
    if it.get("text"): tag(im, w // 2, 460, it["text"], ease((t - .8) / .3))
    return im


@functools.lru_cache(None)
def _edificio(w, h):
    im = grad(w, h, (160, 176, 196), (212, 214, 212)).copy()

    def f(d, s):
        p, R, E = _tr(s, d); R(330, 30, 830, 440, (222, 200, 160), 8); R(318, 20, 842, 48, (170, 146, 116), 7)
        for r in range(2):
            for i in range(4):
                if (r, i) == (1, 1): continue
                x, y = 362 + i * 118, 78 + r * 170; R(x, y, x + 74, y + 104, (112, 140, 160), 6); d.line(((x + 37) * s, y * s, (x + 37) * s, (y + 104) * s), fill=INK, width=5 * s); R(x - 8, y + 104, x + 82, y + 118, (190, 164, 128), 5)
        R(476, 262, 568, 440, (112, 74, 54), 7); E(552, 360, 6, 6, (240, 200, 90), 4)
        R(-10, 436, w + 10, h + 10, (140, 138, 142), 7)
        for i in range(10): d.line((i * 96 * s, 436 * s, (i * 96 - 40) * s, (h + 10) * s), fill=(118, 116, 122), width=4 * s)
    l = S(w, h, f); im.paste(l, (0, 0), l); return im


def protegida(it, t, w, h):
    im = _edificio(w, h).copy(); k = ease((t - .5) / .4); bandera(im, "es", 330, 262, 116, t); d = ImageDraw.Draw(im)
    if k > 0:
        y = 216 - 40 * (1 - k); d.rounded_rectangle((398, y - 38, 806, y + 34), 6, fill=(252, 248, 236), outline=INK, width=7); d.text((602, y - 16), "LEGACIÓN DE ESPAÑA", font=F(29, "Black"), fill=RED, anchor="mm"); d.text((602, y + 15), "Edificio protegido", font=F(21, "Bold"), fill=INK, anchor="mm")
    if it.get("who"): mu.draw(im, it["who"], 160, h, h * .82, t + .3, gest=it.get("gest", "senala"), talk=t % 3 < 1.8, seed=3)
    if it.get("text"): tag(im, 560, 474 - 24, it["text"], ease((t - .8) / .3))
    return im


def cartas(it, t, w, h):
    im = grad(w, h, (96, 104, 112), (66, 72, 82)).copy(); d = ImageDraw.Draw(im)
    for x in range(20, w, 110): d.rectangle((x, 30, x + 80, 250), outline=(82, 90, 98), width=6)
    mu.draw(im, it.get("who", "sanz_briz"), 170, 420, 350, t + .3, gest="explica", talk=t % 3 < 1.5, seed=3); d = ImageDraw.Draw(im); d.rectangle((-5, 400, w + 5, h + 5), fill=(134, 90, 60), outline=INK, width=8)
    n = min(9, int(t * 2.4) + 1)
    for i in range(n):
        u = min(1, max(0, t * 2.4 - i)) if i == n - 1 and n < 9 else 1; x = 560 + 9 * math.sin(i * 2.1); y = 372 - i * 11 - 120 * (1 - u)
        P = [(x - 150, y - 62), (x + 142, y - 78), (x + 156, y + 24), (x - 136, y + 40)]; d.polygon(P, fill=(250, 244, 226)); d.line(P + P[:1], fill=INK, width=5, joint="curve")
    l = Image.new("RGBA", (330, 170)); e = ImageDraw.Draw(l); e.text((165, 34), "CARTA DE PROTECCIÓN", font=F(24, "Black"), fill=INK, anchor="mm"); f = _flag("es", 54, 34); l.paste(f, (24, 58)); e.rectangle((24, 58, 77, 91), outline=INK, width=4)
    for i in range(3): e.line((96, 64 + i * 15, 290 - i * 30, 64 + i * 15), fill=(130, 120, 110), width=5)
    im.paste(l.rotate(3.2, Image.BICUBIC), (int(x) - 162, int(y) - 80), l.rotate(3.2, Image.BICUBIC)); d = ImageDraw.Draw(im)
    if t % .85 < .22: d.rounded_rectangle((int(x) + 40, int(y) - 100, int(x) + 96, int(y) - 20), 8, fill=(70, 50, 44), outline=INK, width=6)
    if it.get("text"): tag(im, w // 2 + 90, 446, it["text"], ease((t - .8) / .3))
    return im


@functools.lru_cache(None)
def _desp(w, h):
    im = grad(w, h, (146, 122, 98), (112, 90, 74)).copy()

    def f(d, s):
        p, R, E = _tr(s, d); R(-10, 396, w + 10, h + 10, (96, 68, 52), 7); R(330, 36, 650, 250, (236, 222, 184), 9)
        p([(390, 92), (430, 78), (520, 84), (598, 100), (576, 140), (556, 176), (528, 206), (470, 214), (440, 206), (400, 200), (396, 150)], (200, 140, 96), 7)
        E(486, 140, 9, 9, RED, 5)
    l = S(w, h, f); im.paste(l, (0, 0), l); return im


def despacho(it, t, w, h):
    im = _desp(w, h).copy(); bandera(im, it.get("flag", "rep"), 706, 424, 110, t); mu.draw(im, it.get("who", "jose_maldonado"), 230, 424, 330, t + .3, gest=it.get("gest", "explica"), talk=t % 3 < 1.8, seed=3); d = ImageDraw.Draw(im)
    d.rectangle((60, 392, 660, h + 8), fill=(136, 90, 58), outline=INK, width=8); d.line((60, 418, 660, 418), fill=INK, width=4)
    d.polygon([(420, 376), (560, 368), (570, 390), (426, 392)], fill=(252, 246, 232), outline=INK, width=5); d.rounded_rectangle((330, 356, 396, 392), 8, fill=(40, 40, 48), outline=INK, width=5); d.arc((328, 336, 398, 372), 180, 360, fill=INK, width=10)
    k = ease((t - 1.8) / .25) if it.get("cierra") else 0
    if k > 0:
        l = Image.new("RGBA", (420, 130)); e = ImageDraw.Draw(l); e.rounded_rectangle((8, 8, 412, 122), 12, fill=(255, 250, 240), outline=RED, width=10); e.text((210, 66), it.get("sello", "SE ACABÓ"), font=F(46, "Black"), fill=RED, anchor="mm")
        z = 1.6 - .6 * k; l = l.resize((int(420 * z), int(130 * z))).rotate(8, Image.BICUBIC, expand=True); im.paste(l, (600 - l.width // 2, 150 - l.height // 2), l)
    if it.get("text"): tag(im, w // 2, 460, it["text"], ease((t - .6) / .3))
    return im


es.SC.update(escondite=escondite, protegida=protegida, cartas=cartas, despacho=despacho)
