"""Centésima cuarta tanda de escenas dibujadas para el motor v7; se registran solas en escenas.SC.

puente104    un vagabundo bajo un puente que sueña con un pollo asado                                          {"text"}
palabra104   bocadillo de tebeo con una palabra que el lápiz rojo tacha y cambia por otra                       {"mal", "bien", "text"}
tiempo104    mapa del tiempo de la tele antigua: soles o nubes con lluvia sobre España                          {"lluvia": bool, "text"}
bigote104    espejo y navaja: el bigote se cae al afeitarse                                                     {"text"}
separa104    Australia partida: el oeste se aleja con su bandera de votos; con «vuelve», regresa                 {"vuelve": bool, "text"}
"""
import math
from PIL import Image, ImageDraw

import escenas as es
from engine3 import F, ease, RED
from escenas import INK, grad, tag
from escenas2 import _flag

PIEL = (238, 194, 158)


def _pollo(d, x, y, k=1.0):
    d.ellipse((x - 92 * k, y + 14 * k, x + 92 * k, y + 48 * k), fill=(240, 244, 248), outline=INK, width=6); d.ellipse((x - 58 * k, y - 34 * k, x + 58 * k, y + 32 * k), fill=(206, 128, 62), outline=INK, width=7)
    for v in (-1, 1): d.line((x + v * 40 * k, y + 8 * k, x + v * 74 * k, y - 26 * k), fill=INK, width=int(26 * k)); d.line((x + v * 40 * k, y + 8 * k, x + v * 70 * k, y - 22 * k), fill=(190, 110, 50), width=int(15 * k)); d.ellipse((x + v * 78 * k - 9 * k, y - 42 * k, x + v * 78 * k + 9 * k, y - 24 * k), fill=(252, 248, 236), outline=INK, width=4)
    d.arc((x - 34 * k, y - 24 * k, x + 20 * k, y + 10 * k), 200, 300, fill=(244, 190, 120), width=6)


def puente104(it, t, w, h):
    im = grad(w, h, (62, 78, 124), (146, 132, 160)).copy(); d = ImageDraw.Draw(im); [d.ellipse((x, y, x + 6, y + 6), fill=(250, 244, 210)) for x, y in ((60, 20), (240, 34), (420, 12), (620, 30), (780, 18))]; d.rectangle((-5, 400, w + 5, h + 5), fill=(108, 104, 96), outline=INK, width=7); d.rectangle((-5, 60, w + 5, 120), fill=(168, 150, 132), outline=INK, width=8); d.rectangle((-5, 118, 90, 402), fill=(152, 134, 118), outline=INK, width=8); d.rectangle((760, 118, w + 5, 402), fill=(152, 134, 118), outline=INK, width=8); d.arc((84, 112, 764, 500), 180, 360, fill=INK, width=9); [d.line((x, 64, x, 116), fill=(134, 116, 102), width=5) for x in range(40, 840, 90)]
    x, y = 270, 420; b = 3 * math.sin(t * 2); d.rounded_rectangle((x - 58, y - 128 + b, x + 58, y), 24, fill=(94, 92, 108), outline=INK, width=8); d.rectangle((x + 10, y - 70 + b, x + 40, y - 42 + b), fill=(178, 142, 96), outline=INK, width=4); d.ellipse((x - 50, y - 244 + b, x + 50, y - 122 + b), fill=PIEL, outline=INK, width=7); d.chord((x - 48, y - 196 + b, x + 48, y - 122 + b), 20, 160, fill=(150, 124, 108)); d.pieslice((x - 56, y - 268 + b, x + 56, y - 168 + b), 180, 360, fill=(110, 82, 62), outline=INK, width=7); d.rounded_rectangle((x - 66, y - 224 + b, x + 66, y - 208 + b), 7, fill=(88, 64, 50), outline=INK, width=5); [d.ellipse((x + q - 6, y - 192 + b, x + q + 6, y - 178 + b), fill=INK) for q in (-16, 22)]; d.arc((x - 18, y - 160 + b, x + 26, y - 136 + b), 190, 350, fill=INK, width=5); d.rounded_rectangle((x - 40, y - 60 + b, x + 26, y - 34 + b), 12, fill=PIEL, outline=INK, width=5)
    k = ease((t - .5) / .5)
    if k > .05: [d.ellipse((X - r * k, Y - r * k, X + r * k, Y + r * k), fill=(252, 250, 244), outline=INK, width=6) for X, Y, r in ((352, 236, 10), (384, 214, 16))]; d.ellipse((550 - 150 * k, 238 - 88 * k, 550 + 150 * k, 238 + 88 * k), fill=(252, 250, 244), outline=INK, width=8)
    if k > .9: _pollo(d, 550, 242 + 4 * math.sin(t * 2.6), 1.05); [d.line([(X + 7 * math.sin(q * 1.3 + t * 4), 196 - q * 6) for q in range(6)], fill=(170, 164, 160), width=5) for X in (520, 552, 584)]
    if it.get("text"): tag(im, w // 2, 460, it["text"], ease((t - .5) / .3))
    return im


def palabra104(it, t, w, h):
    im = grad(w, h, (250, 226, 150), (244, 200, 120)).copy(); d = ImageDraw.Draw(im); [d.ellipse((x - 5, y - 5, x + 5, y + 5), fill=(236, 186, 104)) for x in range(20, 840, 40) for y in range(20, 506, 40)]; d.polygon([(230, 300), (330, 300), (190, 410)], fill=(252, 250, 246), outline=INK, width=9); d.ellipse((90, 60, 750, 330), fill=(252, 250, 246), outline=INK, width=10); d.polygon([(246, 294), (318, 306), (216, 374)], fill=(252, 250, 246)); d.text((420, 132), "¡TENGO", font=F(52, "Black"), fill=INK, anchor="mm")
    a, b = str(it.get("mal", "HAMBRE")), str(it.get("bien", "APETITO")); f = F(92, "Black"); k = ease((t - 1.0) / .6); j = ease((t - 1.9) / .4); W = f.getlength(a + "!") / 2
    if j < .05: d.text((420, 220), a + "!", font=f, fill=INK, anchor="mm")
    else: d.text((420, 288), a, font=F(38, "Black"), fill=(170, 164, 160), anchor="mm"); d.line((420 - 100, 288, 420 + 100, 288), fill=RED, width=8); d.text((420, 212), b + "!", font=f, fill=RED, anchor="mm")
    if k > .02 and j < .05: d.line((420 - W, 230, 420 - W + 2 * W * k, 214), fill=RED, width=16)
    X, Y = (420 - W + 2 * W * k, 214) if j < .05 else (640, 330 + 5 * math.sin(t * 3)); d.line((X + 8, Y + 8, X + 110, Y + 110), fill=INK, width=40); d.line((X + 16, Y + 16, X + 104, Y + 104), fill=RED, width=24); d.polygon([(X, Y), (X + 38, Y + 12), (X + 12, Y + 38)], fill=(240, 206, 160), outline=INK, width=5)
    if it.get("text"): tag(im, w // 2, 462, it["text"], ease((t - .5) / .3))
    return im


ESP = [(250, 130), (330, 112), (460, 122), (560, 150), (640, 164), (600, 220), (560, 262), (566, 320), (510, 366), (420, 376), (366, 400), (320, 366), (268, 356), (276, 270), (262, 200)]


def tiempo104(it, t, w, h):
    im = grad(w, h, (92, 82, 78), (66, 58, 58)).copy(); d = ImageDraw.Draw(im); d.rounded_rectangle((90, 26, 770, 440), 44, fill=(134, 92, 62), outline=INK, width=10); d.rounded_rectangle((126, 58, 700, 410), 40, fill=(206, 212, 208), outline=INK, width=9); d.ellipse((716, 110, 756, 150), fill=(226, 214, 186), outline=INK, width=6); d.ellipse((716, 176, 756, 216), fill=(226, 214, 186), outline=INK, width=6); [d.line((718, y, 754, y), fill=INK, width=5) for y in (270, 290, 310, 330)]
    d.polygon([(x - 34, y - 12) for x, y in ESP], fill=(150, 158, 152), outline=INK, width=8); f = F(30, "Black")
    for i, (x, y) in enumerate(((300, 176), (440, 184), (350, 296), (480, 300))):
        q = 5 * math.sin(t * 2 + i)
        if it.get("lluvia"): [d.line((x - 24 + j * 22, y + 18 + (t * 60 + j * 9) % 24, x - 30 + j * 22, y + 32 + (t * 60 + j * 9) % 24), fill=(60, 70, 84), width=5) for j in range(3)]; [d.ellipse((x + a - r + q, y - r + c, x + a + r + q, y + r + c), fill=(244, 246, 244), outline=INK, width=5) for a, c, r in ((-22, 2, 18), (22, 2, 18), (0, -8, 24))]; d.rectangle((x - 22 + q, y - 6, x + 22 + q, y + 14), fill=(244, 246, 244))
        else: [d.line((x + 27 * math.cos(a), y + 27 * math.sin(a), x + 40 * math.cos(a), y + 40 * math.sin(a)), fill=INK, width=5) for a in (j * math.pi / 4 + t * .6 for j in range(8))]; d.ellipse((x - 21, y - 21, x + 21, y + 21), fill=(250, 250, 244), outline=INK, width=5)
    [d.line((140, y, 688, y), fill=(190, 196, 192), width=1) for y in range(80, 392, 9)]; d.arc((560, 64, 760, 264), 90, 200, fill=(120, 126, 124), width=4)
    if it.get("text"): tag(im, 420, 466, it["text"], ease((t - .5) / .3))
    return im


def bigote104(it, t, w, h):
    im = grad(w, h, (176, 212, 214), (212, 230, 226)).copy(); d = ImageDraw.Draw(im); [d.line((x, 0, x, 400), fill=(160, 198, 202), width=4) for x in range(60, 840, 90)]; [d.line((0, y, w, y), fill=(160, 198, 202), width=4) for y in range(50, 400, 90)]; d.rectangle((-5, 398, w + 5, h + 5), fill=(236, 238, 240), outline=INK, width=8); d.ellipse((230, 14, 610, 394), fill=(150, 104, 70), outline=INK, width=9); d.ellipse((254, 38, 586, 370), fill=(224, 236, 240), outline=INK, width=7)
    m = Image.new("RGBA", (w, h)); q = ImageDraw.Draw(m); q.rounded_rectangle((330, 300, 510, 460), 40, fill=(70, 78, 96), outline=INK, width=8); q.polygon([(384, 300), (456, 300), (420, 360)], fill=(250, 250, 248), outline=INK, width=5); q.ellipse((336, 84, 504, 318), fill=PIEL, outline=INK, width=9); q.pieslice((330, 70, 510, 210), 180, 360, fill=(74, 62, 58), outline=INK, width=8); [(q.ellipse((x - 21, 168, x + 21, 204), fill=(252, 252, 252), outline=INK, width=5), q.ellipse((x - 7, 178, x + 7, 194), fill=INK), q.line((x - 22, 154, x + 22, 152), fill=INK, width=8)) for x in (386, 454)]; q.line((420, 196, 412, 226, 428, 228), fill=INK, width=6, joint="curve"); q.arc((388, 256, 452, 292), 200, 340, fill=INK, width=6)
    a = Image.new("L", (w, h)); ImageDraw.Draw(a).ellipse((258, 42, 582, 366), fill=255); im.paste(m, (0, 0), Image.composite(m.split()[3], Image.new("L", (w, h)), a)); d = ImageDraw.Draw(im); d.ellipse((254, 38, 586, 370), outline=INK, width=7)
    k = max(0, min(1, (t - 1.0) / 1.0)); c = max(0, t - 2.0); L, y = [(420, 236), (386, 234), (366, 252), (392, 256), (420, 250)], 230 * c * c
    [d.polygon([(420 + v * (x - 420), min(Y + (y if v < 0 or k >= 1 else 0), 430)) for x, Y in L], fill=(58, 48, 46), outline=INK, width=4) for v in (1, -1)] if y < 160 else d.polygon([(366, 440), (392, 424), (420, 432), (448, 424), (474, 440), (420, 446)], fill=(58, 48, 46), outline=INK, width=4)
    X = 360 + 120 * k if t < 2.1 else 500 + min(60, (t - 2.1) * 120); d.line((X, 238, X + 24, 262), fill=INK, width=16); d.line((X, 238, X + 24, 262), fill=(214, 222, 230), width=8); d.line((X + 24, 262, X + 116, 344), fill=INK, width=20); d.line((X + 24, 262, X + 112, 340), fill=(206, 62, 62), width=10)
    if it.get("text"): tag(im, w // 2, 474, it["text"], ease((t - .5) / .3))
    return im


OES = [(330, 130), (290, 150), (250, 176), (196, 206), (150, 262), (166, 330), (150, 392), (206, 398), (270, 372), (330, 352)]
EST = [(330, 130), (372, 96), (430, 104), (452, 88), (510, 104), (516, 142), (560, 164), (580, 92), (606, 128), (640, 190), (690, 250), (696, 320), (650, 400), (600, 424), (548, 404), (520, 366), (470, 350), (400, 344), (330, 352)]


def separa104(it, t, w, h):
    im = grad(w, h, (92, 178, 210), (54, 138, 180)).copy(); d = ImageDraw.Draw(im); [d.arc((x + 10 * math.sin(t * 2 + x), y, x + 60 + 10 * math.sin(t * 2 + x), y + 14), 200, 340, fill=(190, 226, 238), width=5) for x, y in ((30, 60), (200, 40), (740, 90), (40, 440), (720, 400), (340, 430), (620, 40))]
    k = ease((t - .7) / 1.1); s = 74 * (k if not it.get("vuelve") else 1 - k); d.polygon([(x + 30, y) for x, y in EST], fill=(238, 190, 110), outline=INK, width=9); d.ellipse((610, 420, 660, 462), fill=(238, 190, 110), outline=INK, width=7); d.polygon([(x + 30 - s, y + s * .1) for x, y in OES], fill=(222, 120, 84), outline=INK, width=9); g = _flag("au", 130, 74); im.paste(g, (510, 230), g if g.mode == "RGBA" else None); d = ImageDraw.Draw(im); d.rectangle((510, 230, 510 + g.width, 230 + g.height), outline=INK, width=6)
    X, Y = 270 - s, 262 + s * .1; d.rounded_rectangle((X - 62, Y - 34, X + 62, Y + 34), 10, fill=(252, 250, 244), outline=INK, width=6); d.text((X, Y), "66 %", font=F(40, "Black"), fill=RED, anchor="mm")
    if it.get("text"): tag(im, w // 2, 470, it["text"], ease((t - .5) / .3))
    return im


es.SC.update(puente104=puente104, palabra104=palabra104, tiempo104=tiempo104, bigote104=bigote104, separa104=separa104)
