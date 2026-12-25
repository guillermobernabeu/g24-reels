"""Sexta tanda de escenas dibujadas para el motor v7; se registran solas en escenas.SC.

laboratorio  matraces, plantas y un bidón que se llena   {"who", "sello", "text", "agua": bool}
hotel        hotel cortado por una frontera              {"a": "fr", "b": "ch", "foco": None|"cama"|"escalera", "who", "text"}
selva        soldado escondido entre las hojas           {"who", "folletos": bool, "text"}
refresco     cinta de fábrica con botellas y cajas       {"color": (r,g,b), "vacia": bool, "ingredientes": [..], "text"}
fichas       monedas de plástico de formas distintas     {"text"}
tregua       tierra de nadie nevada, de noche o de día  {"fase": "canto|regalos|balon", "a", "b", "text"}
kuriles      cuatro islas entre dos banderas             {"dos": bool, "text"}
"""
import functools, math
from PIL import Image, ImageDraw

import escenas as es
import escenas2 as e2
import munecos as mu
from engine3 import F, ease, RED
from escenas import INK, S, grad, sello, tag, waves
from escenas2 import bandera


def _tr(s, d):
    p = lambda P, c, wd=6: d.polygon([(x * s, y * s) for x, y in P], fill=c, outline=INK, width=int(wd * s))
    R = lambda a, b, c, e, col, wd=6: d.rectangle((a * s, b * s, c * s, e * s), fill=col, outline=INK, width=int(wd * s))
    E = lambda x, y, r, q, col, wd=5: d.ellipse(((x - r) * s, (y - q) * s, (x + r) * s, (y + q) * s), fill=col, outline=INK, width=int(wd * s))
    return p, R, E


@functools.lru_cache(None)
def _lab(w, h):
    im = grad(w, h, (92, 112, 116), (146, 158, 146)).copy()

    def f(d, s):
        p, R, E = _tr(s, d)
        R(500, 40, 780, 200, (168, 208, 226)); d.line((640 * s, 40 * s, 640 * s, 200 * s), fill=INK, width=int(6 * s))
        R(30, 90, 250, 108, (128, 86, 56)); R(30, 180, 250, 198, (128, 86, 56))
        for i, c in enumerate(((196, 90, 70), (90, 140, 90), (214, 176, 84), (110, 120, 170))):
            R(44 + i * 50, 46, 80 + i * 50, 90, c, 4); R(44 + i * 50, 136, 80 + i * 50, 180, (c[1], c[2], c[0]), 4)
        R(-10, 400, w + 10, 430, (150, 100, 64)); R(-10, 430, w + 10, h + 10, (112, 72, 46))
    l = S(w, h, f); im.paste(l, (0, 0), l)
    return im


@functools.lru_cache(None)
def _vidrio():
    def f(d, s):
        p, R, E = _tr(s, d)
        p([(60, 10), (100, 10), (100, 90), (150, 210), (10, 210), (60, 90)], (214, 236, 240))
        p([(46, 130), (114, 130), (144, 204), (16, 204)], (96, 176, 96), 3)
        R(52, 4, 108, 20, (236, 246, 248), 4)
    return S(160, 220, f)


def laboratorio(it, t, w, h):
    im = _lab(w, h).copy()
    if it.get("who"):
        mu.draw(im, it["who"], 180, h + 6, h * .9, t + .3, gest="senala" if t % 4 < 2.4 else "brazos", talk=t % 3 < 1.9, seed=1)
    v = _vidrio(); im.paste(v, (350, 196), v)
    d = ImageDraw.Draw(im)
    for i in range(6):                                        # burbujas
        a = (t * .7 + i / 6) % 1
        x, y, r = 430 + 22 * math.sin(i * 2 + t * 3), 380 - 180 * a, 5 + 7 * a
        d.ellipse((x - r, y - r, x + r, y + r), outline=(240, 255, 240), width=4)
    d.line([(430, 200), (430, 160), (590, 160), (620, 214)], fill=INK, width=16, joint="curve"); d.line([(430, 200), (430, 160), (590, 160), (620, 212)], fill=(200, 226, 232), width=7, joint="curve")
    y = 216 + (t * 150) % 60                                  # gotas al bidón
    d.ellipse((614, y, 628, y + 18), fill=(236, 186, 60), outline=INK, width=3)
    d.rounded_rectangle((536, 268, 708, 404), 14, fill=(188, 52, 48), outline=INK, width=7); d.rectangle((590, 246, 656, 272), fill=(150, 40, 38), outline=INK, width=6)
    d.text((622, 336), "GASOLINA", font=F(27, "Black"), fill=(255, 244, 224), anchor="mm")
    for i, x in enumerate((728, 762, 796)):                   # plantas
        b = 5 * math.sin(t * 2 + i)
        d.line((x, 402, x + b, 330), fill=(48, 106, 52), width=7)
        for k in (-1, 1): d.ellipse((x + b + k * 14 - 13, 322 + 10 * i, x + b + k * 14 + 13, 344 + 10 * i), fill=(92, 164, 80), outline=INK, width=4)
    if it.get("sello"):
        sello(im, it["sello"], 590, 120, (t - it.get("sello_t", 1.2)) / .2, (206, 26, 34), -7, 40, 330)
    if it.get("text"): tag(im, 560, h - 56, it["text"], ease((t - .7) / .3))
    return im


@functools.lru_cache(None)
def _hot(w, h):
    im = grad(w, h, (142, 188, 224), (226, 236, 236)).copy()

    def f(d, s):
        p, R, E = _tr(s, d)
        p([(-10, 330), (130, 130), (260, 300), (560, 110), (700, 280), (w + 10, 170), (w + 10, 440), (-10, 440)], (112, 146, 118), 5)
        R(-10, 440, w + 10, h + 10, (128, 160, 96))
        R(130, 150, 690, 462, (244, 226, 190)); p([(96, 156), (200, 54), (620, 54), (724, 156)], (134, 74, 56))
        R(130, 296, 690, 314, (134, 90, 60), 5)
        for i in range(8):                                    # escalera de Francia a Suiza
            R(320 + i * 24, 442 - i * 18, 344 + i * 24, 462, (180, 126, 82), 3)
        R(170, 236, 330, 282, (236, 240, 246)); R(156, 196, 174, 296, (150, 94, 58)); R(176, 214, 226, 240, (255, 255, 255), 4); R(230, 226, 334, 284, (92, 126, 176), 4)
        R(420, 236, 580, 282, (236, 240, 246)); R(578, 196, 596, 296, (150, 94, 58)); R(526, 214, 576, 240, (255, 255, 255), 4); R(416, 226, 522, 284, (92, 126, 176), 4)
        R(170, 372, 290, 462, (150, 94, 58)); R(156, 358, 304, 378, (196, 138, 90), 5)
        R(590, 360, 654, 462, (150, 94, 58))
    l = S(w, h, f); im.paste(l, (0, 0), l)
    return im


def hotel(it, t, w, h):
    im = _hot(w, h).copy(); d = ImageDraw.Draw(im)
    k = ease((t - .3) / .9); X = 470
    for y in range(40, int(40 + 430 * k), 26):
        d.line((X, y, X, min(y + 16, 470)), fill=RED, width=9)
    d.text((384, 100), "HOTEL", font=F(34, "Black"), fill=(255, 238, 206), anchor="mm")
    bandera(im, it.get("a", "fr"), 66, 300, 100, t); bandera(im, it.get("b", "ch"), 716, 300, 86, t + .4)
    if it.get("foco") == "cama":                              # alguien duerme en la frontera
        a = 3 * math.sin(t * 2)
        d.ellipse((520, 196 + a / 2, 562, 238 + a / 2), fill=(240, 196, 164), outline=INK, width=5); d.line((531, 218, 541, 218), fill=INK, width=4); d.line((546, 218, 555, 218), fill=INK, width=4)
        for i in range(3):
            q = (t * .5 + i / 3) % 1
            d.text((580 + 50 * q, 200 - 60 * q), "Z", font=F(int(18 + 18 * q), "Black"), fill=INK, anchor="mm", stroke_width=3, stroke_fill=(255, 255, 255))
    if it.get("who"):
        mu.draw(im, it["who"], 236, h + 4, h * .5, t, gest="duda", talk=t % 3 < 1.4, seed=1)
    if it.get("foco") == "escalera":
        q = mu.spring(t - .8) if t > .8 else 0
        if q > 0:
            r = int(44 * q); cx, cy = 470, 372
            d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=RED, outline=(255, 255, 255), width=6); d.rectangle((cx - r * .62, cy - 9 * q, cx + r * .62, cy + 9 * q), fill=(255, 255, 255))
    if it.get("text"): tag(im, w / 2, h - 52, it["text"], ease((t - .8) / .3))
    return im


@functools.lru_cache(None)
def _sel(w, h):
    im = grad(w, h, (96, 152, 120), (188, 206, 138)).copy()

    def f(d, s):
        p, R, E = _tr(s, d)
        p([(-10, 260), (190, 120), (380, 230), (600, 90), (w + 10, 230), (w + 10, 430), (-10, 430)], (74, 122, 88), 4)
        for x, q in ((60, 26), (330, 20), (560, 24), (760, 30)):
            R(x - q / 2, 60, x + q / 2, 450, (112, 82, 56), 5)
            for a in range(0, 360, 45):
                r = math.radians(a); p([(x, 70), (x + 90 * math.cos(r - .16), 74 + 46 * math.sin(r - .16)), (x + 122 * math.cos(r), 84 + 60 * math.sin(r)), (x + 90 * math.cos(r + .16), 80 + 46 * math.sin(r + .16))], (56, 112 + (a % 90) // 3, 62), 4)
        R(-10, 440, w + 10, h + 10, (92, 104, 56))
    l = S(w, h, f); im.paste(l, (0, 0), l)
    return im


def _hojas(im, t, y0, n, sd):
    d = ImageDraw.Draw(im); W, _ = im.size
    for i in range(n):
        x = (i + .5) * W / n + 14 * math.sin(i * 2.3 + sd); b = 6 * math.sin(t * 1.4 + i + sd)
        H = 90 + 34 * math.sin(i * 1.7 + sd)
        for k in (-1, 0, 1):
            tx, ty = x + k * 46 + b, y0 - H + abs(k) * 26
            d.polygon([(x - 13, y0 + 60), (x + k * 22 - 18, y0 - H * .3), (tx, ty), (x + k * 22 + 18, y0 - H * .3), (x + 13, y0 + 60)], fill=(44 + 10 * k, 104 + 14 * ((i + k) % 3), 54), outline=INK, width=4)


def selva(it, t, w, h):
    im = _sel(w, h).copy()
    _hojas(im, t, 420, 9, 1)
    if it.get("who"):
        x = 410 if not it.get("b") else 260
        mu.draw(im, it["who"], x, h + 20, h * .84, t, gest=it.get("gest", "duda"), talk=bool(it.get("habla")), seed=1)
    if it.get("b"):
        mu.draw(im, it["b"], 580, h + 20, h * .84, t + .5, gest="explica", talk=t % 3 < 2, seed=2)
    d = ImageDraw.Draw(im)
    if it.get("folletos"):                                    # octavillas que caen
        for i in range(9):
            a = (t * .2 + i * .37) % 1; x = (i * 97) % w + 30 * math.sin(t * 2 + i); y = -40 + (h + 60) * a; q = math.sin(t * 3 + i) * .5
            P = [(x + u * math.cos(q) - v * math.sin(q), y + u * math.sin(q) + v * math.cos(q)) for u, v in ((-24, -17), (24, -17), (24, 17), (-24, 17))]
            d.polygon(P, fill=(252, 248, 232), outline=INK, width=4)
    _hojas(im, t, 486, 7, 4)
    if it.get("text"): tag(im, w / 2, 40, it["text"], ease((t - .6) / .3))
    return im


@functools.lru_cache(None)
def _bot(col, vacia):
    def f(d, s):
        p, R, E = _tr(s, d)
        c = (222, 236, 238) if vacia else col
        p([(38, 14), (62, 14), (64, 70), (88, 104), (88, 214), (12, 214), (12, 104), (36, 70)], c)
        R(32, 4, 68, 24, (200, 60, 56), 4); R(16, 128, 84, 176, (255, 248, 230), 4)
        d.line((26 * s, 112 * s, 26 * s, 204 * s), fill=(255, 255, 255), width=int(5 * s))
    return S(100, 220, f)


def refresco(it, t, w, h):
    im = grad(w, h, (196, 208, 208), (232, 226, 208)).copy(); d = ImageDraw.Draw(im)
    for x in range(40, w, 190):
        d.rectangle((x, 40, x + 120, 170), fill=(150, 196, 218), outline=INK, width=6); d.line((x + 60, 40, x + 60, 170), fill=INK, width=5)
    d.rectangle((-10, 420, w + 10, 456), fill=(86, 92, 104), outline=INK, width=6); d.rectangle((-10, 456, w + 10, h + 10), fill=(140, 134, 128), outline=INK, width=5)
    v = 0 if it.get("vacia") else 70
    for i in range(-1, 9):
        x = (i * 110 + t * v) % (9 * 110) - 110
        d.ellipse((x + 40, 426, x + 64, 450), fill=(190, 196, 204), outline=INK, width=4)
        if it.get("vacia") and i % 2: continue
        b = _bot(tuple(it.get("color", (240, 200, 90))), bool(it.get("vacia"))); im.paste(b, (int(x), 206), b)
    if it.get("who"):
        mu.draw(im, it["who"], 170, h + 6, h * .88, t, gest="duda" if it.get("vacia") else "explica", talk=t % 3 < 1.9, seed=1)
    for i, s_ in enumerate(it.get("ingredientes", [])):
        k = ease((t - .5 - i * .8) / .3)
        if k > 0: tag(im, 590, 60 + i * 62, s_, k)
    if it.get("sello"): sello(im, it["sello"], 560, 130, (t - .9) / .2, (206, 26, 34), -6, 40, 330)
    if it.get("text"): tag(im, w / 2 + 100, h - 56, it["text"], ease((t - .8) / .3))
    return im


def fichas(it, t, w, h):
    im = grad(w, h, (62, 92, 82), (98, 134, 112)).copy(); d = ImageDraw.Draw(im)
    for i, (n, sd, c) in enumerate((("1", 0, (222, 184, 74)), ("3", 4, (92, 166, 104)), ("5", 5, (86, 134, 206)), ("10", 6, (214, 92, 84)))):
        k = mu.spring(t - .2 - i * .35) if t > .2 + i * .35 else 0
        if k <= 0: continue
        cx, cy, r = 130 + i * 187, 250 + 10 * math.sin(t * 2 + i), 84 * k
        for o, q, col in ((8, r, INK), (0, r, c), (0, r * .78, tuple(min(255, v + 34) for v in c))):
            if sd: d.polygon([(cx + q * math.cos(2 * math.pi * j / sd - math.pi / 2 + (math.pi / 4 if sd == 4 else 0)), cy + o + q * math.sin(2 * math.pi * j / sd - math.pi / 2 + (math.pi / 4 if sd == 4 else 0))) for j in range(sd)], fill=col, outline=INK, width=6)
            else: d.ellipse((cx - q, cy + o - q, cx + q, cy + o + q), fill=col, outline=INK, width=6)
        d.text((cx, cy), n, font=F(max(8, int(58 * k)), "Black"), fill=INK, anchor="mm")
        if k > .8: d.text((cx, cy + 118), "RUBLO" if n == "1" else "RUBLOS", font=F(24, "Black"), fill=(244, 240, 220), anchor="mm")
    if it.get("text"): tag(im, w / 2, 60, it["text"], ease((t - 1.4) / .3))
    return im


def kuriles(it, t, w, h):
    im = grad(w, h, (164, 200, 222), (222, 234, 236)).copy(); d = ImageDraw.Draw(im)
    d.rectangle((0, 150, w, h), fill=(58, 118, 156)); waves(im, 160, t, (74, 138, 176, 255), 5, 1, 190)
    I = [("HABOMAI", 190, 392, 44, 16), ("SHIKOTAN", 330, 330, 58, 22), ("KUNASHIR", 330, 236, 96, 24), ("ITURUP", 580, 196, 130, 26)]
    d.polygon([(-10, 220), (70, 230), (120, 290), (84, 380), (110, 440), (40, h + 10), (-10, h + 10)], fill=(196, 176, 126), outline=INK, width=6)
    for i, (n, x, y, a, b) in enumerate(I):
        k = ease((t - .3 - i * .3) / .3)
        if k <= 0: continue
        c = (240, 206, 90) if it.get("dos") and i < 2 and t > 1.6 else (112, 156, 98)
        d.polygon([(x - a * k, y + b * .4), (x - a * .5, y - b * k), (x - a * .1, y - b * .5), (x + a * .4, y - b * 1.3 * k), (x + a * k, y), (x + a * .5, y + b * k), (x - a * .4, y + b * k)], fill=c, outline=INK, width=6)
        d.text((x, y + b + 20), n, font=F(23, "Black"), fill=(255, 255, 255), anchor="mm", stroke_width=4, stroke_fill=INK)
    bandera(im, "jp", 24, 330, 84, t); bandera(im, "ru", 690, 190, 90, t + .5)
    if it.get("barco", True):
        x = 520 + 60 * math.sin(t * .5); y = 400 + 4 * math.sin(t * 2)
        d.polygon([(x - 70, y), (x + 80, y), (x + 56, y + 34), (x - 52, y + 34)], fill=(200, 60, 56), outline=INK, width=6); d.rectangle((x - 34, y - 34, x + 14, y), fill=(250, 246, 236), outline=INK, width=5)
    waves(im, 446, t, (40, 96, 134, 245), 7, 1.4, 160, 1)
    if it.get("text"): tag(im, w / 2, 48, it["text"], ease((t - .8) / .3))
    return im


@functools.lru_cache(None)
def _nadie(w, h, dia):
    im = grad(w, h, (150, 184, 212) if dia else (16, 22, 52), (232, 238, 242) if dia else (70, 78, 124)).copy()

    def f(d, s):
        p, R, E = _tr(s, d)
        if not dia:
            for i in range(60):
                x, y = (i * i * 137 + i * 61) % w, (i * i * 53 + i * 29) % 230; r = 1.5 + i % 3 * .7
                d.ellipse(((x - r) * s, (y - r) * s, (x + r) * s, (y + r) * s), fill=(246, 240, 214))
        c = (244, 248, 252) if dia else (190, 204, 232)
        p([(-10, 300), (160, 262), (420, 292), (660, 256), (w + 10, 290), (w + 10, h + 10), (-10, h + 10)], c)
        for x in (300, 420, 540):                             # estacas y alambre
            d.line((x * s, 262 * s, (x + 6) * s, 326 * s), fill=INK, width=int(9 * s))
        d.line([(230 * s, 296 * s), (300 * s, 278 * s), (420 * s, 290 * s), (540 * s, 276 * s), (620 * s, 296 * s)], fill=(90, 84, 92), width=int(4 * s))
        for x0 in (-20, 620):                                 # sacos terreros
            for j in range(3):
                for i in range(4 - j):
                    x = x0 + i * 64 + j * 32; y = 352 - j * 30
                    d.rounded_rectangle((x * s, y * s, (x + 66) * s, (y + 34) * s), int(14 * s), fill=(176, 152, 112) if dia else (120, 108, 104), outline=INK, width=int(5 * s))
        d.line((0, 386 * s, w * s, 386 * s), fill=(206, 216, 228) if dia else (160, 176, 210), width=int(5 * s))
    l = S(w, h, f); im.paste(l, (0, 0), l)
    return im


def tregua(it, t, w, h):
    fase = it.get("fase", "canto"); im = _nadie(w, h, fase != "canto").copy(); d = ImageDraw.Draw(im)
    if fase == "canto":                                       # arbolitos con velas sobre las trincheras
        for x in (36, 128, 690, 790):
            for j in range(3): d.polygon([(x - 36 + j * 8, 292 - j * 26), (x, 246 - j * 26), (x + 36 - j * 8, 292 - j * 26)], fill=(40, 96, 68), outline=INK, width=4)
            for k, (a, b) in enumerate(((-20, 284), (14, 272), (-8, 248), (10, 228))):
                r = 5 + 2 * math.sin(t * 6 + k + x); d.ellipse((x + a - r, b - r, x + a + r, b + r), fill=(255, 216, 96), outline=(210, 120, 40), width=2)
    n = it.get("a", "soldado_uk14"), it.get("b", "soldado_de14")
    g = {"canto": ("brazos", "explica"), "regalos": ("senala", "senala"), "balon": ("brazos", "saluda")}[fase]
    if n[0]: mu.draw(im, n[0], 226, h + 8, h * .82, t + .3, gest=g[0], talk=t % 3 < 2, seed=1)
    if n[1]: mu.draw(im, n[1], 614, h + 8, h * .82, t + .1, gest=g[1], talk=t % 3 > 1, seed=2)
    d = ImageDraw.Draw(im)
    if fase == "canto":
        for i in range(5):                                    # notas musicales
            a = (t * .28 + i / 5) % 1; x = 300 + i * 60 + 16 * math.sin(t * 2 + i); y = 260 - 210 * a
            d.ellipse((x - 12, y - 8, x + 8, y + 8), fill=(255, 232, 150), outline=INK, width=3); d.line((x + 7, y, x + 7, y - 38), fill=(255, 232, 150), width=6); d.line((x + 7, y - 38, x + 24, y - 28), fill=(255, 232, 150), width=6)
    elif fase == "regalos":                                   # el regalo va y viene
        u = .5 - .5 * math.cos(t * 1.6); x = 340 + 160 * u; y = 350 - 40 * math.sin(math.pi * u)
        d.rectangle((x - 34, y - 28, x + 34, y + 30), fill=(200, 52, 56), outline=INK, width=6); d.rectangle((x - 7, y - 28, x + 7, y + 30), fill=(250, 220, 120)); d.ellipse((x - 26, y - 50, x, y - 26), fill=(250, 220, 120), outline=INK, width=4); d.ellipse((x, y - 50, x + 26, y - 26), fill=(250, 220, 120), outline=INK, width=4)
    else:
        u = .5 - .5 * math.cos(t * 2.2); x = 320 + 200 * u; y = 456 - 110 * abs(math.sin(t * 2.2)); r = 26
        d.ellipse((320 + 200 * u - 24, 470, 320 + 200 * u + 24, 482), fill=(190, 202, 216)); d.ellipse((x - r, y - r, x + r, y + r), fill=(164, 100, 58), outline=INK, width=6); d.arc((x - r + 6, y - r - 10, x + r - 6, y + 8), 20, 160, fill=INK, width=4); d.arc((x - r + 6, y - 8, x + r - 6, y + r + 10), 200, 340, fill=INK, width=4)
    for i in range(36):
        x = (i * 97 + 22 * math.sin(t + i) - t * 20) % w; y = (i * 61 + t * (46 + i % 5 * 12)) % h; r = 3 + i % 2; d.ellipse((x - r, y - r, x + r, y + r), fill=(255, 255, 255))
    if it.get("text"): tag(im, w / 2, 40, it["text"], ease((t - .7) / .3))
    return im


for _n in ("tregua", "laboratorio", "hotel", "selva", "refresco", "fichas", "kuriles"):
    es.SC[_n] = globals()[_n]
