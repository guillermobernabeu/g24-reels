"""Duodécima tanda de escenas dibujadas para el motor v7; se registran solas en escenas.SC.

cine       sala de cine; en la pantalla, un rótulo u otra escena en blanco y negro   {"titulo", "sub", "peli": {escena}, "text"}
concierto  cuatro músicos en una plaza de toros con la grada llena a medias           {"cast": [4], "lleno": 0-1, "text"}
metro      túnel con dos vías y un tren por cada lado                                 {"lado": "izq"|"der", "text"}
calle20    calle de los años veinte; los coches cambian de lado                       {"cambia": segundo, "lado", "text"}
"""
import functools, math
import numpy as np
from PIL import Image, ImageDraw, ImageOps

import escenas as es
import munecos as mu
from engine3 import F, ease, RED
from escenas import INK, grad, tag

PELO = [(38, 30, 34), (74, 50, 38), (150, 104, 58), (28, 28, 40), (120, 116, 118)]


@functools.lru_cache(None)
def _sala(w, h):
    im = grad(w, h, (58, 18, 26), (26, 10, 18)).copy(); d = ImageDraw.Draw(im)
    for s in (0, 1):                                           # cortinas
        for i in range(4):
            x = i * 30 if not s else w - (i + 1) * 30
            d.rectangle((x, -5, x + 30, h), fill=((150, 32, 42), (118, 22, 34))[i % 2], outline=INK, width=4)
    d.rectangle((126, 22, w - 126, 372), fill=(20, 18, 22), outline=INK, width=8)
    return im


def _pantalla(it, t, w, h):
    if it.get("peli"):
        p = it["peli"]; f = es.SC[p["scene"]](p, t, w, h).convert("L").resize((w - 156, 326), Image.BILINEAR)
    else:
        f = Image.new("L", (w - 156, 326), 40); d = ImageDraw.Draw(f); W, H = f.size
        for i in range(12):                                    # rayos que giran detrás del rótulo
            a = math.radians(i * 30 + t * 14); b = a + math.radians(15)
            d.polygon([(W / 2, H / 2), (W / 2 + 600 * math.cos(a), H / 2 + 600 * math.sin(a)), (W / 2 + 600 * math.cos(b), H / 2 + 600 * math.sin(b))], fill=74)
        k = .9 + .1 * ease(t / .6)
        d.text((W / 2, H / 2 - 18), it.get("titulo", "NO-DO"), font=F(int((116 if len(it.get("titulo", "")) < 9 else 850 / len(it["titulo"])) * k), "Black"), fill=240, anchor="mm", stroke_width=7, stroke_fill=16)
        if it.get("sub"): d.text((W / 2, H / 2 + 80), it["sub"], font=F(29, "Black"), fill=226, anchor="mm", stroke_width=4, stroke_fill=16)
    k = int(t * 12); a = np.asarray(f, np.int16) + np.int16(7 * math.sin(k * 2.3)); f = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)); d = ImageDraw.Draw(f)
    for i in range(2): x = (k * 97 + i * 331) % f.width; d.line((x, 0, x + 3, f.height), fill=210, width=1)
    return ImageOps.colorize(f, (18, 16, 20), (246, 240, 224))


def cine(it, t, w, h):
    im = _sala(w, h).copy()
    p = _pantalla(it, t, w, h).resize((w - 268, 334), Image.BILINEAR); im.paste(p, (134, 30)); d = ImageDraw.Draw(im)
    for fila, (y, r, n) in enumerate(((424, 27, 9), (476, 36, 7))):
        for i in range(n):
            x = (i + .5 + .25 * (fila % 2)) * w / n; m = 2 * math.sin(t * 1.7 + i * 1.9 + fila)
            d.ellipse((x - r, y - r - 14 + m, x + r, y + r - 14 + m), fill=PELO[(i * 3 + fila) % 5], outline=INK, width=5)
            d.rounded_rectangle((x - w / n * .43, y + 12, x + w / n * .43, h + 30), 16, fill=((146, 34, 44), (178, 44, 54))[fila], outline=INK, width=5)
    if it.get("text"): tag(im, w // 2, 400, it["text"], ease((t - .6) / .3))
    return im


@functools.lru_cache(None)
def _plaza(w, h, lleno):
    im = grad(w, h, (52, 48, 92), (150, 96, 110)).copy(); d = ImageDraw.Draw(im)
    d.rectangle((-5, 70, w + 5, 330), fill=(196, 112, 84), outline=INK, width=5)
    for i in range(12): x = i * 74 + 8; d.rounded_rectangle((x, 82, x + 50, 150), 24, fill=(96, 48, 52), outline=INK, width=4)
    col = [(230, 190, 90), (90, 140, 200), (226, 226, 230), (206, 80, 80), (110, 170, 120)]
    for f in range(4):
        y = 178 + f * 36; d.line((-5, y + 17, w + 5, y + 17), fill=(150, 78, 62), width=5)
        for i in range(30):
            if (i * 37 + f * 61) % 100 < lleno * 100: x = i * 29 + (f % 2) * 13; d.ellipse((x - 8, y - 14, x + 8, y + 2), fill=(236, 190, 160), outline=INK, width=3); d.rectangle((x - 9, y + 1, x + 9, y + 15), fill=col[(i + f) % 5], outline=INK, width=2)
    d.rectangle((-5, 326, w + 5, 362), fill=(178, 40, 44), outline=INK, width=5); d.rectangle((-5, 362, w + 5, h + 5), fill=(226, 190, 128))
    d.rectangle((40, 402, w - 40, h + 5), fill=(104, 70, 52), outline=INK, width=6)
    return im


def _guitarra(im, x, y, a, col):
    l = Image.new("RGBA", (300, 150)); d = ImageDraw.Draw(l)
    d.rectangle((120, 64, 276, 82), fill=(104, 66, 44), outline=INK, width=4); d.rounded_rectangle((264, 56, 298, 90), 6, fill=(60, 40, 34), outline=INK, width=4)
    d.ellipse((12, 24, 104, 122), fill=col, outline=INK, width=6); d.ellipse((74, 36, 146, 110), fill=col, outline=INK, width=6); d.ellipse((66, 42, 122, 104), fill=col); d.ellipse((78, 58, 108, 88), fill=(50, 34, 32), outline=INK, width=3)
    l = l.rotate(a, Image.BICUBIC, expand=True); im.paste(l, (int(x - l.width / 2), int(y - l.height / 2)), l)


def concierto(it, t, w, h):
    im = _plaza(w, h, it.get("lleno", 1)).copy(); c = it["cast"]
    for i, x in enumerate((118, 306, 494, 694)):
        b = 7 * abs(math.sin(t * 6.4 + i * .8)); s = h * (.66 if i < 3 else .6)
        mu.draw(im, c[i], x, h + 26 - b - (26 if i == 3 else 0), s, t + i * .37, gest="explica", talk=i < 2, seed=i + 1)
        if i < 3: _guitarra(im, x + 8, h - 62 - b, 12 + 4 * math.sin(t * 6.4 + i), ((204, 126, 52), (124, 74, 46), (40, 40, 52))[i])
    d = ImageDraw.Draw(im); q = 5 * abs(math.sin(t * 12.8))     # batería
    d.ellipse((636, h - 104, 752, h + 12), fill=(240, 238, 230), outline=INK, width=8); d.ellipse((660, h - 80, 728, h - 12), outline=(150, 150, 158), width=4)
    for x, g in ((610, 1), (780, -1)): d.line((x, h, x, h - 118), fill=INK, width=6); d.ellipse((x - 48, h - 128 - q * g, x + 48, h - 110 + q * g), fill=(236, 194, 84), outline=INK, width=5)
    for x in (212, 400): d.line((x, h, x, h - 156), fill=INK, width=6); d.ellipse((x - 12, h - 176, x + 12, h - 146), fill=(70, 72, 82), outline=INK, width=4)
    if it.get("text"): tag(im, w // 2, 40, it["text"], ease((t - .4) / .3))
    return im


@functools.lru_cache(None)
def _tunel(w, h):
    im = Image.new("RGB", (w, h), (236, 232, 216)); d = ImageDraw.Draw(im)
    for y in range(0, 300, 26):                                # azulejo blanco
        for x in range(-40, w, 52): d.rectangle((x + (y // 26 % 2) * 26, y, x + 52 + (y // 26 % 2) * 26, y + 26), outline=(206, 200, 184), width=2)
    d.ellipse((70, 60, w - 70, 760), fill=(38, 36, 48), outline=INK, width=9); d.rectangle((-5, 420, w + 5, h + 5), fill=(92, 88, 96), outline=INK, width=6)
    cx = w / 2
    for s in (-1, 1):
        a, b = cx + s * 34, cx + s * 62; A, B = cx + s * 70, cx + s * 300
        d.polygon([(a, 250), (b, 250), (B, h), (A, h)], fill=(70, 62, 62), outline=INK)
        for i in range(8):
            u = (i / 8) ** 1.6; y = 262 + u * (h - 262); d.line((a + (A - a) * u, y, b + (B - b) * u, y), fill=(122, 84, 58), width=int(3 + 9 * u))
        for q in (.18, .82): d.line((a + (b - a) * q, 250, A + (B - A) * q, h), fill=(196, 200, 210), width=5)
    return im


def _tren(im, x, y, s, luz):
    l = Image.new("RGBA", (260, 300)); d = ImageDraw.Draw(l)
    d.rounded_rectangle((8, 8, 252, 270), 46, fill=(200, 44, 50), outline=INK, width=9); d.rectangle((12, 176, 248, 200), fill=(240, 236, 224))
    d.rounded_rectangle((32, 62, 114, 158), 10, fill=(180, 214, 232), outline=INK, width=7); d.rounded_rectangle((146, 62, 228, 158), 10, fill=(180, 214, 232), outline=INK, width=7)
    d.rounded_rectangle((70, 22, 190, 52), 8, fill=(32, 30, 40)); d.text((130, 37), "METRO", font=F(22, "Black"), fill=(255, 214, 96), anchor="mm")
    for X in (54, 206): d.ellipse((X - 18, 212, X + 18, 248), fill=(255, 240, 170) if luz else (176, 30, 36), outline=INK, width=6)
    d.rectangle((30, 268, 230, 288), fill=(60, 58, 66), outline=INK, width=5)
    l = l.resize((max(2, int(260 * s)), max(2, int(300 * s))), Image.BILINEAR); im.paste(l, (int(x - l.width / 2), int(y - l.height)), l)


def metro(it, t, w, h):
    im = _tunel(w, h).copy(); cx = w / 2; izq = -1 if it.get("lado", "izq") == "izq" else 1
    u = min(1, t / 3.2); v = 1 - .93 * ease(u)                   # el nuestro se aleja por su lado; el otro viene de frente
    for s, k in ((izq, v), (-izq, .06 + .8 * ease(max(0, t - .5) / 3.4) ** 1.5)):
        y = 262 + k * (h - 262); _tren(im, cx + s * (48 + 137 * k), y, .2 + .72 * k, s != izq)
    d = ImageDraw.Draw(im); a = ease((t - .7) / .4)
    if a > 0:
        x = cx + izq * 270; d.rounded_rectangle((x - 78, 78, x + 78, 152), 14, fill=(30, 90, 170), outline=INK, width=6)
        for z in (-1, 1): d.line((x - 40, 115, x + 40, 115), fill="white", width=13)
        m = izq * 46; d.polygon([(x + m, 115), (x + m * .3, 90), (x + m * .3, 140)], fill="white")
    if it.get("text"): tag(im, w // 2, 36, it["text"], ease((t - .4) / .3))
    return im


@functools.lru_cache(None)
def _antiguo(col):
    """Coche de los años veinte: capota, estribo y radiador (300 x 170), mirando a la derecha."""
    l = Image.new("RGBA", (300, 170)); d = ImageDraw.Draw(l)
    d.rectangle((52, 20, 176, 34), fill=(48, 44, 52), outline=INK, width=5)
    for x in (60, 112, 168): d.line((x, 30, x, 84), fill=INK, width=6)
    d.ellipse((74, 40, 104, 72), fill=(236, 190, 160), outline=INK, width=4); d.rectangle((70, 34, 108, 46), fill=(44, 40, 50), outline=INK, width=3)
    d.rounded_rectangle((40, 76, 186, 128), 8, fill=col, outline=INK, width=6); d.rounded_rectangle((180, 86, 262, 128), 6, fill=col, outline=INK, width=6)
    d.rectangle((256, 80, 270, 130), fill=(206, 172, 90), outline=INK, width=4); d.ellipse((264, 84, 288, 108), fill=(255, 240, 170), outline=INK, width=4); d.rectangle((90, 128, 206, 138), fill=(48, 44, 52), outline=INK, width=3)
    for x in (74, 232):
        d.ellipse((x - 32, 104, x + 32, 168), fill=(40, 38, 46), outline=INK, width=4); d.ellipse((x - 22, 114, x + 22, 158), fill=(230, 222, 200), outline=INK, width=3)
        for a in range(0, 180, 45): r = math.radians(a); d.line((x - 20 * math.cos(r), 136 - 20 * math.sin(r), x + 20 * math.cos(r), 136 + 20 * math.sin(r)), fill=INK, width=3)
    return l.resize((210, 119), Image.LANCZOS)


@functools.lru_cache(None)
def _calle(w, h):
    from escenas8 import trafico
    im = trafico({"scene": "trafico"}, 0, w, h).copy(); d = ImageDraw.Draw(im); d.rectangle((-10, 250, w + 10, h + 10), fill=(150, 140, 130), outline=INK, width=6)
    for y in range(270, h, 26):                                # adoquines
        for x in range(-40, w, 58): d.arc((x + (y // 26 % 2) * 29, y, x + 40 + (y // 26 % 2) * 29, y + 20), 200, 340, fill=(124, 114, 106), width=3)
    return im


def calle20(it, t, w, h):
    im = _calle(w, h).copy(); c = it.get("cambia"); k = ease((t - c) / 1.2) if c is not None else (1 if it.get("lado") == "der" else 0)
    C = ((178, 48, 50), (60, 96, 140), (70, 116, 84), (196, 150, 70)); L = []
    for i in range(3):
        L.append((((i * 420 + t * 110) % 1260) - 230, 262 + 122 * k, C[i], 1)); L.append((w - (((i * 420 + 200 + t * 110) % 1260) - 230) - 210, 384 - 122 * k, C[i + 1], -1))
    for x, y, col, s in sorted(L, key=lambda q: q[1]):
        q = _antiguo(col); q = q if s > 0 else q.transpose(Image.FLIP_LEFT_RIGHT); im.paste(q, (int(x), int(y - 8 + 2 * math.sin(t * 13 + x * .01))), q)
    if it.get("text"): tag(im, w // 2, 40, it["text"], ease((t - .6) / .3))
    return im


for _n in ("cine", "concierto", "metro", "calle20"):
    es.SC[_n] = globals()[_n]
