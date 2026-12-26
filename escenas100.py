"""Centésima tanda de escenas dibujadas para el motor v7; se registran solas en escenas.SC.

butan100    valle del Himalaya con un templo; con «antena», una parabólica tachada; con «pantalla», partido en pantalla gigante   {"antena": bool, "pantalla": bool, "text"}
bolido100   deportivo rojo de 1951 lanzado por una recta, con el marcador de velocidad                 {"kmh", "text"}
fabrica100  nave con un camión y, al lado, un deportivo                                                {"text"}
teide100    Puerto de la Cruz en 1927: el Teide, un hotel con palmeras y el mar                       {"text"}
maquina100  máquina de escribir de la que sale un folio                                                {"lineas": [texto, ...], "text"}
"""
import functools, math
from PIL import Image, ImageDraw

import escenas as es
from engine3 import F, ease, RED
from escenas import INK, S, grad, tag


def butan100(it, t, w, h):
    im = grad(w, h, (142, 196, 226), (232, 240, 236)).copy(); d = ImageDraw.Draw(im); d.polygon([(-10, 300), (110, 90), (190, 200), (320, 40), (440, 210), (560, 70), (690, 220), (790, 120), (w + 10, 240), (w + 10, 340), (-10, 340)], fill=(150, 164, 186), outline=INK, width=7); [d.polygon(p, fill=(250, 250, 252), outline=INK, width=5) for p in ([(74, 154), (110, 90), (140, 132), (118, 146), (100, 136)], [(270, 94), (320, 40), (362, 100), (336, 92), (312, 112), (292, 88)], [(514, 124), (560, 70), (606, 130), (572, 116), (546, 134)])]
    d.polygon([(-10, 330), (180, 270), (420, 320), (640, 262), (w + 10, 312), (w + 10, h + 10), (-10, h + 10)], fill=(120, 170, 106), outline=INK, width=7)
    if it.get("pantalla"):
        d.rectangle((220, 90, 620, 330), fill=(48, 50, 66), outline=INK, width=9); d.rectangle((238, 106, 602, 314), fill=(82, 158, 88), outline=INK, width=5); d.line((420, 108, 420, 312), fill=(238, 246, 236), width=5); d.ellipse((376, 166, 464, 254), outline=(238, 246, 236), width=5); [d.rectangle(b, outline=(238, 246, 236), width=5) for b in ((238, 156, 282, 264), (558, 156, 602, 264))]
        for i in range(8): x = 270 + (i * 47 + 30 * math.sin(t * 1.4 + i)) % 300; y = 140 + (i * 61) % 140; d.ellipse((x - 9, y - 9, x + 9, y + 9), fill=(52, 86, 190) if i % 2 else (250, 214, 70), outline=INK, width=3)
        x, y = 420 + 130 * math.sin(t * 1.7), 210 + 60 * math.sin(t * 2.6); d.ellipse((x - 7, y - 7, x + 7, y + 7), fill=(255, 255, 255), outline=INK, width=3); [d.line((x, 326, x, 390), fill=INK, width=14) for x in (270, 570)]
        for f, (Y, r) in enumerate(((418, 25), (470, 32))):
            for i in range(11 - f * 2): x = (i + .5 + .3 * f) * w / (11 - f * 2); m = 5 * abs(math.sin(t * 4 + i * 1.7 + f)); d.rounded_rectangle((x - r * 1.3, Y + r - 8 - m, x + r * 1.3, h + 30), 14, fill=((190, 92, 60), (92, 104, 160), (206, 160, 70), (110, 74, 110))[(i + f) % 4], outline=INK, width=5); d.ellipse((x - r, Y - r - m, x + r, Y + r - m), fill=(44, 36, 40), outline=INK, width=5)
    else:
        X, Y = 300, 390
        for a, b, H in ((190, 0, 96), (146, 96, 70), (100, 166, 54)): d.polygon([(X - a, Y - b), (X + a, Y - b), (X + a - 14, Y - b - H + 18), (X - a + 14, Y - b - H + 18)], fill=(250, 246, 236), outline=INK, width=7); d.polygon([(X - a - 26, Y - b - H + 26), (X + a + 26, Y - b - H + 26), (X + a - 16, Y - b - H - 6), (X - a + 16, Y - b - H - 6)], fill=(176, 58, 48), outline=INK, width=7); d.rectangle((X - a + 14, Y - b - H + 26, X + a - 14, Y - b - H + 40), fill=(214, 156, 60), outline=INK, width=4); [d.rectangle((q - 12, Y - b - H + 48, q + 12, Y - b - 8), fill=(120, 70, 48), outline=INK, width=4) for q in range(int(X - a + 44), int(X + a - 20), 44) if H > 60]
        d.polygon([(X - 16, Y - 226), (X + 16, Y - 226), (X, Y - 276)], fill=(250, 204, 80), outline=INK, width=6)
        p = [(490, 250), (560, 262), (640, 256), (720, 238), (800, 206)]; d.line(p, fill=INK, width=4); [d.polygon([(a, b), (a + 26, b + 2), (a + 20 + 5 * math.sin(t * 5 + i), b + 38), (a + 2 + 5 * math.sin(t * 5 + i), b + 36)], fill=((66, 118, 190), (255, 255, 255), (206, 60, 56), (92, 156, 90), (250, 206, 80))[i % 5], outline=INK, width=3) for i, (a, b) in enumerate((x, 250 + 12 * math.sin((x - 490) / 100) - max(0, x - 660) * .3) for x in range(500, 780, 36))]
        if it.get("antena"):
            d.line((640, 400, 640, 330), fill=INK, width=16); d.line((610, 404, 670, 404), fill=INK, width=14); d.pieslice((576, 260, 704, 388), 30, 210, fill=(206, 212, 224), outline=INK, width=8); d.line((640, 324, 690, 268), fill=INK, width=8); d.ellipse((680, 256, 702, 278), fill=RED, outline=INK, width=5); k = ease((t - .7) / .3)
            if k > 0: d.ellipse((640 - 94, 324 - 94, 640 + 94, 324 + 94), outline=RED, width=15); r = 66 * k; d.line((640 - r, 324 - r, 640 + r, 324 + r), fill=RED, width=15)
    if it.get("text"): tag(im, w // 2, 458, it["text"], ease((t - .5) / .3))
    return im


@functools.lru_cache(None)
def _coche(c):
    im = Image.new("RGBA", (1100, 400)); d = ImageDraw.Draw(im); p = [(50, 270), (62, 200), (150, 168), (330, 150), (430, 70), (560, 44), (690, 66), (800, 140), (960, 158), (1040, 210), (1050, 280), (50, 290)]; d.polygon(p, fill=c); d.line(p + p[:2], fill=INK, width=18, joint="curve"); d.polygon([(372, 150), (448, 88), (548, 66), (548, 150)], fill=(176, 212, 226)); d.line((372, 150, 448, 88, 548, 66, 548, 150, 372, 150), fill=INK, width=12, joint="curve"); d.polygon([(576, 66), (676, 86), (752, 150), (576, 150)], fill=(176, 212, 226)); d.line((576, 66, 676, 86, 752, 150, 576, 150, 576, 66), fill=INK, width=12, joint="curve")
    d.line((562, 60, 556, 270), fill=INK, width=8); d.line((90, 232, 1010, 232), fill=tuple(int(v * .7) for v in c), width=9); d.ellipse((980, 184, 1034, 236), fill=(255, 238, 170), outline=INK, width=9); d.ellipse((56, 206, 90, 240), fill=(250, 150, 60), outline=INK, width=7); d.line((590, 196, 630, 196), fill=INK, width=10)
    for x in (240, 850): d.ellipse((x - 86, 194, x + 86, 366), fill=(40, 40, 48), outline=INK, width=14); d.ellipse((x - 46, 234, x + 46, 326), fill=(206, 212, 222), outline=INK, width=10)
    return im


def bolido100(it, t, w, h):
    im = grad(w, h, (250, 214, 150), (252, 238, 206)).copy(); d = ImageDraw.Draw(im); o = t * 900
    for i in range(9): x = (i * 130 - o * .5) % 1170 - 130; d.ellipse((x, 150 - 26 * (i % 3), x + 96, 330), fill=(110, 156, 96), outline=INK, width=6)
    d.rectangle((-5, 296, w + 5, h + 5), fill=(124, 122, 132), outline=INK, width=7); [d.rectangle(((i * 210 - o) % 1260 - 210, 432, (i * 210 - o) % 1260 - 90, 446), fill=(250, 246, 236)) for i in range(6)]; [d.line(((i * 173 - o * 1.5) % 1100 - 150, 60 + (i * 47) % 230, (i * 173 - o * 1.5) % 1100 + 10, 60 + (i * 47) % 230), fill=(255, 255, 255), width=5) for i in range(10)]
    g = _coche((206, 52, 48)).resize((594, 216), Image.LANCZOS); y = int(208 + 3 * math.sin(t * 21)); im.paste(g, (110, y), g); d = ImageDraw.Draw(im)
    for x in (110 + 240 * .54, 110 + 850 * .54): [d.line((x, y + 151, x + 22 * math.cos(q + t * 20), y + 151 + 22 * math.sin(q + t * 20)), fill=INK, width=5) for q in (0, 2.09, 4.19)]
    n = int(it.get("kmh", 243) * ease((t - .2) / 2.0)); d.rounded_rectangle((540, 24, 806, 124), 20, fill=INK); d.text((624, 74), str(n), font=F(72, "Black"), fill=(255, 226, 110), anchor="mm"); d.text((744, 84), "km/h", font=F(32, "Black"), fill=(255, 255, 255), anchor="mm")
    if it.get("text"): tag(im, w // 2, 462, it["text"], ease((t - .5) / .3))
    return im


def fabrica100(it, t, w, h):
    im = grad(w, h, (206, 198, 186), (184, 176, 168)).copy(); d = ImageDraw.Draw(im); [d.polygon([(x, 110), (x, 40), (x + 120, 110)], fill=(150, 190, 208), outline=INK, width=6) for x in range(0, w, 120)]; d.rectangle((-5, 106, w + 5, 340), fill=(224, 214, 198), outline=INK, width=6); [d.rectangle((x, 140, x + 80, 216), fill=(150, 190, 208), outline=INK, width=6) for x in range(40, w, 140)]; d.rectangle((-5, 336, w + 5, h + 5), fill=(150, 142, 138), outline=INK, width=7)
    d.rectangle((60, 206, 300, 370), fill=(84, 112, 148), outline=INK, width=9); [d.line((x, 210, x, 366), fill=(62, 88, 122), width=6) for x in range(100, 300, 40)]; d.polygon([(300, 370), (300, 200), (370, 200), (412, 270), (424, 370)], fill=(212, 160, 64), outline=INK, width=9); d.polygon([(322, 218), (362, 218), (392, 272), (322, 272)], fill=(176, 212, 226), outline=INK, width=6); [(d.ellipse((x - 40, 336, x + 40, 416), fill=(40, 40, 48), outline=INK, width=8), d.ellipse((x - 18, 358, x + 18, 394), fill=(206, 212, 222), outline=INK, width=5)) for x in (120, 220, 366)]
    k = ease((t - .5) / .8); g = _coche((206, 52, 48)).resize((352, 128), Image.LANCZOS); im.paste(g, (int(860 - 410 * k), 296), g); d = ImageDraw.Draw(im)
    if t > 1.5: [d.line((x + 9 * math.cos(q), y + 9 * math.sin(q), x + 26 * math.cos(q), y + 26 * math.sin(q)), fill=(255, 252, 236), width=6) for x, y in ((520, 280), (740, 300)) for q in (0, .8, 1.6, 2.4, 3.1, 3.9, 4.7, 5.5)]
    if it.get("text"): tag(im, w // 2, 458, it["text"], ease((t - .5) / .3))
    return im


def teide100(it, t, w, h):
    im = grad(w, h, (146, 202, 230), (250, 236, 206)).copy(); d = ImageDraw.Draw(im); d.polygon([(60, 330), (300, 120), (346, 82), (392, 80), (430, 116), (690, 330)], fill=(150, 132, 140), outline=INK, width=8); d.polygon([(290, 129), (346, 82), (392, 80), (442, 126), (412, 142), (388, 122), (360, 146), (326, 124)], fill=(252, 252, 252), outline=INK, width=6); d.ellipse((690, 40, 770, 120), fill=(255, 222, 110), outline=INK, width=6)
    d.polygon([(-10, 330), (200, 270), (460, 300), (700, 262), (w + 10, 300), (w + 10, 400), (-10, 400)], fill=(112, 164, 96), outline=INK, width=7); d.rectangle((-5, 390, w + 5, h + 5), fill=(56, 140, 176), outline=INK, width=7); [d.arc((X + 14 * math.sin(t * 2 + X), Y, X + 70 + 14 * math.sin(t * 2 + X), Y + 18), 200, 340, fill=(200, 230, 238), width=5) for X, Y in ((40, 410), (240, 440), (470, 412), (650, 446), (740, 408))]
    d.rectangle((420, 210, 700, 372), fill=(250, 240, 222), outline=INK, width=8); d.polygon([(404, 212), (440, 172), (680, 172), (716, 212)], fill=(200, 92, 60), outline=INK, width=7); [d.rounded_rectangle((x, y, x + 30, y + 42), 12, fill=(112, 150, 172), outline=INK, width=5) for x in range(444, 680, 48) for y in (226, 286)]; d.rectangle((540, 330, 580, 372), fill=(120, 78, 54), outline=INK, width=5); tag(im, 560, 176, "Hotel Taoro", 1); d = ImageDraw.Draw(im)
    for x, y in ((120, 380), (250, 386), (760, 380)):
        d.line((x, y, x + 12, y - 110), fill=INK, width=22); d.line((x, y, x + 12, y - 110), fill=(150, 104, 66), width=12); [(d.line((x + 12, y - 110, x + 12 + 62 * math.cos(a), y - 110 + 40 * math.sin(a) + 5 * math.sin(t * 2)), fill=INK, width=17), d.line((x + 12, y - 110, x + 12 + 60 * math.cos(a), y - 110 + 38 * math.sin(a) + 5 * math.sin(t * 2)), fill=(58, 128, 72), width=9)) for a in (-2.7, -2.0, -1.1, -.4, .35, 2.8)]
    if it.get("text"): tag(im, w // 2, 460, it["text"], ease((t - .5) / .3))
    return im


def maquina100(it, t, w, h):
    im = grad(w, h, (92, 70, 84), (66, 50, 66)).copy(); d = ImageDraw.Draw(im); L = it.get("lineas", ["Capítulo uno"]); T = sum(map(len, L)); n = int(T * min(1, max(0, (t - .3) / 2.2))); up = 150 * min(1, max(0, (t - .3) / 2.2)); y0 = 200 - up; d.rectangle((250, y0, 590, 300), fill=(252, 248, 236), outline=INK, width=7)
    for i, s in enumerate(L): m = max(0, min(len(s), n - sum(map(len, L[:i])))); d.text((420, y0 + 42 + i * 44), s[:m], font=F(29, "Bold"), fill=(60, 52, 60), anchor="mm")
    d.rectangle((-5, 420, w + 5, h + 5), fill=(142, 98, 70), outline=INK, width=7); d.rounded_rectangle((190, 236, 650, 284), 22, fill=(44, 44, 54), outline=INK, width=8); [d.ellipse((x - 26, 234, x + 26, 286), fill=(110, 112, 126), outline=INK, width=7) for x in (184, 656)]; d.polygon([(230, 284), (610, 284), (690, 436), (150, 436)], fill=(62, 84, 92), outline=INK, width=9)
    for f in range(3):
        for i in range(9): x = 232 + i * 46 - f * 10 + f * i * 2.4; y = 320 + f * 36; p = 5 if int(t * 11) % 27 == f * 9 + i else 0; d.ellipse((x - 15, y - 13 + p, x + 15, y + 13 + p), fill=(248, 244, 232), outline=INK, width=5)
    if it.get("text"): tag(im, w // 2, 466, it["text"], ease((t - .5) / .3))
    return im


es.SC.update(butan100=butan100, bolido100=bolido100, fabrica100=fabrica100, teide100=teide100, maquina100=maquina100)
