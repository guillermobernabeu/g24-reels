"""Nonagésima séptima tanda de escenas dibujadas para el motor v7; se registran solas en escenas.SC.

celda97    muro de una cárcel con un personaje tras los barrotes                         {"who", "text"}
vapor97    transatlántico de época que se aleja del puerto                               {"a", "text"}
cambio97   isla tropical con dos picos; la bandera del mástil cambia y suma              {"a", "b", "n", "text"}
pozo97     patio andaluz con un pozo y flores                                            {"text"}
rodaje97   plató con cámara antigua, foco y claqueta                                     {"titulo", "text"}
"""
import functools, math
from PIL import Image, ImageDraw

import escenas as es
import munecos as mu
from engine3 import F, ease, RED
from escenas import INK, S, grad, tag
from escenas2 import _flag


def celda97(it, t, w, h):
    im = grad(w, h, (150, 146, 150), (118, 114, 122)).copy(); d = ImageDraw.Draw(im); [d.rounded_rectangle((x - (y // 62 % 2) * 60, y, x + 112 - (y // 62 % 2) * 60, y + 54), 6, outline=(100, 96, 106), width=4) for y in range(0, h, 62) for x in range(0, w + 120, 120)]
    box = (230, 40, 610, 400); d.rectangle((210, 20, 630, 420), fill=(92, 88, 98), outline=INK, width=8); g = grad(380, 360, (64, 60, 74), (44, 42, 56)).copy(); mu.draw(g, it["who"], 190, 372, 390, 1.0, gest="quieto", talk=False, seed=3); im.paste(g, box[:2]); d = ImageDraw.Draw(im); d.rectangle(box, outline=INK, width=7)
    for x in (270, 340, 500, 570): d.rectangle((x - 9, 40, x + 9, 400), fill=(70, 72, 84), outline=INK, width=5)
    d.rectangle((230, 316, 610, 334), fill=(70, 72, 84), outline=INK, width=5)
    if it.get("text"): tag(im, w // 2, 456, it["text"], ease((t - .5) / .3))
    return im


@functools.lru_cache(None)
def _vapor():
    im = Image.new("RGBA", (1200, 560)); d = ImageDraw.Draw(im); B = dict(outline=INK, width=16)
    for x in (400, 580, 760): d.polygon([(x, 60), (x + 90, 60), (x + 80, 250), (x - 10, 250)], fill=(196, 72, 58)); d.line((x, 60, x + 90, 60, x + 80, 250, x - 10, 250, x, 60), fill=INK, width=16, joint="curve"); d.rectangle((x, 60, x + 90, 96), fill=INK)
    d.line((250, 260, 250, 30), fill=INK, width=14); d.line((960, 260, 960, 30), fill=INK, width=14); d.line((250, 34, 960, 34), fill=INK, width=5)
    d.rectangle((210, 236, 1000, 300), fill=(250, 246, 234), **B); d.rectangle((150, 292, 1060, 360), fill=(250, 246, 234), **B); [d.ellipse((x, 312, x + 26, 338), fill=(96, 128, 150), outline=INK, width=6) for x in range(190, 1030, 60)]; [d.rectangle((x, 254, x + 30, 282), fill=(96, 128, 150), outline=INK, width=6) for x in range(250, 970, 70)]
    p = [(40, 350), (1170, 350), (1110, 540), (120, 540)]; d.polygon(p, fill=(44, 50, 70)); d.line(p + p[:1], fill=INK, width=18, joint="curve"); d.polygon([(100, 490), (1126, 490), (1110, 540), (120, 540)], fill=(168, 58, 52)); [d.ellipse((x, 398, x + 26, 424), fill=(238, 214, 140), outline=INK, width=6) for x in range(160, 1090, 72)]
    return im


def vapor97(it, t, w, h):
    im = grad(w, h, (238, 196, 158), (250, 226, 190)).copy(); d = ImageDraw.Draw(im); k = min(1, t / 7); z = .62 - .22 * k; g = _vapor(); g = g.resize((int(1200 * z), int(560 * z)), Image.LANCZOS); x, y = int(60 + 330 * k), int(392 - 560 * z - 60 * k + 4 * math.sin(t * 2))
    for q in range(3):
        for j in range(4): a = (t * .5 + j / 4 + q * .1) % 1; r = (12 + 30 * a) * z * 1.6; X = x + (445 + q * 180 - 330 * a) * z; Y = y + 40 * z - 90 * a * z; d.ellipse((X - r, Y - r, X + r, Y + r), fill=(150 + int(60 * a), 140 + int(56 * a), 136 + int(46 * a)))
    d.rectangle((-5, 330, w + 5, h + 5), fill=(66, 116, 142)); d.line((0, 330, w, 330), fill=INK, width=5); im.paste(g, (x, y), g); d = ImageDraw.Draw(im); s = y + 548 * z; d.rectangle((x + 30 * z, s, x + 1190 * z, s + 30), fill=(66, 116, 142)); [d.arc((X + 14 * math.sin(t * 2 + X), Y, X + 70 + 14 * math.sin(t * 2 + X), Y + 18), 200, 340, fill=(178, 212, 220), width=5) for X, Y in ((40, 350), (300, 412), (520, 396), (700, 432), (640, 350), (420, 360))]
    p = [(-5, 420), (250, 420), (290, h + 5), (-5, h + 5)]; d.polygon(p, fill=(172, 164, 156)); d.line(p, fill=INK, width=7); [d.rounded_rectangle((X, 396, X + 30, 428), 8, fill=(80, 78, 88), outline=INK, width=5) for X in (60, 190)]; tag(im, 130, 446, it.get("a", "Barcelona"), 1)
    if it.get("text"): tag(im, w // 2 + 130, 456, it["text"], ease((t - .5) / .3))
    return im


def cambio97(it, t, w, h):
    im = grad(w, h, (150, 206, 226), (222, 240, 236)).copy(); d = ImageDraw.Draw(im); d.rectangle((-5, 330, w + 5, h + 5), fill=(52, 146, 170), outline=INK, width=6)
    for P, c in (([(330, 350), (390, 200), (440, 110), (486, 190), (540, 350)], (70, 132, 88)), ([(510, 350), (580, 210), (640, 140), (690, 220), (750, 350)], (84, 150, 96))): d.polygon(P, fill=c); d.line(P, fill=INK, width=8, joint="curve")
    d.ellipse((40, 318, 800, 432), fill=(238, 214, 150), outline=INK, width=8); d.ellipse((90, 312, 760, 398), fill=(104, 168, 98), outline=INK, width=6)
    for x, y in ((610, 360), (700, 372), (330, 376)):
        d.line((x, y, x + 10, y - 70), fill=INK, width=18); d.line((x, y, x + 10, y - 70), fill=(150, 104, 66), width=9); [d.line((x + 10, y - 70, x + 10 + 40 * math.cos(a), y - 70 + 26 * math.sin(a) + 6 * math.sin(t * 2)), fill=(48, 116, 66), width=11) for a in (-2.7, -2.0, -1.1, -.4, .3, 2.8)]
    n = it.get("n", 14); k = min(1, max(0, (t - .3) / 2.6)); i = int(round(n * k)); u = (n * k) % 1 if k < 1 else 1; d.rectangle((192, 70, 206, 366), fill=(236, 232, 224), outline=INK, width=5); d.ellipse((186, 54, 212, 80), fill=(250, 208, 90), outline=INK, width=5)
    f = _flag(it.get("a", "fr") if i % 2 else it.get("b", "gb"), 190, 124); y = int(84 + (30 * (1 - abs(2 * u - 1)) if k < 1 else 0)); im.paste(f, (206, y)); d = ImageDraw.Draw(im); d.rectangle((206, y, 206 + f.width, y + f.height), outline=INK, width=7)
    if n > 1: d.ellipse((650, 24, 800, 174), fill=RED, outline=INK, width=8); d.text((725, 88), str(i), font=F(64, "Black"), fill=(255, 255, 255), anchor="mm"); d.text((725, 138), "VECES", font=F(22, "Black"), fill=(255, 255, 255), anchor="mm")
    if it.get("text"): tag(im, w // 2, 456, it["text"], ease((t - .5) / .3))
    return im


def pozo97(it, t, w, h):
    im = grad(w, h, (250, 214, 150), (252, 236, 196)).copy(); d = ImageDraw.Draw(im); d.polygon([(-5, 190), (180, 120), (380, 176), (600, 104), (w + 5, 180), (w + 5, 300), (-5, 300)], fill=(196, 160, 110), outline=INK, width=6); d.rectangle((-5, 170, w + 5, 372), fill=(250, 246, 236), outline=INK, width=7); d.rectangle((-5, 150, w + 5, 184), fill=(206, 104, 66), outline=INK, width=6); [d.arc((x, 150, x + 40, 196), 0, 180, fill=INK, width=4) for x in range(0, w, 40)]
    for x in (90, 230, 610, 750):
        d.polygon([(x - 28, 262), (x + 28, 262), (x + 20, 304), (x - 20, 304)], fill=(196, 96, 62), outline=INK, width=5); [d.ellipse((x + a - 14, 238 + b - 14, x + a + 14, 238 + b + 14), fill=c, outline=INK, width=4) for a, b, c in ((-20, 6, (226, 74, 92)), (4, -10, (240, 120, 140)), (24, 8, (226, 74, 92)))]
    d.rectangle((-5, 368, w + 5, h + 5), fill=(214, 178, 128), outline=INK, width=6); [d.ellipse((x, y, x + 46, y + 14), fill=(200, 162, 112)) for x, y in ((60, 420), (180, 456), (640, 430), (740, 470), (560, 474))]
    d.line((320, 330, 320, 90), fill=INK, width=20); d.line((520, 330, 520, 90), fill=INK, width=20); d.line((300, 92, 540, 92), fill=INK, width=24); d.line((300, 92, 540, 92), fill=(120, 82, 54), width=11); d.ellipse((398, 92, 442, 136), fill=(110, 112, 124), outline=INK, width=6); a = 5 * math.sin(t * 1.4); d.line((420, 130, 420 + a, 210), fill=INK, width=6); d.polygon([(396 + a, 210), (444 + a, 210), (438 + a, 252), (402 + a, 252)], fill=(150, 158, 170), outline=INK, width=6)
    d.rectangle((300, 316, 540, 424), fill=(238, 226, 204)); d.line((300, 316, 300, 424), fill=INK, width=8); d.line((540, 316, 540, 424), fill=INK, width=8); d.pieslice((300, 392, 540, 456), 0, 180, fill=(238, 226, 204), outline=INK, width=7); d.rectangle((306, 410, 534, 426), fill=(238, 226, 204)); d.ellipse((296, 286, 544, 346), fill=(238, 226, 204), outline=INK, width=8); d.ellipse((322, 298, 518, 336), fill=(74, 60, 56), outline=INK, width=6); [d.arc((x, 358, x + 60, 382), 200, 340, fill=(190, 172, 146), width=5) for x in (320, 392, 464)]
    for i, (x, c) in enumerate(((342, (226, 74, 92)), (374, (250, 204, 90)), (408, (240, 246, 250)), (444, (226, 74, 92)), (478, (250, 204, 90)))): y = 290 + 6 * abs(i - 2) - 4; k = ease((t - .5 - i * .15) / .4); y -= 200 * (1 - k); [d.ellipse((x + 13 * math.cos(q) - 9, y + 13 * math.sin(q) - 9, x + 13 * math.cos(q) + 9, y + 13 * math.sin(q) + 9), fill=c, outline=INK, width=3) for q in (0, 1.26, 2.5, 3.8, 5)]; d.ellipse((x - 7, y - 7, x + 7, y + 7), fill=(250, 170, 60), outline=INK, width=3)
    if it.get("text"): tag(im, w // 2, 458, it["text"], ease((t - .5) / .3))
    return im


def rodaje97(it, t, w, h):
    im = grad(w, h, (58, 54, 74), (36, 34, 50)).copy(); d = ImageDraw.Draw(im); d.polygon([(130, 110), (430, 400), (820, 400), (820, 330), (170, 80)], fill=(92, 86, 98)); d.rectangle((-5, 396, w + 5, h + 5), fill=(96, 68, 56), outline=INK, width=7)
    [d.line((130, 200, x, 440), fill=INK, width=13) for x in (60, 130, 200)]; d.polygon([(70, 70), (150, 40), (186, 108), (104, 146)], fill=(120, 122, 136), outline=INK, width=8); d.ellipse((136, 38, 200, 118), fill=(255, 236, 160), outline=INK, width=7); d.line((130, 140, 130, 210), fill=INK, width=14)
    [d.line((640, 270, x, 452), fill=INK, width=15) for x in (550, 640, 730)]; a = t * 2
    for x, y in ((604, 92), (704, 92)): d.ellipse((x - 54, y - 54, x + 54, y + 54), fill=(74, 76, 92), outline=INK, width=8); [d.ellipse((x + 28 * math.cos(a + q) - 11, y + 28 * math.sin(a + q) - 11, x + 28 * math.cos(a + q) + 11, y + 28 * math.sin(a + q) + 11), fill=(36, 36, 48)) for q in (0, 2.1, 4.2)]
    d.rounded_rectangle((560, 134, 750, 272), 14, fill=(92, 94, 112), outline=INK, width=9); d.polygon([(560, 170), (492, 144), (492, 256), (560, 232)], fill=(60, 62, 78), outline=INK, width=8); d.ellipse((620, 168, 690, 238), fill=(60, 62, 78), outline=INK, width=6)
    k = abs(math.sin(min(t, 1.2) * 2.6)) if t < 1.2 else 0; g = Image.new("RGBA", (300, 60)); q = ImageDraw.Draw(g); q.rectangle((3, 14, 292, 50), fill=(250, 246, 234), outline=INK, width=7); [q.polygon([(20 + j * 58, 17), (48 + j * 58, 17), (36 + j * 58, 47), (8 + j * 58, 47)], fill=INK) for j in range(5)]; g = g.rotate(24 * k, center=(6, 46), resample=Image.BICUBIC); d.rectangle((220, 262, 510, 424), fill=(44, 46, 60), outline=INK, width=9); im.paste(g, (218, 212), g); d.text((365, 318), it.get("titulo", "ESCENA 1"), font=F(36, "Black"), fill=(255, 255, 255), anchor="mm"); d.line((240, 356, 490, 356), fill=(200, 200, 210), width=5); d.text((365, 386), it.get("sub", "TOMA 1"), font=F(26, "Black"), fill=(250, 208, 90), anchor="mm")
    if it.get("text"): tag(im, w // 2, 458, it["text"], ease((t - .5) / .3))
    return im


es.SC.update(celda97=celda97, vapor97=vapor97, cambio97=cambio97, pozo97=pozo97, rodaje97=rodaje97)
