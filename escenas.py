"""Escenas dibujadas con muñecos para la ventana del motor v7. scene(it, t, w, h) -> imagen RGB.

surtidor  conductora + surtidor con contador      {"from", "to", "unit", "gest", "mouth"}
pase      a le lanza un objeto a b (y vuelta)     {"a", "b", "na", "nb", "obj": "bidon|isla|naranja", "fondo": "congreso|rio"}
playa     dos personajes en el agua, con olas     {"a", "b", "na", "nb"}
bombas    3 paracaídas a tierra y 1 al mar        {}
barco     pescador en su barca y la bomba abajo   {}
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
    k = ease((t - 2.4) / .3)
    tag(im, w * .30, 22, "3 en tierra", k)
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


def reyes(it, t, w, h):
    im = bg("rio", w, h).copy()
    waves(im, h * .72, t, (66, 142, 186, 255), 5)
    mu.draw(im, it["a"], w * .235, h, h * .93, t + .3, gest="senala" if t % 4 > 2.2 else "saluda", seed=1)
    mu.draw(im, it["b"], w * .765, h, h * .93, t + .15, gest="senala_izq" if t % 4 > 2.2 else "quieto", seed=2)
    put(im, "isla", w / 2, h * .74 + 5 * math.sin(t * 2), 190)
    k = mu.spring(t - .5)
    if t > .5:                                                # corazón: la boda
        cx, cy, r = w / 2, h * .28 + 6 * math.sin(t * 3), 30 * k * (1 + .08 * math.sin(t * 7))
        if r > 2:
            def f(d, s):
                q = r * s
                c = 60 * s
                d.ellipse((c - 1.0 * q, c - .9 * q, c + .05 * q, c + .15 * q), fill=RED)
                d.ellipse((c - .05 * q, c - .9 * q, c + 1.0 * q, c + .15 * q), fill=RED)
                d.polygon([(c - .93 * q, c - .1 * q), (c + .93 * q, c - .1 * q), (c, c + 1.05 * q)], fill=RED)
            l = S(120, 120, f)
            im.paste(l, (round(cx - 60), round(cy - 60)), l)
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


SC = {f.__name__: f for f in (surtidor, pase, playa, bombas, barco, reyes, naranjas)}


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
