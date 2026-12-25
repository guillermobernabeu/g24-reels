"""Tercera tanda de escenas dibujadas para el motor v7; se registran solas en escenas.SC.

raya      casa partida por la frontera; la puerta cambia de país   {"mueve": bool, "text"}
parches   croquis de un pueblo a trozos                              {"a", "b", "text"}
tienda    tienda partida, media abierta y media cerrada             {"text"}
presa     presa que se llena y personaje que corta la cinta          {"who", "text", "corta": bool}
planos    plan de obras con sello y presas marcadas                  {"titulo", "sub", "who", "n"}
valle     cruz del Valle y helicóptero que se va                     {"heli": bool, "text"}
"""
import functools, math
from PIL import Image, ImageDraw

import engine3 as e3
import escenas as es
import munecos as mu
from engine3 import F, tw, ease, RED
from escenas import INK, S, grad, sello, tag, waves
from escenas2 import bandera, heli


def _cruz(d, x, y, r=7):
    d.line((x - r, y - r, x + r, y + r), fill=(255, 255, 255), width=6)
    d.line((x - r, y + r, x + r, y - r), fill=(255, 255, 255), width=6)


@functools.lru_cache(None)
def _calle(w, h):
    im = grad(w, h, (142, 206, 240), (226, 242, 246)).copy()

    def f(d, s):
        def R(a, b, c, e, **k):
            d.rectangle((a * s, b * s, c * s, e * s), outline=INK, width=6 * s, **k)
        d.rectangle((0, 400 * s, w * s, h * s), fill=(188, 180, 172)); d.line((0, 400 * s, w * s, 400 * s), fill=INK, width=5 * s)
        for x0, x1, top, c in ((-20, 130, 210, (206, 132, 100)), (w - 130, w + 20, 190, (222, 190, 140))):
            R(x0, top, x1, 400, fill=c)
            d.polygon([((x0 - 14) * s, top * s), ((x0 + x1) / 2 * s, (top - 80) * s), ((x1 + 14) * s, top * s)], fill=(120, 66, 56), outline=INK, width=6 * s)
        R(200, 170, 640, 400, fill=(232, 150, 108))
        for y in range(186, 400, 22):
            d.line((206 * s, y * s, 634 * s, y * s), fill=(214, 130, 92), width=3 * s)
        d.polygon([(176 * s, 172 * s), (240 * s, 70 * s), (600 * s, 70 * s), (664 * s, 172 * s)], fill=(104, 60, 58), outline=INK, width=7 * s)
        for x in (230, 540):
            R(x, 200, x + 76, 276, fill=(190, 226, 240))
            d.line(((x + 38) * s, 200 * s, (x + 38) * s, 276 * s), fill=INK, width=4 * s)
    im.paste(l := S(w, h, f), (0, 0), l)
    return im


def raya(it, t, w, h):
    im = _calle(w, h).copy()
    d = ImageDraw.Draw(im)
    k = ease((t - .3) / .7)
    for i in range(12):                                       # la raya de cruces baja por la casa y la calle
        y = 180 + i * 28
        if i < 12 * k:
            _cruz(d, 420 + (0 if y < 400 else (y - 400) * .3), y)
    m = ease((t - 1.5) / .8) if it.get("mueve") else 0
    x = 322 + 134 * m
    d.rounded_rectangle((x, 292, x + 72, 400), 6, fill=(52, 92, 140) if m < .5 else (204, 74, 50), outline=INK, width=6)
    d.ellipse((x + 52, 344, x + 62, 354), fill=(250, 214, 110), outline=INK, width=2)
    for fl, px in (("be", 232), ("nl", 540)):
        b = e3.flag(fl).resize((78, 52)); im.paste(b, (px, 308)); d.rectangle((px, 308, px + 78, 360), outline=INK, width=4)
    fl = "be" if m < .5 else "nl"
    if t > .9:
        q = mu.spring(t - (.9 if m < .5 else 1.9))
        s = max(4, int(56 * min(1.15, q)))
        b = e3.flag(fl).resize((s, int(s * .66))); im.paste(b, (int(x + 36 - s / 2), int(272 - s * .33)))
    tag(im, 110, 60, "Bélgica", ease((t - .6) / .3)); tag(im, w - 130, 60, "Países Bajos", ease((t - .8) / .3))
    if it.get("text"):
        tag(im, w / 2, 440, it["text"], ease((t - 1.6) / .3))
    return im


def parches(it, t, w, h):
    """Croquis (no es un mapa exacto): trozos de un país dentro del otro."""
    im = Image.new("RGB", (w, h), (250, 190, 110))
    d = ImageDraw.Draw(im)
    for i in range(0, w + h, 46):
        d.line((i, 0, i - h, h), fill=(246, 182, 100), width=8)
    d.polygon([(0, 440), (180, 412), (400, 448), (620, 410), (w, 436), (w, h), (0, h)], fill=(250, 224, 110), outline=INK, width=7)
    P = [(300, 200, 118), (500, 250, 92), (640, 130, 46), (150, 110, 40), (170, 290, 46), (690, 300, 54), (420, 90, 34), (560, 370, 34), (330, 370, 38), (720, 200, 26), (60, 210, 30), (240, 60, 26)]
    for i, (x, y, r) in enumerate(P):
        k = min(1.1, mu.spring(t - .25 - i * .11)) if t > .25 + i * .11 else 0
        if k > 0:
            q = [(x + r * k * (1 + .22 * math.sin(3 * a + i)) * math.cos(a), y + r * k * (.78 + .16 * math.cos(2 * a + i)) * math.sin(a)) for a in [j * math.pi / 5 for j in range(10)]]
            d.polygon(q, fill=(250, 224, 110), outline=RED, width=6)
    for i, (x, y, r) in enumerate([(270, 180, 26), (346, 226, 20), (300, 252, 14), (504, 250, 22)]):
        k = min(1.1, mu.spring(t - 1.9 - i * .15)) if t > 1.9 + i * .15 else 0
        if k > 0:
            d.ellipse((x - r * k, y - r * k * .8, x + r * k, y + r * k * .8), fill=(250, 190, 110), outline=INK, width=5)
    tag(im, 150, 34, it.get("a", "Países Bajos"), 1); tag(im, 130, 456, it.get("b", "Bélgica"), 1)
    if it.get("text"):
        tag(im, 560, 456, it["text"], ease((t - 1.4) / .3))
    return im


def tienda(it, t, w, h):
    im = grad(w, h, (150, 210, 238), (228, 240, 244)).copy()
    d = ImageDraw.Draw(im)
    d.rectangle((0, 412, w, h), fill=(186, 180, 174)); d.line((0, 412, w, 412), fill=INK, width=5)
    d.rectangle((90, 60, 750, 412), fill=(240, 226, 200), outline=INK, width=7)
    d.rectangle((90, 60, 750, 128), fill=(40, 96, 128), outline=INK, width=7)
    f = F(44, "Black"); d.text((420 - tw(d, "TIENDA", f) / 2, 68), "TIENDA", font=f, fill=(255, 255, 255))
    for i in range(12):
        x = 90 + i * 55
        d.pieslice((x, 100, x + 55, 164), 0, 180, fill=(224, 66, 60) if i % 2 else (255, 255, 255), outline=INK, width=4)
    for x in (130, 460):
        d.rectangle((x, 186, x + 250, 412), fill=(255, 236, 170), outline=INK, width=6)
        for r in range(2):
            d.line((x, 266 + r * 74, x + 250, 266 + r * 74), fill=(150, 100, 60), width=9)
            for j in range(4):
                c = [(226, 88, 80), (78, 150, 190), (250, 190, 80), (110, 170, 100)][(j + r) % 4]
                d.rounded_rectangle((x + 20 + j * 56, 222 + r * 74, x + 60 + j * 56, 262 + r * 74), 6, fill=c, outline=INK, width=4)
    k = ease((t - .8) / .9)
    if k > 0:                                                 # persiana de la mitad cerrada
        y = 186 + 226 * k
        d.rectangle((130, 186, 380, y), fill=(150, 156, 166), outline=INK, width=6)
        for yy in range(204, int(y), 20):
            d.line((136, yy, 374, yy), fill=(116, 122, 134), width=4)
    for i in range(12):
        y = 150 + i * 30
        if t * 30 > i:
            _cruz(d, 420, y)
    for fl, x in (("be", 150), ("nl", 620)):
        im.paste(e3.flag(fl).resize((66, 44)), (x, 72)); d.rectangle((x, 72, x + 66, 116), outline=INK, width=4)
    sello(im, "CERRADO", 255, 300, (t - 1.7) / .22, (206, 26, 34), -9, 40, 235)
    sello(im, "ABIERTO", 585, 300, (t - 2.1) / .22, (36, 140, 70), 7, 40, 235)
    if it.get("text"):
        tag(im, 420, 440, it["text"], ease((t - 1.2) / .3))
    return im


def presa(it, t, w, h):
    im = grad(w, h, (134, 200, 240), (228, 242, 244)).copy()
    d = ImageDraw.Draw(im)
    d.polygon([(0, 230), (120, 110), (250, 200), (380, 90), (540, 210), (680, 120), (w, 220), (w, h), (0, h)], fill=(150, 156, 140), outline=INK, width=6)
    k = ease((t - .2) / 2.2)
    y = 330 - 120 * k
    d.rectangle((150, y, 690, 420), fill=(66, 148, 196))
    waves(im, y, t, (66, 148, 196, 255), 5, 1.4, 120)
    d = ImageDraw.Draw(im)
    d.polygon([(0, 190), (110, 200), (190, 330), (240, h), (0, h)], fill=(128, 156, 96), outline=INK, width=6)
    d.polygon([(w, 180), (740, 196), (650, 330), (600, h), (w, h)], fill=(128, 156, 96), outline=INK, width=6)
    d.polygon([(140, 236), (700, 236), (640, 440), (200, 440)], fill=(206, 204, 198), outline=INK, width=7)
    d.rectangle((126, 214, 714, 244), fill=(226, 224, 218), outline=INK, width=6)
    for i in range(1, 7):
        d.line((140 + 80 * i, 246, 200 + 62.8 * i, 436), fill=(176, 174, 170), width=5)
    for x in (330, 420, 510):                                  # aliviaderos
        d.rectangle((x - 24, 262, x + 24, 300), fill=(70, 74, 84), outline=INK, width=5)
        if t > 1.6:
            q = ease((t - 1.6) / .5)
            d.polygon([(x - 18, 296), (x + 18, 296), (x + 30, 296 + 160 * q), (x - 30, 296 + 160 * q)], fill=(214, 238, 250))
            for j in range(3):
                yy = 300 + ((t * 1.8 + j / 3) % 1) * 150 * q
                d.line((x - 12 + j * 11, yy, x - 12 + j * 11, yy + 22), fill=(140, 200, 230), width=5)
    d.rectangle((200, 440, 640, h), fill=(90, 166, 206)); d.line((200, 440, 640, 440), fill=(236, 248, 252), width=9)
    if it.get("who"):
        x = 690 if it.get("corta") else 150
        mu.draw(im, it["who"], x, h + 12, 330, t, gest="explica" if t < 1.4 else "brazos", talk=t > 1.2, seed=2)
    if it.get("text"):
        tag(im, 420, 40, it["text"], ease((t - .8) / .3))
    return im


def planos(it, t, w, h):
    im = grad(w, h, (122, 84, 58), (88, 60, 42)).copy()
    p = Image.new("RGB", (600, 440), (44, 92, 150)); d = ImageDraw.Draw(p)
    for i in range(0, 600, 30):
        d.line((i, 0, i, 440), fill=(60, 108, 166), width=2)
        d.line((0, i, 600, i), fill=(60, 108, 166), width=2)
    d.rectangle((6, 6, 593, 433), outline=(230, 240, 250), width=5)
    f = F(38, "Black"); d.text((300 - tw(d, it["titulo"], f) / 2, 22), it["titulo"], font=f, fill=(255, 255, 255))
    if it.get("sub"):
        f = F(27, "Bold"); d.text((300 - tw(d, it["sub"], f) / 2, 72), it["sub"], font=f, fill=(206, 226, 246))
    n = it.get("n", 8)
    for i in range(n):                                        # ríos y presas que se van marcando
        x, y = 80 + (i % 4) * 146, 180 + (i // 4) * 130
        k = ease((t - .5 - i * .16) / .4)
        if k <= 0:
            continue
        d.line([(x - 50 + 100 * k * j / 8, y + 14 * math.sin(j * 1.1 + i)) for j in range(9)], fill=(150, 210, 245), width=7, joint="curve")
        if k >= 1:
            d.polygon([(x - 10, y - 34), (x + 14, y - 34), (x + 26, y + 34), (x - 10, y + 34)], fill=(250, 250, 250), outline=INK, width=4)
    p = p.rotate(2, Image.BICUBIC, expand=True, fillcolor=(104, 72, 50))
    x0 = 210 if it.get("who") else (w - p.width) // 2
    im.paste(p, (int(x0), int(26 + 300 * (1 - min(1, mu.spring(t + .15))))))
    if it.get("who"):
        mu.draw(im, it["who"], 130, h + 10, 380, t, gest="explica", talk=t > .6, seed=4)
    if it.get("text"):
        tag(im, 520, h - 60, it["text"], ease((t - 1.6) / .3))
    return im


@functools.lru_cache(None)
def _valle(w, h):
    im = grad(w, h, (150, 190, 226), (238, 232, 216)).copy()

    def f(d, s):
        def poly(P, c):
            d.polygon([(x * s, y * s) for x, y in P], fill=c, outline=INK, width=6 * s)
        poly([(-10, 300), (120, 190), (260, 270), (400, 170), (560, 270), (720, 180), (w + 10, 280), (w + 10, h + 10), (-10, h + 10)], (142, 160, 150))
        poly([(150, 420), (260, 300), (330, 250), (400, 236), (480, 260), (560, 320), (680, 420)], (170, 164, 150))
        d.rectangle((388 * s, 40 * s, 414 * s, 246 * s), fill=(206, 200, 186), outline=INK, width=5 * s)
        d.rectangle((342 * s, 84 * s, 460 * s, 108 * s), fill=(206, 200, 186), outline=INK, width=5 * s)
        d.rectangle((391 * s, 82 * s, 411 * s, 110 * s), fill=(206, 200, 186))
        poly([(-10, 400), (200, 380), (640, 380), (w + 10, 400), (w + 10, h + 10), (-10, h + 10)], (92, 132, 88))
        d.rectangle((210 * s, 350 * s, 600 * s, 404 * s), fill=(214, 206, 190), outline=INK, width=6 * s)
        for i in range(9):
            x = 228 + i * 41
            if i == 4:
                d.rounded_rectangle(((x - 4) * s, 356 * s, (x + 32) * s, 402 * s), 12 * s, fill=(70, 60, 56), outline=INK, width=4 * s)
            else:
                d.rounded_rectangle((x * s, 364 * s, (x + 24) * s, 402 * s), 10 * s, fill=(150, 140, 126), outline=INK, width=4 * s)
        poly([(150, h + 10), (250, 408), (560, 408), (690, h + 10)], (226, 218, 202))
        for i in range(8):
            for sx in (1, -1):
                x, y = w / 2 + sx * (300 + (i % 4) * 34), 420 + (i // 4) * 44
                d.polygon([((x - 22) * s, (y + 34) * s), (x * s, (y - 34) * s), ((x + 22) * s, (y + 34) * s)], fill=(62, 104, 70), outline=INK, width=4 * s)
    im.paste(l := S(w, h, f), (0, 0), l)
    return im


def valle(it, t, w, h):
    im = _valle(w, h).copy()
    if it.get("heli"):
        k = ease((t - .4) / .9)
        q = max(0, t - 1.5)
        heli(im, 250 + 0 * k - 130 * q * q * .6, 300 - 170 * k - 26 * q, t, .72)
    if it.get("text"):
        tag(im, w / 2, h - 60, it["text"], ease((t - .8) / .3))
    return im


es.SC.update({f.__name__: f for f in (raya, parches, tienda, presa, planos, valle)})

if __name__ == "__main__":
    T = [({"scene": "raya", "mueve": True}, 1.3), ({"scene": "raya", "mueve": True, "text": "Cambia la puerta, cambia el país"}, 3), ({"scene": "parches", "text": "22 trozos belgas"}, 3),
         ({"scene": "tienda", "text": "La misma tienda, dos leyes"}, 3), ({"scene": "presa", "who": "franco_mayor", "text": "Embalses"}, 3), ({"scene": "planos", "titulo": "PLAN DE 1933", "sub": "Obras hidráulicas", "n": 8}, 3),
         ({"scene": "valle"}, 2), ({"scene": "valle", "heli": True, "text": "24 de octubre de 2019"}, 1.8)]
    o = Image.new("RGB", (560 * 3, 337 * 3))
    for i, (it, t) in enumerate(T):
        o.paste(es.scene(it, t, 840, 506).resize((560, 337)), (i % 3 * 560, i // 3 * 337))
    o.save("/tmp/escenas3.jpg", quality=88)
