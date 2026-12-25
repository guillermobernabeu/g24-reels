"""Más escenas dibujadas (historia y fronteras) para el motor v7; se registran solas en escenas.SC.

pizarra   científico y pizarra con el átomo        {"who"}
central   central nuclear con humo de vapor        {}
islote    Perejil con banderas                     {"fase": "marruecos|espana|vacio|medida"}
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
penon     peñón con fuerte; {"noche", "galeon", "soldado", "text"}
gomeras   el peñón no es La Gomera                 {}
malabo    ciudad tropical con catedral              {"flag", "text"}
estacion  tren que entra en la estación             {"nombre"}
fortin    fuerte en el desierto                    {"flag", "who", "text"}
urna      urna vacía y años que pasan              {"text", "anios", "nota"}
verja     verja de Gibraltar                       {"fase": "cerrada|abierta|fuera", "a", "b", "c"}
oro       cajas de oro y contador                  {"n", "vacio", "who", "text"}
senal     señal de stop arrancada                  {"who"}
enclave   trozo de país dentro de otro             {"fuera", "casa", "dentro", "via"}
lineas    Bir Tawil y Hala'ib                      {"modo": "eg|sd|nadie", "text"}
hemiciclo Congreso                                 {"sit", "nn"} o {"who"}
tanques   tanques de noche                         {"text"}
diomedes  dos islas                                {"dist", "dias": [[a, b], [a, b]], "hielo", "who"}
bunker    pantalla que avisa de misiles            {"n", "who", "falsa"}
concurso  escenario de festival                    {"who", "canta", "marcador", "text"}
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
    if it.get("comparar"):                                    # pocos misiles frente a cientos
        (s1, n1), (s2, n2) = it["comparar"]
        f = F(34, "Black")
        for x0, s, n, t0 in ((350, s1, n1, .3), (580, s2, n2, 1.6)):
            if t > t0:
                d.text((x0 + 95 - tw(d, s, f) / 2, 90), s, font=f, fill=(255, 214, 90))
                c, g, z = (10, 19, 1) if n > 20 else (3, 62, 2.6)
                for i in range(int(n * ease((t - t0) / 1.4) + .5)):
                    x, y = x0 + (i % c) * g + (0 if n > 20 else 14), 146 + (i // c) * g * 1.25
                    d.polygon([(x, y + 14 * z), (x, y + 5 * z), (x + 4 * z, y), (x + 8 * z, y + 5 * z), (x + 8 * z, y + 14 * z)], fill=(255, 112, 96) if n > 20 else W)
        mu.draw(im, it["who"], 158, h, h * .93, t + .3, gest="senala", talk=1 < t < 4, seed=1)
        return im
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
        if fase == "medida":
            k = ease((t - 1.6) / .8)
            tag(im, 380, 120, "Perejil", ease((t - .4) / .3))
            tag(im, 760, 232, "Marruecos", ease((t - 2.4) / .3))
        else:
            k = 0
            tag(im, 430, 120, "Nadie", ease((t - .7) / .3))
    waves(im, 412, t, (46, 138, 188, 245), 8, 1.6, 150, 1)
    if fase == "medida" and k > 0:
        d = ImageDraw.Draw(im)
        d.line((676, 330, 676 + 84 * k, 330), fill=RED, width=9)
        for x in (676, 676 + 84 * k):
            d.line((x, 312, x, 348), fill=RED, width=9)
        tag(im, 716, 384, "200 m", ease((t - 2.0) / .3))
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
    if it.get("fondo") == "liso":                             # sin banderas: cortina
        e = ImageDraw.Draw(im)
        for i in range(12): e.rectangle((i * 72, -5, i * 72 + 72, h + 5), fill=((74, 78, 92), (62, 66, 80))[i % 2], outline=(46, 48, 60), width=3)
    else:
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
    bandera(im, it.get("a", "es"), 304, 300, 88, t)
    bandera(im, it.get("b", "ma"), 750, 300, 80, t + .4)
    mu.draw(im, it.get("who", "soldado_es"), 170, h, h * .84, t + .3, gest="saluda", seed=1)
    mu.draw(im, it.get("who2", "gendarme_ma"), 668, h, h * .84, t + .15, gest="duda", seed=2)
    d = ImageDraw.Draw(im)
    for i in range(9):
        y = 296 + i * 26
        d.line((w / 2 - 6, y, w / 2 - 6, y + 14), fill=RED, width=12)
    tag(im, 170, h - 54, it.get("na", "España"), ease((t - .4) / .3))
    tag(im, 668, h - 54, it.get("nb", "Marruecos"), ease((t - .6) / .3))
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


@functools.lru_cache(None)
def _calle_m(kind, w, h):
    im = grad(w, h, (150, 192, 222), (232, 230, 214)).copy()

    def f(d, s):
        P = lambda q, c, k=6: d.polygon([(a * s, b * s) for a, b in q], fill=c, outline=INK, width=int(k * s))
        R = lambda a, b, c, e, col, k=5: d.rectangle((a * s, b * s, c * s, e * s), fill=col, outline=INK, width=int(k * s))
        if kind == "ciudad":
            for i, (x, y, c) in enumerate(((-30, 110, (236, 222, 196)), (150, 80, (226, 208, 182)), (340, 120, (240, 230, 208)), (520, 86, (228, 212, 186)), (700, 116, (238, 224, 200)))):
                P([(x, y), (x + 24, y - 54), (x + 156, y - 54), (x + 180, y)], (104, 114, 134))
                R(x + 40, y - 40, x + 66, y - 8, (246, 220, 140), 4); R(x + 112, y - 40, x + 138, y - 8, (246, 220, 140), 4)
                R(x, y, x + 180, 400, c)
                for yy in range(y + 18, 300, 58):
                    for xx in (22, 76, 130):
                        R(x + xx, yy, x + xx + 28, yy + 38, (112, 140, 160), 4)
            d.rectangle((-10, 296 * s, (w + 10) * s, (h + 10) * s), fill=(168, 160, 152), outline=INK, width=int(5 * s))
        else:
            P([(-10, 260), (140, 130), (280, 240), (440, 110), (620, 236), (740, 160), (w + 10, 240), (w + 10, 330), (-10, 330)], (92, 142, 110))
            d.rectangle((-10, 280 * s, (w + 10) * s, (h + 10) * s), fill=(150, 186, 96), outline=INK, width=int(5 * s))
            for i in range(26):
                x, y = (i * 97) % w, 292 + (i * 53) % 200
                d.line((x * s, y * s, x * s, (y - 26) * s), fill=(70, 124, 60), width=int(6 * s)); d.line((x * s, (y - 14) * s, (x + 14) * s, (y - 28) * s), fill=(70, 124, 60), width=int(5 * s))
    l = S(w, h, f); im.paste(l, (0, 0), l)
    return im


def marcha(it, t, w, h):
    if it.get("fondo"):
        im = _calle_m(it["fondo"], w, h).copy()
    else:
        im = cache("arena", w, h).copy() if not it.get("puerto") else es.bg("mar", w, h).copy()
    if it.get("puerto"):
        waves(im, 200, t, (46, 138, 188, 245), 7, 1.2, 170)
        ImageDraw.Draw(im).rectangle((0, 300, w, h), fill=(170, 160, 146))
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
                bandera(im, it.get("flag", "ma"), int(x + 66 * esc), int(yy + 90 * esc), int(54 * esc), t + i)
            im.paste(p, (int(x), int(yy)), p)
    tag(im, w / 2, 24, it.get("text", "Unas 350.000 personas"), ease((t - .6) / .3))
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
    d.polygon([(0, 372), (0, 240), (90, 210), (190, 262), (260, 372)], fill=(216, 176, 112) if it.get("tierra") == "arena" else (66, 134, 78), outline=INK, width=6)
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
    bandera(im, it.get("flag", "es"), int(x + 60), int(y + 152), 54, t)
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


@functools.lru_cache(None)
def _fuerte(w, h):
    """Roca alta con murallas y casas blancas."""
    def f(d, s):
        P = lambda q: [(x * s, y * s) for x, y in q]
        d.polygon(P([(196, 430), (216, 330), (250, 270), (262, 190), (330, 150), (420, 128), (500, 158), (552, 210), (586, 300), (640, 352), (668, 430)]), fill=(150, 132, 112), outline=INK, width=8 * s)
        for q in (((290, 300), (312, 350), (300, 410)), ((520, 280), (540, 340), (526, 404)), ((404, 300), (396, 360), (418, 410))):
            d.line(P(q), fill=(108, 92, 76), width=6 * s, joint="curve")
        for x, y, a, b in ((286, 226, 90, 62), (382, 206, 96, 70), (482, 236, 78, 56), (330, 288, 84, 48), (446, 300, 92, 46), (548, 330, 62, 40)):
            d.rectangle((x * s, y * s, (x + a) * s, (y + b) * s), fill=(244, 240, 230), outline=INK, width=5 * s)
            d.rectangle((x * s, (y - 10) * s, (x + a) * s, y * s), fill=(196, 108, 74), outline=INK, width=4 * s)
            for i in range(int(a // 30)):
                d.rectangle(((x + 12 + i * 28) * s, (y + 14) * s, (x + 24 + i * 28) * s, (y + 32) * s), fill=(84, 112, 140))
        d.rectangle((392 * s, 92 * s, 448 * s, 190 * s), fill=(232, 224, 208), outline=INK, width=6 * s)
        for i in range(3):
            d.rectangle(((388 + i * 24) * s, 78 * s, (402 + i * 24) * s, 96 * s), fill=(232, 224, 208), outline=INK, width=4 * s)
    return S(w, h, f)


def _galeon(img, x, y, t, s=1.0):
    y += 5 * math.sin(t * 2)
    d = ImageDraw.Draw(img)
    P = lambda q: [(x + a * s, y + b * s) for a, b in q]
    for a in (-38, 26):
        d.line(P([(a, 0), (a, -118)]), fill=INK, width=7)
        for b in (-110, -62):
            d.polygon(P([(a - 34, b), (a + 34, b), (a + 42, b + 42), (a - 26, b + 42)]), fill=(248, 240, 220), outline=INK, width=4)
    d.line(P([(26, -96), (26, -76)]), fill=RED, width=9)
    d.polygon(P([(-92, -26), (-70, 4), (64, 4), (96, -34), (70, 42), (-66, 42)]), fill=(128, 78, 44), outline=INK, width=6)


def penon(it, t, w, h):
    noche = it.get("noche")
    if noche:
        im = grad(w, h, (16, 22, 52), (52, 66, 110)).copy()
        d = ImageDraw.Draw(im)
        for i in range(40):
            x, y = (i * 197) % w, (i * 83) % 260
            r = 2 + (math.sin(t * 3 + i) > .4)
            d.ellipse((x - r, y - r, x + r, y + r), fill=(240, 236, 210))
        d.ellipse((690, 40, 760, 110), fill=(250, 240, 200))
        a, b = (30, 62, 110, 255), (22, 48, 92, 245)
    else:
        im = es.bg("mar", w, h).copy()
        a, b = (78, 160, 206, 255), (46, 138, 188, 245)
    d = ImageDraw.Draw(im)
    if not it.get("galeon"):
        d.polygon([(600, 420), (680, 348), (760, 300), (w, 230), (w, 430), (600, 430)], fill=(70, 66, 76) if noche else (190, 168, 138), outline=INK, width=6)
    waves(im, 390, t, a, 6, 1.2, 180)
    r = _mem.setdefault("fuerte", _fuerte(w, h).resize((706, 425), Image.LANCZOS))
    if noche:
        r = _mem.setdefault("noche", Image.merge("RGBA", [*(c.point(lambda v, k=k: int(v * k)) for c, k in zip(r.split()[:3], (.42, .45, .62))), r.split()[3]]))
    im.paste(r, (67, 69), r)
    if noche:
        d = ImageDraw.Draw(im)
        for i, (x, y) in enumerate(((298, 240), (422, 220), (494, 250), (458, 314), (342, 302))):
            if t > .3 + i * .25:
                x, y = 67 + x * .84, 69 + y * .84
                d.rectangle((x, y, x + 11, y + 16), fill=(255, 214, 96))
    bandera(im, "es", 419, 140, 58, t, ease((t - .2) / .7))
    if it.get("galeon"):
        k = ease(t / 2.6)
        _galeon(im, -80 + 230 * k, 400, t, 1.0)
        _galeon(im, w + 80 - 170 * k, 372, t + 1, .7)
    waves(im, 428, t, b, 8, 1.6, 150, 1)
    if it.get("soldado"):
        mu.draw(im, "soldado_es", 700, h + 20, 330, t, gest="saluda", seed=1)
    tag(im, 400, h - 62, it.get("text"), ease((t - .5) / .3))
    return im


def gomeras(it, t, w, h):
    """El peñón a la izquierda y la isla canaria a la derecha, con un «no es lo mismo»."""
    im = es.bg("mar", w, h).copy()
    waves(im, 372, t, (78, 160, 206, 255), 6, 1.2, 180)
    r = _mem.setdefault("f2", _fuerte(w, h).resize((w // 2 + 40, h // 2 + 24), Image.LANCZOS))
    im.paste(r, (-10, 152), r)
    d = ImageDraw.Draw(im)
    d.polygon([(500, 400), (540, 330), (600, 262), (650, 226), (700, 250), (760, 320), (812, 400)], fill=(86, 140, 84), outline=INK, width=7)
    for x in (560, 610, 700, 752):
        y = 366 - 20 * (x % 3)
        d.line((x, y, x + 3, y - 38), fill=(120, 84, 52), width=7)
        for a in range(5):
            q = math.pi * (1 + a / 4)
            d.line((x + 3, y - 38, x + 3 + 28 * math.cos(q), y - 38 + 18 * math.sin(q) + 8), fill=(36, 96, 52), width=6)
    waves(im, 402, t, (46, 138, 188, 245), 8, 1.6, 150, 1)
    tag(im, 206, 120, "Peñón de Vélez", ease((t - .2) / .3))
    tag(im, 656, 180, "La Gomera", ease((t - .9) / .3))
    k = mu.spring(t - 1.3) if t > 1.3 else 0
    if k > 0:
        d = ImageDraw.Draw(im)
        q = 44 * k
        d.ellipse((436 - q, 260 - q, 436 + q, 260 + q), fill=RED, outline=(255, 255, 255), width=6)
        for y in (-13, 13):
            d.line((436 - 22 * k, 260 + y * k, 436 + 22 * k, 260 + y * k), fill=(255, 255, 255), width=9)
        d.line((436 - 16 * k, 260 + 28 * k, 436 + 16 * k, 260 - 28 * k), fill=(255, 255, 255), width=8)
    return im


def malabo(it, t, w, h):
    """Ciudad tropical con catedral de dos torres y volcán."""
    im = grad(w, h, (120, 196, 230), (236, 244, 226)).copy()
    d = ImageDraw.Draw(im)
    d.polygon([(0, 350), (150, 250), (330, 110), (430, 104), (600, 230), (w, 330), (w, 380), (0, 380)], fill=(92, 138, 104), outline=INK, width=6)
    for i in range(3):                                        # nubes
        x = (i * 330 + t * 16) % (w + 240) - 120
        for a, b, r in ((0, 0, 34), (36, -14, 40), (78, 2, 32)):
            d.ellipse((x + a - r, 130 + 34 * i + b - r * .6, x + a + r, 130 + 34 * i + b + r * .6), fill=(255, 255, 255))
    d.rectangle((0, 372, w, h), fill=(186, 152, 106))
    d.line((0, 372, w, 372), fill=INK, width=5)
    c, o = (244, 214, 140), (196, 104, 70)
    d.rectangle((340, 220, 500, 420), fill=c, outline=INK, width=6)
    d.polygon([(334, 224), (420, 158), (506, 224)], fill=o, outline=INK, width=6)
    for x in (270, 500):
        d.rectangle((x, 170, x + 72, 420), fill=c, outline=INK, width=6)
        d.polygon([(x - 8, 172), (x + 36, 56), (x + 80, 172)], fill=o, outline=INK, width=6)
        d.line((x + 36, 56, x + 36, 26), fill=INK, width=6)
        d.line((x + 24, 38, x + 48, 38), fill=INK, width=6)
        for y in (204, 280):
            d.rounded_rectangle((x + 20, y, x + 52, y + 50), 14, fill=(74, 98, 120), outline=INK, width=4)
    d.ellipse((392, 240, 448, 296), fill=(110, 160, 190), outline=INK, width=5)
    d.rounded_rectangle((384, 326, 456, 420), 30, fill=(110, 72, 48), outline=INK, width=5)
    for x, y, k in ((110, 440, 1.25), (690, 446, 1.35), (196, 424, .8), (770, 420, .9)):
        a = 6 * math.sin(t * 1.6 + x)
        d.line((x, y, x + a, y - 150 * k), fill=INK, width=int(20 * k)); d.line((x, y, x + a, y - 150 * k), fill=(140, 98, 62), width=int(11 * k))
        for j in range(7):
            q = math.pi * (1 + j / 6)
            p = [(x + a, y - 150 * k), (x + a + 50 * k * math.cos(q), y - 150 * k + 46 * k * math.sin(q)), (x + a * 1.6 + 88 * k * math.cos(q), y - 150 * k + 36 * k * math.sin(q) + 34 * k)]
            d.line(p, fill=INK, width=int(17 * k), joint="curve"); d.line(p, fill=(44, 126, 70), width=int(9 * k), joint="curve")
    bandera(im, it.get("flag", "gq"), 604, 420, 92, t, ease((t - .3) / .9))
    tag(im, w / 2, h - 46, it.get("text", "Malabo"), ease((t - .5) / .3))
    return im


def estacion(it, t, w, h):
    """Estación con un tren que entra."""
    im = grad(w, h, (148, 176, 196), (222, 222, 210)).copy()
    d = ImageDraw.Draw(im)
    d.polygon([(0, 300), (180, 210), (380, 280), (620, 190), (w, 270), (w, 380), (0, 380)], fill=(120, 140, 126))
    d.rectangle((90, 130, 750, 372), fill=(228, 208, 170), outline=INK, width=6)
    d.polygon([(66, 136), (130, 74), (710, 74), (774, 136)], fill=(150, 72, 58), outline=INK, width=6)
    d.rectangle((350, 60, 490, 372), fill=(238, 220, 186), outline=INK, width=6)
    d.polygon([(340, 64), (420, 14), (500, 64)], fill=(150, 72, 58), outline=INK, width=6)
    d.ellipse((384, 74, 456, 146), fill=(255, 255, 255), outline=INK, width=6)
    a = t * 2.2
    d.line((420, 110, 420 + 26 * math.sin(a), 110 - 26 * math.cos(a)), fill=INK, width=5)
    d.line((420, 110, 420 + 17 * math.sin(a / 12 + 1.6), 110 - 17 * math.cos(a / 12 + 1.6)), fill=INK, width=7)
    for x in (126, 206, 286, 520, 600, 680):
        d.rounded_rectangle((x, 176, x + 46, 256), 20, fill=(84, 112, 134), outline=INK, width=5)
        d.rectangle((x, 286, x + 46, 372), fill=(120, 84, 56), outline=INK, width=4)
    d.rectangle((300, 170, 540, 216), fill=(28, 52, 96), outline=INK, width=5)
    f = F(32, "Black"); s = it.get("nombre", "HENDAYE")
    d.text((420 - tw(d, s, f) / 2, 174), s, font=f, fill=(255, 255, 255))
    d.rectangle((0, 372, w, 400), fill=(170, 160, 148), outline=INK, width=4)
    d.rectangle((0, 400, w, h), fill=(112, 104, 98))
    for x in range(-20, w, 60):
        d.rectangle((x, 470, x + 34, 484), fill=(92, 66, 48))
    d.line((0, 468, w, 468), fill=(60, 60, 66), width=7)
    x0 = w + 30 - (w - 190) * ease((t - .5) / 2.6)               # locomotora hacia la izquierda y vagones
    for i in range(4):
        q = (t * .8 + i / 4) % 1
        r = 14 + 34 * q
        d.ellipse((x0 + 58 + 120 * q - r, 250 - 130 * q - r, x0 + 58 + 120 * q + r, 250 - 130 * q + r), fill=(236, 236, 236))
    for j in range(3):
        v = x0 + 250 + j * 300
        d.rounded_rectangle((v, 300, v + 286, 446), 12, fill=(58, 82, 74), outline=INK, width=6)
        for z in range(4):
            d.rectangle((v + 20 + z * 66, 324, v + 62 + z * 66, 370), fill=(250, 224, 150), outline=INK, width=4)
        for z in (50, 236):
            d.ellipse((v + z - 24, 424, v + z + 24, 472), fill=(50, 50, 56), outline=INK, width=6)
    d.rounded_rectangle((x0, 320, x0 + 180, 420), 26, fill=(44, 46, 54), outline=INK, width=6)
    d.rectangle((x0 + 150, 276, x0 + 240, 440), fill=(150, 40, 44), outline=INK, width=6)
    d.rectangle((x0 + 168, 296, x0 + 222, 344), fill=(180, 214, 226), outline=INK, width=4)
    d.rectangle((x0 + 40, 268, x0 + 72, 324), fill=(44, 46, 54), outline=INK, width=6)
    d.polygon([(x0 + 10, 420), (x0 - 30, 464), (x0 + 60, 464)], fill=(150, 40, 44), outline=INK, width=5)
    for z in (44, 110, 196):
        d.ellipse((x0 + z - 32, 408, x0 + z + 32, 472), fill=(50, 50, 56), outline=INK, width=6)
        q = t * 6
        d.line((x0 + z, 440, x0 + z + 24 * math.cos(q), 440 + 24 * math.sin(q)), fill=(200, 200, 206), width=5)
    return im


def fortin(it, t, w, h):
    """Fuerte blanco en el desierto con bandera y centinela."""
    im = cache("arena", w, h).copy()
    d = ImageDraw.Draw(im)
    B = (246, 238, 220)
    d.rectangle((150, 190, 690, 380), fill=B, outline=INK, width=7)
    for x in range(156, 680, 44):
        d.rectangle((x, 166, x + 24, 194), fill=B, outline=INK, width=5)
    for x in (110, 620):
        d.rectangle((x, 120, x + 110, 384), fill=(238, 226, 200), outline=INK, width=7)
        for a in range(3):
            d.rectangle((x + 4 + a * 40, 98, x + 26 + a * 40, 124), fill=(238, 226, 200), outline=INK, width=5)
        d.rectangle((x + 44, 180, x + 66, 226), fill=(70, 58, 52))
    d.pieslice((360, 230, 480, 470), 180, 360, fill=(120, 80, 50), outline=INK, width=6)
    d.rectangle((360, 350, 480, 384), fill=(120, 80, 50))
    d.line((420, 236, 420, 384), fill=INK, width=5)
    d.rectangle((90, 380, 750, 392), fill=INK)
    bandera(im, it.get("flag", "es"), 420, 190, 72, t, ease((t - .2) / .9))
    if it.get("who", "soldado_es"):
        mu.draw(im, it.get("who", "soldado_es"), 250, h + 10, 300, t, gest="saluda", seed=1)
    d = ImageDraw.Draw(im)
    for i in range(16):
        x = (i * 71 + t * 190) % (w + 60) - 30
        y = 420 + (i * 37) % 80
        d.line((x, y, x + 26, y), fill=(240, 196, 128), width=4)
    tag(im, 600, h - 40 - 20, it.get("text"), ease((t - .6) / .3))
    return im


def urna(it, t, w, h):
    """Urna vacía con telaraña y los años que pasan."""
    im = grad(w, h, (206, 186, 156), (160, 134, 104)).copy()
    d = ImageDraw.Draw(im)
    d.rectangle((0, 400, w, h), fill=(110, 78, 54)); d.line((0, 400, w, 400), fill=INK, width=6)
    d.rectangle((120, 190, 420, 410), fill=(214, 234, 240), outline=INK, width=8)
    d.rectangle((104, 160, 436, 196), fill=(240, 240, 244), outline=INK, width=7)
    d.rectangle((210, 172, 330, 184), fill=INK)
    f = F(34, "Black"); s = it.get("text", "REFERÉNDUM")
    d.text((270 - tw(d, s, f) / 2, 276), s, font=f, fill=(40, 60, 90))
    k = ease((t - .8) / 1.6)
    for q in range(6):                                        # telaraña
        a = q / 5 * math.pi / 2
        d.line((420, 196, 420 - 130 * k * math.sin(a), 196 + 130 * k * math.cos(a)), fill=(120, 130, 140), width=3)
    for r in (40, 75, 110):
        if r < 130 * k:
            d.line([(420 - r * math.sin(q / 5 * math.pi / 2), 196 + r * math.cos(q / 5 * math.pi / 2)) for q in range(6)], fill=(120, 130, 140), width=3)
    a0, a1 = it.get("anios", [1991, 2026])
    y = int(a0 + (a1 - a0) * ease((t - .6) / 3.2))
    d.rounded_rectangle((520, 150, 760, 390), 14, fill=(252, 250, 244), outline=INK, width=7)
    d.rounded_rectangle((520, 150, 760, 214), 14, fill=RED, outline=INK, width=7)
    for x in (570, 710):
        d.rectangle((x - 7, 130, x + 7, 172), fill=(90, 90, 96), outline=INK, width=3)
    f = F(82, "Black")
    d.text((640 - tw(d, str(y), f) / 2, 246), str(y), font=f, fill=INK)
    tag(im, 640, 446, it.get("nota", "Sin votar"), ease((t - 3.4) / .3))
    return im


def _valla(d, x0, x1, y0, y1, dx=0):
    """Reja de barrotes; dx inclina la parte de arriba."""
    for x in range(int(x0), int(x1) + 1, 34):
        d.line((x, y1, x + dx, y0), fill=INK, width=13); d.line((x, y1, x + dx, y0), fill=(66, 116, 84), width=6)
    for a in (.12, .88):
        y = y0 + (y1 - y0) * a
        o = dx * (1 - a)
        d.line((x0 + o, y, x1 + o, y), fill=INK, width=17); d.line((x0 + o, y, x1 + o, y), fill=(66, 116, 84), width=9)


def verja(it, t, w, h):
    """La verja de Gibraltar: {"fase": "cerrada|abierta|fuera"}."""
    fase = it.get("fase", "cerrada")
    im = grad(w, h, (128, 196, 236), (232, 240, 236)).copy()
    d = ImageDraw.Draw(im)
    d.polygon([(470, 330), (520, 200), (560, 96), (610, 60), (668, 110), (740, 190), (w, 260), (w, 330)], fill=(150, 156, 140), outline=INK, width=6)
    d.polygon([(500, 330), (560, 260), (640, 240), (740, 280), (w, 300), (w, 330)], fill=(98, 142, 92))
    d.rectangle((0, 326, w, h), fill=(178, 172, 160)); d.line((0, 326, w, 326), fill=INK, width=5)
    L_, R_ = it.get("a", "conductora"), it.get("b", "pescador")
    if fase == "cerrada":
        mu.draw(im, L_, 160, h + 24, 380, t, gest="saluda", talk=t % 2.4 < 1.2, seed=1)
        mu.draw(im, R_, 690, h + 24, 380, t + .4, gest="saluda", talk=t % 2.4 >= 1.2, seed=2)
        d = ImageDraw.Draw(im)
        _valla(d, 330, 372, 130, h, 0); _valla(d, 470, 512, 130, h, 0)
        s, x = (("¡HOLA!", 290) if t % 2.4 < 1.2 else ("¡HOLA!", 560))
        f = F(40, "Black")
        k = min(1, (t % 1.2) / .25)
        d.text((x - tw(d, s, f) / 2 + (30 if x < 400 else -30) * k, 70), s, font=f, fill=RED, stroke_width=6, stroke_fill=(255, 255, 255))
        d.rectangle((394, 400, 450, 440), fill=(210, 206, 196), outline=INK, width=4)
        tag(im, 420, 236, it.get("dist", "100 m"), ease((t - 1.0) / .3))
    elif fase == "abierta":
        k = ease((t - .5) / 1.2)
        d = ImageDraw.Draw(im)
        _valla(d, 40, 40 + 340 * (1 - .8 * k), 130, h); _valla(d, w - 40 - 340 * (1 - .8 * k), w - 40, 130, h)
        x = 150 + (240 if it.get("c") else 400) * ease((t - 1.5) / 2.2)
        mu.draw(im, L_, x, h + 24, 370, t, gest="saluda", seed=1)
        if it.get("c"):
            mu.draw(im, it["c"], 690, h + 24, 370, t + .3, gest="explica", seed=3)
    else:
        k = ease((t - .5) / 1.1)
        d = ImageDraw.Draw(im)
        if k < 1:
            y0 = 130 + 330 * k
            _valla(d, 120, 720, y0, h - 20, 160 * k)
        else:
            for i in range(9):
                d.line((60 + i * 88, h - 26 - (i % 3) * 7, 130 + i * 88, h - 16), fill=INK, width=13); d.line((60 + i * 88, h - 26 - (i % 3) * 7, 130 + i * 88, h - 16), fill=(66, 116, 84), width=6)
            q = ease((t - 1.6) / .8)
            mu.draw(im, L_, 40 + 220 * q, h + 24, 370, t, gest="brazos", seed=1)
            mu.draw(im, R_, w - 40 - 220 * q, h + 24, 370, t + .3, gest="brazos", seed=2)
    tag(im, 120, 40, it.get("la", "La Línea"), ease((t - .3) / .3)); tag(im, w - 120, 40, it.get("lb", "Gibraltar"), ease((t - .5) / .3))
    return im


@functools.lru_cache(None)
def _caja(a):
    def f(d, s):
        d.rectangle((6 * s, 40 * s, 134 * s, 112 * s), fill=(166, 116, 70), outline=INK, width=6 * s)
        d.rectangle((6 * s, 62 * s, 134 * s, 74 * s), fill=(126, 84, 50))
        if a:
            for i in range(3):
                d.polygon([((18 + i * 36) * s, 42 * s), ((26 + i * 36) * s, 16 * s), ((48 + i * 36) * s, 16 * s), ((56 + i * 36) * s, 42 * s)], fill=(250, 206, 70), outline=INK, width=4 * s)
    return S(140, 118, f)


def oro(it, t, w, h):
    """Cajas de oro que se apilan (o se vacían) y contador de toneladas: {"n", "vacio", "who", "text"}."""
    im = grad(w, h, (74, 82, 98), (44, 50, 62)).copy()
    d = ImageDraw.Draw(im)
    d.ellipse((520, 30, 800, 310), fill=(136, 144, 158), outline=INK, width=9)
    d.ellipse((566, 76, 754, 264), fill=(108, 116, 130), outline=INK, width=6)
    a = t * .7
    for i in range(3):
        q = a + i * math.pi / 3
        d.line((660 - 70 * math.cos(q), 170 - 70 * math.sin(q), 660 + 70 * math.cos(q), 170 + 70 * math.sin(q)), fill=(210, 214, 222), width=13)
    d.rectangle((0, 420, w, h), fill=(94, 88, 84)); d.line((0, 420, w, 420), fill=INK, width=6)
    P = [(300, 0), (440, 0), (580, 0), (720, 0), (370, 1), (510, 1), (650, 1), (440, 2), (580, 2)]
    for i, (x, y) in enumerate(P):
        yy = 460 - y * 74
        if it.get("vacio"):
            q = ease((t - .4 - (len(P) - i) * .16) / .4)
            if q < 1:
                c = _caja(True); im.paste(c, (int(x - 70 + 700 * q), int(yy - 112)), c)
        else:
            q = min(1, max(0, (t - .15 - i * .16) / .3))
            if q > 0:
                c = _caja(True); im.paste(c, (int(x - 70), int(yy - 112 - 400 * (1 - q) ** 2)), c)
    if it.get("who"):
        mu.draw(im, it["who"], 130, h, h * .86, t, gest="senala", talk=t % 3 < 1.6, seed=1)
    if it.get("n"):
        k = ease((t - .4) / 1.6)
        v = int(it["n"] * ((1 - k) if it.get("vacio") else k))
        f = F(64, "Black"); s = f"{v} t"
        d = ImageDraw.Draw(im)
        d.text((300, 40), s, font=f, fill=(255, 212, 80), stroke_width=6, stroke_fill=INK)
    tag(im, 510, 446, it.get("text"), ease((t - 1.2) / .3))
    return im


def senal(it, t, w, h):
    """Carretera de montaña y una señal de stop que arrancan una y otra vez."""
    im = grad(w, h, (140, 204, 240), (232, 244, 240)).copy()
    d = ImageDraw.Draw(im)
    d.polygon([(0, 300), (140, 130), (240, 210), (380, 70), (540, 230), (660, 120), (w, 280), (w, 360), (0, 360)], fill=(132, 150, 164), outline=INK, width=6)
    for x, y in ((140, 130), (380, 70), (660, 120)):
        d.polygon([(x - 42, y + 52), (x, y), (x + 44, y + 48), (x + 14, y + 40), (x - 8, y + 56)], fill=(255, 255, 255), outline=INK, width=4)
    d.rectangle((0, 320, w, h), fill=(120, 170, 92)); d.line((0, 320, w, 320), fill=INK, width=5)
    d.polygon([(300, h), (404, 320), (446, 320), (600, h)], fill=(90, 92, 98), outline=INK, width=5)
    for i in range(4):
        a = ((t * .7 + i / 4) % 1) ** 2
        y = 324 + 180 * a
        d.line((425 + 26 * a, y, 425 + 32 * a, y + 8 + 26 * a), fill=(255, 255, 255), width=int(4 + 8 * a))
    c = t % 2.6                                               # aparece, tiembla, sale volando
    if c < 1.9:
        k = mu.spring(c + .02)
        y, x, ang = 0, 660, 5 * math.sin(c * 34) if c > 1.1 else 0
    else:
        q = (c - 1.9) / .7
        k, y, x, ang = 1, -520 * q, 660 + 160 * q, -160 * q
    lay = Image.new("RGBA", (260, 420)); e = ImageDraw.Draw(lay)
    e.rectangle((120, 170, 140, 410), fill=(176, 180, 188), outline=INK, width=5)
    O = [(130 + 96 * math.cos(math.pi / 8 + i * math.pi / 4), 104 + 96 * math.sin(math.pi / 8 + i * math.pi / 4)) for i in range(8)]
    e.polygon(O, fill=(206, 32, 40), outline=INK, width=7)
    f = F(56, "Black"); e.text((130 - tw(e, "STOP", f) / 2, 70), "STOP", font=f, fill=(255, 255, 255))
    lay = lay.rotate(ang, Image.BICUBIC, center=(130, 300))
    im.paste(lay, (int(x - 130), int(80 + y + 300 * (1 - min(1, k)))), lay)
    mu.draw(im, it.get("who", "pescador"), 180, h + 20, 380, t, gest="brazos" if c > 1.1 else "duda", talk=c > 1.6, seed=2)
    return im


def enclave(it, t, w, h):
    """Croquis: un trozo de España dentro de Francia y la carretera que los une."""
    im = Image.new("RGB", (w, h), (188, 206, 236)); d = ImageDraw.Draw(im)
    d.polygon([(0, 380), (120, 350), (260, 372), (400, 340), (560, 366), (700, 338), (w, 356), (w, h), (0, h)], fill=(250, 208, 84), outline=INK, width=7)
    k = mu.spring(t - .4) if t > .4 else 0
    k2 = ease((t - 1.5) / .9)
    if k2 > 0:
        P = [(470, 356), (452, 318), (474, 280), (456, 236)]
        n = max(2, int(1 + 3 * k2 + .5))
        d.line(P[:n], fill=INK, width=24, joint="curve"); d.line(P[:n], fill=(255, 255, 255), width=13, joint="curve")
    if k > 0:
        q = [(-86, 20), (-60, -44), (4, -66), (70, -40), (92, 14), (48, 58), (-30, 62)]
        d.polygon([(450 + a * k, 176 + b * k) for a, b in q], fill=(250, 208, 84), outline=RED, width=9)
    tag(im, 130, 60, it.get("fuera", "Francia"), 1); tag(im, 160, 450, it.get("casa", "España"), 1)
    tag(im, 450, 176, it.get("dentro", "Llívia"), ease((t - .8) / .3))
    tag(im, 640, 288, it.get("via", "Carretera"), ease((t - 2.2) / .3))
    return im


def lineas(it, t, w, h):
    """Bir Tawil: la línea recta de 1899 y la de 1902. {"modo": "eg|sd|nadie"}."""
    modo = it.get("modo", "eg")
    A, B = (236, 204, 146), (206, 158, 104)
    im = Image.new("RGB", (w, h), A); d = ImageDraw.Draw(im)
    d.rectangle((0, 260, w, h), fill=B)
    mar = [(700, 0), (724, 90), (760, 170), (790, 260), (w, 330), (w, 0)]
    hal = [(330, 260), (420, 180), (560, 150), (690, 70), (712, 50), (724, 90), (760, 170), (790, 260)]
    bir = [(150, 260), (180, 330), (270, 336), (312, 260)]
    C = {"eg": (A, B), "sd": (B, A), "nadie": (A, B)}[modo]
    d.polygon(hal, fill=C[0]); d.polygon(bir, fill=C[1])
    if modo == "nadie":
        q = .5 + .5 * math.sin(t * 5)
        d.polygon(bir, fill=(255, 255, 255) if q > .5 else (240, 236, 226))
    d.polygon(mar, fill=(70, 140, 196), outline=INK, width=5)
    k = ease((t - .3) / 1.4)
    if modo == "eg":
        d.line((0, 260, 790 * k, 260), fill=RED, width=11)
    elif modo == "sd":
        P = [(0, 260), *bir, *hal[:5]]
        n = max(2, int(len(P) * k)); d.line(P[:n], fill=(40, 96, 190), width=11, joint="curve")
    else:
        d.line((0, 260, 790, 260), fill=INK, width=6); d.line([*bir, *hal[:5]], fill=INK, width=6)
    tag(im, 110, 60, "Egipto", 1); tag(im, 110, 440, "Sudán", 1)
    tag(im, 590, 214, "Hala'ib", ease((t - .9) / .3)); tag(im, 232, 384 if modo != "nadie" else 392, "Bir Tawil", ease((t - 1.2) / .3))
    if it.get("text"):
        tag(im, 500, 440, it["text"], ease((t - 1.6) / .3))
    return im


def hemiciclo(it, t, w, h):
    """El Congreso el 23-F: {"sit": [personajes sentados], "who": en la tribuna}."""
    im = es.bg("congreso", w, h).copy() if "congreso" in getattr(es, "BGS", ("congreso",)) else grad(w, h, (120, 40, 44), (80, 26, 30)).copy()
    sit = it.get("sit")
    if sit:
        n = len(sit)
        for i, p in enumerate(sit):
            x = w * (i + .5) / n
            mu.draw(im, p, x, h + 60, h * .92, t + i * .4, gest="quieto", seed=i)
        d = ImageDraw.Draw(im)
        d.rounded_rectangle((-20, h - 116, w + 20, h + 20), 20, fill=(122, 74, 42), outline=INK, width=7)
        d.line((0, h - 92, w, h - 92), fill=(158, 104, 64), width=9)
        for i, nm in enumerate(it.get("nn", [])):
            tag(im, w * (i + .5) / n, h - 46, nm, ease((t - .3 - i * .35) / .3))
    else:
        d = ImageDraw.Draw(im)
        mu.draw(im, it["who"], w / 2, h - 40, h * .84, t, gest="brazos", talk=t % 2.4 < 1.5, seed=1)
        d.rectangle((210, h - 130, 630, h + 10), fill=(122, 74, 42), outline=INK, width=7)
        d.rectangle((190, h - 146, 650, h - 116), fill=(150, 96, 56), outline=INK, width=6)
        if it.get("text"):
            tag(im, w / 2, h - 62, it["text"], ease((t - .4) / .3))
    return im


def tanques(it, t, w, h):
    """Tanques por una avenida de noche."""
    im = grad(w, h, (26, 32, 62), (74, 78, 116)).copy()
    d = ImageDraw.Draw(im)
    for i in range(9):
        x, a = i * 98 - 10, 110 + (i * 57) % 90
        d.rectangle((x, 350 - a - 90, x + 92, 360), fill=(46, 50, 78), outline=INK, width=4)
        for r in range(4):
            for c in range(3):
                if (i + r * 2 + c) % 4 == 0:
                    d.rectangle((x + 14 + c * 26, 276 - a + r * 36, x + 28 + c * 26, 294 - a + r * 36), fill=(250, 216, 120))
    d.rectangle((0, 356, w, h), fill=(66, 68, 78)); d.line((0, 356, w, 356), fill=INK, width=5)
    if "tq" not in _mem:
        def f(d, s):
            R = lambda a, b, c, e, r, fl: d.rounded_rectangle((a * s, b * s, c * s, e * s), r * s, fill=fl, outline=INK, width=6 * s)
            R(230, 40, 400, 58, 6, (92, 104, 70)); R(110, 18, 250, 82, 22, (108, 122, 82)); R(20, 78, 330, 130, 14, (108, 122, 82)); R(8, 122, 342, 178, 28, (58, 60, 62))
            for i in range(6):
                d.ellipse(((22 + i * 52) * s, 130 * s, (62 + i * 52) * s, 170 * s), fill=(120, 124, 122), outline=INK, width=5 * s)
        _mem["tq"] = S(410, 186, f)
    q = _mem["tq"]
    for i in range(3):
        x = -430 + ((t * 120 + i * 440) % (w + 860))
        im.paste(q, (int(x), int(286 + 3 * math.sin(t * 16 + i))), q)
    tag(im, w / 2, h - 34 - 14, it.get("text", "Valencia"), ease((t - .4) / .3))
    return im


def diomedes(it, t, w, h):
    """Dos islas con sus calendarios y, si «hielo», el mar helado y alguien que cruza."""
    hielo = it.get("hielo")
    im = grad(w, h, (150, 190, 220), (226, 238, 244)).copy() if hielo else es.bg("mar", w, h).copy()
    d = ImageDraw.Draw(im)
    if not hielo:
        waves(im, 352, t, (78, 160, 206, 255), 6, 1.2, 180)
        d = ImageDraw.Draw(im)
    for q, c in (([(20, 400), (50, 290), (120, 220), (240, 206), (320, 260), (360, 400)], (118, 124, 128)), ([(560, 400), (590, 310), (650, 262), (740, 270), (800, 330), (822, 400)], (134, 128, 116))):
        d.polygon(q, fill=c, outline=INK, width=7)
    d.polygon([(74, 262), (120, 220), (240, 206), (296, 244), (250, 250), (200, 236), (150, 262), (110, 250)], fill=(250, 252, 255), outline=INK, width=4)
    d.polygon([(612, 292), (650, 262), (740, 270), (776, 304), (730, 298), (690, 286), (650, 304)], fill=(250, 252, 255), outline=INK, width=4)
    bandera(im, "ru", 200, 212, 80, t, ease((t - .2) / .7)); bandera(im, "us", 690, 270, 80, t, ease((t - .4) / .7))
    if hielo:
        d = ImageDraw.Draw(im)
        d.rectangle((0, 396, w, h), fill=(224, 240, 248)); d.line((0, 396, w, 396), fill=INK, width=5)
        for i in range(7):
            d.line([(i * 130 - 20, 420 + (i % 3) * 22), (i * 130 + 40, 432 + (i % 2) * 20), (i * 130 + 90, 416 + (i % 3) * 26)], fill=(170, 206, 226), width=5)
        if it.get("who"):
            mu.draw(im, it["who"], 640 - 260 * ease((t - .8) / 3), h + 6, 250, t, gest="duda", seed=3)
    else:
        waves(im, 398, t, (46, 138, 188, 245), 8, 1.6, 150, 1)
    d = ImageDraw.Draw(im)
    if it.get("dist"):
        k = ease((t - .9) / .7)
        d.line((372, 340, 372 + 178 * k, 340), fill=RED, width=10)
        for x in (372, 372 + 178 * k):
            d.line((x, 320, x, 360), fill=RED, width=10)
        tag(im, 461, 296, it["dist"], ease((t - 1.5) / .3))
    if it.get("dias"):
        f, g = F(30, "Black"), F(40, "Black")
        for x, (a, b), dt in ((200, it["dias"][0], .5), (690, it["dias"][1], 1.0)):
            k = mu.spring(t - dt) if t > dt else 0
            if k > .05:
                y = 36
                d.rounded_rectangle((x - 98, y, x + 98, y + 104 * min(1, k)), 12, fill=(255, 255, 255), outline=INK, width=6)
                d.rounded_rectangle((x - 98, y, x + 98, y + 42), 12, fill=RED, outline=INK, width=6)
                if k > .8:
                    d.text((x - tw(d, a, f) / 2, y + 2), a, font=f, fill=(255, 255, 255)); d.text((x - tw(d, b, g) / 2, y + 48), b, font=g, fill=INK)
    tag(im, 190, 444, "Rusia", ease((t - .3) / .3)); tag(im, 690, 444, "Estados Unidos", ease((t - .5) / .3))
    return im


def bunker(it, t, w, h):
    """Pantalla soviética que avisa de misiles: {"n": misiles, "who", "falsa"}."""
    im = grad(w, h, (46, 54, 62), (28, 32, 40)).copy()
    d = ImageDraw.Draw(im)
    falsa = it.get("falsa") and t > it.get("falsa_t", 1.2)
    on = falsa or t % .8 < .5
    d.rounded_rectangle((270, 40, 806, 350), 20, fill=(20, 26, 30), outline=INK, width=9)
    d.rounded_rectangle((292, 60, 784, 330), 10, fill=(14, 46, 34), outline=(70, 90, 96), width=5)
    for x in range(330, 784, 60):
        d.line((x, 62, x, 328), fill=(24, 74, 54), width=2)
    for y in range(90, 330, 48):
        d.line((294, y, 782, y), fill=(24, 74, 54), width=2)
    c = im.crop((294, 62, 782, 328)); ImageDraw.Draw(c).ellipse((250, 140, 560, 450), fill=(28, 88, 62)); im.paste(c, (294, 62))
    n = it.get("n", 5)
    for i in range(n):
        q = min(1, max(0, (t - .3 - i * it.get("paso", .5)) / 2.6))
        if q > 0 and not falsa:
            pts = [(330 + i * 22 + 340 * u, 306 - 420 * u * (1 - u) * (.72 + .1 * i) - 40 * u) for u in (q * j / 12 for j in range(13))]
            d.line(pts, fill=(255, 92, 80), width=5, joint="curve")
            x, y = pts[-1]; d.ellipse((x - 9, y - 9, x + 9, y + 9), fill=(255, 214, 90), outline=INK, width=3)
    d.rounded_rectangle((270, 352, 806, 500), 12, fill=(64, 74, 84), outline=INK, width=7)
    for i in range(14):
        c = [(230, 60, 60), (250, 200, 70), (90, 200, 120)][(i * 7 + int(t * 5)) % 3]
        d.ellipse((300 + i * 36, 380, 320 + i * 36, 400), fill=c, outline=INK, width=3)
    for i in range(10):
        d.rounded_rectangle((300 + i * 50, 418, 338 + i * 50, 446), 6, fill=(120, 130, 140), outline=INK, width=3)
    f = F(44, "Black")
    s, c = (("FALSA ALARMA", (96, 226, 140)) if falsa else ("¡ATAQUE!", (255, 84, 76)))
    if not n:
        s, c, on = "TODO EN CALMA", (96, 226, 140), True
    if on:
        d.text((538 - tw(d, s, f) / 2, 74), s, font=f, fill=c)
    if it.get("who"):
        mu.draw(im, it["who"], 140, h, h * .88, t, gest="explica" if falsa else "duda", talk=False, seed=1)
    return im


def concurso(it, t, w, h):
    """Escenario de festival: {"who", "canta": bool, "marcador": [[país, bandera, puntos], ...], "text"}."""
    im = grad(w, h, (52, 34, 92), (22, 18, 48)).copy()
    lay = Image.new("RGBA", (w, h)); d = ImageDraw.Draw(lay)
    for i, c in enumerate(((255, 214, 96), (240, 110, 150), (110, 190, 250), (255, 214, 96))):
        a = .34 * math.sin(t * 1.3 + i * 1.4)
        x = 110 + i * 206
        d.polygon([(x - 8, 0), (x + 8, 0), (x + 70 + 420 * a, h), (x - 70 + 420 * a, h)], fill=(*c, 62))
    im.paste(lay, (0, 0), lay)
    d = ImageDraw.Draw(im)
    d.ellipse((-60, h - 96, w + 60, h + 120), fill=(108, 62, 128), outline=INK, width=6)
    M = it.get("marcador")
    x = 200 if M else w / 2
    if it.get("who"):
        mu.draw(im, it["who"], x, h + 4, h * .92, t, gest="brazos" if it.get("canta") and t % 2 < 1.1 else "saluda", talk=bool(it.get("canta")), seed=1)
    d = ImageDraw.Draw(im)
    if it.get("canta"):
        for i in range(5):
            q = (t * .45 + i / 5) % 1
            nx, ny = x + (130 + 50 * math.sin(i * 2 + t)) * (1 if i % 2 else -1), 330 - 300 * q
            c = [(255, 214, 96), (240, 130, 165), (130, 200, 250)][i % 3]
            d.ellipse((nx - 15, ny - 11, nx + 11, ny + 11), fill=c, outline=INK, width=4)
            d.line([(nx + 10, ny), (nx + 10, ny - 50), (nx + 30, ny - 40)], fill=c, width=7, joint="curve")
    if M:
        d.rounded_rectangle((390, 70, 812, 100 + 112 * len(M)), 16, fill=(18, 20, 34), outline=(255, 214, 96), width=6)
        f = F(40, "Black")
        for i, (nm, fl, pt) in enumerate(M):
            y = 96 + i * 112
            b = e3.flag(fl).resize((92, 62)); im.paste(b, (414, y + 8))
            d.text((526, y + 10), nm, font=f, fill=(255, 255, 255))
            v = str(int(pt * ease((t - .4 - i * .3) / 1.4)))
            d.text((788 - tw(d, v, f), y + 10), v, font=f, fill=(255, 214, 96))
    if it.get("text"):
        tag(im, 600 if M else w / 2, h - 46, it["text"], ease((t - 1.2) / .3))
    return im


es.SC.update({f.__name__: f for f in (pizarra, central, islote, duo, atril, istmo, regla, garita, caravana, cama, marcha, cacao, barcos, periodico, anden, lista, muelas, puerta, penon, gomeras, malabo, estacion, fortin, urna, verja, oro, senal, enclave, lineas, hemiciclo, tanques, diomedes, bunker, concurso)})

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
