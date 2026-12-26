"""Nonagésima quinta tanda de escenas dibujadas para el motor v7; se registran solas en escenas.SC.

prensa95   cuatro periódicos callados y uno que sí lo cuenta                                        {"dice": seg, "text"}
red95      tablero de espía: una foto en el centro y siluetas unidas con hilo; con «falsos», sello   {"n": int, "falsos": seg, "text"}
medallas95 dos medallas de los dos bandos que caen sobre una mesa                                   {"na", "nb", "text"}
subasta95  una piedra negra en medio y dos compradores que suben el precio                           {"na", "nb", "text"}
surtidor95 surtidor de gasolina de los años cuarenta; con «corta», cartel de cerrado                 {"corta": seg, "text"}
"""
import math
from PIL import Image, ImageDraw

import escenas as es
from engine3 import F, ease, RED
from escenas import INK, grad, tag
from escenas2 import _flag
from escenas93 import _sello

PIEL = (238, 194, 158)


def prensa95(it, t, w, h):
    im = grad(w, h, (170, 128, 98), (136, 98, 80)).copy(); d = ImageDraw.Draw(im); s = it.get("dice", 1.4)
    def hoja(x, y, W, H, c, L, z, col):
        d.rectangle((x, y, x + W, y + H), fill=(248, 243, 228), outline=INK, width=6); g = _flag(c, 46, 30); im.paste(g, (int(x + 12), int(y + 12))); d.rectangle((x + 12, y + 12, x + 12 + g.width, y + 12 + g.height), outline=INK, width=3); d.line((x + 70, y + 27, x + W - 14, y + 27), fill=INK, width=9); [d.text((x + W / 2, y + 72 + i * z * 1.05), l, font=F(z, "Black"), fill=col, anchor="mm") for i, l in enumerate(L)]
        y0 = y + 72 + len(L) * z * 1.05; [d.line((x + 14, q, x + W - 14 - (int(q) % 3) * 16, q), fill=(176, 170, 156), width=7) for q in range(int(y0), int(y + H - 12), 19)]
    for i, (c, L) in enumerate((("fr", ["TODO", "BIEN"]), ("gb", ["SIN", "NOVEDAD"]), ("pt", ["TODO", "BIEN"]), ("us", ["SIN", "NOVEDAD"]))):
        k = ease((t - .12 * i) / .35); x, y = ((36, 34), (36, 252), (614, 34), (614, 252))[i]; hoja(x + (-260 if i < 2 else 260) * (1 - k), y, 190, 196, c, L, 29, (120, 114, 108))
    k = ease((t - s) / .35)
    if k > 0: y = 40 + 500 * (1 - k); hoja(262, y, 316, 386, "es", ["¡HAY GRIPE!"], 46, RED); d.ellipse((352, y + 138, 488, y + 274), fill=(214, 226, 214), outline=INK, width=6); d.ellipse((384, y + 156, 456, y + 236), fill=PIEL, outline=INK, width=5); d.rounded_rectangle((388, y + 194, 452, y + 230), 8, fill=(250, 250, 250), outline=INK, width=4); [d.ellipse((q - 4, y + 180, q + 4, y + 190), fill=INK) for q in (406, 434)]
    if it.get("text"): tag(im, w // 2, 458, it["text"], ease((t - .5) / .3))
    return im


def red95(it, t, w, h):
    im = Image.new("RGB", (w, h), (196, 154, 108)); d = ImageDraw.Draw(im); [d.point((x, y), fill=(170, 128, 86)) for x in range(4, w, 11) for y in range(4 + x % 7, h, 13)]; d.rectangle((3, 3, w - 4, h - 4), outline=(118, 78, 52), width=16); N = it.get("n", 10); cx, cy = 420, 226; s = it.get("falsos"); P = [(cx + 330 * math.cos(-math.pi / 2 + i * 2 * math.pi / N + .3), cy + 158 * math.sin(-math.pi / 2 + i * 2 * math.pi / N + .3)) for i in range(N)]
    for i, (x, y) in enumerate(P):
        k = ease((t - .25 - i * .14) / .25)
        if k > 0: d.line((cx, cy, cx + (x - cx) * k, cy + (y - cy) * k), fill=RED, width=5)
    for i, (x, y) in enumerate(P):
        k = ease((t - .4 - i * .14) / .2)
        if k <= 0: continue
        W, H = 34 * k, 42 * k; d.rectangle((x - W, y - H, x + W, y + H), fill=(248, 244, 234), outline=INK, width=5)
        if k > .8: c = ((92, 104, 132), (128, 100, 92), (96, 122, 104))[i % 3]; d.ellipse((x - 13, y - 27, x + 13, y + 1), fill=c); d.pieslice((x - 25, y + 2, x + 25, y + 56), 180, 360, fill=c); i % 2 and d.rectangle((x - 21, y - 25, x + 21, y - 19), fill=c); i % 2 and d.rectangle((x - 13, y - 36, x + 13, y - 20), fill=c); d.text((x, y - 6), "?", font=F(30, "Black"), fill=(255, 255, 255), anchor="mm"); d.ellipse((x - 6, y - 48, x + 6, y - 36), fill=RED, outline=INK, width=3)
    d.rectangle((cx - 62, cy - 76, cx + 62, cy + 76), fill=(252, 250, 242), outline=INK, width=7); d.rectangle((cx - 48, cy - 62, cx + 48, cy + 40), fill=(172, 196, 210), outline=INK, width=4); d.pieslice((cx - 42, cy + 2, cx + 42, cy + 78), 180, 360, fill=(70, 74, 92), outline=INK, width=4); d.ellipse((cx - 25, cy - 48, cx + 25, cy + 14), fill=PIEL, outline=INK, width=5); d.pieslice((cx - 27, cy - 54, cx + 27, cy - 2), 180, 360, fill=(44, 36, 36), outline=INK, width=4); [d.ellipse((cx + q - 4, cy - 22, cx + q + 4, cy - 13), fill=INK) for q in (-10, 10)]; d.arc((cx - 11, cy - 12, cx + 11, cy + 4), 20, 160, fill=INK, width=4); d.text((cx, cy + 58), "GARBO", font=F(23, "Black"), fill=INK, anchor="mm")
    if s is not None: _sello(im, "INVENTADOS", 420, 236, ease((t - s) / .25), 66)
    if it.get("text"): tag(im, w // 2, 450, it["text"], ease((t - .5) / .3))
    return im


def medallas95(it, t, w, h):
    im = grad(w, h, (96, 62, 66), (72, 48, 58)).copy(); d = ImageDraw.Draw(im); d.polygon([(-5, 380), (w + 5, 380), (w + 5, h + 5), (-5, h + 5)], fill=(132, 92, 64), outline=INK, width=6)
    for i, (x, n) in enumerate(((236, it.get("na", "ALEMANIA")), (604, it.get("nb", "REINO UNIDO")))):
        k = ease((t - .2 - i * 1.0) / .4); y = -330 + 356 * k + 2 * math.sin(t * 2 + i); C = ((40, 40, 48), (236, 236, 236)) if i == 0 else ((190, 66, 100), (214, 190, 196))
        d.polygon([(x - 46, y), (x + 46, y), (x + 46, y + 128), (x, y + 156), (x - 46, y + 128)], fill=C[0], outline=INK, width=7); [d.rectangle((x + q - 7, y + 4, x + q + 7, y + 130), fill=C[1]) for q in (-26, 26)]; cy = y + 236
        def brazo(a, r, b0, b1, c, wd): u = (math.cos(a), math.sin(a)); v = (-u[1], u[0]); d.polygon([(x + 12 * u[0] + b0 * v[0], cy + 12 * u[1] + b0 * v[1]), (x + r * u[0] + b1 * v[0], cy + r * u[1] + b1 * v[1]), (x + r * u[0] - b1 * v[0], cy + r * u[1] - b1 * v[1]), (x + 12 * u[0] - b0 * v[0], cy + 12 * u[1] - b0 * v[1])], fill=c, outline=INK if wd else None, width=wd or 1)
        for q in range(4): brazo(q * math.pi / 2, 80, 13, 44, (212, 216, 224) if i == 0 else (232, 196, 100), 7)
        for q in range(4): brazo(q * math.pi / 2, 69, 7, 33, (46, 46, 56) if i == 0 else (250, 224, 150), 0)
        d.ellipse((x - 20, cy - 20, x + 20, cy + 20), fill=(46, 46, 56) if i == 0 else (232, 196, 100), outline=None if i == 0 else INK, width=5); d.ellipse((x - 14, y + 150, x + 14, y + 174), outline=INK, width=6)
        if k > .8: tag(im, x, 402, n, (k - .8) * 5)
    if it.get("text"): tag(im, w // 2, 456, it["text"], ease((t - .5) / .3))
    return im


def subasta95(it, t, w, h):
    im = grad(w, h, (150, 176, 164), (206, 214, 192)).copy(); d = ImageDraw.Draw(im); d.polygon([(-5, 330), (180, 150), (330, 270), (480, 130), (700, 290), (w + 5, 220), (w + 5, 400), (-5, 400)], fill=(108, 138, 112), outline=INK, width=6); d.rectangle((-5, 384, w + 5, h + 5), fill=(142, 126, 104), outline=INK, width=6)
    d.pieslice((330, 160, 510, 420), 180, 360, fill=(48, 42, 48), outline=INK, width=8); [d.rectangle(b, fill=(150, 104, 68), outline=INK, width=5) for b in ((318, 214, 342, 386), (498, 214, 522, 386), (306, 196, 534, 222))]
    d.polygon([(350, 384), (362, 318), (404, 284), (454, 292), (492, 336), (498, 384)], fill=(62, 64, 80), outline=INK, width=7); [d.polygon(P, fill=(126, 132, 156)) for P in ([(372, 330), (402, 298), (412, 330)], [(430, 344), (456, 306), (474, 340)])]
    for i, (x, c, n) in enumerate(((132, (92, 100, 112), it.get("na", "ALEMANIA")), (708, (70, 104, 158), it.get("nb", "LOS ALIADOS")))):
        y = 398; v = 1 if i == 0 else -1; q = 5 * math.sin(t * 5 + i * 2); [d.rectangle((x + a - 14, y - 52, x + a + 14, y + 6), fill=(54, 52, 66), outline=INK, width=5) for a in (-19, 19)]; d.rounded_rectangle((x - 48, y - 170, x + 48, y - 40), 20, fill=c, outline=INK, width=7); d.polygon([(x - 14, y - 166), (x + 14, y - 166), (x, y - 118)], fill=(250, 248, 242), outline=INK, width=4); a, b = (x + 34 * v, y - 140), (x + 102 * v, y - 210 + q); d.line((*a, *b), fill=INK, width=30); d.line((*a, *b), fill=c, width=18)
        [d.rectangle((b[0] - 34 + m * 6, b[1] - 34 - m * 7, b[0] + 34 + m * 6, b[1] - m * 7), fill=(132, 178, 120), outline=INK, width=4) for m in range(1 + int(min(4, t * 1.3)))]; d.ellipse((b[0] - 16, b[1] - 12, b[0] + 16, b[1] + 18), fill=PIEL, outline=INK, width=5)
        d.ellipse((x - 40, y - 254, x + 40, y - 164), fill=PIEL, outline=INK, width=7); d.rectangle((x - 58, y - 236, x + 58, y - 224), fill=(52, 48, 58), outline=INK, width=4); d.rectangle((x - 36, y - 274, x + 36, y - 230), fill=(52, 48, 58), outline=INK, width=5); [d.ellipse((x + 10 * v + m - 5, y - 214, x + 10 * v + m + 5, y - 203), fill=INK) for m in (-14, 14)]; tag(im, x, 412, n, 1); d = ImageDraw.Draw(im)
    k = min(1, max(0, (t - .4) / 2.6)); d.rounded_rectangle((292, 30, 548, 116), 14, fill=(252, 248, 236), outline=INK, width=7); d.polygon([(318, 94), (344, 48), (370, 94)], fill=RED, outline=INK, width=5); d.text((456, 73), "MÁS CARO" if k < 1 else "¡Y MÁS!", font=F(29, "Black"), fill=INK, anchor="mm")
    if it.get("text"): tag(im, w // 2, 458, it["text"], ease((t - .5) / .3))
    return im


def surtidor95(it, t, w, h):
    im = grad(w, h, (236, 206, 160), (246, 230, 200)).copy(); d = ImageDraw.Draw(im); d.rectangle((-5, 404, w + 5, h + 5), fill=(150, 146, 150), outline=INK, width=6); d.rectangle((520, 170, w + 5, 406), fill=(240, 236, 224), outline=INK, width=7); d.rectangle((500, 142, w + 5, 178), fill=RED, outline=INK, width=6); d.rectangle((570, 216, 700, 320), fill=(136, 172, 190), outline=INK, width=6); s = it.get("corta")
    d.rounded_rectangle((210, 150, 370, 408), 16, fill=RED, outline=INK, width=8); d.ellipse((222, 26, 358, 158), fill=(252, 248, 236), outline=INK, width=8); d.text((290, 92), "GASOLINA", font=F(22, "Black"), fill=INK, anchor="mm"); d.rounded_rectangle((234, 182, 346, 262), 8, fill=(252, 248, 236), outline=INK, width=6); on = s is None or t < s; v = min(t, s) if s is not None else t; d.text((290, 222), f"{max(0, 40 - int(v * 16)):02d}", font=F(48, "Black"), fill=INK if on else RED, anchor="mm")
    d.line([(370, 220), (424, 236), (430, 330), (396, 366), (386, 300)], fill=INK, width=18, joint="curve"); d.line([(370, 220), (424, 236), (430, 330), (396, 366), (386, 300)], fill=(70, 70, 84), width=8, joint="curve"); d.rectangle((372, 270, 402, 306), fill=(110, 116, 130), outline=INK, width=5)
    if s is not None: _sello(im, it.get("sello", "SIN PETRÓLEO"), 410, 250, ease((t - s) / .25), 62)
    if it.get("text"): tag(im, w // 2, 454, it["text"], ease((t - .5) / .3))
    return im


es.SC.update(prensa95=prensa95, red95=red95, medallas95=medallas95, subasta95=subasta95, surtidor95=surtidor95)
