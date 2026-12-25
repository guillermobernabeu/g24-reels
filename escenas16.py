"""Decimosexta tanda de escenas dibujadas para el motor v7; se registran solas en escenas.SC.

bombo      bombo de lotería que gira y suelta una bola   {"bola": texto, "sitio", "flag", "t0"}
bombos     dos bombos a la vez, uno a cada lado          {"na", "nb"}
roscon     roscón que se corta y enseña la sorpresa      {"dentro": "haba"|"rey"|"moneda"|None, "corta": segundo, "who", "text"}
"""
import functools, math
from PIL import Image, ImageDraw

import escenas as es
import munecos as mu
from engine3 import F, ease, RED
from escenas import INK, grad, tag
from escenas2 import bandera


@functools.lru_cache(None)
def _salon(w, h):
    im = grad(w, h, (112, 36, 48), (66, 22, 34)).copy(); d = ImageDraw.Draw(im)
    for i in range(10): d.rectangle((i * 90, -5, i * 90 + 45, h), fill=(126, 44, 56))
    d.rectangle((-5, h - 92, w + 5, h + 5), fill=(122, 78, 48), outline=INK, width=6)
    return im


def _bola_jaula(im, cx, cy, r, t):
    d = ImageDraw.Draw(im)
    for s in (-1, 1): d.line((cx + s * r * .3, cy, cx + s * r * .8, cy + r * 1.42), fill=INK, width=20); d.line((cx + s * r * .3, cy, cx + s * r * .8, cy + r * 1.42), fill=(214, 172, 78), width=11)
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(92, 60, 58), outline=INK, width=8)
    for i in range(34):                                        # bolas revueltas
        a = i * 2.4 + t * (3.2 + .5 * (i % 3)); q = r * (.28 + .6 * ((i * 37) % 100) / 100); x = cx + q * math.cos(a); y = cy + min(q * math.sin(a) * .8 + r * .16, r * .8); s = r * .1
        if (x - cx) ** 2 + (y - cy) ** 2 < (r * .86) ** 2: d.ellipse((x - s, y - s, x + s, y + s), fill=(240, 214, 160), outline=INK, width=3)
    for i in range(5):                                         # barrotes que giran
        k = math.cos(t * 2.6 + i * math.pi / 5) * r; d.arc((cx - abs(k), cy - r, cx + abs(k), cy + r), 90 if k < 0 else 270, 270 if k < 0 else 90, fill=(232, 192, 96), width=6)
    d.line((cx - r, cy, cx + r, cy), fill=(232, 192, 96), width=7); d.ellipse((cx - r, cy - r, cx + r, cy + r), outline=(232, 192, 96), width=5)


def bombo(it, t, w, h):
    im = _salon(w, h).copy(); cx = 270; _bola_jaula(im, cx, 196, 156, t); t0 = it.get("t0", 1.2); u = ease((t - t0) / .8); d = ImageDraw.Draw(im)
    if u > 0:
        x = cx + 150 + (600 - cx - 150) * u; y = 330 - 130 * math.sin(math.pi * min(1, u * .8)) * (1 - u) - 90 * u; r = 26 + 96 * u
        d.ellipse((x - r, y - r, x + r, y + r), fill=(244, 222, 172), outline=INK, width=8); d.arc((x - r * .8, y - r * .8, x + r * .8, y + r * .8), 200, 260, fill=(255, 246, 220), width=8)
        s = int(54 * u)
        while s > 8 and d.textlength(it["bola"], font=F(s, "Black")) > r * 1.7: s -= 2
        if s > 8: d.text((x, y), it["bola"], font=F(s, "Black"), fill=RED, anchor="mm")
    if it.get("flag"): bandera(im, it["flag"], 716, h - 20, 104, t)
    if it.get("sitio"): tag(im, 420, h - 46, it["sitio"], ease((t - .4) / .3))
    return im


def bombos(it, t, w, h):
    im = _salon(w, h).copy()
    for x, n, q in ((216, it["na"], 0), (624, it["nb"], 1.3)): _bola_jaula(im, x, 190, 134, t + q); tag(im, x, h - 46, n, ease((t - .3 - q * .3) / .3))
    d = ImageDraw.Draw(im)
    for y in range(10, h, 40): d.line((w / 2, y, w / 2, y + 22), fill=(250, 240, 220), width=8)
    return im


@functools.lru_cache(None)
def _roscon():
    n = 440; im = Image.new("RGBA", (n * 2, n * 2)); d = ImageDraw.Draw(im); c = n
    for k in range(24): a = math.radians(k * 15); x, y = c + 300 * math.cos(a), c + 300 * math.sin(a); d.ellipse((x - 128, y - 128, x + 128, y + 128), fill=INK)
    for k in range(24): a = math.radians(k * 15); x, y = c + 300 * math.cos(a), c + 300 * math.sin(a); d.ellipse((x - 116, y - 116, x + 116, y + 116), fill=(206, 130, 58))
    for k in range(24): a = math.radians(k * 15); x, y = c + 296 * math.cos(a), c + 292 * math.sin(a); d.ellipse((x - 82, y - 86, x + 82, y + 78), fill=(226, 156, 78))
    d.ellipse((c - 186, c - 186, c + 186, c + 186), fill=INK); d.ellipse((c - 174, c - 174, c + 174, c + 174), fill=(0, 0, 0, 0))
    for k in range(9):                                         # fruta escarchada
        a = math.radians(k * 40 + 14); x, y = c + 298 * math.cos(a), c + 298 * math.sin(a); col = ((206, 46, 52), (90, 156, 78), (240, 170, 60))[k % 3]
        l = Image.new("RGBA", (150, 90)); e = ImageDraw.Draw(l); e.rounded_rectangle((8, 14, 142, 76), 30, fill=col, outline=INK, width=9); e.arc((28, 24, 110, 66), 190, 300, fill=(255, 240, 220), width=7); l = l.rotate(90 - k * 40 - 14, expand=True); im.paste(l, (int(x - l.width / 2), int(y - l.height / 2)), l)
    for k in range(70): a = k * 2.39; q = 226 + (k * 53) % 150; x, y = c + q * math.cos(a), c + q * math.sin(a); d.rectangle((x - 7, y - 5, x + 7, y + 5), fill=(255, 252, 244))
    return im.resize((n, n), Image.LANCZOS)


@functools.lru_cache(None)
def _trozo():
    """El sector que se separa, y el resto del roscón."""
    r = _roscon(); m = Image.new("L", r.size, 0); ImageDraw.Draw(m).pieslice((-60, -60, 500, 500), -28, 28, fill=255); a = Image.new("RGBA", r.size); a.paste(r, (0, 0), m)
    b = Image.new("RGBA", r.size); b.paste(r, (0, 0), m.point(lambda v: 255 - v)); return a, b


def roscon(it, t, w, h):
    im = grad(w, h, (196, 66, 70), (140, 38, 52)).copy(); d = ImageDraw.Draw(im); who = it.get("who"); cx = 330 if not who else 520; cy = 252
    for i in range(6):
        for j in range(4): X, Y = i * 160 + (j % 2) * 80 - 20, j * 150 + 10; d.regular_polygon((X, Y, 16), 4, rotation=t * 14, fill=(224, 104, 96))
    d.ellipse((cx - 246, cy - 224, cx + 246, cy + 246), fill=(250, 248, 242), outline=INK, width=7); d.ellipse((cx - 214, cy - 194, cx + 214, cy + 214), outline=(214, 208, 198), width=5)
    a, b = _trozo(); u = ease((t - it.get("corta", 1.3)) / .7); D = it.get("dentro"); dx = 150 * u if not who else 90 * u
    im.paste(b, (cx - 220, cy - 220), b)
    if D and u > .3:                                           # la sorpresa queda en el hueco
        X, Y = cx + 150, cy; k = ease((u - .3) / .5); s = k * (1 + .06 * math.sin(t * 6)); d = ImageDraw.Draw(im)
        for i in range(10): q = math.radians(i * 36 + t * 40); d.line((X + 52 * s * math.cos(q), Y + 52 * s * math.sin(q), X + 72 * s * math.cos(q), Y + 72 * s * math.sin(q)), fill=(255, 226, 120), width=7)
        if D == "haba": d.ellipse((X - 40 * s, Y - 26 * s, X + 40 * s, Y + 28 * s), fill=(132, 90, 52), outline=INK, width=6); d.arc((X - 26 * s, Y - 18 * s, X + 20 * s, Y + 14 * s), 190, 280, fill=(196, 150, 100), width=6); d.line((X + 28 * s, Y - 8 * s, X + 36 * s, Y + 6 * s), fill=INK, width=6)
        elif D == "moneda": d.ellipse((X - 38 * s, Y - 38 * s, X + 38 * s, Y + 38 * s), fill=(240, 194, 70), outline=INK, width=6); d.ellipse((X - 26 * s, Y - 26 * s, X + 26 * s, Y + 26 * s), outline=(196, 146, 40), width=5); d.text((X, Y), "1", font=F(max(8, int(38 * s)), "Black"), fill=INK, anchor="mm")
        else:
            d.polygon([(X - 26 * s, Y + 44 * s), (X - 16 * s, Y - 8 * s), (X + 16 * s, Y - 8 * s), (X + 26 * s, Y + 44 * s)], fill=(70, 110, 190), outline=INK); d.ellipse((X - 19 * s, Y - 36 * s, X + 19 * s, Y + 2 * s), fill=(240, 196, 164), outline=INK, width=4); d.pieslice((X - 18 * s, Y - 26 * s, X + 18 * s, Y + 14 * s), 20, 160, fill=(120, 80, 54), outline=INK, width=3)
            d.polygon([(X - 20 * s, Y - 28 * s), (X - 24 * s, Y - 54 * s), (X - 9 * s, Y - 42 * s), (X, Y - 60 * s), (X + 9 * s, Y - 42 * s), (X + 24 * s, Y - 54 * s), (X + 20 * s, Y - 28 * s)], fill=(240, 194, 70), outline=INK)
    im.paste(a, (int(cx - 220 + dx), cy - 220), a)
    if who: mu.draw(im, who, 150, h, h * .82, t + .3, gest=it.get("gest", "brazos"), talk=True, seed=1)
    if it.get("text"): tag(im, 640 if not who else 560, 40, it["text"], ease((t - .5) / .3))
    return im


for _n in ("bombo", "bombos", "roscon"):
    es.SC[_n] = globals()[_n]
