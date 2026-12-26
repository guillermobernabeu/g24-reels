"""Centésima sexta tanda de escenas dibujadas para el motor v7; se registran solas en escenas.SC.

ajedrez106  tablero visto de lado con un niño y un señor; las piezas se mueven y puede salir un sello      {"sello", "text"}
helado106   cima de un puerto con un ciclista que se come un helado junto a su bici                        {"text"}
isleta106   islita griega pegada a la costa turca, con un barco y la distancia entre las dos               {"km", "text"}
"""
import math
from PIL import Image, ImageDraw

import escenas as es
from engine3 import F, ease, RED
from escenas import INK, grad, tag
from escenas2 import _flag

PIEL = (240, 198, 164)


def _pieza(d, x, y, c, k=1.0, rey=False):
    d.rounded_rectangle((x - 17 * k, y - 12 * k, x + 17 * k, y), 4, fill=c, outline=INK, width=4); d.polygon([(x - 11 * k, y - 12 * k), (x + 11 * k, y - 12 * k), (x + 7 * k, y - 42 * k), (x - 7 * k, y - 42 * k)], fill=c, outline=INK, width=4)
    if rey: d.polygon([(x - 13 * k, y - 42 * k), (x + 13 * k, y - 42 * k), (x + 17 * k, y - 66 * k), (x, y - 56 * k), (x - 17 * k, y - 66 * k)], fill=c, outline=INK, width=4)
    else: d.ellipse((x - 12 * k, y - 64 * k, x + 12 * k, y - 40 * k), fill=c, outline=INK, width=4)


def ajedrez106(it, t, w, h):
    im = grad(w, h, (92, 74, 70), (140, 110, 92)).copy(); d = ImageDraw.Draw(im); d.rectangle((300, 26, 540, 150), fill=(226, 208, 170), outline=INK, width=8)
    for a in range(6):
        for b in range(3): d.rectangle((312 + a * 36, 38 + b * 33, 348 + a * 36, 71 + b * 33), fill=(250, 240, 214) if (a + b) % 2 else (128, 90, 64))
    b = 3 * math.sin(t * 2)
    # el maestro, a la derecha
    x, y = 690, 420; d.rounded_rectangle((x - 78, y - 190 + b, x + 78, y), 30, fill=(66, 74, 94), outline=INK, width=9); d.polygon([(x - 34, y - 190 + b), (x + 14, y - 190 + b), (x - 14, y - 120 + b)], fill=(248, 246, 240), outline=INK, width=5); d.ellipse((x - 66, y - 332 + b, x + 56, y - 180 + b), fill=PIEL, outline=INK, width=8); d.pieslice((x - 66, y - 346 + b, x + 62, y - 224 + b), 190, 370, fill=(226, 200, 142), outline=INK, width=7); [d.ellipse((x + q - 7, y - 272 + b, x + q + 7, y - 256 + b), fill=INK) for q in (-40, -4)]; d.line((x - 24, y - 264 + b, x - 34, y - 238 + b, x - 20, y - 236 + b), fill=INK, width=5, joint="curve"); d.arc((x - 42, y - 216 + b, x - 6, y - 196 + b), 200, 340, fill=INK, width=5)
    # el niño, a la izquierda, subido a un cajón
    x, y = 150, 420; d.rectangle((x - 60, y - 34, x + 60, y + 6), fill=(190, 140, 90), outline=INK, width=7); y -= 34; d.rounded_rectangle((x - 46, y - 112 - b, x + 46, y), 20, fill=(196, 72, 66), outline=INK, width=8); d.polygon([(x - 16, y - 112 - b), (x + 26, y - 112 - b), (x + 6, y - 80 - b)], fill=(248, 246, 240), outline=INK, width=4); d.ellipse((x - 48, y - 222 - b, x + 50, y - 104 - b), fill=PIEL, outline=INK, width=7); d.pieslice((x - 54, y - 238 - b, x + 54, y - 126 - b), 170, 350, fill=(56, 44, 42), outline=INK, width=7); [d.ellipse((x + q - 7, y - 172 - b, x + q + 7, y - 156 - b), fill=INK) for q in (8, 34)]; d.arc((x + 6, y - 144 - b, x + 38, y - 122 - b), 20, 160, fill=INK, width=5)
    d.polygon([(230, 330), (610, 330), (650, 372), (190, 372)], fill=(232, 214, 176), outline=INK, width=7); d.rectangle((190, 372, 650, 396), fill=(146, 98, 66), outline=INK, width=7); [d.polygon([(230 + i * 47.5, 330), (277 + i * 47.5, 330), (247 + (i + 1) * 57.5 - 57, 372), (190 + i * 57.5, 372)], fill=(128, 90, 64)) for i in range(0, 8, 2)]; d.line((190, 372, 650, 372), fill=INK, width=6); [d.rectangle((x, 396, x + 22, 506), fill=(116, 78, 54), outline=INK, width=6) for x in (240, 578)]
    k = ease((t - .8) / .6); [_pieza(d, X, 362, (250, 246, 234), 1, i == 1) for i, X in enumerate((240, 284 + 0 * k, 322 + 48 * k))]; [_pieza(d, X, 362, (72, 56, 60), 1, i == 1) for i, X in enumerate((596, 552, 514 - 50 * ease((t - 1.8) / .6)))]
    if k < 1 or t < 2.4: X = 322 + 48 * k if t < 1.7 else None; (d.line((190, 300, 250, 270, X, 286), fill=INK, width=30, joint="curve"), d.line((190, 300, 250, 270, X, 286), fill=(196, 72, 66), width=17, joint="curve"), d.ellipse((X - 14, 276, X + 14, 304), fill=PIEL, outline=INK, width=5)) if X else None
    if it.get("sello"):
        z = ease((t - 1.6) / .3)
        if z > .05: f = F(50, "Black"); s = Image.new("RGBA", (320, 110)); q = ImageDraw.Draw(s); q.rounded_rectangle((8, 8, 312, 102), 14, fill=(252, 248, 240), outline=RED, width=10); q.text((160, 55), it["sello"].upper(), font=f, fill=RED, anchor="mm"); s = s.rotate(8, expand=True, resample=Image.BICUBIC); s = s.resize((int(s.width * (1.6 - .6 * z)), int(s.height * (1.6 - .6 * z)))); im.paste(s, (420 - s.width // 2, 200 - s.height // 2), s)
    if it.get("text"): tag(im, w // 2, 464, it["text"], ease((t - .5) / .3))
    return im


def helado106(it, t, w, h):
    im = grad(w, h, (120, 186, 226), (226, 240, 244)).copy(); d = ImageDraw.Draw(im); d.polygon([(-10, 330), (110, 180), (220, 280), (380, 150), (520, 290), (680, 190), (w + 10, 320), (w + 10, 440), (-10, 440)], fill=(152, 170, 190), outline=INK, width=6); [d.polygon(p, fill=(250, 252, 254), outline=INK, width=4) for p in ([(380, 150), (340, 186), (366, 196), (384, 184), (404, 200), (420, 188)], [(110, 180), (84, 214), (108, 220), (134, 206)])]
    d.polygon([(-10, 430), (260, 372), (600, 368), (w + 10, 440), (w + 10, h + 5), (-10, h + 5)], fill=(116, 160, 98), outline=INK, width=8); d.polygon([(120, h + 5), (330, 396), (430, 392), (360, h + 5)], fill=(126, 122, 126), outline=INK, width=6); d.line((640, 390, 640, 250), fill=INK, width=12); d.rounded_rectangle((540, 206, 760, 276), 10, fill=(252, 250, 244), outline=INK, width=8); d.text((650, 241), "CIMA", font=F(48, "Black"), fill=RED, anchor="mm")
    # bici apoyada
    B = [(480, 396), (610, 396)]
    for i, (x, y) in enumerate(B): d.ellipse((x - 44, y - 44, x + 44, y + 44), outline=INK, width=9); [d.line((x, y, x + 40 * math.cos(a), y + 40 * math.sin(a)), fill=(96, 100, 112), width=3) for a in (j * math.pi / 4 + .2 for j in range(8)) if not (i == 1 and a > 4.5)]
    d.line((480, 396, 512, 330, 586, 326, 540, 396, 480, 396), fill=(206, 62, 62), width=10, joint="curve"); d.line((512, 330, 540, 396), fill=(206, 62, 62), width=10); d.line((610, 396, 582, 312, 606, 306), fill=INK, width=9, joint="curve"); d.line((494, 318, 526, 318), fill=INK, width=12)
    x, y = 260, 440; b = 3 * math.sin(t * 2); d.rectangle((x - 34, y - 60, x - 8, y + 20), fill=PIEL, outline=INK, width=6); d.rectangle((x + 8, y - 60, x + 34, y + 20), fill=PIEL, outline=INK, width=6); d.rounded_rectangle((x - 46, y - 92, x + 46, y - 40), 12, fill=(40, 42, 52), outline=INK, width=7); d.rounded_rectangle((x - 54, y - 204 + b, x + 54, y - 80), 22, fill=(72, 116, 176), outline=INK, width=8); d.rectangle((x - 50, y - 158 + b, x + 50, y - 132 + b), fill=(250, 246, 236), outline=INK, width=4); d.ellipse((x - 50, y - 320 + b, x + 50, y - 194 + b), fill=PIEL, outline=INK, width=8); d.pieslice((x - 54, y - 332 + b, x + 54, y - 230 + b), 180, 360, fill=(250, 246, 236), outline=INK, width=7); d.rounded_rectangle((x + 4, y - 288 + b, x + 78, y - 272 + b), 7, fill=(250, 246, 236), outline=INK, width=5); [d.ellipse((x + q - 6, y - 264 + b, x + q + 6, y - 250 + b), fill=INK) for q in (-6, 26)]
    m = .5 + .5 * math.sin(t * 2.4); hx, hy = x + 96 - 22 * m, y - 206 + b - 14 * m; d.arc((x - 6, y - 238 + b, x + 32, y - 216 + b), 10, 170, fill=INK, width=6); d.line((x + 46, y - 180 + b, x + 104, y - 150 + b, hx, hy + 24), fill=INK, width=32, joint="curve"); d.line((x + 46, y - 180 + b, x + 104, y - 150 + b, hx, hy + 24), fill=PIEL, width=18, joint="curve"); d.polygon([(hx - 20, hy - 16), (hx + 20, hy - 16), (hx, hy + 44)], fill=(230, 176, 104), outline=INK, width=6); d.ellipse((hx - 26, hy - 56, hx + 26, hy - 8), fill=(252, 236, 200), outline=INK, width=6); d.ellipse((hx - 18, hy - 84, hx + 18, hy - 46), fill=(244, 156, 170), outline=INK, width=6); d.ellipse((hx - 12, hy + 8, hx + 14, hy + 34), fill=PIEL, outline=INK, width=5)
    d.line((x - 46, y - 180 + b, x - 84, y - 130, x - 44, y - 96), fill=INK, width=30, joint="curve"); d.line((x - 46, y - 180 + b, x - 84, y - 130, x - 44, y - 96), fill=PIEL, width=16, joint="curve")
    if it.get("text"): tag(im, w // 2 + 60, 462, it["text"], ease((t - .5) / .3))
    return im


def isleta106(it, t, w, h):
    im = grad(w, h, (104, 194, 220), (40, 134, 178)).copy(); d = ImageDraw.Draw(im); [d.arc((x + 10 * math.sin(t * 2 + x), y, x + 60 + 10 * math.sin(t * 2 + x), y + 14), 200, 340, fill=(206, 236, 242), width=5) for x, y in ((40, 300), (200, 240), (620, 300), (740, 400), (90, 430), (330, 450), (560, 210))]
    d.polygon([(-10, -10), (w + 10, -10), (w + 10, 176), (740, 150), (660, 176), (560, 142), (470, 178), (380, 150), (300, 172), (200, 136), (100, 168), (-10, 140)], fill=(226, 196, 138), outline=INK, width=9); [d.polygon([(x - 50, 100), (x, 36), (x + 50, 100)], fill=(184, 156, 110), outline=INK, width=6) for x in (90, 660, 750)]; g = _flag("tr", 126, 84); im.paste(g, (356, 26), g if g.mode == "RGBA" else None); d = ImageDraw.Draw(im); d.rectangle((356, 26, 356 + g.width, 26 + g.height), outline=INK, width=6); d.line((356, 22, 356, 146), fill=INK, width=9)
    d.ellipse((290, 330, 550, 440), fill=(236, 214, 160), outline=INK, width=9); d.pieslice((320, 296, 520, 430), 180, 360, fill=(126, 164, 96), outline=INK, width=7); [d.rectangle((x, 380, x + 34, 414), fill=c, outline=INK, width=5) for x, c in ((336, (250, 220, 200)), (376, (250, 250, 246)), (416, (180, 212, 230)), (456, (250, 226, 160)))]; [d.polygon([(x - 3, 380), (x + 37, 380), (x + 17, 362)], fill=(210, 96, 72), outline=INK, width=4) for x in (336, 376, 416, 456)]
    g = _flag("gr", 108, 72); d.line((430, 296, 430, 206), fill=INK, width=8); im.paste(g, (430, 204), g if g.mode == "RGBA" else None); d = ImageDraw.Draw(im); d.rectangle((430, 204, 430 + g.width, 204 + g.height), outline=INK, width=5)
    k = ease((t - .4) / .6); d.line((330, 180, 330, 180 + 136 * k), fill=RED, width=8)
    if k > .9: d.polygon([(330, 172), (318, 194), (342, 194)], fill=RED); d.polygon([(330, 324), (318, 302), (342, 302)], fill=RED); d.rounded_rectangle((196, 218, 316, 276), 10, fill=(252, 250, 244), outline=INK, width=6); d.text((256, 247), it.get("km", "2 km"), font=F(38, "Black"), fill=RED, anchor="mm")
    X, Y = 660 - 40 * math.sin(t * .8), 350 + 4 * math.sin(t * 2); d.polygon([(X - 54, Y), (X + 54, Y), (X + 38, Y + 30), (X - 38, Y + 30)], fill=(250, 250, 246), outline=INK, width=6); d.line((X, Y, X, Y - 80), fill=INK, width=6); d.polygon([(X + 5, Y - 78), (X + 5, Y - 12), (X + 48, Y - 12)], fill=(250, 250, 246), outline=INK, width=5)
    if it.get("text"): tag(im, w // 2, 462, it["text"], ease((t - .5) / .3))
    return im


es.SC.update(ajedrez106=ajedrez106, helado106=helado106, isleta106=isleta106)
