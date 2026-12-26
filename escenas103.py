"""Centésima tercera tanda de escenas dibujadas para el motor v7; se registran solas en escenas.SC.

trono103     trono vacío con telarañas y una corona que espera encima; con «anos», un contador que sube       {"anos": int, "text"}
futbolin103  futbolín visto de frente, con las barras que giran y la bola que corre; muletas apoyadas al lado  {"muletas": bool, "text"}
venta103     tres islas que cambian de bandera y un saco de monedas que cruza al otro lado                    {"a", "b", "precio", "text"}
"""
import math
from PIL import ImageDraw

import escenas as es
from engine3 import F, ease, RED
from escenas import INK, grad, tag
from escenas2 import _flag

ORO = (250, 206, 100)


def trono103(it, t, w, h):
    im = grad(w, h, (96, 56, 66), (62, 38, 48)).copy(); d = ImageDraw.Draw(im); [d.polygon([(x, -5), (x + 80, -5), (x + 60, 200), (x + 78, 400), (x + 2, 400), (x + 20, 200)], fill=(134, 44, 58), outline=INK, width=6) for x in (20, 110, 650, 740)]; d.rectangle((-5, 396, w + 5, h + 5), fill=(116, 92, 84), outline=INK, width=7); d.polygon([(300, 396), (540, 396), (620, h + 5), (220, h + 5)], fill=(178, 42, 52), outline=INK, width=6)
    d.rectangle((286, 380, 554, 410), fill=(150, 112, 74), outline=INK, width=7); d.rounded_rectangle((330, 86, 510, 380), 30, fill=ORO, outline=INK, width=9); d.rounded_rectangle((354, 112, 486, 270), 20, fill=(178, 42, 52), outline=INK, width=6); [d.ellipse((x - 5, y - 5, x + 5, y + 5), fill=ORO, outline=INK, width=2) for x in (390, 420, 450) for y in (150, 190, 230)]; d.rounded_rectangle((316, 268, 524, 318), 16, fill=(196, 52, 62), outline=INK, width=8)
    [(d.rounded_rectangle((x - 17, 230, x + 17, 382), 10, fill=ORO, outline=INK, width=7), d.ellipse((x - 20, 206, x + 20, 246), fill=ORO, outline=INK, width=6)) for x in (314, 526)]; [d.ellipse((x - 15, 62, x + 15, 92), fill=ORO, outline=INK, width=6) for x in (344, 496)]
    y = 236 + 5 * math.sin(t * 2); d.polygon([(378, y + 30), (366, y - 26), (394, y - 2), (420, y - 40), (446, y - 2), (474, y - 26), (462, y + 30)], fill=(255, 224, 120), outline=INK, width=7); [d.ellipse((x - 7, Y + y - 7, x + 7, Y + y + 7), fill=RED, outline=INK, width=3) for x, Y in ((366, -28), (420, -42), (474, -28))]
    X, Y, c = 510, 90, (226, 222, 226); [d.line((X, Y, X + 104 * math.cos(a), Y + 104 * math.sin(a)), fill=c, width=3) for a in (.15, .55, .95, 1.35)]; [d.line([(X + r * math.cos(a), Y + r * math.sin(a)) for a in (.15, .35, .55, .75, .95, 1.15, 1.35)], fill=c, width=3) for r in (36, 66, 94)]; s = 150 + 26 * math.sin(t * 1.3); d.line((574, 150, 574, s + 60), fill=c, width=3); d.ellipse((562, s + 56, 586, s + 82), fill=INK); [d.line((574, s + 68, 574 + v * 20, s + 56 + q), fill=INK, width=4) for v in (-1, 1) for q in (0, 12, 24)]
    if it.get("anos"): n = int(it["anos"] * ease((t - .5) / 1.8)); d.rounded_rectangle((36, 170, 250, 316), 18, fill=(252, 246, 232), outline=INK, width=8); d.text((143, 226), str(n), font=F(84, "Black"), fill=RED, anchor="mm"); d.text((143, 288), "AÑOS", font=F(30, "Black"), fill=INK, anchor="mm")
    if it.get("text"): tag(im, w // 2, 460, it["text"], ease((t - .5) / .3))
    return im


def futbolin103(it, t, w, h):
    im = grad(w, h, (214, 226, 226), (232, 226, 208)).copy(); d = ImageDraw.Draw(im); d.rectangle((-5, 400, w + 5, h + 5), fill=(166, 134, 104), outline=INK, width=7); [(d.rectangle((x, 60, x + 110, 170), fill=(170, 208, 226), outline=INK, width=7), d.line((x + 55, 60, x + 55, 170), fill=INK, width=5)) for x in (40, 690)]
    [d.polygon([(x, 330), (x + 40, 330), (x + 30, 446), (x + 8, 446)], fill=(122, 78, 52), outline=INK, width=7) for x in (170, 630)]; d.polygon([(190, 180), (650, 180), (730, 320), (110, 320)], fill=(92, 164, 98), outline=INK, width=9); d.line((420, 180, 420, 320), fill=(240, 250, 240), width=5); d.ellipse((366, 224, 474, 276), outline=(240, 250, 240), width=5)
    bx = 420 + 210 * math.sin(t * 2.1); by = 250 + 44 * math.sin(t * 3.7); d.ellipse((bx - 11, by - 9, bx + 11, by + 11), fill=(250, 250, 250), outline=INK, width=4)
    for i, (x, n, c) in enumerate(((210, 2, (206, 62, 62)), (300, 3, (60, 96, 170)), (385, 4, (206, 62, 62)), (470, 4, (60, 96, 170)), (555, 3, (206, 62, 62)), (640, 2, (60, 96, 170)))):
        j = 14 * math.sin(t * 2.6 + i * 1.3); sx = (x - 420) * .17; d.line((x - sx * .6, 150, x + sx * .9, 356), fill=(196, 202, 210), width=9); d.line((x - sx * .6 - 4, 150, x + sx * .9 - 4, 356), fill=INK, width=3); d.rounded_rectangle((x + sx * .9 - 11, 350, x + sx * .9 + 11, 392), 7, fill=(40, 40, 48), outline=INK, width=4)
        for q in range(n): y = 250 + (q - (n - 1) / 2) * 34 + j; a = 9 * math.sin(t * 6 + i); u = x + sx * (y - 250) / 105; d.rounded_rectangle((u - 9, y - 16, u + 9, y + 10), 4, fill=c, outline=INK, width=3); d.ellipse((u - 7, y - 27, u + 7, y - 13), fill=(238, 194, 158), outline=INK, width=3); d.line((u, y + 9, u + a, y + 18), fill=INK, width=6)
    d.polygon([(110, 320), (730, 320), (724, 364), (116, 364)], fill=(150, 98, 64), outline=INK, width=8)
    if it.get("muletas"): [(d.line((x, 446, x + 34, 200), fill=INK, width=15), d.line((x, 446, x + 34, 200), fill=(206, 160, 110), width=7), d.line((x + 10, 196, x + 60, 204), fill=INK, width=17), d.line((x + 6, 330, x + 34, 334), fill=INK, width=9)) for x in (28, 66)]
    if it.get("text"): tag(im, w // 2 + 20, 462, it["text"], ease((t - .5) / .3))
    return im


def venta103(it, t, w, h):
    im = grad(w, h, (132, 206, 226), (52, 150, 186)).copy(); d = ImageDraw.Draw(im); [d.arc((x + 10 * math.sin(t * 2 + x), y, x + 60 + 10 * math.sin(t * 2 + x), y + 14), 200, 340, fill=(214, 240, 244), width=5) for x, y in ((40, 60), (330, 40), (690, 90), (60, 400), (400, 350), (720, 330), (250, 200))]; k = ease((t - 1.3) / 1.0)
    for i, (x, y, r) in enumerate(((170, 200, 92), (420, 150, 74), (640, 230, 100))):
        d.ellipse((x - r, y - r * .42, x + r, y + r * .42), fill=(248, 226, 170), outline=INK, width=7); d.pieslice((x - r * .78, y - r * .62, x + r * .78, y + r * .4), 180, 360, fill=(98, 172, 100), outline=INK, width=6); d.line((x, y - r * .5, x, y - r * .5 - 100), fill=INK, width=8); up = k < .5; q = abs(1 - 2 * k); g = _flag(it.get("a", "dk") if up else it.get("b", "us"), 84, 56); Y = int(y - r * .5 - 100 + (1 - q) * 46); im.paste(g, (int(x), Y), g if g.mode == "RGBA" else None); d = ImageDraw.Draw(im); d.rectangle((x, Y, x + g.width, Y + g.height), outline=INK, width=5)
    u = ease((t - .5) / 1.8); X, Y = 730 - 560 * u, 372 - 40 * math.sin(math.pi * u); d.polygon([(X - 26, Y - 42), (X + 26, Y - 42), (X + 58, Y + 44), (X - 58, Y + 44)], fill=(196, 146, 92), outline=INK, width=8); d.polygon([(X - 26, Y - 42), (X - 38, Y - 66), (X + 38, Y - 66), (X + 26, Y - 42)], fill=(214, 166, 110), outline=INK, width=6); d.text((X, Y + 8), "$", font=F(58, "Black"), fill=INK, anchor="mm"); [d.ellipse((X + a - 14, Y + 32 - b, X + a + 14, Y + 56 - b), fill=ORO, outline=INK, width=5) for a, b in ((-76, 0), (-56, 16), (76, 0), (58, 18))]
    if it.get("precio"): tag(im, w // 2, 300, it["precio"], ease((t - .9) / .3))
    if it.get("text"): tag(im, w // 2, 460, it["text"], ease((t - .5) / .3))
    return im


es.SC.update(trono103=trono103, futbolin103=futbolin103, venta103=venta103)
