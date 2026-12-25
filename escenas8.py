"""Octava tanda de escenas dibujadas para el motor v7; se registran solas en escenas.SC.

calendario  hojas que caen y se saltan un día        {"dias": ["29", "31"], "mes", "text"}
cerdo       cerdo que se come las patatas            {"who", "text"}
volcan      isla volcánica que sale o se hunde       {"fase": "sale|banderas|hunde", "flags", "text"}
trafico     coches que cambian de carril             {"cambia": segundo, "text"}
benidorm    playa con sombrillas y torres            {"torres": bool, "tendedero": bool, "who", "text"}
reparto     sacos de dinero para unos y no para otros {"flags", "no", "text"}
"""
import functools, math
from PIL import Image, ImageDraw

import escenas as es
import munecos as mu
from engine3 import F, ease, RED
from escenas import INK, S, grad, sello, tag, waves
from escenas2 import bandera
from escenas6 import _tr
from escenas7 import _auto, COL


def calendario(it, t, w, h):
    im = grad(w, h, (36, 116, 146), (120, 196, 196)).copy(); d = ImageDraw.Draw(im)
    for x, sg in ((60, 1), (780, -1)):                        # palmeras
        d.line([(x, h), (x + sg * 14, 330), (x + sg * 34, 210)], fill=INK, width=26, joint="curve"); d.line([(x, h), (x + sg * 14, 330), (x + sg * 34, 210)], fill=(150, 106, 66), width=16, joint="curve")
        for a in range(0, 360, 60):
            r = math.radians(a + 5 * math.sin(t * 1.4)); X, Y = x + sg * 34, 206
            d.polygon([(X, Y), (X + 70 * math.cos(r - .2), Y + 40 * math.sin(r - .2)), (X + 100 * math.cos(r), Y + 62 * math.sin(r) + 14), (X + 70 * math.cos(r + .2), Y + 48 * math.sin(r + .2))], fill=(64, 142, 84), outline=INK, width=4)
    a, b = it.get("dias", ["29", "31"])

    def hoja(n, tach=False, mes=None):
        l = Image.new("RGBA", (300, 330)); e = ImageDraw.Draw(l)
        e.rounded_rectangle((6, 6, 294, 324), 16, fill=(252, 250, 244), outline=INK, width=8); e.rounded_rectangle((6, 6, 294, 84), 16, fill=RED, outline=INK, width=8)
        e.text((150, 46), mes or it.get("mes", "DICIEMBRE"), font=F(34, "Black"), fill=(255, 255, 255), anchor="mm"); e.text((150, 204), n, font=F(150, "Black"), fill=(150, 146, 150) if tach else INK, anchor="mm")
        if tach: e.line((50, 120, 250, 290), fill=RED, width=18); e.line((250, 120, 50, 290), fill=RED, width=18)
        return l
    L = [hoja(a), hoja(str(int(a) + 1), True), hoja(b)] if int(b) > int(a) else [hoja(a), hoja(b, mes=it.get("mes2", "ENERO"))]
    im.paste(L[-1], (270, 90), L[-1])
    for i in range(len(L) - 2, -1, -1):                       # cada hoja se arranca
        t0 = 1.0 + i * 1.1; u = (t - t0) / .7
        if u >= 1: continue
        l = L[i]; u = max(0, u)
        if u > 0: l = l.rotate(-50 * u, Image.BICUBIC, expand=True)
        im.paste(l, (int(420 + 420 * u * u - l.width / 2), int(255 + 330 * u * u - 80 * u - l.height / 2)), l)
    if it.get("text"): tag(im, w / 2, 40, it["text"], ease((t - .8) / .3))
    return im


@functools.lru_cache(None)
def _huerto(w, h):
    im = grad(w, h, (150, 200, 226), (228, 236, 214)).copy()

    def f(d, s):
        p, R, E = _tr(s, d)
        p([(-10, 260), (180, 170), (400, 250), (650, 150), (w + 10, 240), (w + 10, 330), (-10, 330)], (104, 146, 112), 5)
        for x in (60, 150, 690, 770):
            for j in range(3): p([(x - 40 + j * 9, 292 - j * 34), (x, 226 - j * 34), (x + 40 - j * 9, 292 - j * 34)], (58, 112, 84), 4)
        R(-10, 290, w + 10, h + 10, (128, 92, 62), 5)
        for y in (330, 392, 454):
            d.line((-10 * s, y * s, (w + 10) * s, y * s), fill=(100, 70, 46), width=int(12 * s))
        for x in range(20, w, 130): R(x, 256, x + 16, 330, (176, 132, 86), 4)
        for y in (272, 302): R(-10, y, w + 10, y + 10, (176, 132, 86), 4)
    l = S(w, h, f); im.paste(l, (0, 0), l)
    return im


@functools.lru_cache(None)
def _pig():
    def f(d, s):
        p, R, E = _tr(s, d); c = (242, 170, 168)
        for x in (76, 116, 196, 232): R(x, 128, x + 26, 186, (226, 148, 148), 6)
        E(160, 92, 122, 66, c, 7); E(276, 92, 58, 52, c, 7)
        p([(246, 56), (252, 14), (284, 44)], (226, 148, 148), 6); p([(286, 46), (312, 18), (314, 60)], (226, 148, 148), 6)
        E(322, 104, 24, 22, (252, 196, 192), 6); E(316, 104, 4, 6, INK, 1); E(330, 104, 4, 6, INK, 1); E(286, 78, 6, 7, INK, 1)
        d.arc((14 * s, 60 * s, 54 * s, 100 * s), 40, 350, fill=INK, width=int(7 * s))
    return S(360, 200, f)


def cerdo(it, t, w, h):
    im = _huerto(w, h).copy(); d = ImageDraw.Draw(im); P = _pig()
    for i in range(8):
        x, y = 90 + i * 98, 430 + 18 * (i % 2)
        if it.get("come", True) and 250 < x < 250 + 60 * t: continue
        d.polygon([(x - 20, y - 18), (x - 8, y - 52), (x, y - 20), (x + 12, y - 56), (x + 20, y - 18)], fill=(92, 156, 78), outline=INK, width=4); d.ellipse((x - 22, y - 22, x + 20, y + 12), fill=(204, 162, 104), outline=INK, width=5)
    x = 210 + 26 * t if t < 5 else 340; y = 262 + 5 * abs(math.sin(t * 5)); r = P.rotate(-4 * abs(math.sin(t * 5)), Image.BICUBIC, expand=True)
    im.paste(r, (int(x), int(y)), r)
    if it.get("who"): mu.draw(im, it["who"], 700, h + 6, h * .86, t, gest="brazos", mouth="o" if t % 1.4 < .8 else "a", seed=1)
    if it.get("text"): tag(im, w / 2 - (80 if it.get("who") else 0), 40, it["text"], ease((t - .7) / .3))
    return im


def volcan(it, t, w, h):
    fase = it.get("fase", "sale"); im = grad(w, h, (132, 178, 208), (240, 226, 200)).copy(); waves(im, 270, t, (68, 134, 170, 255), 6, 1.1, 180)
    k = {"sale": ease(t / 2.4), "banderas": 1, "hunde": 1 - ease((t - .4) / 3.2)}[fase]; y0 = 380 + 230 * (1 - k)
    if fase != "banderas":
        l = Image.new("RGBA", (w, h)); e = ImageDraw.Draw(l)
        for i in range(12):
            a = (t * .35 + i / 12) % 1; r = 22 + 74 * a; x = 420 + 80 * a * math.sin(i * 2.1) + 30 * a; y = y0 - 170 - 260 * a
            e.ellipse((x - r, y - r, x + r, y + r), fill=(96, 92, 100, int(200 * (1 - a) * (1 if fase == "sale" else k))))
        im.paste(l, (0, 0), l)
    d = ImageDraw.Draw(im)
    d.polygon([(170, y0 + 30), (250, y0 - 50), (340, y0 - 100), (386, y0 - 170), (410, y0 - 152), (436, y0 - 152), (460, y0 - 172), (510, y0 - 96), (600, y0 - 44), (690, y0 + 30)], fill=(88, 76, 82), outline=INK, width=8)
    if fase == "sale" and k > .6:
        for i in range(7):
            a = (t * .9 + i / 7) % 1; x = 424 + (i - 3) * 60 * a; y = y0 - 160 - 190 * a + 260 * a * a; d.ellipse((x - 8, y - 8, x + 8, y + 8), fill=(255, 128, 50), outline=INK, width=3)
        d.polygon([(400, y0 - 154), (446, y0 - 154), (440, y0 - 100), (424, y0 - 70), (412, y0 - 108)], fill=(255, 128, 50), outline=INK, width=5)
    if fase in ("banderas", "hunde"):
        for i, (f_, x, y) in enumerate(zip(it.get("flags", ["gb", "fr", "it", "es"]), (250, 346, 486, 580), (-40, -96, -104, -44))):
            q = ease((t - .3 - i * .6) / .4) if fase == "banderas" else 1
            if q > 0: bandera(im, f_, x, y0 + y, 78, t + i, q)
    waves(im, 392, t, (48, 108, 148, 250), 9, 1.5, 150, 1); ImageDraw.Draw(im).rectangle((0, 470, w, h), fill=(48, 108, 148))
    if it.get("text"): tag(im, w / 2, h - 50, it["text"], ease((t - .8) / .3))
    return im


def trafico(it, t, w, h):
    im = grad(w, h, (156, 196, 222), (234, 236, 226)).copy(); d = ImageDraw.Draw(im)
    for i, (x, hh, c) in enumerate(((20, 170, (206, 120, 90)), (150, 210, (232, 190, 110)), (290, 160, (150, 176, 190)), (420, 220, (214, 150, 120)), (560, 180, (240, 214, 160)), (700, 200, (176, 110, 96)))):
        d.rectangle((x, 250 - hh, x + 122, 250), fill=c, outline=INK, width=5); d.polygon([(x - 6, 250 - hh), (x + 61, 212 - hh), (x + 128, 250 - hh)], fill=(112, 76, 72), outline=INK, width=5)
        for r in range(int(hh // 56)):
            for q in range(3): d.rectangle((x + 18 + q * 34, 264 - hh + r * 52, x + 38 + q * 34, 292 - hh + r * 52), fill=(244, 240, 214), outline=INK, width=3)
    d.rectangle((-10, 250, w + 10, h + 10), fill=(104, 104, 114), outline=INK, width=6)
    for i in range(9): x = (i * 120) - 60; d.rectangle((x, 372, x + 66, 382), fill=(250, 246, 226))
    c = it.get("cambia"); k = ease((t - c) / 1.2) if c is not None else (1 if it.get("lado") == "der" else 0)

    # dos coches por carril: el de arriba y el de abajo se cruzan
    A = [(((i * 420 + t * 120) % 1260) - 330, 262 + 122 * k, COL[i]) for i in range(3)]; B = [(((i * 420 + 200 + t * 120) % 1260) - 330, 0, COL[i + 1]) for i in range(3)]
    for x, y, col in sorted(A, key=lambda q: q[1]) if k < .5 else []: _auto(im, x, y, t, col, .62)

    from escenas7 import _coche
    for x, _, col in B:                                       # sentido contrario, reflejado
        X = w - x - 190; y = 384 - 122 * k; q = _coche(col).resize((192, 93)).transpose(Image.FLIP_LEFT_RIGHT); im.paste(q, (int(X), int(y)), q); e = ImageDraw.Draw(im)
        for wx in (46, 147): cx, cy = X + wx, y + 87; e.ellipse((cx - 17, cy - 17, cx + 17, cy + 17), fill=(44, 42, 50), outline=INK, width=4); e.ellipse((cx - 8, cy - 8, cx + 8, cy + 8), fill=(214, 220, 226), outline=INK, width=2)
    if k >= .5:
        for x, y, col in A: _auto(im, x, y, t, col, .62)
    if it.get("text"): tag(im, w / 2, 40, it["text"], ease((t - .6) / .3))
    return im


def benidorm(it, t, w, h):
    im = grad(w, h, (110, 188, 232), (246, 232, 200)).copy(); d = ImageDraw.Draw(im); d.ellipse((60, 40, 160, 140), fill=(255, 222, 100), outline=INK, width=5)
    if it.get("torres"):
        for i, (x, hh, c) in enumerate(((210, 170, (236, 226, 206)), (290, 240, (206, 220, 230)), (380, 200, (244, 214, 170)), (470, 280, (226, 232, 236)), (570, 210, (236, 200, 180)), (650, 250, (214, 224, 214)), (750, 180, (240, 226, 190)))):
            q = hh * ease((t - .2 - i * .2) / .6)
            if q < 6: continue
            d.rectangle((x, 276 - q, x + 68, 276), fill=c, outline=INK, width=5)
            for r in range(int(q // 26)): d.rectangle((x + 10, 288 - q + r * 26, x + 58, 298 - q + r * 26), fill=(110, 150, 176))
    else:
        for x, c in ((300, (250, 246, 236)), (400, (240, 210, 160)), (500, (250, 246, 236)), (600, (206, 224, 232))): d.rectangle((x, 216, x + 94, 276), fill=c, outline=INK, width=5); d.rectangle((x + 36, 240, x + 58, 276), fill=(120, 76, 52), outline=INK, width=4)
    waves(im, 280, t, (54, 150, 184, 255), 6, 1.2, 170); waves(im, 330, t, (104, 190, 206, 250), 6, 1.5, 150, 1); d = ImageDraw.Draw(im)
    d.polygon([(-10, 380), (300, 366), (600, 384), (w + 10, 360), (w + 10, h + 10), (-10, h + 10)], fill=(242, 214, 150), outline=INK, width=6)
    if it.get("tendedero"):
        d.line((420, 480, 420, 330), fill=INK, width=14); d.line((770, 480, 770, 330), fill=INK, width=14); d.line([(420, 338), (595, 352 + 3 * math.sin(t * 2)), (770, 338)], fill=INK, width=5)
        s_ = 6 * math.sin(t * 2.4)
        for x in (520, 566): d.pieslice((x - 26 + s_, 332, x + 26 + s_, 392), 0, 180, fill=RED, outline=INK, width=5)
        d.polygon([(630, 352), (720, 348), (704 + s_, 384), (680 + s_, 410), (664 + s_, 410), (644 + s_, 386)], fill=RED, outline=INK, width=5)
        for x, y in ((512, 372), (540, 366), (578, 370), (668, 372), (690, 366)): d.ellipse((x + s_ - 5, y - 5, x + s_ + 5, y + 5), fill=(255, 255, 255))
    else:
        for i, (x, y, c) in enumerate(((250, 470, RED), (420, 450, (60, 130, 180)), (590, 476, (240, 180, 60)), (760, 452, (70, 160, 120)))):
            d.line((x, y, x + 6, y - 92), fill=INK, width=9); d.pieslice((x - 72, y - 142, x + 84, y - 32), 180, 360, fill=c, outline=INK, width=6); d.pieslice((x - 20, y - 142, x + 32, y - 32), 180, 360, fill=(252, 248, 236), outline=INK, width=4); d.rounded_rectangle((x - 60, y + 4, x + 30, y + 20), 6, fill=(250, 246, 236), outline=INK, width=4)
    if it.get("who"): mu.draw(im, it["who"], 160, h + 6, h * .84, t, gest="senala" if t % 4 < 2.4 else "brazos", talk=t % 3 < 1.9, seed=1)
    if it.get("text"): tag(im, w / 2 + (70 if it.get("who") else 0), 40, it["text"], ease((t - .8) / .3))
    return im


def reparto(it, t, w, h):
    im = grad(w, h, (52, 74, 96), (104, 130, 142)).copy(); d = ImageDraw.Draw(im); d.rectangle((-10, 410, w + 10, h + 10), fill=(74, 62, 58), outline=INK, width=6)
    fl = it.get("flags", ["gb", "fr", "it", "de"]) + [it.get("no", "es")]
    for i, f_ in enumerate(fl):
        x = 90 + i * 165; bandera(im, f_, x - 30, 230, 84, t + i); d = ImageDraw.Draw(im)
        d.rounded_rectangle((x - 58, 330, x + 58, 410), 10, fill=(150, 104, 66), outline=INK, width=6)
        if i < len(fl) - 1:
            for j in range(3):
                t0 = .3 + i * .25 + j * .45; u = min(1, (t - t0) / .5)
                if u <= 0: continue
                X = x - 32 + j * 32; Y = -40 + (322 - (j == 1) * 34 + 40) * u * u
                d.ellipse((X - 26, Y - 26, X + 26, Y + 26), fill=(206, 176, 116), outline=INK, width=5); d.text((X, Y), "$", font=F(34, "Black"), fill=(70, 110, 60), anchor="mm")
        else:
            k = ease((t - 2.0) / .3)
            if k > 0: d.text((x, 292), "0 $", font=F(int(8 + 46 * k), "Black"), fill=(255, 214, 90), anchor="mm", stroke_width=5, stroke_fill=INK)
    if it.get("text"): tag(im, w / 2, h - 46, it["text"], ease((t - .6) / .3))
    return im


def pasan(it, t, w, h):
    """Los coches oficiales cruzan el pueblo engalanado sin parar."""
    from escenas4 import _plaza
    im = _plaza(w, h).copy(); d = ImageDraw.Draw(im)
    for x in range(-20, w, 44): d.polygon([(x, 150 + 4 * math.sin(t * 3 + x)), (x + 34, 150 + 4 * math.sin(t * 3 + x)), (x + 17, 186)], fill=((232, 84, 70), (250, 206, 90), (90, 150, 200))[x // 44 % 3], outline=INK, width=4)
    d.rectangle((-10, 420, w + 10, h + 10), fill=(196, 172, 130), outline=INK, width=5)
    for i in range(4):
        x = -360 - i * 350 + t * 620; _auto(im, x, 316, t, (44, 46, 58), 1.0); d = ImageDraw.Draw(im); l = Image.new("RGBA", (w, h)); e = ImageDraw.Draw(l)
        for j in range(4): r = 20 + j * 9; e.ellipse((x - 30 - j * 44 - r, 446 - r, x - 30 - j * 44 + r, 446 + r), fill=(222, 204, 168, 190 - j * 36))
        im.paste(l, (0, 0), l)
    if it.get("text"): tag(im, w / 2, 44, it["text"], ease((t - .6) / .3))
    return im


for _n in ("pasan", "calendario", "cerdo", "volcan", "trafico", "benidorm", "reparto"):
    es.SC[_n] = globals()[_n]
