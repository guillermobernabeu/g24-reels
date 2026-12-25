"""Vigesimocuarta tanda de escenas dibujadas para el motor v7; se registran solas en escenas.SC.

estacion   gran estación de montaña con un tren de mercancías     {"oro": bool, "vacia": bool, "text"}
ventanilla mostrador de banco: ella pide, falta la firma de él    {"who", "ok": bool, "cartel", "text"}
cruz       cruz monumental sobre un risco, al atardecer           {"text"}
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
def _estacion(w, h, vacia):
    im = grad(w, h, (140, 186, 222) if not vacia else (150, 156, 168), (238, 236, 224) if not vacia else (206, 204, 200)).copy()

    def f(d, s):
        p, R, E = _tr(s, d); W = (238, 226, 198) if not vacia else (190, 184, 172); T = (74, 86, 104)
        p([(-10, 300), (110, 90), (210, 210), (330, 50), (470, 220), (600, 70), (730, 200), (w + 10, 110), (w + 10, 330), (-10, 330)], (126, 142, 158), 7)
        for t in ([(110, 90), (78, 146), (108, 134), (142, 130)], [(330, 50), (282, 118), (328, 104), (376, 114)], [(600, 70), (556, 122), (600, 112), (648, 118)]): p(t, (250, 252, 255), 4)
        R(-10, 230, w + 10, 392, W, 7); p([(-10, 232), (10, 200), (w - 10, 200), (w + 10, 232)], T, 6); R(330, 176, 510, 392, W, 7); p([(318, 180), (350, 120), (490, 120), (522, 180)], T, 7); E(420, 154, 16, 16, (250, 250, 246), 4)
        for i in range(18):
            x = 8 + i * 47
            if 316 < x < 510: continue
            for y, q in ((250, 38), (312, 60)): R(x, y, x + 26, y + q, (70, 78, 96) if not vacia or i % 3 else (120, 96, 72), 4)
        for i in range(3): R(348 + i * 52, 206, 386 + i * 52, 262, (70, 78, 96), 4); R(348 + i * 52, 306, 386 + i * 52, 392, (92, 66, 52), 4)
        R(-10, 390, w + 10, h + 10, (172, 164, 150), 6); R(-10, 474, w + 10, 480, (110, 112, 122), 3)
        if vacia:
            for i in range(20): x = i * 44; d.line((x * s, 474 * s, (x + 8) * s, 448 * s), fill=(110, 130, 80), width=5 * s); d.line((x * s, 474 * s, (x - 8) * s, 454 * s), fill=(110, 130, 80), width=5 * s)
    l = S(w, h, f); im.paste(l, (0, 0), l); d = ImageDraw.Draw(im); d.rounded_rectangle((340, 272, 500, 300), 6, fill=(40, 70, 120), outline=INK, width=4); d.text((420, 286), "CANFRANC", font=F(20, "Black"), fill="white", anchor="mm"); return im


def estacion(it, t, w, h):
    v = bool(it.get("vacia")); im = _estacion(w, h, v).copy(); d = ImageDraw.Draw(im)
    if not v:
        X = 900 - 640 * ease(t / 2.6); r = 1.5 * math.sin(t * 20)
        for i in range(4):
            x = X + 150 + i * 176; d.rectangle((x, 394 + r, x + 164, 458 + r), fill=(128, 82, 56), outline=INK, width=6); d.rectangle((x + 54, 400 + r, x + 110, 456 + r), fill=(96, 62, 46) if not it.get("oro") else (54, 40, 36), outline=INK, width=4)
            if it.get("oro"):
                for a, b in ((60, 442), (84, 442), (72, 428)): d.polygon([(x + a, b + 12 + r), (x + a + 4, b + r), (x + a + 18, b + r), (x + a + 22, b + 12 + r)], fill=(250, 206, 80), outline=INK)
            for q in (34, 130): d.ellipse((x + q - 14, 450, x + q + 14, 478), fill=(56, 56, 66), outline=INK, width=5)
        d.rectangle((X + 70, 372 + r, X + 146, 456 + r), fill=(44, 50, 62), outline=INK, width=6); d.rounded_rectangle((X - 50, 398 + r, X + 76, 456 + r), 18, fill=(44, 50, 62), outline=INK, width=6); d.rectangle((X - 34, 360 + r, X - 10, 402 + r), fill=(44, 50, 62), outline=INK, width=5)
        for q in (-30, 16, 62, 118): d.ellipse((X + q - 17, 444, X + q + 17, 478), fill=(56, 56, 66), outline=INK, width=5)
        for i in range(6): q = (t * .8 + i / 6) % 1; g = 9 + 30 * q; xx, yy = X - 22 + 130 * q, 350 - 70 * q; d.ellipse((xx - g, yy - g, xx + g, yy + g), fill=(238, 238, 240), outline=(150, 150, 160), width=3)
    if it.get("text"): tag(im, w // 2, 40, it["text"], ease((t - .5) / .3))
    return im


def ventanilla(it, t, w, h):
    im = grad(w, h, (196, 176, 140), (166, 140, 108)).copy(); d = ImageDraw.Draw(im)
    for x in range(-20, w, 90): d.line((x, 0, x, 380), fill=(178, 154, 118), width=5)
    d.rounded_rectangle((330, 26, 800, 92), 10, fill=(44, 74, 66), outline=INK, width=6); d.text((565, 59), it.get("cartel", "BANCO"), font=F(34, "Black"), fill=(246, 226, 170), anchor="mm")
    mu.draw(im, it.get("emp", "directivo_tv"), 620, 430, 330, t + .6, gest="duda" if not it.get("ok") else "explica", talk=t % 3 > 1.5, seed=2); d = ImageDraw.Draw(im)
    d.rectangle((330, 372, w + 5, h + 5), fill=(120, 78, 52), outline=INK, width=8); d.rectangle((316, 356, w + 5, 382), fill=(154, 104, 68), outline=INK, width=7)
    for x in (380, 480, 760): d.line((x, 104, x, 358), fill=(214, 180, 96), width=8)
    d.line((350, 104, w, 104), fill=(214, 180, 96), width=10)
    k = ease((t - .5) / .4)
    if k > 0:
        y = 470 - 60 * k; d.polygon([(420, y), (700, y), (716, y + 84), (404, y + 84)], fill=(252, 250, 240), outline=INK); d.line([(420, y), (700, y), (716, y + 84), (404, y + 84), (420, y)], fill=INK, width=5); d.text((560, y + 20), "FIRMA DEL MARIDO", font=F(22, "Black"), fill=INK, anchor="mm"); d.line((470, y + 66, 650, y + 66), fill=(120, 116, 112), width=4)
        if it.get("ok"): d.line((450, y + 20, 450 + 220 * ease((t - 1.2) / .4), y + 20), fill=RED, width=9)
        elif math.sin(t * 5) > -.2: d.text((560, y + 52), "?", font=F(36, "Black"), fill=RED, anchor="mm")
    mu.draw(im, it.get("who", "conductora"), 170, h, h * .86, t + .3, gest="brazos" if it.get("ok") else it.get("gest", "explica"), talk=t % 3 < 1.5, seed=1)
    if it.get("text"): tag(im, 430, 132, it["text"], ease((t - .5) / .3))
    return im


@functools.lru_cache(None)
def _cruz(w, h):
    im = grad(w, h, (86, 104, 144), (232, 190, 160)).copy()

    def f(d, s):
        p, R, E = _tr(s, d)
        p([(-10, 380), (130, 270), (270, 320), (560, 250), (720, 320), (w + 10, 260), (w + 10, h + 10), (-10, h + 10)], (74, 92, 92), 6)
        p([(290, 420), (330, 330), (376, 296), (420, 272), (470, 300), (520, 336), (560, 420)], (134, 128, 122), 8)
        p([(404, 280), (408, 40), (436, 40), (440, 280)], (206, 200, 188), 7); R(346, 96, 498, 122, (206, 200, 188), 7); R(410, 90, 434, 128, (206, 200, 188), 0); R(386, 268, 458, 296, (190, 184, 172), 6)
        for r, y in ((300, 420), (360, 446)): d.arc(((422 - r) * s, (y - 60) * s, (422 + r) * s, (y + 60) * s), 200, 340, fill=INK, width=5 * s)
        R(170, 404, 676, 440, (196, 190, 178), 6); R(388, 380, 456, 440, (150, 144, 136), 6)
        for i in range(12):
            x = 184 + i * 41
            if not 380 < x < 456: R(x, 412, x + 20, 440, (92, 88, 90), 3)
        R(-10, 438, w + 10, h + 10, (126, 124, 112), 6)
        for i in range(16):
            x = (i * 61) % w; k = 28 + i % 4 * 6
            if 250 < x < 600: continue
            p([(x - k * .5, 448 + i % 3 * 14), (x, 448 - k * 2 + i % 3 * 14), (x + k * .5, 448 + i % 3 * 14)], (48, 78, 66), 4)
    l = S(w, h, f); im.paste(l, (0, 0), l); return im


def cruz(it, t, w, h):
    im = _cruz(w, h); z = 1 + .035 * min(t, 9) / 9 * 2; W, H = int(w * z), int(h * z); im = im.resize((W, H), Image.BILINEAR).crop(((W - w) // 2, (H - h) // 3, (W - w) // 2 + w, (H - h) // 3 + h)); d = ImageDraw.Draw(im)
    for i in range(3):
        X = (i * 330 + t * 16) % (w + 300) - 150; Y = 60 + i * 52
        for q, r in ((-40, 20), (0, 28), (44, 18)): d.ellipse((X + q - r * 1.4, Y - r * .5, X + q + r * 1.4, Y + r * .5), fill=(206, 184, 180))
    if it.get("text"): tag(im, 640, 60, it["text"], ease((t - .5) / .3))
    return im


es.SC.update(estacion=estacion, ventanilla=ventanilla, cruz=cruz)
