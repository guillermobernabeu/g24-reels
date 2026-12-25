"""Escenas dibujadas con muñecos para la ventana del motor v7. scene(it, t, w, h) -> imagen RGB.

surtidor  conductora + surtidor con contador      {"from", "to", "unit", "gest", "mouth"}
pase      a le lanza un objeto a b (y vuelta)     {"a", "b", "na", "nb", "obj": "bidon|isla|naranja", "fondo": "congreso|rio"}
playa     dos personajes en el agua, con olas     {"a", "b", "na", "nb"}
bombas    3 paracaídas a tierra y 1 al mar; luego la nube {"nube": segundo}
barco     pescador en su barca y la bomba abajo   {}
valla     zona vallada con la señal de radiactividad {}
pergamino documento con sellos                    {"titulo", "sub", "flags", "sellos"}
iglesia   iglesia manuelina con torre              {"text"}
campo     la isla sobre un campo de fútbol        {}
desierta  la isla sin nadie                       {}
reyes     dos reyes con la isla y el tratado      {"a", "b", "na", "nb"}
naranjas  Godoy y las naranjas para la reina      {}
Los fondos fijos se pintan una sola vez.
"""
import functools, math
from PIL import Image, ImageDraw

import munecos as mu
from engine3 import F, tw, ease, RED

INK = (28, 21, 34)


def S(w, h, fn):
    """Dibuja a doble tamaño y reduce (bordes suaves)."""
    im = Image.new("RGBA", (w * 2, h * 2))
    fn(ImageDraw.Draw(im), 2)
    return im.resize((w, h), Image.LANCZOS)


def grad(w, h, a, b):
    im = Image.new("RGB", (1, h))
    for y in range(h):
        k = y / h
        im.putpixel((0, y), tuple(int(a[i] + (b[i] - a[i]) * k) for i in range(3)))
    return im.resize((w, h))


def tag(img, x, y, text, k=1.0):
    if not text or k <= 0:
        return
    d = ImageDraw.Draw(img)
    f = F(28, "Black")
    w = tw(d, text.upper(), f)
    x = min(max(x, w / 2 + 24), img.width - w / 2 - 24)
    y += (1 - k) * 50
    d.rounded_rectangle((x - w / 2 - 14, y, x + w / 2 + 14, y + 44), 10, fill=(14, 14, 16))
    d.text((x - w / 2, y + 5), text.upper(), font=f, fill=(255, 255, 255))


# ---------------- fondos ----------------
@functools.lru_cache(None)
def bg(kind, w, h):
    if kind == "gas":
        im = grad(w, h, (126, 196, 232), (214, 238, 246))

        def f(d, s):
            d.rectangle((0, h * .84 * s, w * s, h * s), fill=(92, 98, 110))
            d.rectangle((0, h * .84 * s, w * s, h * .86 * s), fill=(60, 64, 76))
            d.rectangle((0, 24 * s, w * s, 84 * s), fill=(214, 40, 48), outline=INK, width=5 * s)
            d.rectangle((0, 66 * s, w * s, 84 * s), fill=(250, 250, 250), outline=INK, width=4 * s)
            for x in (70, w - 100):
                d.rectangle((x * s, 84 * s, (x + 30) * s, h * .85 * s), fill=(235, 235, 238), outline=INK, width=4 * s)
        im.paste(l := S(w, h, f), (0, 0), l)
        return im
    if kind == "congreso":
        im = grad(w, h, (150, 60, 58), (96, 32, 38))

        def f(d, s):
            for i in range(5):
                y = h * (.40 + i * .13)
                d.arc((-w * .25 * s, y * s, w * 1.25 * s, (y + h * .9) * s), 180, 360, fill=(70, 22, 28), width=10 * s)
                for j in range(15):
                    a = math.pi * (j + .5) / 15
                    x, yy = w / 2 - math.cos(a) * w * .72, y + h * .45 - math.sin(a) * h * .45
                    d.rounded_rectangle(((x - 20) * s, (yy - 26) * s, (x + 20) * s, (yy + 14) * s), 9 * s, fill=(178, 78, 72), outline=(70, 22, 28), width=3 * s)
            d.rectangle((0, 0, w * s, 40 * s), fill=(232, 208, 150), outline=INK, width=4 * s)
        im.paste(l := S(w, h, f), (0, 0), l)
        return im
    if kind in ("rio", "mar", "playa"):
        im = grad(w, h, (120, 194, 236), (222, 242, 248))

        def f(d, s):
            if kind == "rio":
                d.polygon([(0, h * .62 * s), (w * .2 * s, h * .40 * s), (w * .42 * s, h * .6 * s), (w * .7 * s, h * .36 * s), (w * s, h * .6 * s), (w * s, h * s), (0, h * s)], fill=(112, 168, 104))
                d.rectangle((0, h * .62 * s, w * s, h * s), fill=(66, 142, 186))
            elif kind == "playa":
                d.ellipse((w * .76 * s, 26 * s, (w * .76 + 90) * s, 116 * s), fill=(255, 222, 110))
                d.polygon([(0, h * .52 * s), (w * .18 * s, h * .36 * s), (w * .4 * s, h * .5 * s), (w * .62 * s, h * .42 * s), (w * s, h * .53 * s), (w * s, h * .6 * s), (0, h * .6 * s)], fill=(196, 160, 116))
                d.rectangle((0, h * .55 * s, w * s, h * s), fill=(46, 138, 188))
            else:
                d.ellipse((w * .1 * s, 30 * s, (w * .1 + 80) * s, 110 * s), fill=(255, 222, 110))
        im.paste(l := S(w, h, f), (0, 0), l)
        return im
    return grad(w, h, (240, 214, 160), (206, 160, 104))


def waves(img, y, t, col, amp=8, sp=1.6, ln=130, ph=0.0):
    w, h = img.size
    pts = [(x, y + amp * math.sin(x / ln * 2 * math.pi + t * sp * 2 + ph)) for x in range(-10, w + 20, 10)]
    lay = Image.new("RGBA", (w, h))
    d = ImageDraw.Draw(lay)
    d.polygon(pts + [(w + 10, h), (-10, h)], fill=col)
    d.line(pts, fill=(255, 255, 255, 220), width=5)
    img.paste(lay, (0, 0), lay)


# ---------------- objetos ----------------
@functools.lru_cache(None)
def obj(kind):
    def f(d, s):
        if kind == "bidon":
            d.rounded_rectangle((20 * s, 44 * s, 120 * s, 150 * s), 14 * s, fill=(214, 40, 48), outline=INK, width=6 * s)
            d.line((40 * s, 64 * s, 100 * s, 132 * s), fill=(150, 20, 30), width=9 * s)
            d.line((100 * s, 64 * s, 40 * s, 132 * s), fill=(150, 20, 30), width=9 * s)
            d.rounded_rectangle((36 * s, 20 * s, 86 * s, 48 * s), 10 * s, outline=INK, width=9 * s)
            d.rectangle((94 * s, 22 * s, 114 * s, 48 * s), fill=(250, 200, 60), outline=INK, width=5 * s)
        elif kind == "isla":
            d.ellipse((4 * s, 84 * s, 156 * s, 140 * s), fill=(222, 196, 130), outline=INK, width=6 * s)
            d.ellipse((16 * s, 80 * s, 144 * s, 122 * s), fill=(98, 170, 88), outline=INK, width=5 * s)
            for x, y, r in ((48, 58, 26), (84, 44, 32), (118, 62, 22)):
                d.rectangle(((x - 5) * s, y * s, (x + 5) * s, 100 * s), fill=(112, 74, 44), outline=INK, width=3 * s)
                d.ellipse(((x - r) * s, (y - r) * s, (x + r) * s, (y + r) * s), fill=(56, 138, 70), outline=INK, width=5 * s)
        elif kind == "bomba":
            d.rounded_rectangle((52 * s, 40 * s, 108 * s, 150 * s), 26 * s, fill=(150, 156, 168), outline=INK, width=6 * s)
            d.polygon([(52 * s, 62 * s), (30 * s, 34 * s), (54 * s, 34 * s)], fill=(110, 116, 128), outline=INK)
            d.polygon([(108 * s, 62 * s), (130 * s, 34 * s), (106 * s, 34 * s)], fill=(110, 116, 128), outline=INK)
            d.rectangle((54 * s, 88 * s, 106 * s, 102 * s), fill=(250, 200, 60), outline=INK, width=3 * s)
        else:
            d.ellipse((30 * s, 40 * s, 130 * s, 140 * s), fill=(246, 146, 38), outline=INK, width=6 * s)
            d.ellipse((50 * s, 58 * s, 76 * s, 80 * s), fill=(255, 196, 110))
            d.ellipse((78 * s, 20 * s, 122 * s, 46 * s), fill=(78, 158, 70), outline=INK, width=5 * s)
    return S(160, 160, f)


@functools.lru_cache(200)
def _obj(kind, size, ang):
    return obj(kind).resize((size, size), Image.LANCZOS).rotate(ang, Image.BICUBIC, expand=True)


def put(img, kind, x, y, size, ang=0):
    o = _obj(kind, int(size), int(ang / 4) * 4)
    img.paste(o, (round(x - o.width / 2), round(y - o.height / 2)), o)


def trebol(img, x, y, r):
    """Señal de radiactividad."""
    if r < 3:
        return
    def f(d, s):
        c = 60 * s
        q = 54 * s
        d.ellipse((c - q, c - q, c + q, c + q), fill=(250, 204, 40), outline=INK, width=6 * s)
        for a in (-120, 0, 120):
            d.pieslice((c - 42 * s, c - 42 * s, c + 42 * s, c + 42 * s), a - 120, a - 60, fill=INK)
        d.ellipse((c - 15 * s, c - 15 * s, c + 15 * s, c + 15 * s), fill=(250, 204, 40))
        d.ellipse((c - 9 * s, c - 9 * s, c + 9 * s, c + 9 * s), fill=INK)
    im = S(120, 120, f).resize((int(r * 2.2), int(r * 2.2)), Image.LANCZOS)
    img.paste(im, (round(x - im.width / 2), round(y - im.height / 2)), im)


# ---------------- escenas ----------------
def surtidor(it, t, w, h):
    im = bg("gas", w, h).copy()
    d = ImageDraw.Draw(im)
    x0 = w - 372 + (1 - mu.spring(t + .05)) * 60
    d.rounded_rectangle((x0, 62, x0 + 290, h + 20), 24, fill=(236, 238, 242), outline=INK, width=6)
    d.rounded_rectangle((x0 + 22, 84, x0 + 268, 232), 14, fill=(18, 30, 26), outline=INK, width=5)
    a, b = float(it.get("from", 0)), float(it.get("to", 1))
    k = ease((t - .35) / it.get("dur", 1.7))
    v = a + (b - a) * k
    s = f"{v:.0f}" if b >= 20 else f"{v:.1f}".replace(".", ",")
    s = s if k < 1 or b >= 20 else f"{b:.0f}"
    pre = "+" if "MÁS" in it.get("unit", "") else ""
    f = F(84, "Black")
    d.text((x0 + 145 - tw(d, pre + s, f) / 2, 88), pre + s, font=f, fill=(120, 255, 150))
    u = it.get("unit", "")
    fs = 28
    while tw(d, u, F(fs, "Black")) > 226:
        fs -= 1
    d.text((x0 + 145 - tw(d, u, F(fs, "Black")) / 2, 194), u, font=F(fs, "Black"), fill=(120, 255, 150))
    d.rounded_rectangle((x0 + 40, 254, x0 + 250, 312), 10, fill=(214, 40, 48), outline=INK, width=5)
    d.text((x0 + 145 - tw(d, "GASOLINA", F(34, "Black")) / 2, 262), "GASOLINA", font=F(34, "Black"), fill=(255, 255, 255))
    # manguera
    sw = 10 * math.sin(t * 2.4)
    pts = [(x0 + 8 - 90 * math.sin(math.pi * i / 20) + sw * math.sin(math.pi * i / 20), 200 + 190 * i / 20) for i in range(21)]
    d.line(pts, fill=INK, width=18, joint="curve")
    d.line(pts, fill=(70, 74, 86), width=9, joint="curve")
    mu.draw(im, "conductora", 215, h, h * .93, t + .25, gest=it.get("gest", "duda"), mouth=it.get("mouth", "s") if t > .6 else "s")
    return im


def pase(it, t, w, h):
    kind = "congreso" if it.get("fondo") == "congreso" else "rio"
    im = bg(kind, w, h).copy()
    if kind == "rio":
        waves(im, h * .70, t, (66, 142, 186, 255), 5)
    per = 2.3
    t1 = max(0, t - .55)
    n = int(t1 // per)
    u = (t1 % per) / 1.05
    fly = min(u, 1)
    left = n % 2 == 0
    if not it.get("vuelta", kind == "rio") and n >= 1:       # un solo pase: se queda en b
        left, fly = True, 1
    xa, xb, y = w * .235, w * .765, h * .60
    ga = "brazos" if (left and fly < .35) or (not left and fly > .6) else "explica"
    gb = "brazos" if (left and fly > .6) or (not left and fly < .35) else "duda"
    mu.draw(im, it["a"], xa, h, h * .93, t + .3, gest=ga, mouth="s", seed=1)
    mu.draw(im, it["b"], xb, h, h * .93, t + .2, gest=gb, mouth="o" if .3 < fly < 1 and left else "s", seed=2)
    f = fly if left else 1 - fly
    x = xa + 105 + (xb - xa - 210) * f
    yy = y - math.sin(math.pi * fly) * h * .42 + 4 * math.sin(t * 5)
    if t > .3:
        put(im, it.get("obj", "bidon"), x, yy, 128, (-360 if left else 360) * fly if it.get("obj") != "isla" else 12 * math.sin(t * 5))
    k = ease((t - .5) / .3)
    tag(im, xa, h - 58, it.get("na"), k)
    tag(im, xb, h - 58, it.get("nb"), k)
    return im


def playa(it, t, w, h):
    im = bg("playa", w, h).copy()
    waves(im, h * .60, t, (58, 150, 198, 255), 6, 1.2, 170)
    bob = 7 * math.sin(t * 2.2)
    mu.draw(im, it["b"], w * .73, h + 34 + round(bob), h * .98, t + .1 - .35, gest="saluda", seed=2)
    mu.draw(im, it["a"], w * .30, h + 30 - round(bob), h * 1.04, t + .25, gest="brazos" if t % 3 < 1.7 else "saluda", mouth="a", seed=1)
    waves(im, h * .80, t, (44, 134, 186, 235), 9, 1.7, 150, 1)
    d = ImageDraw.Draw(im)
    for i in range(9):                                        # salpicaduras
        a = (t * 1.5 + i * .37) % 1
        x = w * .30 + (i - 4) * 38
        yy = h * .80 - 90 * math.sin(math.pi * a)
        r = 7 * (1 - a) + 2
        d.ellipse((x - r, yy - r, x + r, yy + r), fill=(235, 248, 255))
    waves(im, h * .91, t, (30, 114, 168, 245), 8, 2.1, 190, 2)
    tag(im, w * .30, h - 54, it.get("na"), ease((t - .5) / .3))
    tag(im, w * .73, h - 54, it.get("nb"), ease((t - .9) / .3))
    return im


def bombas(it, t, w, h):
    im = bg("mar", w, h).copy()
    g = h * .76
    lay = Image.new("RGBA", (w, h))
    d = ImageDraw.Draw(lay)
    d.polygon([(0, g - 34), (w * .16, g - 70), (w * .33, g - 22), (w * .5, g - 40), (w * .64, g + 6), (w * .70, h), (0, h)], fill=(206, 172, 122, 255))
    d.line([(0, g - 34), (w * .16, g - 70), (w * .33, g - 22), (w * .5, g - 40), (w * .64, g + 6), (w * .70, h)], fill=INK, width=5)
    waves(im, g + 22, t, (46, 138, 188, 255), 6)
    im.paste(lay, (0, 0), lay)
    d = ImageDraw.Draw(im)
    for i in range(5):                                        # casas del pueblo
        x, y = 26 + i * 52, g + 6 + (i % 2) * 18
        d.rectangle((x, y, x + 42, y + 40), fill=(250, 248, 240), outline=INK, width=4)
        d.rectangle((x + 15, y + 18, x + 27, y + 40), fill=(90, 120, 160), outline=INK, width=2)
    for i, (x, yy, dl) in enumerate(((w * .13, g - 62, .1), (w * .34, g - 38, .5), (w * .52, g - 44, .9), (w * .84, g + 74, 1.3))):
        k = ease(max(0, t - dl) / 1.7)
        if t < dl:
            continue
        sea = i == 3
        y = -90 + (yy + 90) * k
        xx = x + 16 * math.sin(t * 2.2 + i) * (1 - k)
        if sea and k > .97:
            r = 24 + (t * 40) % 50
            d.ellipse((xx - r, g + 34 - r * .25, xx + r, g + 34 + r * .25), outline=(255, 255, 255), width=4)
        c = 1 if k < .97 else max(0, 1 - (t - dl - 1.7) / .5)
        if c > 0:                                             # paracaídas
            d.pieslice((xx - 52 * c, y - 128, xx + 52 * c, y - 32), 180, 360, fill=(246, 244, 236), outline=INK, width=4)
            for s in (-1, 1):
                d.line((xx + s * 50 * c, y - 80, xx + s * 12, y - 22), fill=INK, width=3)
        put(im, "bomba", xx, y, 92 if not sea else 84, 12 * math.sin(t * 3 + i) * (1 - k))
        if k > .95:
            n = str(i + 1)
            d.ellipse((xx + 20, y - 58, xx + 62, y - 16), fill=RED, outline=INK, width=4)
            d.text((xx + 41 - tw(d, n, F(28, "Black")) / 2, y - 55), n, font=F(28, "Black"), fill=(255, 255, 255))
    tr = t - it.get("nube", 4.3)                              # dos se rompen: plutonio
    if tr > 0:
        lay = Image.new("RGBA", (w, h))
        d = ImageDraw.Draw(lay)
        for x, y in ((w * .34, g - 38), (w * .52, g - 44)):
            for i in range(9):
                a = (tr * .35 + i / 9) % 1
                r = (16 + 46 * a) * min(1, tr / .5)
                xx, yy = x + math.sin(i * 2.4 + tr) * 62 * a, y - 10 - 92 * a
                d.ellipse((xx - r, yy - r, xx + r, yy + r), fill=(196, 214, 60, int(150 * (1 - a))))
        im.paste(lay, (0, 0), lay)
        q = mu.spring(tr - .2)
        if tr > .2:
            trebol(im, w * .43, g - 128, 40 * q)
    k = ease((t - 2.4) / .3)
    tag(im, w * .40, 22, "3 en tierra", k)
    tag(im, w * .84, 22, "1 en el mar", ease((t - 3.0) / .3))
    return im


def barco(it, t, w, h):
    im = bg("mar", w, h).copy()
    sea = h * .60
    waves(im, sea - 14, t, (92, 172, 210, 255), 6, 1.2, 180)
    b = 8 * math.sin(t * 2)
    x = w * .34 + 14 * math.sin(t * .7)
    mu.draw(im, "pescador", x, round(sea + 34 + b), h * .62, t + .3, gest="senala", mouth="o" if t > .8 else "s")
    lay = Image.new("RGBA", (w, h))
    d = ImageDraw.Draw(lay)
    d.polygon([(x - 190, sea - 6 + b), (x + 190, sea - 26 + b), (x + 130, sea + 74 + b), (x - 130, sea + 74 + b)], fill=(196, 62, 54, 255))
    d.line([(x - 190, sea - 6 + b), (x + 190, sea - 26 + b), (x + 130, sea + 74 + b), (x - 130, sea + 74 + b), (x - 190, sea - 6 + b)], fill=INK, width=7)
    d.line([(x - 176, sea + 16 + b), (x + 176, sea - 2 + b)], fill=(255, 255, 255, 255), width=10)
    im.paste(lay, (0, 0), lay)
    waves(im, sea + 40, t, (36, 122, 176, 215), 9, 1.7, 150, 1)
    k = ease((t - .5) / 1.8)
    yy = -60 + (h - 50 + 60) * k
    put(im, "bomba", w * .80 + 10 * math.sin(t * 2), yy, 104, 150 + 14 * math.sin(t * 2))
    if k > .75:
        d = ImageDraw.Draw(im)
        for i in range(5):
            a = (t * .8 + i * .2) % 1
            r = 5 + 5 * a
            bx, by = w * .80 + (i - 2) * 16, h - 90 - a * 110
            d.ellipse((bx - r, by - r, bx + r, by + r), outline=(235, 248, 255), width=3)
    tag(im, x, h - 58, "Paco el de la Bomba", ease((t - .6) / .3))
    return im


def valla(it, t, w, h):
    """Terreno vallado con la señal y el pescador al lado."""
    im = bg("sol", w, h).copy()
    d = ImageDraw.Draw(im)
    g = h * .62
    d.polygon([(0, g), (w * .22, g - 70), (w * .5, g - 16), (w * .74, g - 84), (w, g - 20), (w, h), (0, h)], fill=(176, 130, 84), outline=INK)
    d.rectangle((0, g + 40, w, h), fill=(158, 112, 70))
    for i in range(6):                                        # matorrales
        x = 40 + i * 156
        d.ellipse((x, g + 30 + (i % 2) * 26, x + 60, g + 62 + (i % 2) * 26), fill=(120, 128, 70), outline=INK, width=3)
    top, bot = h * .42, h * .93
    for x in range(-20, w + 40, 26):                          # malla
        d.line((x, top, x + (bot - top) * .5, bot), fill=(92, 96, 108), width=2)
        d.line((x, top, x - (bot - top) * .5, bot), fill=(92, 96, 108), width=2)
    for y in (top, bot):
        d.line((0, y, w, y), fill=INK, width=6)
    for x in range(30, w, 190):
        d.rectangle((x - 7, top - 22, x + 7, h), fill=(150, 154, 166), outline=INK, width=4)
    k = mu.spring(t - .25)
    if t > .25:
        cx, cy = w * .66, h * .60 + (1 - k) * 60
        d.rounded_rectangle((cx - 150, cy - 88, cx + 150, cy + 104), 14, fill=(250, 250, 246), outline=INK, width=6)
        trebol(im, cx, cy - 22, 48 * k)
        f = F(30, "Black")
        d.text((cx - tw(d, "ZONA VALLADA", f) / 2, cy + 48), "ZONA VALLADA", font=f, fill=(20, 16, 24))
    mu.draw(im, "pescador", w * .20, h, h * .9, t + .3, gest="senala" if t > .8 else "duda", seed=1)
    return im


def sello(img, text, x, y, k, col, ang=-12, fs=54, fondo=60):
    """Sello de tinta que cae con golpe."""
    if k <= 0:
        return
    f = F(fs, "Black")
    d0 = ImageDraw.Draw(img)
    w = int(tw(d0, text, f)) + 56
    lay = Image.new("RGBA", (w, fs + 44))
    d = ImageDraw.Draw(lay)
    d.rounded_rectangle((4, 4, w - 5, fs + 39), 14, fill=(255, 255, 255, fondo), outline=col + (255,), width=8)
    d.text((28, 12), text, font=f, fill=col + (255,))
    z = 1 + 1.4 * (1 - ease(k)) ** 2
    lay = lay.resize((int(w * z), int((fs + 44) * z)), Image.BILINEAR).rotate(ang, Image.BICUBIC, expand=True)
    a = min(1, k * 2)
    lay.putalpha(lay.getchannel("A").point(lambda v: int(v * a)))
    img.paste(lay, (round(x - lay.width / 2), round(y - lay.height / 2)), lay)


def pergamino(it, t, w, h):
    """Documento con título y renglones; sellos {"sellos": [{"text", "t", "color": "rojo|verde"}]}."""
    im = grad(w, h, (92, 60, 44), (58, 36, 28)).copy()
    k = mu.spring(t + .12)
    pw, ph = 620, h - 40
    x, y = (w - pw) / 2, 20 + (1 - k) * h * .5

    def f(d, s):
        d.rounded_rectangle((8 * s, 14 * s, (pw - 8) * s, (ph - 14) * s), 10 * s, fill=(246, 228, 188), outline=INK, width=6 * s)
        for yy in (4, ph - 36):
            d.rounded_rectangle((0, yy * s, pw * s, (yy + 32) * s), 15 * s, fill=(226, 200, 150), outline=INK, width=6 * s)
    l = S(pw, int(ph), f)
    im.paste(l, (round(x), round(y)), l)
    d = ImageDraw.Draw(im)
    yy = y + 56
    for i, (txt, fs) in enumerate(((it.get("titulo", ""), 44), (it.get("sub", ""), 28))):
        fo = F(fs, "Black")
        d.text((w / 2 - tw(d, txt, fo) / 2, yy), txt, font=fo, fill=(70, 34, 22))
        yy += fs + 18
    for i in range(6):                                        # renglones que se escriben
        kk = ease((t - .3 - i * .22) / .5)
        if kk > 0:
            d.line((x + 70, yy + 22 + i * 34, x + 70 + (pw - 140 - (i % 3) * 50) * kk, yy + 22 + i * 34), fill=(150, 112, 78), width=7)
    for i, fl in enumerate(it.get("flags", [])):
        import engine3 as e3
        b = e3.flag(fl).resize((112, 76))
        bx = int(x + 60 + i * (pw - 232))
        d.rectangle((bx - 4, y + ph - 134, bx + 115, y + ph - 51), fill=INK)
        im.paste(b, (bx, int(y + ph - 130)))
    for i, q in enumerate(it.get("sellos", [])):
        sello(im, q["text"], w / 2 + (-60 if i % 2 == 0 else 70), y + ph * (.52 + .22 * (i % 2)), (t - q["t"]) / .22, (190, 26, 34) if q.get("color") != "verde" else (28, 122, 62), -10 if i % 2 == 0 else 7)
    return im


@functools.lru_cache(None)
def _iglesia(w, h):
    def f(d, s):
        O = dict(outline=INK, width=6 * s)
        W, W2, G = (246, 244, 238), (226, 222, 212), (214, 196, 160)
        P = lambda *q: [(x * s, y * s) for x, y in q]
        d.rectangle((0, 440 * s, w * s, h * s), fill=(206, 184, 150))
        d.line((0, 440 * s, w * s, 440 * s), fill=INK, width=6 * s)
        d.rectangle((250 * s, 190 * s, 610 * s, 440 * s), fill=W, **O)            # nave
        for i in range(8):                                                        # almenas y pináculos retorcidos
            x = 256 + i * 48
            d.polygon(P((x, 190), (x + 6, 150), (x + 11, 128), (x + 16, 150), (x + 22, 190)), fill=G, outline=INK, width=5 * s)
            d.line(P((x + 3, 174), (x + 19, 162)), fill=INK, width=3 * s)
        d.rectangle((120 * s, 120 * s, 250 * s, 440 * s), fill=W2, **O)           # torre
        d.polygon(P((112, 120), (185, 36), (258, 120)), fill=(192, 92, 62), outline=INK, width=6 * s)
        d.rectangle((160 * s, 150 * s, 210 * s, 226 * s), fill=(74, 60, 60), **O)
        d.ellipse((168 * s, 172 * s, 202 * s, 214 * s), fill=(226, 172, 62), outline=INK, width=4 * s)
        for r, c in ((86, G), (66, W), (50, (112, 60, 40))):                      # portada
            d.pieslice(((430 - r) * s, (330 - r) * s, (430 + r) * s, (330 + r) * s), 180, 360, fill=c, outline=INK, width=5 * s)
            d.rectangle(((430 - r) * s, 330 * s, (430 + r) * s, 440 * s), fill=c)
            for q in (-r, r):
                d.line(P((430 + q, 330), (430 + q, 440)), fill=INK, width=5 * s)
        d.line(P((430, 282), (430, 440)), fill=INK, width=4 * s)
        for cx in (346, 514):                                                     # columnas retorcidas
            d.rectangle(((cx - 13) * s, 236 * s, (cx + 13) * s, 440 * s), fill=G, outline=INK, width=5 * s)
            for y in range(250, 440, 20):
                d.line(P((cx - 12, y), (cx + 12, y - 14)), fill=INK, width=4 * s)
        for x in (286, 560):
            d.ellipse(((x - 18) * s, 262 * s, (x + 18) * s, 298 * s), fill=(98, 168, 214), outline=INK, width=5 * s)
    return S(w, h, f)


def iglesia(it, t, w, h):
    """Iglesia blanca de estilo manuelino: torre, portada y columnas retorcidas."""
    im = grad(w, h, (118, 190, 236), (214, 236, 248)).copy()
    d = ImageDraw.Draw(im)
    d.ellipse((680, 40, 770, 130), fill=(255, 218, 108))
    for i in range(2):
        x = (t * 16 + i * 380) % (w + 260) - 180
        for dx, r in ((0, 26), (34, 36), (74, 28)):
            d.ellipse((x + dx - r, 92 + i * 60 - r, x + dx + r, 92 + i * 60 + r), fill=(255, 255, 255))
    k = min(1, mu.spring(t + .1))
    l = _iglesia(w, h)
    im.paste(l, (40, round((1 - k) * h * .4)), l)
    tag(im, 470, 26, it.get("text", "Estilo manuelino"), ease((t - .8) / .3))
    return im


@functools.lru_cache(None)
def _campo(w, h):
    im = grad(w, h, (72, 146, 70), (58, 126, 60))

    def f(d, s):
        for i in range(0, 10, 2):
            d.rectangle(((40 + i * 76) * s, 36 * s, (116 + i * 76) * s, (h - 36) * s), fill=(82, 158, 78))
        L = dict(outline=(255, 255, 255), width=6 * s)
        d.rectangle((40 * s, 36 * s, (w - 40) * s, (h - 36) * s), **L)
        d.line((w / 2 * s, 36 * s, w / 2 * s, (h - 36) * s), fill=(255, 255, 255), width=6 * s)
        d.ellipse(((w / 2 - 66) * s, (h / 2 - 66) * s, (w / 2 + 66) * s, (h / 2 + 66) * s), **L)
        for a, b in ((40, 160), (w - 160, w - 40)):
            d.rectangle((a * s, (h / 2 - 120) * s, b * s, (h / 2 + 120) * s), **L)
    im.paste(l := S(w, h, f), (0, 0), l)
    return im


def campo(it, t, w, h):
    """La isla, colocada sobre un campo de fútbol para comparar."""
    im = _campo(w, h).copy()
    k = mu.spring(t - .15)
    if t > .15:
        def f(d, s):
            p = [(20, 70), (90, 26), (230, 14), (390, 24), (500, 60), (536, 96), (470, 140), (330, 160), (160, 154), (60, 122)]
            q = [(x * s, y * s) for x, y in p]
            d.polygon(q, fill=(222, 196, 130), outline=INK, width=7 * s)
            d.polygon([((278 + (x - 278) * .92) * s, (88 + (y - 88) * .84) * s) for x, y in p], fill=(98, 170, 88))
            for i in range(17):
                x, y, r = 80 + (i * 83) % 400, 54 + (i * 37) % 74, 18 + i % 4 * 4
                d.ellipse(((x - r) * s, (y - r) * s, (x + r) * s, (y + r) * s), fill=(52, 132, 66) if i % 2 else (68, 150, 78), outline=INK, width=4 * s)
        l = _isla_plana(f)
        z = max(.02, k)
        l = l.resize((int(l.width * z), int(l.height * z)), Image.BILINEAR)
        im.paste(l, (round(w / 2 - l.width / 2), round(h / 2 - l.height / 2 + (1 - min(k, 1)) * -160)), l)
    tag(im, w / 2, h * .70, "Isla de los Faisanes", ease((t - .7) / .3))
    tag(im, w * .82, 16, "Campo de fútbol", ease((t - .3) / .3))
    return im


_ip = []


def _isla_plana(f):
    if not _ip:
        _ip.append(S(556, 176, f))
    return _ip[0]


def desierta(it, t, w, h):
    """La isla vista desde el río: árboles, el monumento y nadie."""
    im = bg("rio", w, h).copy()
    waves(im, h * .66, t, (66, 142, 186, 255), 5)
    b = 3 * math.sin(t * 1.6)

    def f(d, s):
        d.ellipse((20 * s, 230 * s, 660 * s, 350 * s), fill=(222, 196, 130), outline=INK, width=7 * s)
        d.ellipse((44 * s, 222 * s, 636 * s, 322 * s), fill=(98, 170, 88), outline=INK, width=6 * s)
        for x, y, r in ((110, 150, 58), (190, 110, 74), (520, 116, 76), (600, 164, 52), (440, 160, 48)):
            d.rectangle(((x - 9) * s, y * s, (x + 9) * s, 268 * s), fill=(112, 74, 44), outline=INK, width=5 * s)
            d.ellipse(((x - r) * s, (y - r) * s, (x + r) * s, (y + r) * s), fill=(56, 138, 70), outline=INK, width=6 * s)
        d.rectangle((292 * s, 236 * s, 372 * s, 268 * s), fill=(196, 196, 204), outline=INK, width=5 * s)
        d.polygon([(306 * s, 236 * s), (314 * s, 110 * s), (350 * s, 110 * s), (358 * s, 236 * s)], fill=(222, 222, 230), outline=INK, width=6 * s)
        d.line((320 * s, 150 * s, 344 * s, 150 * s), fill=INK, width=4 * s)
        d.line((319 * s, 168 * s, 345 * s, 168 * s), fill=INK, width=4 * s)
    if "isla" not in _des:
        _des["isla"] = S(680, 360, f)
    l = _des["isla"]
    im.paste(l, (round(w / 2 - 340), round(h * .16 + b)), l)
    waves(im, h * .86, t, (52, 126, 172, 235), 6, 1.8, 160, 1)
    d = ImageDraw.Draw(im)
    for i in range(3):                                        # pájaros
        x, y = (t * 70 + i * 90) % (w + 120) - 60, 60 + i * 24 + 8 * math.sin(t * 3 + i)
        v = 10 * math.sin(t * 9 + i)
        d.line([(x - 18, y - v), (x, y), (x + 18, y - v)], fill=INK, width=5, joint="curve")
    tag(im, w * .5, h - 56, "0 habitantes", ease((t - .7) / .3))
    return im


_des = {}


def reyes(it, t, w, h):
    im = bg("rio", w, h).copy()
    waves(im, h * .72, t, (66, 142, 186, 255), 5)
    mu.draw(im, it["a"], w * .235, h, h * .93, t + .3, gest="senala" if t % 4 > 2.2 else "saluda", seed=1)
    mu.draw(im, it["b"], w * .765, h, h * .93, t + .15, gest="senala_izq" if t % 4 > 2.2 else "quieto", seed=2)
    put(im, "isla", w / 2, h * .74 + 5 * math.sin(t * 2), 190)
    k = mu.spring(t - .5)
    if t > .5:                                                # anillos: la boda de la hija de Felipe IV
        def f(d, s):
            for cx, cy in ((62, 74), (108, 74)):
                d.ellipse(((cx - 36) * s, (cy - 36) * s, (cx + 36) * s, (cy + 36) * s), outline=INK, width=20 * s)
                d.ellipse(((cx - 33) * s, (cy - 33) * s, (cx + 33) * s, (cy + 33) * s), outline=(250, 196, 60), width=13 * s)
            d.polygon([(x * s, y * s) for x, y in ((90, 18), (126, 18), (134, 28), (108, 48), (82, 28))], fill=(150, 220, 246), outline=INK, width=4 * s)
        l = S(170, 120, f)
        z = max(.02, k)
        l = l.resize((int(170 * z), int(120 * z)), Image.BILINEAR)
        im.paste(l, (round(w / 2 - l.width / 2), round(h * .22 + 6 * math.sin(t * 3) - l.height / 2)), l)
    tag(im, w / 2, h * .37, it.get("boda"), ease((t - .9) / .3))
    tag(im, w * .235, h - 56, it.get("na"), ease((t - .4) / .3))
    tag(im, w * .765, h - 56, it.get("nb"), ease((t - .6) / .3))
    return im


def naranjas(it, t, w, h):
    im = bg("sol", w, h).copy()
    d = ImageDraw.Draw(im)
    g = h * .8
    d.rectangle((0, g, w, h), fill=(128, 160, 84))
    d.line((0, g, w, g), fill=INK, width=5)
    x = w * .76                                               # naranjo
    d.rectangle((x - 18, h * .42, x + 18, g + 24), fill=(122, 80, 48), outline=INK, width=5)
    for dx, dy, r in ((-78, 0, 74), (78, 4, 72), (0, -52, 92), (0, 20, 78)):
        d.ellipse((x + dx - r, h * .33 + dy - r, x + dx + r, h * .33 + dy + r), fill=(64, 138, 66), outline=INK, width=5)
    for dx, dy, r in ((-78, 0, 68), (78, 4, 66), (0, -52, 86), (0, 20, 72)):
        d.ellipse((x + dx - r, h * .33 + dy - r, x + dx + r, h * .33 + dy + r), fill=(64, 138, 66))
    for i, (dx, dy) in enumerate(((-96, 6), (-40, -70), (30, -92), (86, -10), (4, 30), (-30, -10), (60, 44))):
        put(im, "naranja", x + dx + 2 * math.sin(t * 3 + i), h * .33 + dy, 48)
    hands = mu.draw(im, "manuel_godoy", w * .27, h, h * .8, t + .3, gest="brazos", seed=1, talk=False)
    if hands:                                                 # malabares
        (ax, ay), (bx, by) = hands
        for i in range(3):
            a = (t * .85 + i / 3) % 1
            put(im, "naranja", ax + (bx - ax) * a, (ay + (by - ay) * a) - 46 - math.sin(math.pi * a) * 150, 62, a * 360)
    return im


SC = {f.__name__: f for f in (surtidor, pase, playa, bombas, barco, valla, iglesia, pergamino, campo, desierta, reyes, naranjas)}


def scene(it, t, w, h):
    return SC[it["scene"]](it, t, w, h)


if __name__ == "__main__":
    W_, H_ = 840, 506
    tests = [({"scene": "surtidor", "to": 3, "unit": "€ MÁS POR DEPÓSITO", "gest": "brazos", "mouth": "o"}, (0.3, 3)),
             ({"scene": "pase", "a": "pedro_sanchez", "b": "alberto_nunez_feijoo", "na": "Sánchez", "nb": "Feijóo", "obj": "bidon", "fondo": "congreso"}, (1.0, 3)),
             ({"scene": "playa", "a": "manuel_fraga", "b": "embajador_duke", "na": "Manuel Fraga", "nb": "Embajador Duke"}, (0.9, 2.6)),
             ({"scene": "bombas"}, (1.4, 4.2)), ({"scene": "barco"}, (1.0, 3.2)),
             ({"scene": "reyes", "a": "felipe_iv", "b": "luis_xiv", "na": "Felipe IV", "nb": "Luis XIV"}, (1.2, 3)), ({"scene": "naranjas"}, (1.2, 2.4)),
             ({"scene": "pase", "a": "marino_fr", "b": "marino_es", "na": "Francia", "nb": "España", "obj": "isla", "fondo": "rio"}, (1.0, 3.3))]
    o = Image.new("RGB", (W_ * 4, H_ * 4))
    for i, (it, ts) in enumerate(tests):
        for j, t in enumerate(ts):
            o.paste(scene(it, t, W_, H_), ((i % 2 * 2 + j) * W_, i // 2 * H_))
    o.resize((W_ * 2, H_ * 2)).save("/tmp/escenas.jpg", quality=88)
