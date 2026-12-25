"""Más escenas dibujadas (historia y fronteras) para el motor v7; se registran solas en escenas.SC.

pizarra   científico y pizarra con el átomo        {"who"}
central   central nuclear con humo de vapor        {}
islote    Perejil con banderas                     {"fase": "marruecos|espana|vacio"}
duo       dos personajes con fondo                 {"a", "b", "na", "nb", "fondo": "mar|vagon|nieve|sol", "obj"?}
atril     personaje hablando ante micrófonos       {"who", "fondo": bandera}
istmo     la arena une la isla a tierra            {}
regla     85 m frente a un campo de fútbol         {}
garita    soldados a cada lado de la raya          {}
caravana  dunas, jaima y camellos                  {}
cama      monitor de hospital                      {}
marcha    multitud con banderas                    {}
cacao     árbol del cacao y saco                   {}
barcos    barco que se marcha                      {}
periodico portada con sello                        {"titulo", "sello"}
anden     dos dirigentes ante el tren              {"a", "b"}
lista     personaje y lista de peticiones          {"who", "titulo", "filas": [[texto, segundo]]}
muelas    alicates y muelas                        {}
puerta    embajadores que se van                   {"who"}
"""
import functools, math
from PIL import Image, ImageDraw, ImageFilter

import engine3 as e3
import escenas as es
import munecos as mu
from engine3 import F, tw, ease, RED
from escenas import INK, S, grad, put, sello, tag, waves


def bandera(img, fl, x, y, w, t, k=1.0):
    """Bandera ondeando en un mástil; (x, y) = pie del mástil. k = altura izada."""
    h = int(w * .66)
    d = ImageDraw.Draw(img)
    top = y - w * 2.0
    d.line((x, y, x, top), fill=INK, width=9)
    d.line((x, y, x, top), fill=(214, 214, 220), width=4)
    f = _flag(fl, w, h)
    y0 = top + (1 - k) * (w * 1.2)
    for i in range(0, w, 3):
        dy = math.sin(i / w * 6 - t * 7) * 6 * i / w
        img.paste(f.crop((i, 0, min(i + 3, w), h + 8)), (int(x + 4 + i), int(y0 + dy)))


@functools.lru_cache(None)
def _flag(fl, w, h):
    f = Image.new("RGB", (w, h + 8), INK)
    f.paste(e3.flag(fl).convert("RGB").resize((w - 4, h)), (0, 4))
    return f


@functools.lru_cache(None)
def cache(kind, w, h):
    if kind == "pizarra":
        im = grad(w, h, (206, 190, 164), (176, 156, 128)).copy()

        def f(d, s):
            d.rounded_rectangle((300 * s, 34 * s, 806 * s, 410 * s), 12 * s, fill=(122, 78, 46), outline=INK, width=6 * s)
            d.rectangle((320 * s, 54 * s, 786 * s, 390 * s), fill=(38, 74, 62), outline=INK, width=4 * s)
        im.paste(l := S(w, h, f), (0, 0), l)
        return im
    if kind == "central":
        im = grad(w, h, (142, 196, 230), (236, 226, 204)).copy()

        def f(d, s):
            P = lambda *q: [(x * s, y * s) for x, y in q]
            d.rectangle((0, 400 * s, w * s, h * s), fill=(150, 160, 104))
            d.rectangle((0, 455 * s, w * s, h * s), fill=(58, 140, 186))
            d.line((0, 400 * s, w * s, 400 * s), fill=INK, width=5 * s)
            d.rectangle((90 * s, 190 * s, 330 * s, 404 * s), fill=(232, 226, 214), outline=INK, width=7 * s)
            d.rectangle((120 * s, 130 * s, 300 * s, 194 * s), fill=(210, 92, 62), outline=INK, width=7 * s)
            for x in range(112, 320, 42):
                d.rectangle((x * s, 224 * s, (x + 22) * s, 300 * s), fill=(110, 160, 190), outline=INK, width=4 * s)
            d.rectangle((330 * s, 280 * s, 560 * s, 404 * s), fill=(200, 204, 212), outline=INK, width=7 * s)
            d.polygon(P((588, 404), (628, 210), (620, 130), (742, 130), (734, 210), (774, 404)), fill=(238, 236, 230), outline=INK, width=7 * s)
            d.ellipse((620 * s, 116 * s, 742 * s, 146 * s), fill=(150, 150, 156), outline=INK, width=6 * s)
        im.paste(l := S(w, h, f), (0, 0), l)
        return im
    if kind == "vagon":
        im = grad(w, h, (122, 72, 46), (92, 50, 34)).copy()

        def f(d, s):
            for x in (60, 320, 580):
                d.rounded_rectangle((x * s, 60 * s, (x + 200) * s, 250 * s), 18 * s, fill=(150, 196, 218), outline=INK, width=8 * s)
                d.polygon([(x * s, 60 * s), ((x + 54) * s, 60 * s), ((x + 20) * s, 250 * s), (x * s, 250 * s)], fill=(150, 40, 46), outline=INK, width=4 * s)
                d.polygon([((x + 200) * s, 60 * s), ((x + 146) * s, 60 * s), ((x + 180) * s, 250 * s), ((x + 200) * s, 250 * s)], fill=(150, 40, 46), outline=INK, width=4 * s)
            d.rectangle((0, 290 * s, w * s, 306 * s), fill=(214, 168, 90), outline=INK, width=4 * s)
        im.paste(l := S(w, h, f), (0, 0), l)
        return im
    if kind == "nieve":
        im = grad(w, h, (150, 168, 190), (226, 232, 240)).copy()

        def f(d, s):
            d.polygon([(0, 360 * s), (200 * s, 310 * s), (460 * s, 366 * s), (w * s, 320 * s), (w * s, h * s), (0, h * s)], fill=(246, 249, 252), outline=INK, width=5 * s)
            for x in (60, 390, 470, 790):
                for j in range(3):
                    d.polygon([((x - 40 + j * 8) * s, (330 - j * 46) * s), (x * s, (240 - j * 46) * s), ((x + 40 - j * 8) * s, (330 - j * 46) * s)], fill=(70, 104, 92), outline=INK, width=4 * s)
        im.paste(l := S(w, h, f), (0, 0), l)
        return im
    if kind == "arena":
        im = grad(w, h, (250, 200, 120), (252, 232, 182)).copy()

        def f(d, s):
            d.ellipse((640 * s, 46 * s, 740 * s, 146 * s), fill=(255, 246, 196))
            d.polygon([(0, 330 * s), (180 * s, 250 * s), (420 * s, 330 * s), (640 * s, 262 * s), (w * s, 326 * s), (w * s, h * s), (0, h * s)], fill=(228, 170, 96), outline=INK, width=5 * s)
            d.polygon([(0, 400 * s), (300 * s, 330 * s), (560 * s, 396 * s), (w * s, 350 * s), (w * s, h * s), (0, h * s)], fill=(214, 150, 78), outline=INK, width=5 * s)
        im.paste(l := S(w, h, f), (0, 0), l)
        return im
    if kind == "estacion":
        im = grad(w, h, (150, 176, 196), (220, 222, 214)).copy()

        def f(d, s):
            P = lambda *q: [(x * s, y * s) for x, y in q]
            d.polygon(P((-20, 96), (w / 2, 10), (w + 20, 96)), fill=(86, 92, 104), outline=INK, width=7 * s)
            d.rectangle((0, 96 * s, w * s, 116 * s), fill=(60, 64, 76), outline=INK, width=4 * s)
            d.rounded_rectangle((-20 * s, 150 * s, 620 * s, 400 * s), 26 * s, fill=(44, 72, 58), outline=INK, width=8 * s)
            for x in (20, 150, 280, 410):
                d.rounded_rectangle((x * s, 182 * s, (x + 96) * s, 280 * s), 10 * s, fill=(250, 226, 150), outline=INK, width=6 * s)
            d.rectangle((-20 * s, 310 * s, 620 * s, 324 * s), fill=(214, 168, 90))
            d.rounded_rectangle((590 * s, 190 * s, 800 * s, 400 * s), 40 * s, fill=(34, 36, 44), outline=INK, width=8 * s)
            d.rectangle((716 * s, 128 * s, 752 * s, 196 * s), fill=(34, 36, 44), outline=INK, width=6 * s)
            d.ellipse((764 * s, 240 * s, 812 * s, 288 * s), fill=(255, 236, 160), outline=INK, width=6 * s)
            for x in (40, 160, 300, 430, 550, 640, 730):
                d.ellipse((x * s, 366 * s, (x + 66) * s, 432 * s), fill=(120, 40, 44), outline=INK, width=7 * s)
            d.rectangle((0, 424 * s, w * s, h * s), fill=(176, 168, 156), outline=INK, width=5 * s)
        im.paste(l := S(w, h, f), (0, 0), l)
        return im
    if kind == "selva":
        im = grad(w, h, (128, 200, 214), (214, 238, 214)).copy()

        def f(d, s):
            for x, y, r in ((40, 250, 110), (190, 210, 120), (360, 240, 110), (540, 200, 130), (720, 240, 120), (840, 220, 90)):
                d.ellipse(((x - r) * s, (y - r) * s, (x + r) * s, (y + r) * s), fill=(48, 122, 70), outline=INK, width=5 * s)
            d.rectangle((0, 330 * s, w * s, h * s), fill=(150, 108, 62))
            d.line((0, 330 * s, w * s, 330 * s), fill=INK, width=5 * s)
        im.paste(l := S(w, h, f), (0, 0), l)
        return im
    return es.bg(kind, w, h)


# ---------------- objetos nuevos ----------------
_viejo = es.obj.__wrapped__


@functools.lru_cache(None)
def obj2(kind):
    if kind == "dolares":
        def f(d, s):
            for i in range(3):
                y = 52 + i * 24
                d.rounded_rectangle((12 * s, y * s, 148 * s, (y + 50) * s), 7 * s, fill=(112, 176, 116), outline=INK, width=6 * s)
            d.ellipse((58 * s, 102 * s, 102 * s, 146 * s), fill=(206, 234, 196), outline=INK, width=5 * s)
            d.text((69 * s, 98 * s), "$", font=F(38 * s, "Black"), fill=(30, 92, 50))
        return S(160, 160, f)
    if kind == "muela":
        def f(d, s):
            d.polygon([(x * s, y * s) for x, y in ((36, 40), (60, 26), (80, 38), (100, 26), (124, 40), (128, 76), (116, 100), (110, 142), (94, 142), (82, 104), (76, 104), (66, 142), (50, 142), (44, 100), (32, 76))],
                      fill=(255, 253, 244), outline=INK, width=7 * s)
        return S(160, 160, f)
    return _viejo(kind)


es.obj = obj2
es._obj.cache_clear()


# ---------------- escenas ----------------
def pizarra(it, t, w, h):
    im = cache("pizarra", w, h).copy()
    d = ImageDraw.Draw(im)
    W = (236, 244, 236)
    cx, cy = 440, 210
    k = ease(t / 1.0)
    for a in (0, 60, 120):                                    # átomo que se dibuja
        pts = []
        for i in range(int(48 * k) + 1):
            q = i / 48 * 2 * math.pi
            x, y = 92 * math.cos(q), 32 * math.sin(q)
            r = math.radians(a)
            pts.append((cx + x * math.cos(r) - y * math.sin(r), cy + x * math.sin(r) + y * math.cos(r)))
        if len(pts) > 1:
            d.line(pts, fill=W, width=5, joint="curve")
        q = t * 3 + a
        x, y = 92 * math.cos(q), 32 * math.sin(q)
        r = math.radians(a)
        px, py = cx + x * math.cos(r) - y * math.sin(r), cy + x * math.sin(r) + y * math.cos(r)
        d.ellipse((px - 9, py - 9, px + 9, py + 9), fill=(255, 214, 90))
    d.ellipse((cx - 15, cy - 15, cx + 15, cy + 15), fill=RED)
    k2 = ease((t - .8) / .4)
    if k2 > 0:
        d.line((556, cy, 556 + 60 * k2, cy), fill=W, width=7)
        if k2 > .9:
            d.line([(600, cy - 16), (618, cy), (600, cy + 16)], fill=W, width=7)
    if t > 1.2:
        put(im, "bomba", 700, cy + 4 * math.sin(t * 3), int(170 * max(.05, mu.spring(t - 1.2))))
    if t > .6:
        d.text((560, 332), "PLUTONIO", font=F(36, "Black"), fill=W)
    mu.draw(im, it["who"], 158, h, h * .93, t + .3, gest="senala", talk=1 < t < 4, seed=1)
    return im


def central(it, t, w, h):
    im = cache("central", w, h).copy()
    lay = Image.new("RGBA", (w, h))
    d = ImageDraw.Draw(lay)
    for i in range(7):
        a = (t * .22 + i / 7) % 1
        r = 26 + 50 * a
        x, y = 681 + 60 * a + 8 * math.sin(t + i), 124 - 130 * a
        d.ellipse((x - r, y - r, x + r, y + r), fill=(255, 255, 255, int(220 * (1 - a))))
    im.paste(lay, (0, 0), lay)
    waves(im, 462, t, (58, 140, 186, 255), 5)
    if t > .6:
        es.trebol(im, 446, 214 + 4 * math.sin(t * 2), 62 * mu.spring(t - .6))
    return im


@functools.lru_cache(None)
def _roca(w, h):
    def f(d, s):
        p = [(150, 420), (178, 320), (230, 262), (300, 236), (366, 190), (452, 178), (520, 214), (598, 238), (650, 306), (690, 420)]
        d.polygon([(x * s, y * s) for x, y in p], fill=(156, 142, 122), outline=INK, width=8 * s)
        d.polygon([(x * s, y * s) for x, y in ((214, 288), (300, 242), (366, 196), (452, 184), (520, 220), (600, 246), (560, 262), (470, 236), (380, 250), (300, 284))], fill=(122, 158, 92))
        for q in (((270, 330), (300, 372), (290, 410)), ((430, 290), (412, 340), (436, 396)), ((570, 300), (590, 350), (580, 404))):
            d.line([(x * s, y * s) for x, y in q], fill=(104, 92, 78), width=6 * s, joint="curve")
    return S(w, h, f)


def heli(img, x, y, t, s=1.0):
    lay = Image.new("RGBA", (300, 170))
    d = ImageDraw.Draw(lay)
    d.polygon([(150, 72), (286, 56), (290, 72), (170, 104)], fill=(92, 108, 72), outline=INK, width=5)
    d.ellipse((34, 50, 190, 128), fill=(106, 124, 82), outline=INK, width=6)
    d.pieslice((40, 56, 128, 122), 120, 270, fill=(160, 208, 226), outline=INK, width=5)
    d.rectangle((112, 72, 146, 106), fill=(66, 78, 54), outline=INK, width=4)
    d.line((60, 140, 176, 140), fill=INK, width=7)
    d.line((84, 124, 78, 140), fill=INK, width=5)
    d.line((150, 124, 156, 140), fill=INK, width=5)
    d.line((112, 50, 112, 30), fill=INK, width=8)
    r = 108 * abs(math.cos(t * 24)) + 12
    d.line((112 - r, 30, 112 + r, 30), fill=INK, width=7)
    r = 22 * abs(math.sin(t * 30)) + 3
    d.line((284, 62 - r, 284, 62 + r), fill=INK, width=5)
    if s != 1:
        lay = lay.resize((int(300 * s), int(170 * s)), Image.BILINEAR)
    img.paste(lay, (round(x - 112 * s), round(y - 80 * s)), lay)


def islote(it, t, w, h):
    fase = it.get("fase", "vacio")
    im = es.bg("mar", w, h).copy()
    d = ImageDraw.Draw(im)
    d.polygon([(560, 372), (680, 300), (760, 322), (w, 262), (w, 380), (560, 380)], fill=(178, 160, 140))
    waves(im, 364, t, (78, 160, 206, 255), 6, 1.2, 180)
    im.paste(r := _roca(w, h), (0, 0), r)
    if fase == "marruecos":
        if t > .5:
            bandera(im, "ma", 440, 190, 84, t, ease((t - .7) / 1.3))
        d = ImageDraw.Draw(im)
        k = mu.spring(t - .2)
        if t > .2:
            d.polygon([(480, 226), (540, 226 - 66 * k), (606, 240)], fill=(196, 176, 120), outline=INK, width=6)
        mu.draw(im, "gendarme_ma", 316, 262, 190, t + .1, gest="saluda", seed=1)
    elif fase == "espana":
        k = ease((t - .2) / 1.6)
        hx, hy = 960 - 480 * k, 66 + 8 * math.sin(t * 3)
        if t > 1.9:
            d = ImageDraw.Draw(im)
            d.line((hx, hy + 40, 480, 200), fill=INK, width=4)
            y = min(1, (t - 1.9) / .7)
            mu.draw(im, "soldado_es", 480, round(hy + 60 + (206 - hy - 60) * y + 40), 160, 5 + t, gest="quieto", seed=3)
        heli(im, hx, hy, t, 1.0)
        heli(im, 1080 - 420 * ease((t - .8) / 2.0) + 30, 40 + 6 * math.sin(t * 2.6), t + .3, .55)
        if t > 1.2:
            mu.draw(im, "soldado_es", 316, 262, 190, t - 1.2, gest="senala", seed=1)
        if t > 2.4:
            bandera(im, "es", 580, 236, 84, t, ease((t - 2.5) / .9))
    else:
        d = ImageDraw.Draw(im)
        for i in range(4):
            x, y = (t * 60 + i * 110) % (w + 120) - 60, 70 + i * 22 + 8 * math.sin(t * 3 + i)
            v = 11 * math.sin(t * 9 + i)
            d.line([(x - 20, y - v), (x, y), (x + 20, y - v)], fill=INK, width=5, joint="curve")
        tag(im, 430, 120, "Nadie", ease((t - .7) / .3))
    waves(im, 412, t, (46, 138, 188, 245), 8, 1.6, 150, 1)
    return im


def duo(it, t, w, h):
    im = cache(it.get("fondo", "congreso"), w, h).copy()
    if it.get("fondo") == "mar":
        waves(im, h * .66, t, (66, 142, 186, 255), 6)
    ta = t % 5 < 2.5
    mu.draw(im, it["a"], w * .235, h, h * .93, t + .3, gest="explica" if ta else "quieto", talk=ta, seed=1)
    mu.draw(im, it["b"], w * .765, h, h * .93, t + .15, gest="duda" if ta else "explica", talk=not ta, seed=2)
    if it.get("obj") and t > .3:
        put(im, it["obj"], w / 2, h * .46 + 9 * math.sin(t * 3), int(200 * max(.05, mu.spring(t - .3))), 8 * math.sin(t * 4))
    if it.get("fondo") == "nieve":
        d = ImageDraw.Draw(im)
        for i in range(46):
            x = (i * 97 + 26 * math.sin(t + i) - t * 40) % w
            y = (i * 61 + t * (70 + i % 5 * 16)) % h
            r = 3 + i % 3
            d.ellipse((x - r, y - r, x + r, y + r), fill=(255, 255, 255))
    tag(im, w * .235, h - 56, it.get("na"), ease((t - .4) / .3))
    tag(im, w * .765, h - 56, it.get("nb"), ease((t - .6) / .3))
    return im


def atril(it, t, w, h):
    im = grad(w, h, (52, 70, 112), (24, 32, 58)).copy()
    for x in (90, w - 250):
        bandera(im, it.get("fondo", "es"), x, h + 20, 170, t * .5)
    d = ImageDraw.Draw(im)
    mu.draw(im, it["who"], w / 2, h, h * .96, t + .35, gest="explica", talk=t > .4, seed=1)
    d.rounded_rectangle((w / 2 - 150, h - 92, w / 2 + 150, h + 20), 14, fill=(126, 82, 50), outline=INK, width=7)
    for dx in (-54, 0, 54):
        d.line((w / 2 + dx, h - 90, w / 2 + dx * .7, h - 134), fill=INK, width=7)
        d.ellipse((w / 2 + dx * .7 - 14, h - 158, w / 2 + dx * .7 + 14, h - 126), fill=(70, 74, 86), outline=INK, width=4)
    if int(t * 2.2) % 3 == 0 and (t * 2.2) % 1 < .22:         # flases, suaves
        lay = Image.new("RGBA", (w, h), (255, 255, 255, 46))
        im.paste(lay, (0, 0), lay)
    return im


def istmo(it, t, w, h):
    """Vista aérea: la arena cierra el canal entre la isla y la costa."""
    im = grad(w, h, (52, 146, 192), (36, 118, 168)).copy()
    d = ImageDraw.Draw(im)
    for i in range(14):
        x, y = (i * 137 + t * 22) % (w + 80) - 40, 40 + (i * 79) % 320
        d.arc((x - 26, y - 8, x + 26, y + 12), 200, 340, fill=(150, 212, 234), width=4)
    d.polygon([(0, 392), (150, 372), (330, 396), (520, 376), (700, 398), (w, 370), (w, h), (0, h)], fill=(214, 184, 130), outline=INK, width=6)
    d.polygon([(0, 440), (220, 424), (480, 444), (w, 420), (w, h), (0, h)], fill=(166, 150, 100))
    k = ease((t - 1.6) / 1.8)
    if k > 0:                                                 # arena
        wd = 20 + 46 * k
        top = 392 - 150 * k
        d.polygon([(420 - wd - 24, 396), (420 - wd, top), (420 + wd, top), (420 + wd + 24, 396)], fill=(236, 208, 152))
        for i in range(24):
            a = (t * .9 + i / 24) % 1
            if k < 1:
                x = 420 + (i % 9 - 4) * 13
                y = 396 - 150 * k * a
                d.ellipse((x - 4, y - 4, x + 4, y + 4), fill=(250, 232, 190))
    r = _roca(w, h).resize((int(w * .62), int(h * .62)), Image.LANCZOS) if not _mem.get("r") else _mem["r"]
    _mem["r"] = r
    im.paste(r, (420 - r.width // 2, 8), r)
    d = ImageDraw.Draw(im)
    if t > .4:
        bandera(im, "es", 408, 128, 58, t)
    if t > 3.6:                                               # la frontera
        kk = ease((t - 3.6) / .5)
        x0, x1 = 330, 510
        for i in range(8):
            a = x0 + (x1 - x0) * i / 8
            if i / 8 < kk:
                d.line((a, 330, a + 13, 330), fill=RED, width=11)
        tag(im, 640, 306, "85 metros", kk)
    tag(im, 420, 452, "Marruecos", ease((t - .5) / .3))
    return im


_mem = {}


def regla(it, t, w, h):
    im = es._campo(w, h).copy()
    d = ImageDraw.Draw(im)
    x0, full = 40, w - 80
    k = ease((t - .3) / 1.0)
    x1 = x0 + full * 85 / 105 * k
    d.rounded_rectangle((x0, h / 2 - 34, x1, h / 2 + 34), 8, fill=RED, outline=INK, width=6)
    f = F(46, "Black")
    s = f"{int(85 * k)} m"
    if k > .25:
        d.text(((x0 + x1) / 2 - tw(d, "FRONTERA: " + s, f) / 2 if k > .7 else x1 - 130, h / 2 - 28), ("FRONTERA: " if k > .7 else "") + s, font=f, fill=(255, 255, 255))
    d.line((x0, h - 70, x0 + full, h - 70), fill=(255, 255, 255), width=6)
    for x in (x0, x0 + full):
        d.line((x, h - 86, x, h - 54), fill=(255, 255, 255), width=6)
    tag(im, w / 2, h - 94, "Campo de fútbol: unos 105 m", 1)
    return im


def garita(it, t, w, h):
    im = grad(w, h, (124, 194, 236), (226, 242, 248)).copy()
    d = ImageDraw.Draw(im)
    d.polygon([(0, 300), (0, 120), (90, 70), (210, 92), (300, 170), (370, 300)], fill=(166, 150, 130), outline=INK, width=6)
    d.rectangle((60, 44, 150, 110), fill=(240, 236, 226), outline=INK, width=5)
    d.rectangle((92, 66, 116, 110), fill=(90, 110, 140), outline=INK, width=4)
    d.rectangle((0, 292, w, h), fill=(236, 208, 152))
    d.line((0, 292, w, 292), fill=INK, width=5)
    bandera(im, "es", 304, 300, 88, t)
    bandera(im, "ma", 750, 300, 80, t + .4)
    mu.draw(im, "soldado_es", 170, h, h * .84, t + .3, gest="saluda", seed=1)
    mu.draw(im, "gendarme_ma", 668, h, h * .84, t + .15, gest="duda", seed=2)
    d = ImageDraw.Draw(im)
    for i in range(9):
        y = 296 + i * 26
        d.line((w / 2 - 6, y, w / 2 - 6, y + 14), fill=RED, width=12)
    tag(im, 170, h - 54, "España", ease((t - .4) / .3))
    tag(im, 668, h - 54, "Marruecos", ease((t - .6) / .3))
    return im


@functools.lru_cache(None)
def _camello(fr):
    def f(d, s):
        C = (190, 130, 74)
        q = 8 if fr else -8
        for x, o in ((52, q), (76, -q), (128, -q), (150, q)):
            d.line((x * s, 100 * s, (x + o) * s, 168 * s), fill=INK, width=17 * s)
            d.line((x * s, 100 * s, (x + o) * s, 165 * s), fill=C, width=9 * s)
        d.line((152 * s, 92 * s, 186 * s, 80 * s, 194 * s, 40 * s), fill=INK, width=25 * s, joint="curve")
        d.ellipse((40 * s, 66 * s, 168 * s, 122 * s), fill=C, outline=INK, width=5 * s)
        d.ellipse((76 * s, 36 * s, 128 * s, 100 * s), fill=C, outline=INK, width=5 * s)
        d.rectangle((62 * s, 78 * s, 146 * s, 104 * s), fill=C)
        d.line((152 * s, 92 * s, 186 * s, 80 * s, 194 * s, 40 * s), fill=C, width=16 * s, joint="curve")
        d.ellipse((182 * s, 24 * s, 230 * s, 54 * s), fill=C, outline=INK, width=5 * s)
        d.ellipse((202 * s, 32 * s, 209 * s, 39 * s), fill=INK)
        d.rounded_rectangle((78 * s, 40 * s, 126 * s, 84 * s), 9 * s, fill=(186, 48, 56), outline=INK, width=5 * s)
    return S(240, 180, f)


def caravana(it, t, w, h):
    im = cache("arena", w, h).copy()
    d = ImageDraw.Draw(im)
    d.polygon([(40, 338), (130, 232), (250, 338)], fill=(70, 58, 54), outline=INK, width=6)
    d.polygon([(110, 338), (132, 270), (160, 338)], fill=(238, 214, 160), outline=INK, width=4)
    for i in range(4):
        x = (t * 46 + i * 205) % (w + 260) - 240
        y = 238 + 24 * math.sin(x / 150) + 3 * math.sin(t * 7 + i)
        c = _camello(int(t * 4 + i) % 2)
        im.paste(c, (int(x), int(y)), c)
    d = ImageDraw.Draw(im)
    for i in range(16):
        x = (i * 71 + t * 190) % (w + 60) - 30
        y = 420 + (i * 37) % 80
        d.line((x, y, x + 26, y), fill=(240, 196, 128), width=4)
    return im


def cama(it, t, w, h):
    """Un monitor de hospital: sobrio, sin el personaje."""
    im = grad(w, h, (188, 204, 208), (150, 168, 174)).copy()
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((150, 60, 690, 390), 24, fill=(56, 62, 74), outline=INK, width=8)
    d.rounded_rectangle((180, 88, 660, 344), 12, fill=(12, 26, 24), outline=INK, width=5)
    d.rectangle((390, 390, 450, 460), fill=(56, 62, 74), outline=INK, width=6)
    d.rectangle((300, 456, 540, 480), fill=(56, 62, 74), outline=INK, width=6)
    pts = []
    for i in range(0, 470, 4):
        u = (i / 120) % 1
        y = 0
        if .40 < u < .46:
            y = 16
        elif .46 <= u < .52:
            y = -92 * (1 - abs(u - .49) / .03)
        elif .52 <= u < .58:
            y = 30
        if i / 470 <= (t * .55) % 1.25:
            pts.append((185 + i, 220 + y))
    if len(pts) > 1:
        d.line(pts, fill=(110, 250, 150), width=6, joint="curve")
        d.ellipse((pts[-1][0] - 8, pts[-1][1] - 8, pts[-1][0] + 8, pts[-1][1] + 8), fill=(220, 255, 226))
    d.text((204, 100), "NOVIEMBRE DE 1975", font=F(30, "Black"), fill=(110, 250, 150))
    return im


@functools.lru_cache(None)
def _persona(i, fr):
    ropa = ((232, 226, 210), (120, 90, 64), (74, 110, 150), (196, 176, 136), (150, 70, 60))[i % 5]
    piel = ((206, 154, 112), (184, 130, 90), (222, 172, 130))[i % 3]

    def f(d, s):
        q = 9 if fr else -9
        d.line((40 * s, 120 * s, (40 + q) * s, 158 * s), fill=INK, width=14 * s)
        d.line((56 * s, 120 * s, (56 - q) * s, 158 * s), fill=INK, width=14 * s)
        d.rounded_rectangle((24 * s, 58 * s, 72 * s, 138 * s), 17 * s, fill=ropa, outline=INK, width=5 * s)
        d.ellipse((27 * s, 16 * s, 69 * s, 62 * s), fill=piel, outline=INK, width=5 * s)
        d.pieslice((27 * s, 14 * s, 69 * s, 56 * s), 180, 360, fill=(240, 236, 226) if i % 2 else (40, 30, 28), outline=INK, width=4 * s)
        d.ellipse((52 * s, 36 * s, 57 * s, 42 * s), fill=INK)
        d.ellipse((62 * s, 36 * s, 66 * s, 42 * s), fill=INK)
    return S(96, 164, f)


def marcha(it, t, w, h):
    im = cache("arena", w, h).copy()
    n = 0
    for fila, (y, esc, v) in enumerate(((232, .62, 26), (268, .82, 36), (318, 1.05, 48))):
        for i in range(13):
            sp = 78 * esc + 14
            L = sp * 13
            x = (i * sp + t * v + fila * 31) % L - 70
            n = i + fila * 5
            p = _persona(n, int(t * 5 + i) % 2)
            p = _esc(n, int(t * 5 + i) % 2, esc)
            yy = y + 4 * math.sin(t * 9 + i * 1.7)
            if n % 4 == 0:
                bandera(im, "ma", int(x + 66 * esc), int(yy + 90 * esc), int(54 * esc), t + i)
            im.paste(p, (int(x), int(yy)), p)
    tag(im, w / 2, 24, "Unas 350.000 personas", ease((t - .6) / .3))
    return im


@functools.lru_cache(None)
def _esc(n, fr, e):
    p = _persona(n, fr)
    return p.resize((int(p.width * e), int(p.height * e)), Image.LANCZOS)


def cacao(it, t, w, h):
    im = cache("selva", w, h).copy()
    if "cac" not in _mem:
        def f(d, s):
            d.rounded_rectangle((176 * s, 120 * s, 222 * s, 420 * s), 12 * s, fill=(122, 80, 48), outline=INK, width=6 * s)
            for x, y, r in ((90, 100, 80), (200, 70, 96), (310, 104, 82)):
                d.ellipse(((x - r) * s, (y - r + 20) * s, (x + r) * s, (y + r) * s), fill=(64, 142, 72), outline=INK, width=6 * s)
            for x, y, c in ((150, 200, (226, 140, 40)), (246, 220, (200, 74, 46)), (160, 300, (226, 170, 50)), (240, 320, (206, 100, 46))):
                d.ellipse(((x - 24) * s, (y - 40) * s, (x + 24) * s, (y + 40) * s), fill=c, outline=INK, width=5 * s)
                d.line((x * s, (y - 34) * s, x * s, (y + 34) * s), fill=INK, width=3 * s)
            d.rounded_rectangle((440 * s, 270 * s, 640 * s, 440 * s), 40 * s, fill=(206, 172, 118), outline=INK, width=7 * s)
            d.ellipse((456 * s, 240 * s, 624 * s, 310 * s), fill=(92, 52, 32), outline=INK, width=6 * s)
            for i in range(12):
                x, y = 480 + (i * 41) % 122, 256 + (i * 17) % 34
                d.ellipse(((x - 12) * s, (y - 8) * s, (x + 12) * s, (y + 8) * s), fill=(130, 76, 46), outline=INK, width=3 * s)
            d.text((468 * s, 344 * s), "CACAO", font=F(40 * s, "Black"), fill=(92, 52, 32))
        _mem["cac"] = S(700, 450, f)
    k = min(1, mu.spring(t + .1))
    l = _mem["cac"]
    im.paste(l, (50, int(40 + (1 - k) * 200)), l)
    d = ImageDraw.Draw(im)
    for i in range(6):                                        # granos que caen al saco
        a = (t * .9 + i / 6) % 1
        x, y = 570 + (i - 3) * 14, 120 + 170 * a * a
        d.ellipse((x - 12, y - 8, x + 12, y + 8), fill=(130, 76, 46), outline=INK, width=3)
    return im


def barcos(it, t, w, h):
    im = es.bg("mar", w, h).copy()
    d = ImageDraw.Draw(im)
    d.polygon([(0, 372), (0, 240), (90, 210), (190, 262), (260, 372)], fill=(66, 134, 78), outline=INK, width=6)
    waves(im, 350, t, (78, 160, 206, 255), 6, 1.2, 180)
    if "bar" not in _mem:
        def f(d, s):
            P = lambda *q: [(x * s, y * s) for x, y in q]
            d.polygon(P((10, 150), (430, 150), (390, 230), (60, 230)), fill=(38, 48, 76), outline=INK, width=7 * s)
            d.rectangle((14 * s, 150 * s, 424 * s, 164 * s), fill=(200, 48, 52))
            d.rectangle((80 * s, 96 * s, 340 * s, 152 * s), fill=(248, 246, 240), outline=INK, width=6 * s)
            d.rectangle((110 * s, 54 * s, 280 * s, 98 * s), fill=(248, 246, 240), outline=INK, width=6 * s)
            d.rectangle((170 * s, 4 * s, 220 * s, 56 * s), fill=(200, 48, 52), outline=INK, width=6 * s)
            for i in range(6):
                d.ellipse(((98 + i * 40) * s, 112 * s, (118 + i * 40) * s, 132 * s), fill=(110, 170, 200), outline=INK, width=4 * s)
        _mem["bar"] = S(440, 240, f)
    l = _mem["bar"]
    x, y = 180 + t * 46, 176 + 6 * math.sin(t * 2)
    lay = Image.new("RGBA", (w, h))
    d = ImageDraw.Draw(lay)
    for i in range(5):
        a = (t * .4 + i / 5) % 1
        r = 14 + 30 * a
        cx, cy = x + 195 - 130 * a, y - 6 - 90 * a
        d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(120, 120, 128, int(170 * (1 - a))))
    im.paste(lay, (0, 0), lay)
    im.paste(l, (int(x), int(y)), l)
    bandera(im, "es", int(x + 60), int(y + 152), 54, t)
    waves(im, 396, t, (46, 138, 188, 245), 9, 1.6, 150, 1)
    return im


def periodico(it, t, w, h):
    im = grad(w, h, (128, 92, 62), (88, 60, 42)).copy()
    k = min(1, mu.spring(t + .1))
    pw, ph = 600, 460
    p = Image.new("RGB", (pw, ph), (240, 236, 224))
    d = ImageDraw.Draw(p)
    d.rectangle((0, 0, pw - 1, ph - 1), outline=INK, width=6)
    f = F(48, "Black")
    d.text((pw / 2 - tw(d, "EL DIARIO", f) / 2, 14), "EL DIARIO", font=f, fill=(30, 26, 30))
    d.line((24, 80, pw - 24, 80), fill=INK, width=5)
    f = F(38, "Black")
    d.text((pw / 2 - tw(d, it["titulo"], f) / 2, 94), it["titulo"], font=f, fill=(30, 26, 30))
    for c in range(3):
        for i in range(9):
            d.rectangle((30 + c * 186, 164 + i * 30, 30 + c * 186 + (164 if i % 4 != 3 else 100), 176 + i * 30), fill=(172, 166, 156))
    n = int(max(0, t - .7) * 16) if it.get("tachar", True) else 0
    for j in range(min(27, n)):                               # tachones de la censura
        c, i = j % 3, j // 3
        d.rectangle((26 + c * 186, 158 + i * 30, 198 + c * 186, 182 + i * 30), fill=(20, 18, 22))
    p = p.rotate(-2.5, Image.BICUBIC, expand=True, fillcolor=(110, 78, 54))
    im.paste(p, (int((w - p.width) / 2), int(24 + (1 - k) * 300)))
    sello(im, it.get("sello", "CENSURADO"), w / 2, h * .62, (t - it.get("sello_t", 2.2)) / .22, (206, 26, 34), -9, 50, 235)
    return im


def anden(it, t, w, h):
    im = cache("estacion", w, h).copy()
    lay = Image.new("RGBA", (w, h))
    d = ImageDraw.Draw(lay)
    for i in range(6):
        a = (t * .35 + i / 6) % 1
        r = 16 + 44 * a
        x, y = 734 - 150 * a, 122 - 84 * a
        d.ellipse((x - r, y - r, x + r, y + r), fill=(246, 246, 250, int(210 * (1 - a))))
    im.paste(lay, (0, 0), lay)
    k = ease(t / 1.2)
    mu.draw(im, it["a"], w * (.12 + .15 * k), h, h * .82, t + .5, gest="explica", talk=t % 4 < 2 and t > 1.2, seed=1)
    mu.draw(im, it["b"], w * (.88 - .15 * k), h, h * .90, t + .5, gest="explica" if t > 1.2 else "quieto", talk=t % 4 >= 2, seed=2)
    tag(im, w / 2, 124, "Hendaya", 1)
    return im


def lista(it, t, w, h):
    im = cache("vagon", w, h).copy()
    mu.draw(im, it["who"], 190, h, h * .95, t + .3, gest="senala", talk=True, seed=1)
    k = min(1, mu.spring(t + .1))
    x, y = 370, int(24 + (1 - k) * 300)
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((x, y, x + 440, y + 456), 12, fill=(248, 240, 216), outline=INK, width=7)
    f = F(42, "Black")
    d.text((x + 220 - tw(d, it["titulo"], f) / 2, y + 16), it["titulo"], font=f, fill=RED)
    d.line((x + 26, y + 78, x + 414, y + 78), fill=INK, width=4)
    for i, (txt, t0) in enumerate(it["filas"]):
        q = ease((t - t0) / .25)
        if q > 0:
            yy = y + 94 + i * 70
            fs = 38
            while tw(d, txt, F(fs, "Black")) > 330:
                fs -= 2
            d.rounded_rectangle((x + 28, yy + 8, x + 62, yy + 42), 6, fill=(255, 255, 255), outline=INK, width=5)
            d.line([(x + 34, yy + 24), (x + 44, yy + 36), (x + 64, yy + 2)], fill=(28, 122, 62), width=8, joint="curve")
            d.text((x + 80 + (1 - q) * 40, yy + 2), txt, font=F(fs, "Black"), fill=(40, 30, 34))
    return im


def muelas(it, t, w, h):
    """Consulta de dentista: sillón, alicates y muelas que saltan."""
    im = grad(w, h, (188, 226, 226), (226, 244, 240)).copy()
    d = ImageDraw.Draw(im)
    for x in range(0, w, 70):
        d.line((x, 0, x, 420), fill=(172, 212, 212), width=3)
    for y in range(0, 420, 70):
        d.line((0, y, w, y), fill=(172, 212, 212), width=3)
    d.rectangle((0, 420, w, h), fill=(150, 176, 180), outline=INK, width=5)
    d.line((560, 0, 470, 70), fill=INK, width=12)
    d.ellipse((392, 44, 520, 104), fill=(250, 244, 190), outline=INK, width=6)
    mu.draw(im, "adolf_hitler", 260, h, h * .92, t + .3, gest="duda", mouth="o" if t % 1.6 < .9 else "a", seed=1)
    a = 10 * math.sin(t * 7)
    lay = Image.new("RGBA", (240, 240))
    q = ImageDraw.Draw(lay)
    for sg in (-1, 1):
        o = 12 + 8 * math.sin(t * 7)
        q.line([(120, 110), (120 + sg * (34 + o), 230)], fill=INK, width=30)
        q.line([(120, 110), (120 + sg * (34 + o), 228)], fill=(200, 50, 56), width=17)
        q.line([(120, 116), (120 - sg * (20 + o * .6), 60), (120 - sg * 8, 18)], fill=INK, width=28, joint="curve")
        q.line([(120, 116), (120 - sg * (20 + o * .6), 60), (120 - sg * 8, 22)], fill=(186, 194, 204), width=15, joint="curve")
    q.ellipse((104, 96, 136, 128), fill=(120, 128, 140), outline=INK, width=5)
    lay = lay.rotate(52 + a, Image.BICUBIC)
    im.paste(lay, (400, 236), lay)
    n = 4
    for i in range(n):
        t0 = 1.0 + i * .8
        if t < t0:
            continue
        u = min(1, (t - t0) / .7)
        x, y = 430 + (560 + (i % 2) * 130 - 430) * u, 260 + (130 + (i // 2) * 150 - 260) * u - 90 * math.sin(math.pi * u)
        put(im, "muela", x, y + 4 * math.sin(t * 4 + i), 128, (1 - u) * 300 + 8 * math.sin(t * 3 + i))
    return im


def puerta(it, t, w, h):
    """España se queda sola: los embajadores cruzan la puerta."""
    im = grad(w, h, (206, 178, 138), (176, 144, 108)).copy()
    d = ImageDraw.Draw(im)
    d.rectangle((0, 430, w, h), fill=(126, 84, 56), outline=INK, width=5)
    d.rectangle((560, 110, 760, 432), fill=(150, 204, 236), outline=INK, width=9)
    d.polygon([(760, 110), (826, 78), (826, 470), (760, 432)], fill=(140, 88, 52), outline=INK, width=7)
    for i in range(3):
        u = (t - .2 - i * .9) / 2.6
        if 0 < u < 1:
            x = 330 + 330 * ease(u)
            p = _maletin(i)
            e = 1 - .22 * u
            q = p.resize((int(p.width * e), int(p.height * e)), Image.BILINEAR)
            im.paste(q, (int(x - q.width / 2), int(446 - q.height + 5 * abs(math.sin(t * 8 + i)))), q)
    mu.draw(im, it["who"], 190, h, h * .93, t + .3, gest="duda", mouth="o" if t > 1 else "s", seed=1)
    return im


@functools.lru_cache(None)
def _maletin(i):
    c = ((52, 60, 84), (84, 88, 96), (60, 84, 72))[i]

    def f(d, s):
        d.line((60 * s, 190 * s, 56 * s, 276 * s), fill=INK, width=20 * s)
        d.line((92 * s, 190 * s, 98 * s, 276 * s), fill=INK, width=20 * s)
        d.rounded_rectangle((36 * s, 84 * s, 116 * s, 212 * s), 24 * s, fill=c, outline=INK, width=6 * s)
        d.ellipse((46 * s, 26 * s, 106 * s, 94 * s), fill=(236, 190, 156), outline=INK, width=6 * s)
        d.rectangle((50 * s, 6 * s, 102 * s, 42 * s), fill=(30, 30, 38), outline=INK, width=5 * s)
        d.rectangle((36 * s, 38 * s, 116 * s, 48 * s), fill=(30, 30, 38), outline=INK, width=3 * s)
        d.rounded_rectangle((104 * s, 176 * s, 164 * s, 222 * s), 7 * s, fill=(150, 92, 52), outline=INK, width=6 * s)
    return S(176, 290, f)


es.SC.update({f.__name__: f for f in (pizarra, central, islote, duo, atril, istmo, regla, garita, caravana, cama, marcha, cacao, barcos, periodico, anden, lista, muelas, puerta)})

if __name__ == "__main__":
    W_, H_ = 840, 506
    T = [({"scene": "pizarra", "who": "guillermo_velarde"}, 2.5), ({"scene": "central"}, 2), ({"scene": "islote", "fase": "marruecos"}, 2.5), ({"scene": "islote", "fase": "espana"}, 3.3),
         ({"scene": "islote"}, 2), ({"scene": "duo", "a": "franco_1940", "b": "soldado_azul", "na": "Franco", "nb": "División Azul", "fondo": "nieve"}, 2), ({"scene": "atril", "who": "federico_trillo", "fondo": "es"}, 2),
         ({"scene": "istmo"}, 4.4), ({"scene": "regla"}, 2), ({"scene": "garita"}, 2), ({"scene": "caravana"}, 3), ({"scene": "cama"}, 1.6), ({"scene": "marcha"}, 2), ({"scene": "cacao"}, 2), ({"scene": "barcos"}, 2.5),
         ({"scene": "periodico", "titulo": "¿QUÉ PASA EN GUINEA?", "sello": "MATERIA RESERVADA"}, 3), ({"scene": "anden", "a": "franco_1940", "b": "adolf_hitler"}, 2.4),
         ({"scene": "lista", "who": "franco_1940", "titulo": "FRANCO PIDE", "filas": [["Gibraltar", 0], ["Marruecos francés", 0], ["Comida", 0], ["Gasolina", 0], ["Armas", 0]]}, 2), ({"scene": "muelas"}, 4.5), ({"scene": "puerta", "who": "franco_mayor"}, 2.4),
         ({"scene": "duo", "a": "jose_maria_aznar", "b": "soldado_es", "na": "Aznar", "nb": "Ejército", "fondo": "mar"}, 1.5)]
    o = Image.new("RGB", (560 * 4, 337 * 6))
    for i, (it, t) in enumerate(T):
        o.paste(es.scene(it, t, W_, H_).resize((560, 337)), (i % 4 * 560, i // 4 * 337))
    o.save("/tmp/escenas2.jpg", quality=88)
