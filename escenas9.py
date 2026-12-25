"""Novena tanda de escenas dibujadas para el motor v7; se registran solas en escenas.SC.

canal    croquis del Beagle: las tres islas y los barcos  {"ar": bool, "cl": bool, "vuelve": segundo, "temporal": bool, "text"}
nomina   papel con una cantidad que sube                  {"titulo", "de", "a", "dec", "unit", "who", "nota", "t0"}
"""
import functools, math
from PIL import Image, ImageDraw

import escenas as es
import munecos as mu
from engine3 import F, ease, RED
from escenas import INK, S, grad, tag
from escenas2 import bandera
from escenas6 import _tr


@functools.lru_cache(None)
def _beagle(w, h, gris):
    a, b = ((52, 74, 100), (86, 112, 134)) if gris else ((58, 142, 186), (122, 192, 214))
    im = grad(w, h, a, b).copy(); v = (92, 116, 96) if gris else (112, 160, 104)

    def f(d, s):
        p, R, E = _tr(s, d)
        p([(-10, -10), (560, -10), (590, 60), (540, 96), (430, 88), (330, 112), (210, 96), (90, 118), (-10, 104)], v, 6)                 # Tierra del Fuego
        p([(-10, 190), (90, 176), (190, 182), (268, 200), (280, 270), (222, 330), (240, 420), (150, 470), (-10, 460)], v, 6)              # Navarino
        for q in ([(316, 178), (396, 158), (430, 190), (388, 226), (326, 216)], [(470, 210), (560, 202), (582, 240), (520, 268), (468, 250)], [(330, 300), (392, 280), (424, 330), (392, 384), (336, 366)]):
            p(q, (240, 200, 92), 7)
    l = S(w, h, f); im.paste(l, (0, 0), l)
    return im


def _buque(im, x, y, t, fl, sg):
    """Buque gris; sg = -1 mira a la izquierda."""
    l = Image.new("RGBA", (220, 120)); d = ImageDraw.Draw(l)
    d.rectangle((92, 34, 140, 66), fill=(176, 182, 190), outline=INK, width=5); d.line((116, 34, 116, 8), fill=INK, width=5)
    d.rectangle((52, 50, 82, 66), fill=(150, 156, 166), outline=INK, width=5); d.line((52, 54, 22, 46), fill=INK, width=6)
    d.polygon([(8, 66), (212, 66), (194, 102), (34, 102)], fill=(126, 134, 146), outline=INK, width=6)
    if sg > 0: l = l.transpose(Image.FLIP_LEFT_RIGHT)
    y += 4 * math.sin(t * 2.2 + x * .01); l = l.rotate(2.5 * math.sin(t * 1.9 + x * .02), Image.BICUBIC)
    im.paste(l, (int(x - 110), int(y - 60)), l); bandera(im, fl, int(x - 26), int(y - 34), 56, t)


def canal(it, t, w, h):
    g = it.get("temporal"); im = _beagle(w, h, bool(g)).copy(); d = ImageDraw.Draw(im)
    for i in range(11):                                        # olas
        x = (i * 173 + t * (150 if g else 26)) % (w + 90) - 60; y = 140 + (i * 97) % 340
        if 290 < x < 600 and y < 400 or x < 290: continue
        d.arc((x, y, x + 46, y + 20), 200, 340, fill=(214, 230, 238), width=5)
    for n, x, y in (("PICTON", 372, 252), ("NUEVA", 526, 294), ("LENNOX", 378, 414)): tag(im, x, y, n, ease((t - .3) / .3))
    if it.get("cl"): _buque(im, 150 + 70 * ease(t / 3), 158, t, "cl", 1)
    if it.get("ar"):
        tv = it.get("vuelve"); atras = tv and t > tv
        for i, y in enumerate((176, 316, 450)):
            x = 960 + i * 14 - 250 * (1 if tv else ease(t / 3.2)) + (280 * ease((t - tv) / 5) if atras else 0)
            _buque(im, x, y, t, "ar", 1 if atras else -1)
    if g:
        d = ImageDraw.Draw(im)
        for i in range(90):
            x = (i * 197 % 911 + t * -520) % (w + 80) - 40; y = (i * 373 % 577 + t * 900) % (h + 60) - 30
            d.line((x, y, x - 12, y + 26), fill=(196, 212, 226), width=3)
    if it.get("text"): tag(im, 190, h - 40, it["text"], ease((t - .8) / .3))
    return im


def nomina(it, t, w, h):
    im = grad(w, h, (38, 92, 118), (92, 160, 172)).copy(); d = ImageDraw.Draw(im)
    for i in range(7):                                         # monedas que caen al fondo
        x = 60 + i * 124; y = (i * 131 + t * 120) % (h + 80) - 40; rx = 22 * abs(math.cos(t * 2.4 + i)) + 4
        d.ellipse((x - rx, y - 22, x + rx, y + 22), fill=(238, 192, 74), outline=INK, width=5)
    if it.get("who"): mu.draw(im, it["who"], 190, h, h * .95, t + .3, gest=it.get("gest", "senala"), talk=True, seed=1)
    x, y = (372, 40) if it.get("who") else (200, 40); y += int((1 - min(1, mu.spring(t + .1))) * 300); d = ImageDraw.Draw(im)
    d.rounded_rectangle((x, y, x + 440, y + 420), 14, fill=(252, 250, 242), outline=INK, width=7)
    d.rounded_rectangle((x, y, x + 440, y + 82), 14, fill=RED, outline=INK, width=7); d.text((x + 220, y + 42), it["titulo"], font=F(36, "Black"), fill=(255, 255, 255), anchor="mm")
    u = ease((t - it.get("t0", .8)) / 1.6); a, b = it["de"], it["a"]; dec = it.get("dec", 0)

    def n(v): return f"{v:,.{dec}f}".replace(",", "_").replace(".", ",").replace("_", "." if v >= 1e4 or it.get("puntos", True) else "") + " " + it.get("unit", "€")
    if a: d.text((x + 220, y + 134), it.get("antes", "Antes") + ": " + n(a), font=F(34, "Bold"), fill=(120, 114, 120), anchor="mm")
    col = (28, 122, 62) if it.get("bueno", True) else RED; s = 92
    while d.textlength(n(b), font=F(s, "Black")) > 390: s -= 4
    d.text((x + 220, y + 236), n(a + (b - a) * u), font=F(s, "Black"), fill=col, anchor="mm")
    if it.get("nota"):
        s = 30
        while d.textlength(it["nota"], font=F(s, "Bold")) > 390: s -= 2
        d.line((x + 40, y + 316, x + 400, y + 316), fill=(206, 200, 190), width=4); d.text((x + 220, y + 362), it["nota"], font=F(s, "Bold"), fill=INK, anchor="mm")
    return im


for _n in ("canal", "nomina"):
    es.SC[_n] = globals()[_n]
