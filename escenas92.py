"""Nonagésima segunda tanda de escenas dibujadas para el motor v7; se registran solas en escenas.SC.

columnas92 ciudad en el centro y cuatro flechas que avanzan; con «quinta», se encienden ventanas dentro  {"quinta": seg, "text"}
plato92    comedor con un camarero que trae un solo plato; con «trampa», el plato viene hasta arriba      {"trampa": bool, "text"}
cartel92   cartel de entrada a un país; con «nuevo», le añaden una segunda línea                           {"a": str, "b": str, "nuevo": seg, "text"}
sol92      bandera roja con un sol de dieciséis puntas que cambia por la actual                            {"cambia": seg, "text"}
"""
import math
from PIL import Image, ImageDraw

import escenas as es
from engine3 import F, ease, RED
from escenas import INK, grad, tag
from escenas2 import _flag

PIEL = (238, 194, 158)


def _flecha(d, a, b, k, c, z=1.0):
    x0, y0 = a; x1, y1 = x0 + (b[0] - x0) * k, y0 + (b[1] - y0) * k; an = math.atan2(b[1] - y0, b[0] - x0); r = lambda u, v: (x1 + u * math.cos(an) - v * math.sin(an), y1 + u * math.sin(an) + v * math.cos(an))
    for col, g in ((INK, 13), (c, 0)): d.line((x0, y0, x1, y1), fill=col, width=int((24 + g) * z)); d.polygon([r(-(6 + g * .5) * z, (-36 - g) * z), r((44 + g) * z, 0), r(-(6 + g * .5) * z, (36 + g) * z)], fill=col)


def columnas92(it, t, w, h):
    im = Image.new("RGB", (w, h), (214, 196, 150)); d = ImageDraw.Draw(im); [d.arc((x - 70, y - 24, x + 70, y + 50), 200, 340, fill=(186, 166, 120), width=6) for x, y in ((90, 250), (250, 60), (600, 50), (760, 240), (120, 440), (700, 440), (330, 470))]; q = it.get("quinta"); on = q is not None and t > q; cx, cy = 420, 236
    d.ellipse((cx - 190, cy - 146, cx + 190, cy + 146), fill=(196, 176, 134), outline=INK, width=6); n = 0
    for i, (x, y, a, b) in enumerate(((-140, 40, 56, 90), (-76, 60, 60, 128), (-6, 50, 70, 172), (72, 62, 54, 118), (134, 38, 50, 84))):
        X, Y = cx + x, cy + y + 30; d.rectangle((X - a / 2, Y - b, X + a / 2, Y), fill=((206, 122, 92), (230, 208, 170), (222, 184, 130), (196, 146, 122), (232, 214, 184))[i], outline=INK, width=6)
        for r in range(int(b // 34)):
            for c in (-1, 1): n += 1; lit = on and (n * 7) % 5 < 2 and t > q + .12 * (n % 6); d.rectangle((X + c * a * .22 - 8, Y - b + 12 + r * 34, X + c * a * .22 + 8, Y - b + 32 + r * 34), fill=RED if lit else (92, 104, 124), outline=INK, width=4)
    for i, (a, b) in enumerate((((-20, 60), (196, 146)), ((-20, 410), (196, 322)), ((250, 520), (338, 398)), ((860, 420), (640, 330)))): _flecha(d, a, b, ease((t - .15 * i) / .9) * (1 + .03 * math.sin(t * 5 + i)), (110, 128, 88)); x, y = a[0] + (b[0] - a[0]) * .5, a[1] + (b[1] - a[1]) * .5; d.ellipse((x - 25, y - 25, x + 25, y + 25), fill=(252, 250, 244), outline=INK, width=5); d.text((x, y), str(i + 1), font=F(32, "Black"), fill=INK, anchor="mm")
    if on: k = ease((t - q) / .35); r = 48 * k; d.ellipse((cx - r, 34 - r * .9 + 26, cx + r, 34 + r * .9 + 26), fill=RED, outline=INK, width=7); d.text((cx, 60), "5", font=F(int(56 * k) + 1, "Black"), fill=(255, 255, 255), anchor="mm")
    tag(im, cx, 288, "MADRID", 1)
    if it.get("text"): tag(im, w // 2 + 130, 458, it["text"], ease((t - .5) / .3))
    return im


def plato92(it, t, w, h):
    im = grad(w, h, (178, 92, 84), (150, 74, 72)).copy(); d = ImageDraw.Draw(im); [d.line((x, 0, x, 320), fill=(164, 82, 78), width=8) for x in range(30, w, 70)]; d.rectangle((-5, 316, w + 5, h + 5), fill=(122, 82, 60), outline=INK, width=6)
    d.rounded_rectangle((540, 40, 790, 214), 12, fill=(60, 74, 66), outline=(150, 104, 66), width=12); [d.text((665, y), l, font=F(z, "Black"), fill=(244, 240, 226), anchor="mm") for y, l, z in ((88, "HOY,", 34), (130, "PLATO", 40), (172, "ÚNICO", 40))]
    k = ease(t / .8); x = -120 + 270 * k; y = 420                                        # camarero
    [d.rectangle((x + q - 13, y - 96, x + q + 13, y), fill=(44, 42, 54), outline=INK, width=5) for q in (-19, 19)]; d.rounded_rectangle((x - 48, y - 234, x + 48, y - 84), 22, fill=(250, 248, 242), outline=INK, width=7); d.polygon([(x - 48, y - 130), (x + 48, y - 130), (x + 52, y - 52), (x - 52, y - 52)], fill=(250, 248, 242), outline=INK, width=6); d.polygon([(x - 18, y - 226), (x + 18, y - 210), (x + 18, y - 226), (x - 18, y - 210)], fill=(38, 36, 46), outline=INK, width=3)
    d.ellipse((x - 42, y - 322, x + 42, y - 228), fill=PIEL, outline=INK, width=7); d.pieslice((x - 44, y - 328, x + 44, y - 236), 180, 360, fill=(56, 42, 38), outline=INK, width=5); [d.ellipse((x + q - 5, y - 278, x + q + 5, y - 266), fill=INK) for q in (-14, 18)]; d.line((x - 12, y - 252, x + 18, y - 252), fill=(92, 60, 42), width=9)
    d.rectangle((300, 372, 790, 398), fill=(250, 246, 236), outline=INK, width=6); d.polygon([(312, 398), (778, 398), (760, 446), (330, 446)], fill=(236, 226, 208), outline=INK, width=6); u = ease((t - .7) / .6); px = x + 120 + (540 - x - 120) * u; py = 262 + 100 * u; d.line((x + 40, y - 196, x + 118 * (1 - u) + 70 * u, (py + 8) * (1 - u) + 270 * u), fill=INK, width=30); d.line((x + 40, y - 196, x + 118 * (1 - u) + 70 * u, (py + 8) * (1 - u) + 270 * u), fill=(250, 248, 242), width=18); hx, hy = x + 118 * (1 - u) + 70 * u, (py + 8) * (1 - u) + 270 * u; d.ellipse((hx - 15, hy - 14, hx + 15, hy + 16), fill=PIEL, outline=INK, width=5)
    if it.get("trampa"):
        d.ellipse((px - 84, py - 92, px + 66, py + 6), fill=(240, 196, 92), outline=INK, width=6); [d.ellipse((px + a - 15, py + b - 13, px + a + 15, py + b + 13), fill=c, outline=INK, width=4) for a, b, c in ((-60, -66, (206, 66, 56)), (-26, -90, (120, 160, 90)), (12, -84, (206, 66, 56)), (40, -52, (120, 160, 90)), (-40, -36, (250, 240, 220)), (4, -46, (250, 240, 220)))]
        for s in (-1, 1): d.line((px + 44, py - 74, px + 44 + s * 40, py - 128), fill=INK, width=17); d.line((px + 44, py - 74, px + 44 + s * 40, py - 128), fill=(222, 74, 58), width=8); d.ellipse((px + 44 + s * 40 - 19, py - 156, px + 44 + s * 40 + 19, py - 114), fill=(222, 74, 58), outline=INK, width=5)
        d.ellipse((px + 16, py - 92, px + 72, py - 16), fill=(222, 74, 58), outline=INK, width=6)
    else: d.ellipse((px - 52, py - 34, px + 52, py + 12), fill=(196, 126, 70), outline=INK, width=5); [d.ellipse((px + a - 9, py - 22 + b, px + a + 9, py - 8 + b), fill=(238, 206, 140), outline=INK, width=3) for a, b in ((-26, 2), (0, -6), (24, 3), (-4, 10))]
    d.ellipse((px - 96, py - 12, px + 96, py + 24), fill=(252, 252, 250), outline=INK, width=6)
    if it.get("text"): tag(im, w // 2, 458, it["text"], ease((t - .5) / .3))
    return im


def cartel92(it, t, w, h):
    im = grad(w, h, (160, 208, 232), (232, 238, 226)).copy(); d = ImageDraw.Draw(im); d.polygon([(-5, 330), (150, 180), (280, 300), (430, 150), (600, 310), (720, 220), (w + 5, 330), (w + 5, 400), (-5, 400)], fill=(142, 164, 150), outline=INK, width=6); d.rectangle((-5, 384, w + 5, h + 5), fill=(146, 178, 112), outline=INK, width=6); [d.rectangle((x, 200, x + 26, 420), fill=(120, 126, 138), outline=INK, width=6) for x in (230, 584)]
    s = it.get("nuevo"); k = ease((t - s) / .45) if s is not None else 0; d.rounded_rectangle((130, 70, 710, 206), 18, fill=(38, 84, 150), outline=INK, width=9); d.rounded_rectangle((144, 84, 696, 192), 10, outline=(250, 250, 246), width=5); d.text((420, 139), it.get("a", "MACEDONIA"), font=F(62, "Black"), fill=(250, 250, 246), anchor="mm")
    if k > 0: y = 212 - 260 * (1 - k); d.rounded_rectangle((190, y, 650, y + 96), 16, fill=(250, 214, 90), outline=INK, width=9); d.text((420, y + 48), it.get("b", "DEL NORTE"), font=F(52, "Black"), fill=INK, anchor="mm")
    if it.get("text"): tag(im, w // 2, 456, it["text"], ease((t - .5) / .3))
    return im


def sol92(it, t, w, h):
    im = grad(w, h, (170, 214, 236), (230, 240, 240)).copy(); d = ImageDraw.Draw(im); s = it.get("cambia"); k = ease((t - s) / .8) if s is not None else 0; d.rectangle((150, 20, 172, h + 5), fill=(150, 154, 166), outline=INK, width=6); d.ellipse((143, 4, 179, 40), fill=(230, 190, 84), outline=INK, width=6)
    def pon(y, g): im.paste(g, (174, int(y))); q = ImageDraw.Draw(im); q.rectangle((174, y, 174 + g.width, y + g.height), outline=INK, width=8)
    a = Image.new("RGB", (900, 540), (206, 32, 40)); q = ImageDraw.Draw(a); O = (250, 214, 60); q.ellipse((372, 192, 528, 348), fill=O)
    for i in range(16): an = i * math.pi / 8; L = 236 if i % 2 == 0 else 176; b = .115; q.polygon([(450 + 92 * math.cos(an - b * 1.3), 270 + 92 * math.sin(an - b * 1.3)), (450 + L * math.cos(an), 270 + L * math.sin(an)), (450 + 92 * math.cos(an + b * 1.3), 270 + 92 * math.sin(an + b * 1.3))], fill=O)
    q.ellipse((364, 184, 536, 356), outline=(206, 32, 40), width=8); a = a.resize((560, 336), Image.LANCZOS)
    if k < 1: pon(48 + 480 * k, a)
    if k > 0: pon(-360 + 408 * k, _flag("mk", 560, 336))
    if it.get("text"): tag(im, w // 2 + 40, 440, it["text"], ease((t - .5) / .3))
    return im


es.SC.update(columnas92=columnas92, plato92=plato92, cartel92=cartel92, sol92=sol92)
