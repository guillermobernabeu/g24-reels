"""Sexagésima segunda tanda de escenas dibujadas para el motor v7; se registran solas en escenas.SC.

encierro   calle de Pamplona con balcones, corredores y un toro                                  {"who", "text"}
muros62    un país en el centro, sus vecinos alrededor y el mar fuera; salta de borde en borde   {"flag", "nombre", "vecinos": [cc...], "text"}
hoja62     hoja de calendario de pared; puede tacharse y pasar a otra fecha                      {"dia", "mes", "nota", "dia2", "mes2", "nota2", "cambia": seg, "text"}
"""
import functools, math
from PIL import Image, ImageDraw

import escenas as es
import munecos as mu
from engine3 import F, ease, RED
from escenas import INK, S, grad, tag
from escenas2 import _flag
from escenas6 import _tr


@functools.lru_cache(None)
def _calle(w, h):
    im = grad(w, h, (142, 198, 230), (238, 226, 200)).copy()

    def f(d, s):
        p, R, E = _tr(s, d)
        for i, (x, c) in enumerate(((-20, (236, 206, 150)), (146, (222, 160, 120)), (312, (244, 230, 200)), (478, (206, 176, 132)), (644, (232, 190, 150)))):
            R(x, 40 + i % 2 * 26, x + 168, 330, c, 7)
            for y in (96, 200):
                for q in (30, 104): R(x + q, y, x + q + 36, y + 58, (92, 112, 122), 5); R(x + q - 8, y + 44, x + q + 44, y + 64, (70, 74, 82), 4); (y == 96) and R(x + q - 2, y + 48, x + q + 38, y + 78, (214, 52, 52), 3)
        R(-10, 326, w + 10, h + 10, (190, 178, 160), 8)
        for y in (348, 440): R(-10, y, w + 10, y + 15, (158, 112, 72), 5)
    l = S(w, h, f); im.paste(l, (0, 0), l); return im


@functools.lru_cache(None)
def _toro62():
    def f(d, s):
        p, R, E = _tr(s, d)
        for x in (44, 74, 150, 178): R(x, 84, x + 16, 136, (44, 36, 40), 5)
        E(110, 72, 92, 42, (54, 44, 48), 7); E(200, 58, 36, 30, (54, 44, 48), 7); p([(186, 34), (178, 4), (202, 30)], (244, 236, 214), 5); p([(214, 34), (232, 6), (230, 40)], (244, 236, 214), 5); E(212, 54, 4, 4, (255, 255, 255), 0)
        d.line([v * s for v in (20, 62, 2, 96)], fill=INK, width=int(8 * s))
    return S(246, 144, f)


def encierro(it, t, w, h):
    im = _calle(w, h).copy(); d = ImageDraw.Draw(im); g = _toro62(); X = int((t * 120) % (w + 700) - 260); im.paste(g, (X, 306 + int(8 * abs(math.sin(t * 9)))), g)
    for i in range(5):
        x = X + 300 + i * 62; y = 344 + (i % 2) * 26 - 9 * abs(math.sin(t * 9 + i)); a = 14 * math.sin(t * 11 + i)
        for q in (a, -a): d.line((x, y + 50, x + q, y + 82), fill=INK, width=14); d.line((x, y + 50, x + q, y + 80), fill=(248, 248, 246), width=7)
        d.rounded_rectangle((x - 15, y, x + 15, y + 54), 9, fill=(250, 250, 248), outline=INK, width=5); d.rectangle((x - 13, y + 36, x + 13, y + 44), fill=(210, 44, 48)); d.ellipse((x - 14, y - 27, x + 14, y + 3), fill=(238, 196, 160), outline=INK, width=5); d.rectangle((x - 11, y, x + 11, y + 9), fill=(210, 44, 48))
    if it.get("who"): c = Image.new("RGBA", (w, h), (0, 0, 0, 0)); mu.draw(c, it["who"], 640, h + 50, 420, t, gest="saluda", talk=True, seed=3); im.paste(c, (0, 0), c)
    if it.get("text"): tag(im, w // 2 if not it.get("who") else 300, 36, it["text"], ease((t - .5) / .3))
    return im


def _blob(cx, cy, a, b, n=26, sd=0): return [(cx + a * (1 + .05 * math.sin(i * 2.3 + sd)) * math.cos(i * 2 * math.pi / n), cy + b * (1 + .05 * math.cos(i * 1.7 + sd)) * math.sin(i * 2 * math.pi / n)) for i in range(n)]


def muros62(it, t, w, h):
    im = Image.new("RGB", (w, h), (74, 140, 196)); d = ImageDraw.Draw(im); V = it.get("vecinos") or ["at", "ch"]
    for i in range(12): x, y = (i * 173 + t * 14) % (w + 60) - 30, 26 + i * 97 % 430; d.arc((x - 16, y - 8, x + 16, y + 12), 190, 350, fill=(150, 200, 230), width=5)
    d.polygon(_blob(400, 236, 380, 216, sd=4), fill=(208, 206, 190), outline=INK, width=8); d.polygon(_blob(400, 236, 290, 162, sd=1), fill=(236, 196, 132), outline=INK, width=8); d.polygon(_blob(400, 236, 138, 78, sd=2), fill=(140, 190, 116), outline=INK, width=8)
    im.paste(_flag(it.get("flag", "li"), 100, 62), (350, 184)); d.text((400, 268), it.get("nombre", ""), font=F(26, "Black"), fill="white", stroke_width=5, stroke_fill=INK, anchor="mm")
    for i, v in enumerate(V): a = 2 * math.pi * i / len(V) + (.0 if len(V) == 2 else -.4); x, y = 400 + 212 * math.cos(a), 236 + 118 * math.sin(a); d.rectangle((x - 33, y - 21, x + 33, y + 21), fill=INK); im.paste(_flag(v, 60, 36), (int(x - 30), int(y - 18)))
    d.text((400, 416), "PAÍSES CON MAR", font=F(23, "Black"), fill=INK, anchor="mm"); d.text((74, 34), "MAR", font=F(34, "Black"), fill="white", stroke_width=5, stroke_fill=INK, anchor="mm")
    for i, (q, n) in enumerate(((700 - 154, "1"), (704, "2"))):
        k = ease((t - .7 - i * .6) / .3)
        if k > .05: x, y = (548, 118) if i == 0 else (668, 100); r = 28 * k; d.ellipse((x - r, y - r, x + r, y + r), fill=RED, outline="white", width=5); (k > .7) and d.text((x, y), n, font=F(34, "Black"), fill="white", anchor="mm")
    if it.get("text"): tag(im, w // 2, 462, it["text"], ease((t - .5) / .3))
    return im


def hoja62(it, t, w, h):
    im = grad(w, h, (214, 196, 160), (176, 150, 112)).copy(); c = it.get("cambia"); q = 0 if c is None else ease((t - c - .5) / .35)

    def hoja(dy, a, m, n, tacha):
        z = Image.new("RGBA", (360, 400)); d = ImageDraw.Draw(z); d.rounded_rectangle((6, 6, 354, 394), 16, fill=(252, 249, 240), outline=INK, width=8); d.rounded_rectangle((6, 6, 354, 92), 16, fill=RED, outline=INK, width=8); d.text((180, 50), m, font=F(48, "Black"), fill="white", anchor="mm")
        d.text((180, 200), a, font=F(170, "Black"), fill=INK, anchor="mm"); s = 34
        while d.textlength(n, font=F(s, "Black")) > 316: s -= 1
        d.text((180, 338), n, font=F(s, "Black"), fill=(70, 74, 90), anchor="mm")
        if tacha > 0: d.line((60, 116, 60 + 240 * tacha, 116 + 180 * tacha), fill=RED, width=16); d.line((300, 116, 300 - 240 * tacha, 116 + 180 * tacha), fill=RED, width=16)
        z = z.rotate(dy / 22 + math.sin(t * 1.5), expand=True, resample=Image.BICUBIC); im.paste(z, (int(w / 2 - z.width / 2 + dy * .3), int(232 - z.height / 2 + dy)), z)
    if it.get("dia2"): hoja(0, it["dia2"], it.get("mes2", ""), it.get("nota2", ""), 0) if q > 0 else None
    if q < 1: hoja(int(q * 560), it.get("dia", "1"), it.get("mes", "MAYO"), it.get("nota", ""), 0 if c is None else ease((t - c) / .3))
    if it.get("text"): tag(im, w // 2, 454, it["text"], ease((t - .5) / .3))
    return im


es.SC.update(encierro=encierro, muros62=muros62, hoja62=hoja62)
