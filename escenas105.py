"""Centésima quinta tanda de escenas dibujadas para el motor v7; se registran solas en escenas.SC.

isla105       volcán que sale del mar echando humo; con «planta», la isla ya fría con una tomatera              {"planta": bool, "text"}
submarino105  submarino en el muelle: primero con la bandera de llegada y un parche, luego con la española      {"cambia": bool, "text"}
buzos105      dos buzos que se acercan a una fragata con una mina; con «alto», una señal los para               {"alto": bool, "text"}
"""
import math
from PIL import ImageDraw

import escenas as es
from engine3 import F, ease, RED
from escenas import INK, grad, tag
from escenas2 import _flag


def _olas(d, t, L, c=(188, 222, 236)):
    [d.arc((x + 12 * math.sin(t * 2 + x), y, x + 62 + 12 * math.sin(t * 2 + x), y + 15), 200, 340, fill=c, width=5) for x, y in L]


def isla105(it, t, w, h):
    f = it.get("planta"); im = grad(w, h, (150, 200, 226) if f else (112, 120, 142), (230, 240, 238) if f else (226, 178, 150)).copy(); d = ImageDraw.Draw(im); k = 1 if f else ease((t - .2) / 1.6); y0 = 340; H = 170 * k
    if not f:
        for i in range(9): q = (t * .35 + i / 9) % 1; r = 26 + 66 * q; X, Y = 420 + 46 * math.sin(i * 2.1 + q * 3) * (1 + q), y0 - H - 10 - 210 * q; d.ellipse((X - r, Y - r * .8, X + r, Y + r * .8), fill=(int(84 + 60 * q),) * 3, outline=INK, width=4)
        for i in range(8): q = (t * .8 + i / 8) % 1; a = -1.2 + i * .34; X, Y = 420 + 170 * q * math.sin(a), y0 - H - 150 * q * (1.6 - q) * math.cos(a) + 60 * q * q; d.ellipse((X - 9, Y - 9, X + 9, Y + 9), fill=(255, 140, 60), outline=INK, width=3)
    d.polygon([(180, y0 + 20), (270, y0 - H * .5), (360, y0 - H), (480, y0 - H), (580, y0 - H * .46), (670, y0 + 20)], fill=(92, 84, 88), outline=INK, width=9)
    if not f and k > .3: d.polygon([(366, y0 - H + 4), (474, y0 - H + 4), (440, y0 - H * .6), (452, y0 - H * .3), (420, y0 - H * .5), (396, y0 - H * .35), (402, y0 - H * .7)], fill=(255, 112, 52), outline=INK, width=5)
    if f:
        [d.ellipse((x - 24, y - 12, x + 24, y + 12), fill=(110, 150, 96), outline=INK, width=4) for x, y in ((290, 290), (560, 286), (500, 236))]; d.rectangle((402, y0 - H - 8, 438, y0 - H + 4), fill=(122, 84, 58), outline=INK, width=4); u = ease((t - .5) / .9); b = 4 * math.sin(t * 2)
        if u > .05:
            d.line((420, y0 - H - 6, 420 + b, y0 - H - 6 - 118 * u), fill=INK, width=14); d.line((420, y0 - H - 6, 420 + b, y0 - H - 6 - 118 * u), fill=(76, 142, 72), width=7)
            for i, (v, q) in enumerate(((-1, .3), (1, .45), (-1, .65), (1, .82), (-1, 1))):
                if u > q - .1: Y = y0 - H - 6 - 118 * q * u; X = 420 + b * q; d.line((X, Y, X + v * 40, Y - 14), fill=INK, width=8); d.ellipse((X + v * 44 - 24, Y - 32, X + v * 44 + 24, Y - 2), fill=(96, 172, 88), outline=INK, width=5)
            if u > .8: [d.ellipse((X - 17, Y - 17, X + 17, Y + 17), fill=(230, 62, 52), outline=INK, width=5) for X, Y in ((384, 142), (456, 116), (394, 84))]
    d.rectangle((-5, y0, w + 5, h + 5), fill=(50, 122, 160)); d.line((-5, y0, w + 5, y0), fill=INK, width=8); d.chord((170, y0 - 26, 680, y0 + 26), 0, 180, fill=(50, 122, 160)); d.line([(170 + i * 30, y0 + 4 + 5 * math.sin(t * 3 + i)) for i in range(18)], fill=(226, 240, 246), width=7); _olas(d, t, ((30, 380), (220, 410), (480, 390), (690, 420), (120, 450)))
    if it.get("text"): tag(im, w // 2, 460, it["text"], ease((t - .5) / .3))
    return im


def submarino105(it, t, w, h):
    im = grad(w, h, (156, 204, 226), (236, 232, 214)).copy(); d = ImageDraw.Draw(im); d.polygon([(-10, 250), (120, 160), (260, 230), (420, 150), (600, 236), (760, 176), (w + 10, 240), (w + 10, 330), (-10, 330)], fill=(186, 170, 140), outline=INK, width=6); [d.rectangle((x, 236, x + 50, 318), fill=c, outline=INK, width=5) for x, c in ((20, (240, 220, 190)), (76, (226, 170, 140)), (700, (240, 220, 190)), (756, (214, 190, 150)))]
    d.rectangle((-5, 316, w + 5, h + 5), fill=(48, 118, 156), outline=INK, width=8); b = 4 * math.sin(t * 1.7); y = 340 + b; k = ease((t - 1.2) / .8) if it.get("cambia") else 0
    d.rounded_rectangle((372, y - 132, 492, y - 20), 20, fill=(112, 122, 134), outline=INK, width=9); d.line((420, y - 130, 420, y - 214), fill=INK, width=10); d.line((416, y - 212, 440, y - 212), fill=INK, width=10); d.line((462, y - 130, 462, y - 176), fill=INK, width=7)
    d.polygon([(90, y - 20), (130, y - 40), (720, y - 40), (780, y + 6), (720, y + 44), (150, y + 44)], fill=(94, 104, 116)); d.line((90, y - 20, 130, y - 40, 720, y - 40, 780, y + 6, 720, y + 44, 150, y + 44, 90, y - 20), fill=INK, width=9, joint="curve"); d.line((620, y - 40, 620, y - 74), fill=INK, width=12); d.line((590, y - 72, 690, y - 78), fill=INK, width=12); [d.ellipse((x - 7, y - 6, x + 7, y + 8), fill=INK) for x in range(180, 700, 52)]
    if not k: [d.line(q, fill=INK, width=6) for q in ((250, y - 34, 272, y - 8, 256, y + 6, 280, y + 28),)]
    else: d.rectangle((236, y - 26, 296, y + 26), fill=(150, 160, 170), outline=INK, width=6); [d.ellipse((x - 4, Y - 4, x + 4, Y + 4), fill=INK) for x in (246, 286) for Y in (y - 16, y + 16)]
    d.line((120, y - 40, 120, y - 160), fill=INK, width=8)
    if k > .5: g = _flag("es", 104, 70); q = int(y - 160 + 70 * (1 - k)); im.paste(g, (120, q), g if g.mode == "RGBA" else None); d = ImageDraw.Draw(im); d.rectangle((120, q, 120 + g.width, q + g.height), outline=INK, width=5)
    n = "S-01" if k > .5 else "U-573"; d.text((432, y - 74), n, font=F(34, "Black"), fill=(248, 248, 244), anchor="mm"); d.rectangle((-5, y + 26, w + 5, h + 5), fill=(48, 118, 156)); d.line([(i * 40 - 10, y + 26 + 5 * math.sin(t * 3 + i)) for i in range(23)], fill=(220, 238, 244), width=7); _olas(d, t, ((60, 420), (260, 440), (520, 420), (700, 446)))
    if it.get("text"): tag(im, w // 2, 460, it["text"], ease((t - .5) / .3))
    return im


def buzos105(it, t, w, h):
    im = grad(w, h, (30, 84, 126), (14, 40, 74)).copy(); d = ImageDraw.Draw(im); d.rectangle((-5, -5, w + 5, 96), fill=(36, 46, 82)); d.ellipse((90, 14, 140, 64), fill=(250, 242, 204), outline=INK, width=5); b = 4 * math.sin(t * 1.6)
    d.polygon([(400, 64 + b), (830, 64 + b), (806, 150 + b), (450, 150 + b)], fill=(140, 150, 164), outline=INK, width=9); d.rectangle((540, 26 + b, 700, 66 + b), fill=(172, 180, 192), outline=INK, width=7); d.line((620, 26 + b, 620, -10), fill=INK, width=9); d.line((470, 50 + b, 430, 40 + b), fill=INK, width=9); d.rounded_rectangle((452, 42 + b, 510, 66 + b), 8, fill=(172, 180, 192), outline=INK, width=6)
    d.line([(i * 40 - 10, 98 + 5 * math.sin(t * 2.4 + i)) for i in range(23)], fill=(160, 204, 224), width=7); k = min(1, t / 3.2) if not it.get("alto") else .55
    for i, (x, y) in enumerate(((120, 320), (40, 410))):
        X, Y = x + 230 * k, y - 90 * k + 6 * math.sin(t * 2 + i); u = 14 * math.sin(t * 7 + i); [(d.line((X - 60, Y + 14, X - 118, Y + 28 + v * u), fill=INK, width=22), d.polygon([(X - 114, Y + 18 + v * u), (X - 168, Y + 22 + v * u * 1.6), (X - 162, Y + 48 + v * u * 1.6), (X - 112, Y + 38 + v * u)], fill=(238, 180, 60), outline=INK, width=5)) for v in (-1, 1)]
        d.line((X - 66, Y + 12, X + 36, Y - 12), fill=INK, width=56); d.line((X - 62, Y + 11, X + 32, Y - 11), fill=(52, 60, 76), width=40); d.rounded_rectangle((X - 50, Y - 44, X + 14, Y - 20), 10, fill=(206, 212, 222), outline=INK, width=6); d.ellipse((X + 24, Y - 54, X + 90, Y + 12), fill=(52, 60, 76), outline=INK, width=7); d.rounded_rectangle((X + 50, Y - 40, X + 94, Y - 12), 8, fill=(150, 214, 230), outline=INK, width=5); d.line((X + 20, Y + 4, X + 92, Y + 26), fill=INK, width=22); d.line((X + 22, Y + 5, X + 90, Y + 25), fill=(52, 60, 76), width=11)
        if i == 0: d.ellipse((X + 82, Y + 2, X + 144, Y + 64), fill=(112, 120, 92), outline=INK, width=7); [d.line((X + 113 + 31 * math.cos(a), Y + 33 + 31 * math.sin(a), X + 113 + 42 * math.cos(a), Y + 33 + 42 * math.sin(a)), fill=INK, width=9) for a in (j * math.pi / 3 for j in range(6))]
        [d.ellipse((X + 60 + 10 * math.sin(j + t * 3) - 5 - j, Y - 60 - (t * 50 + j * 26) % 100 - 5, X + 60 + 10 * math.sin(j + t * 3) + 5 + j, Y - 50 - (t * 50 + j * 26) % 100 + j), outline=(190, 226, 240), width=3) for j in range(4)]
    if it.get("alto"):
        z = ease((t - .7) / .3)
        if z > .1: R = 104 * z; p = [(590 + R * math.cos(a), 306 + R * math.sin(a)) for a in (math.pi / 8 + j * math.pi / 4 for j in range(8))]; d.polygon(p, fill=RED); d.line(p + p[:2], fill=INK, width=9, joint="curve"); d.text((590, 306), "ALTO", font=F(max(8, int(66 * z)), "Black"), fill=(255, 255, 255), anchor="mm")
    if it.get("text"): tag(im, w // 2, 460, it["text"], ease((t - .5) / .3))
    return im


es.SC.update(isla105=isla105, submarino105=submarino105, buzos105=buzos105)
