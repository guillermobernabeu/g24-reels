"""Decimoséptima tanda de escenas dibujadas para el motor v7; se registran solas en escenas.SC.

yate       el yate Azor: en el mar, varado en un campo o hecho cubos       {"modo": "mar"|"campo"|"cubos", "who", "text"}
pasteleria escaparate de pastelería; con «rompe» lo destrozan              {"rompe": segundo, "who", "precio", "text"}
busingen   croquis de un pueblo alemán rodeado por Suiza                   {"text", "nombre"}
"""
import functools, math
from PIL import Image, ImageDraw

import escenas as es
import munecos as mu
from engine3 import F, ease, RED
from escenas import INK, S, grad, tag, waves
from escenas2 import bandera
from escenas6 import _tr


@functools.lru_cache(None)
def _yate():
    l = Image.new("RGBA", (1240, 560)); d = ImageDraw.Draw(l); W = (250, 250, 246)
    d.polygon([(20, 330), (1220, 280), (1130, 480), (110, 480)], fill=(30, 52, 86), outline=INK); d.line([(20, 330), (1220, 280), (1130, 480), (110, 480), (20, 330)], fill=INK, width=14, joint="curve"); d.line((60, 372, 1190, 326), fill=(230, 196, 96), width=9)
    d.polygon([(200, 324), (200, 236), (930, 218), (980, 294)], fill=W, outline=INK); d.line([(200, 324), (200, 236), (930, 218), (980, 294)], fill=INK, width=12)
    d.polygon([(420, 232), (420, 154), (760, 146), (800, 222)], fill=W, outline=INK); d.line([(420, 232), (420, 154), (760, 146), (800, 222)], fill=INK, width=12)
    for i in range(9): d.ellipse((240 + i * 74, 256, 274 + i * 74, 290), fill=(110, 170, 200), outline=INK, width=7)
    for i in range(4): d.rounded_rectangle((452 + i * 76, 172, 508 + i * 76, 208), 6, fill=(110, 170, 200), outline=INK, width=7)
    d.polygon([(540, 152), (552, 60), (640, 56), (650, 148)], fill=(224, 190, 92), outline=INK); d.line([(540, 152), (552, 60), (640, 56), (650, 148)], fill=INK, width=11)
    for x, y in ((330, 30), (860, 40)): d.line((x, 236, x, y), fill=INK, width=11)
    d.line((330, 34, 596, 60, 860, 44, 1200, 280), fill=INK, width=4); d.line((330, 34, 40, 322), fill=INK, width=4)
    return l.resize((620, 280), Image.LANCZOS)


def yate(it, t, w, h):
    m = it.get("modo", "mar"); who = it.get("who")
    if m == "mar":
        im = grad(w, h, (120, 190, 232), (222, 238, 240)).copy(); d = ImageDraw.Draw(im); d.ellipse((60, 40, 130, 110), fill=(255, 224, 120), outline=INK, width=5)
        waves(im, 330, t, (62, 142, 190), amp=9); b = 6 * math.sin(t * 1.6); l = _yate().rotate(1.4 * math.sin(t * 1.3), Image.BICUBIC, expand=True); im.paste(l, (int(110 + 12 * math.sin(t * .6)), int(140 + b)), l); bandera(im, "es", 150, int(318 + b), 64, t)
        waves(im, 398, t + 1, (40, 112, 166), amp=11); waves(im, 456, t + 2, (28, 90, 146), amp=9)
    elif m == "campo":                                         # varado en medio de Castilla
        im = grad(w, h, (156, 204, 230), (244, 234, 204)).copy(); d = ImageDraw.Draw(im); d.polygon([(-5, 290), (260, 262), (560, 296), (w + 5, 256), (w + 5, h), (-5, h)], fill=(222, 192, 116), outline=INK); d.rectangle((-5, 404, w + 5, h + 5), fill=(198, 164, 94), outline=INK, width=5)
        l = _yate().rotate(-4, Image.BICUBIC, expand=True); im.paste(l, (104, 118), l); d = ImageDraw.Draw(im)
        for x in (230, 380, 520, 650): d.line((x, 390, x - 18, 452), fill=INK, width=18); d.line((x, 390, x - 18, 452), fill=(140, 96, 60), width=10)
        for i in range(26): x = (i * 71) % w; y = 430 + (i * 37) % 70; b = 5 * math.sin(t * 2 + i); d.line((x, y, x + b, y - 26), fill=(150, 116, 58), width=4)
        for i in range(3): x = (i * 330 + t * 30) % (w + 160) - 80; d.arc((x, 60 + i * 34, x + 34, 82 + i * 34), 200, 340, fill=INK, width=4); d.arc((x + 30, 60 + i * 34, x + 64, 82 + i * 34), 200, 340, fill=INK, width=4)
    else:                                                      # cubos de chatarra en una sala
        im = grad(w, h, (206, 206, 212), (240, 238, 232)).copy(); d = ImageDraw.Draw(im); d.rectangle((-5, 380, w + 5, h + 5), fill=(160, 152, 148), outline=INK, width=6)
        C = ((30, 52, 86), (232, 232, 228), (224, 190, 92), (120, 130, 144), (170, 90, 62))
        for r in range(3):
            for i in range(7 - r):
                k = ease((t - .15 - (r * 7 + i) * .07) / .25)
                if k <= 0: continue
                x = 78 + i * 100 + r * 50; y = 420 - r * 88 - 240 * (1 - k); c = C[(i * 2 + r) % 5]; d.polygon([(x, y - 84), (x + 18, y - 102), (x + 108, y - 102), (x + 90, y - 84)], fill=tuple(min(255, v + 30) for v in c), outline=INK); d.polygon([(x + 90, y - 84), (x + 108, y - 102), (x + 108, y - 16), (x + 90, y)], fill=tuple(int(v * .7) for v in c), outline=INK)
                d.rectangle((x, y - 84, x + 90, y), fill=c, outline=INK, width=5)
                for q in range(5): a = (q * 31 + i * 17 + r * 11) % 70 + 8; d.line((x + a, y - 78, x + (a * 3) % 80 + 5, y - 6), fill=tuple(int(v * .76) for v in c) if q % 2 else tuple(min(255, v + 40) for v in c), width=4)
    if who: mu.draw(im, who, 690, h, h * .72, t + .3, gest=it.get("gest", "explica"), talk=True, seed=1)
    if it.get("text"): tag(im, w // 2 if not who else 300, 38, it["text"], ease((t - .5) / .3))
    return im


def pasteleria(it, t, w, h):
    im = grad(w, h, (236, 206, 160), (222, 178, 130)).copy(); d = ImageDraw.Draw(im); r = it.get("rompe"); u = ease((t - r) / .3) if r is not None else 0; who = it.get("who"); sx = 5 * math.sin(t * 60) * max(0, 1 - (t - r) * 2.4) if r is not None and t > r else 0
    d.rectangle((-5, h - 70, w + 5, h + 5), fill=(150, 130, 116), outline=INK, width=6); d.rectangle((40 + sx, 92, w - 40 + sx, h - 66), fill=(176, 84, 74), outline=INK, width=8)
    for i in range(10): x = 24 + i * 80 + sx; d.pieslice((x, 40, x + 78, 164), 0, 180, fill=((250, 246, 236), (206, 58, 62))[i % 2], outline=INK, width=5)
    d.rectangle((20 + sx, 48, w - 20 + sx, 106), fill=(94, 52, 48), outline=INK, width=7); d.text((w / 2 + sx, 77), it.get("rotulo", "PASTELERÍA"), font=F(38, "Black"), fill=(255, 232, 180), anchor="mm")
    d.rectangle((80 + sx, 176, w - 80 + sx, 390), fill=(214, 236, 240) if u < 1 else (92, 66, 66), outline=INK, width=8)
    for f, y in enumerate((276, 376)):
        d.rectangle((84, y, w - 84, y + 12), fill=(150, 98, 62), outline=INK, width=3)
        for i in range(6):
            x = 150 + i * 108; q = 0
            if u > 0: q = min(1, max(0, (t - r) / .6 - i * .06)); y2 = y + (h - 84 - y) * q * q; an = 1
            else: y2 = y
            c = ((246, 190, 200), (250, 232, 190), (132, 84, 58))[(i + f) % 3]
            if q > .9: d.ellipse((x - 44, y2 - 10, x + 44, y2 + 12), fill=c, outline=INK, width=4); continue
            d.rounded_rectangle((x - 34, y2 - 44, x + 34, y2 - 2), 8, fill=c, outline=INK, width=5); d.arc((x - 34, y2 - 58, x + 34, y2 - 28), 0, 180, fill=(255, 252, 246), width=9); d.ellipse((x - 9, y2 - 62, x + 9, y2 - 44), fill=(214, 42, 52), outline=INK, width=3)
    if 0 < u:
        for i in range(22):                                    # cristales
            a = i * 2.4; q = (t - r) * (130 + (i * 53) % 120); x, y = 420 + q * math.cos(a) * 1.6, 270 + q * math.sin(a) + 160 * (t - r) ** 2
            if y < h: d.polygon([(x, y - 14), (x + 12, y + 8), (x - 10, y + 10)], fill=(226, 244, 248), outline=INK)
        for i in range(9): a = i * .7; d.line((420, 270, 420 + 300 * math.cos(a), 270 + 100 * math.sin(a)), fill=(226, 244, 248), width=3)
    if who: mu.draw(im, who, 170, h, h * .8, t + .3, gest=it.get("gest", "brazos"), talk=True, seed=1)
    if it.get("text"): tag(im, w // 2, h - 34, it["text"], ease((t - (r or 0) - .5) / .3))
    return im


@functools.lru_cache(None)
def _croquis(w, h):
    im = grad(w, h, (228, 82, 78), (212, 62, 62)).copy()

    def f(d, s):
        p, R, E = _tr(s, d)
        p([(-10, -10), (w + 10, -10), (w + 10, 90), (700, 116), (590, 74), (470, 122), (330, 86), (190, 130), (80, 96), (-10, 120)], (240, 206, 92), 7)
        p([(300, 240), (390, 206), (500, 222), (566, 280), (536, 356), (430, 384), (330, 364), (276, 304)], (240, 206, 92), 7)
        p([(-10, 432), (180, 410), (340, 426), (520, 414), (690, 446), (w + 10, 420), (w + 10, 468), (690, 490), (520, 456), (340, 468), (180, 452), (-10, 476)], (86, 156, 206), 5)
    l = S(w, h, f); im.paste(l, (0, 0), l); return im


def busingen(it, t, w, h):
    im = _croquis(w, h).copy(); d = ImageDraw.Draw(im)
    for i, (x, y) in enumerate(((372, 330), (470, 340), (420, 300))): d.rectangle((x - 22, y - 26, x + 22, y), fill=(250, 246, 236), outline=INK, width=4); d.polygon([(x - 28, y - 26), (x, y - 50), (x + 28, y - 26)], fill=(176, 74, 58), outline=INK)
    bandera(im, "de", 498, 352, 74, t); bandera(im, "ch", 150, 300, 84, t); bandera(im, "ch", 700, 330, 84, t)
    u = ease((t - 1.0) / .6); a = 40 * u
    if u > 0 and it.get("flecha", True): d = ImageDraw.Draw(im); d.line((436, 200, 436, 200 - 78 * u), fill=INK, width=12); d.line((436, 200, 436, 200 - 78 * u), fill="white", width=6); tag(im, 580, 160, "700 metros", u)
    tag(im, 420, 404, it.get("nombre", "Büsingen"), ease((t - .3) / .3)); tag(im, 100, 44, "Alemania", ease((t - .5) / .3)); tag(im, 130, 220, "Suiza", ease((t - .7) / .3))
    if it.get("text"): tag(im, 520, 40, it["text"], ease((t - 1.2) / .3))
    return im


for _n in ("yate", "pasteleria", "busingen"):
    es.SC[_n] = globals()[_n]
