"""Decimocuarta tanda de escenas dibujadas para el motor v7; se registran solas en escenas.SC.

biscuter   el microcoche; con «empuja» topa con un muro y lo sacan a empujones   {"empuja": bool, "text"}
pueblo     pueblo blanco que se levanta casa a casa, con cartel                   {"n", "cartel", "who", "text"}
"""
import functools, math
from PIL import Image, ImageDraw

import escenas as es
import munecos as mu
from engine3 import F, ease, RED
from escenas import INK, grad, tag


@functools.lru_cache(None)
def _bis(col=(96, 156, 176)):
    """Microcoche abierto, sin puertas, morro redondo (420 x 250); mira a la derecha."""
    l = Image.new("RGBA", (840, 500)); d = ImageDraw.Draw(l); W = 14
    d.line([(420, 210), (470, 70), (478, 70)], fill=INK, width=16); d.polygon([(436, 206), (478, 84), (500, 84), (470, 206)], fill=(206, 232, 244, 190), outline=INK)
    d.polygon([(60, 250), (96, 190), (250, 184), (276, 300), (420, 300), (440, 204), (600, 210), (730, 252), (776, 320), (770, 392), (60, 392), (40, 330)], fill=col, outline=INK, width=W)
    d.polygon([(120, 206), (232, 200), (254, 300), (150, 300)], fill=(150, 74, 56), outline=INK, width=9)
    d.arc((340, 170, 420, 290), 200, 330, fill=INK, width=12)
    d.ellipse((700, 262, 760, 322), fill=(255, 240, 176), outline=INK, width=9); d.line((600, 214, 640, 386), fill=INK, width=6)
    for y in (300, 326, 352): d.line((660, y, 700, y), fill=INK, width=7)
    for x in (170, 640):
        d.pieslice((x - 92, 296, x + 92, 480), 180, 360, fill=INK); d.ellipse((x - 74, 322, x + 74, 470), fill=(44, 42, 52), outline=INK, width=10); d.ellipse((x - 40, 356, x + 40, 436), fill=(222, 224, 230), outline=INK, width=8); d.ellipse((x - 10, 386, x + 10, 406), fill=INK)
    return l.resize((420, 250), Image.LANCZOS)


def _cabeza(im, x, y, s, m):
    d = ImageDraw.Draw(im); d.ellipse((x - 26 * s, y - 32 * s, x + 26 * s, y + 28 * s), fill=(238, 190, 156), outline=INK, width=5)
    d.pieslice((x - 30 * s, y - 40 * s, x + 30 * s, y + 14 * s), 180, 360, fill=(52, 48, 62), outline=INK, width=4); d.line((x, y - 13 * s, x + 40 * s, y - 13 * s), fill=INK, width=8)
    d.ellipse((x + 10 * s, y - 6 * s, x + 17 * s, y + 3 * s), fill=INK); d.arc((x + 2 * s, y + 4 * s, x + 20 * s, y + 18 * s), 20, 160, fill=INK, width=4)


def biscuter(it, t, w, h):
    im = grad(w, h, (150, 206, 232), (236, 238, 220)).copy(); d = ImageDraw.Draw(im); emp = it.get("empuja")
    x = 200 + 10 * math.sin(t * 1.3); v = t * 190
    if emp:                                                    # entra, topa y sale empujado
        x = -420 + 700 * ease(t / 1.1) if t < 1.6 else 280 - 190 * ease((t - 1.9) / 2.6); v = 0
    for i in range(8):
        X = (i * 150 - v * .5) % (w + 300) - 160; k = 90 + (i * 47) % 80; d.rectangle((X, 330 - k, X + 118, 332), fill=((222, 150, 112), (240, 212, 152), (166, 186, 196))[i % 3], outline=INK, width=4)
        for q in range(2): d.rectangle((X + 20 + q * 46, 346 - k, X + 46 + q * 46, 378 - k), fill=(250, 244, 220), outline=INK, width=3)
    d.rectangle((-5, 330, w + 5, h + 5), fill=(110, 112, 122), outline=INK, width=6)
    for i in range(9): X = (i * 130 - v) % (w + 200) - 100; d.rectangle((X, 466, X + 66, 476), fill=(246, 236, 190))
    if emp:
        d.rectangle((716, 170, w + 10, 440), fill=(186, 98, 78), outline=INK, width=7)
        for y in range(196, 440, 30): d.line((716, y, w, y), fill=(132, 62, 54), width=4)
    b = 2.5 * math.sin(t * 21) if not emp or t < 1.2 else 0; sal = emp and t > 1.8
    if not sal: d.rounded_rectangle((x + 92, 218 + b, x + 152, 350), 20, fill=(200, 60, 60), outline=INK, width=6); _cabeza(im, x + 122, 196 + b, 1.15, 0)
    c = _bis(); im.paste(c, (int(x), int(190 + b)), c); d = ImageDraw.Draw(im)
    if not sal: d.line((x + 140, 246 + b, x + 196, 262 + b), fill=(200, 60, 60), width=17)
    else:                                                      # el conductor empuja desde el morro
        X = x + 420; p = 9 * math.sin(t * 9); d.line((X + 26, 330, X + 60 + p, 430), fill=(60, 74, 110), width=20); d.line((X + 26, 330, X + 34 - p, 430), fill=(50, 62, 96), width=20)
        d.line((X + 8, 246, X + 28, 334), fill=INK, width=52); d.line((X + 8, 246, X + 28, 334), fill=(200, 60, 60), width=42); d.line((X + 4, 256, X - 58, 288), fill=INK, width=24); d.line((X + 4, 256, X - 58, 288), fill=(200, 60, 60), width=15)
        f = Image.new("RGBA", (120, 120)); _cabeza(f, 50, 62, 1.0, 0); f = f.transpose(Image.FLIP_LEFT_RIGHT); im.paste(f, (int(X - 66), 156), f)
    if it.get("text"): tag(im, w // 2, 38, it["text"], ease((t - (1.6 if emp else .5)) / .3))
    return im


def pueblo(it, t, w, h):
    im = grad(w, h, (132, 196, 230), (240, 236, 214)).copy(); d = ImageDraw.Draw(im); n = it.get("n", 9)
    d.polygon([(-5, 250), (180, 196), (420, 236), (640, 186), (w + 5, 240), (w + 5, 300), (-5, 300)], fill=(170, 178, 130), outline=INK)
    d.rectangle((-5, 270, w + 5, h + 5), fill=(204, 180, 112), outline=INK, width=5)
    for i in range(7): d.line((w / 2 + (i - 3) * 40, 372, w / 2 + (i - 3) * 230, h), fill=(164, 138, 78), width=6)
    a = ease((t - .15) / .5); y = 372 - 288 * a                  # iglesia de torre alta y sola
    d.rectangle((396, y, 446, 372), fill=(250, 248, 240), outline=INK, width=6); d.rectangle((388, y - 14, 454, y + 4), fill=(196, 104, 72), outline=INK, width=5)
    if a > .5: d.ellipse((408, y + 18, 434, y + 48), fill=(74, 72, 88), outline=INK, width=4); d.line((421, y - 14, 421, y - 48), fill=INK, width=6); d.line((408, y - 36, 434, y - 36), fill=INK, width=6)
    X = [10, 104, 198, 292, 462, 556, 650, 744]
    for f, (yy, s) in enumerate(((316, .8), (372, 1.0))):
        for i, x in enumerate(X):
            k = ease((t - .3 - (i + f * 4) * .11) / .3)
            if k <= 0: continue
            hh = 62 * s * k; d.rectangle((x, yy - hh, x + 84, yy), fill=(252, 250, 244), outline=INK, width=5); d.polygon([(x - 7, yy - hh), (x + 14, yy - hh - 24 * k), (x + 70, yy - hh - 24 * k), (x + 91, yy - hh)], fill=(200, 108, 76), outline=INK, width=4)
            if k > .8: d.rectangle((x + 12, yy - 36, x + 34, yy), fill=(76, 116, 92), outline=INK, width=3); d.rectangle((x + 48, yy - 40, x + 70, yy - 20), fill=(110, 150, 176), outline=INK, width=3)
    c = it.get("cartel")
    if it.get("who"): mu.draw(im, it["who"], 170, h, h * .72, t + .3, gest=it.get("gest", "explica"), talk=True, seed=1)
    if c:
        cx = 560 if it.get("who") else w // 2; k = min(1, mu.spring(t - .9)) if t > .9 else 0; y = h - 96 * k; d = ImageDraw.Draw(im); s = 40
        if k > 0:
            while d.textlength(c, font=F(s, "Black")) > 460: s -= 2
            L = d.textlength(c, font=F(s, "Black")) / 2 + 26
            for q in (-L * .7, L * .7): d.rectangle((cx + q - 6, y, cx + q + 6, h + 5), fill=(120, 122, 130), outline=INK, width=3)
            d.rounded_rectangle((cx - L, y - 40, cx + L, y + 34), 10, fill=(255, 255, 255), outline=INK, width=7); d.text((cx, y - 3), c, font=F(s, "Black"), fill=INK, anchor="mm")
    if it.get("text"): tag(im, w // 2 + (190 if not it.get("who") else 0), 36, it["text"], ease((t - .7) / .3))
    return im


for _n in ("biscuter", "pueblo"):
    es.SC[_n] = globals()[_n]
