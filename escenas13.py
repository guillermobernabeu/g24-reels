"""Decimotercera tanda de escenas dibujadas para el motor v7; se registran solas en escenas.SC.

carne      un carné de identidad antiguo con caricatura y número grande   {"who", "num", "nombre", "sello", "text"}
numeros    casillas del 1 al 15 con dueño, libres y una tachada           {"marca": {"13": segundo}, "text"}
ruleta     ruleta que gira con la bola; con «truco» se ve el mecanismo     {"truco": segundo, "text"}
silla      asiento en la ONU: una bandera se va y entra otra               {"a", "b", "t0", "text"}
"""
import functools, math
from PIL import Image, ImageDraw

import escenas as es
import munecos as mu
from engine3 import F, ease, RED
from escenas import INK, grad, sello, tag
from escenas2 import bandera


def carne(it, t, w, h):
    im = grad(w, h, (96, 70, 58), (58, 40, 38)).copy(); u = min(1, mu.spring(t + .05)); y0 = int(56 + (1 - u) * 420)
    c = Image.new("RGBA", (700, 394)); d = ImageDraw.Draw(c); d.rounded_rectangle((3, 3, 696, 390), 26, fill=(206, 222, 208), outline=INK, width=8)
    for i in range(9): d.arc((40 + i * 66, 90, 260 + i * 66, 380), 200, 340, fill=(188, 208, 192), width=5)
    d.rectangle((7, 28, 692, 84), fill=(60, 104, 84)); d.text((350, 57), "DOCUMENTO DE IDENTIDAD", font=F(33, "Black"), fill="white", anchor="mm")
    f = grad(206, 254, (190, 204, 220), (150, 168, 190)).copy(); mu.draw(f, it["who"], 103, 268, 252, t, gest="explica", talk=False, seed=2)
    c.paste(f, (34, 112)); d.rectangle((34, 112, 240, 366), outline=INK, width=6)
    d.text((270, 118), "NÚMERO", font=F(26, "Bold"), fill=(80, 96, 88)); k = ease((t - .5) / .35)
    if k > 0: d.text((272, 218), str(it["num"]), font=F(int(130 * (1.5 - .5 * k)), "Black"), fill=RED, anchor="lm", stroke_width=3, stroke_fill=INK)
    s = 34
    while d.textlength(it["nombre"], font=F(s, "Black")) > 390: s -= 2
    d.text((272, 326), it["nombre"], font=F(s, "Black"), fill=INK, anchor="lm"); d.line((272, 352, 660, 352), fill=(110, 126, 116), width=3)
    c = c.rotate(-2 + .7 * math.sin(t * 1.4), Image.BICUBIC, expand=True); im.paste(c, (int(w / 2 - c.width / 2), y0 - 12), c)
    if it.get("text"): tag(im, w // 2, h - 34, it["text"], ease((t - .9) / .3))
    return im


def numeros(it, t, w, h):
    im = grad(w, h, (38, 66, 104), (84, 122, 156)).copy(); d = ImageDraw.Draw(im); own = it.get("de", {}); X = it.get("tacha", {})
    for i in range(15):
        a = ease((t - i * .05) / .3)
        if a <= 0: continue
        cx, cy = 100 + (i % 5) * 160, 86 + (i // 5) * 136; r = int(60 * a); n = str(i + 1); o = own.get(n)
        d.rounded_rectangle((cx - r, cy - r, cx + r, cy + r), 16, fill=(252, 246, 226) if o else (150, 170, 190), outline=INK, width=6)
        d.text((cx, cy - (14 if o else 0)), n, font=F(max(8, int(62 * a)), "Black"), fill=INK if o else (92, 108, 130), anchor="mm")
        if o:
            s = 22
            while d.textlength(o, font=F(s, "Black")) > 108: s -= 1
            d.text((cx, cy + 40), o, font=F(s, "Black"), fill=RED, anchor="mm")
        if n in X:
            k = ease((t - X[n]) / .3)
            if k > 0: d.line((cx - 50, cy - 50, cx - 50 + 100 * k, cy - 50 + 100 * k), fill=RED, width=16); d.line((cx + 50, cy - 50, cx + 50 - 100 * k, cy - 50 + 100 * k), fill=RED, width=16)
    if it.get("text"): tag(im, w // 2, h - 66, it["text"], ease((t - .9) / .3))
    return im


@functools.lru_cache(None)
def _rueda():
    n = 620; im = Image.new("RGBA", (n, n)); d = ImageDraw.Draw(im); c = n / 2
    d.ellipse((4, 4, n - 4, n - 4), fill=(122, 74, 44), outline=INK, width=12)
    for i in range(24): d.pieslice((56, 56, n - 56, n - 56), i * 15, i * 15 + 15, fill=(46, 130, 78) if i == 0 else ((186, 38, 44), (32, 30, 40))[i % 2], outline=(236, 206, 130), width=3)
    d.ellipse((150, 150, n - 150, n - 150), fill=(150, 94, 56), outline=INK, width=8)
    for i in range(4): a = math.radians(i * 90 + 20); d.line((c, c, c + 120 * math.cos(a), c + 120 * math.sin(a)), fill=(236, 200, 100), width=18); d.ellipse((c + 120 * math.cos(a) - 16, c + 120 * math.sin(a) - 16, c + 120 * math.cos(a) + 16, c + 120 * math.sin(a) + 16), fill=(236, 200, 100), outline=INK, width=5)
    d.ellipse((c - 44, c - 44, c + 44, c + 44), fill=(236, 200, 100), outline=INK, width=8)
    return im


def ruleta(it, t, w, h):
    im = grad(w, h, (26, 92, 66), (14, 56, 44)).copy(); d = ImageDraw.Draw(im); who = it.get("who"); cx = 560 if who else w // 2
    d.rectangle((-5, h - 40, w + 5, h + 5), fill=(112, 70, 44), outline=INK, width=6)
    g = 260 * (1 - math.exp(-t * .5)) + t * 20
    r = _rueda().rotate(-g, Image.BILINEAR).resize((450, 416), Image.BILINEAR); im.paste(r, (cx - 225, 44), r); d = ImageDraw.Draw(im)
    tr = it.get("truco"); q = ease((t - tr) / .5) if tr is not None else 0
    a = math.radians(-(t * 210) if q <= 0 else -(tr * 210) - 90 * q); R = 188 - 22 * min(1, t / 3); bx, by = cx + R * math.cos(a), 252 + R * .925 * math.sin(a)
    d.ellipse((bx - 14, by - 14, bx + 14, by + 14), fill="white", outline=INK, width=5)
    if who: mu.draw(im, who, 170, h, h * .92, t + .3, gest=it.get("gest", "explica"), talk=True, seed=1)
    if q > 0: sello(im, "TRUCADA", cx, 250, q, RED, fondo=245)
    if it.get("text"): tag(im, w // 2, 36, it["text"], ease((t - .5) / .3))
    return im


def silla(it, t, w, h):
    im = grad(w, h, (44, 74, 112), (98, 134, 168)).copy(); d = ImageDraw.Draw(im); t0 = it.get("t0", 1.8); u = ease((t - t0) / .7)
    for i in range(7): x = i * 130 - 30; d.rectangle((x, 60, x + 96, 250), fill=(62, 96, 136), outline=INK, width=4)
    d.text((w / 2, 40), "NACIONES UNIDAS", font=F(38, "Black"), fill="white", anchor="mm", stroke_width=5, stroke_fill=INK)
    for x in (120, w - 120): d.rounded_rectangle((x - 66, 240, x + 66, 420), 22, fill=(70, 110, 160), outline=INK, width=6)
    d.rounded_rectangle((w / 2 - 110, 170, w / 2 + 110, 420), 34, fill=(196, 52, 56), outline=INK, width=8); d.rounded_rectangle((w / 2 - 78, 204, w / 2 + 78, 400), 22, fill=(216, 78, 78))
    d.rectangle((-5, 396, w + 5, h + 5), fill=(142, 94, 60), outline=INK, width=7); d.rounded_rectangle((w / 2 - 120, 420, w / 2 + 120, 482), 10, fill=(250, 246, 232), outline=INK, width=6); d.text((w / 2, 451), "CHINA", font=F(44, "Black"), fill=INK, anchor="mm")
    if u < 1: bandera(im, it["a"], int(w / 2 - 70 - 560 * u), 396, 128, t)
    if u > 0: bandera(im, it["b"], int(w / 2 - 70 + 560 * (1 - u)), 396, 128, t)
    if it.get("text"): tag(im, w // 2, 366, it["text"], ease((t - .8) / .3))
    return im


for _n in ("carne", "numeros", "ruleta", "silla"):
    es.SC[_n] = globals()[_n]
