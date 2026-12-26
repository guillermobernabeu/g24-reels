"""Octogésima octava tanda de escenas dibujadas para el motor v7; se registran solas en escenas.SC.

ceniza88   ciudad al pie de un volcán; con «cubre», la ceniza la entierra hasta los tejados          {"cubre": seg, "text"}
diario88   sede del diario Madrid; con «cierra» cae el precinto y con «cae» se derrumba               {"cierra": seg, "cae": seg, "text"}
plaza88    parque con obelisco y la raya entre Uruguay y Brasil; la gente cruza                       {"text"}
"""
import functools, math
from PIL import Image, ImageDraw

import escenas as es
from engine3 import F, ease, RED
from escenas import INK, S, grad, tag, sello
from escenas2 import _flag
from escenas6 import _tr
from escenas80 import _gente


def ceniza88(it, t, w, h):
    s = it.get("cubre"); k = 0 if s is None else ease((t - s) / 2.2); g = lambda a, b: tuple(int(a[i] + (b[i] - a[i]) * k) for i in range(3))
    im = grad(w, h, g((142, 202, 230), (128, 124, 130)), g((220, 238, 240), (176, 168, 166))).copy(); d = ImageDraw.Draw(im); d.polygon([(60, 340), (320, 90), (370, 104), (420, 90), (690, 340)], fill=g((104, 146, 104), (112, 104, 104)), outline=INK, width=8)
    for i in range(7 if k else 3): a = (t * .35 + i / 7) % 1; r = 26 + 56 * a; x = 370 + (70 * math.sin(i * 2.1)) * a; y = 92 - 130 * a; d.ellipse((x - r, y - r * .8, x + r, y + r * .8), fill=g((214, 214, 218), (86, 82, 90)), outline=INK, width=5)
    if k > .05: d.polygon([(352, 98), (388, 98), (430 + 40 * k, 98 + 250 * k), (330 - 30 * k, 98 + 250 * k)], fill=(140, 130, 128), outline=INK, width=5)
    d.rectangle((-5, 330, w + 5, h + 5), fill=g((150, 188, 120), (158, 150, 148)), outline=INK, width=6)
    for i, (x, c, a) in enumerate(((50, (244, 196, 110), 100), (180, (210, 120, 104), 122), (318, (250, 244, 228), 150), (470, (140, 186, 196), 116), (600, (244, 214, 160), 104), (716, (214, 130, 120), 124))):
        y = 440; d.rectangle((x, y - a, x + 104, y), fill=c, outline=INK, width=6); d.polygon([(x - 10, y - a), (x + 52, y - a - 44), (x + 114, y - a)], fill=(176, 78, 62), outline=INK, width=6); [d.rectangle((x + q, y - a + 20, x + q + 24, y - a + 50), fill=(86, 112, 140), outline=INK, width=4) for q in (18, 62)]
    if k > 0:
        y = 446 - 92 * k; d.polygon([(-10, h + 10), (-10, y + 8), (120, y - 6), (260, y + 10), (420, y - 8), (580, y + 8), (720, y - 4), (w + 10, y + 8), (w + 10, h + 10)], fill=(172, 164, 162), outline=INK, width=7)
        for i in range(26): a = (t * .4 + i * .137) % 1; x = (i * 97 + 30 * math.sin(t + i)) % w; d.ellipse((x - 4, a * h - 4, x + 4, a * h + 4), fill=(224, 220, 218))
    if it.get("text"): tag(im, w // 2, 462, it["text"], ease((t - .5) / .3))
    return im


@functools.lru_cache(None)
def _sede():
    def f(d, s):
        p, R, E = _tr(s, d); R(20, 50, 360, 330, (206, 188, 164), 8); [R(x, y, x + 36, y + 34, (108, 136, 162), 4) for x in (44, 100, 156, 212, 268, 308) for y in (112, 166, 220)]; R(156, 270, 224, 330, (84, 62, 52), 6); R(70, 6, 310, 66, (34, 38, 52), 7)
        d.text((190 * s, 36 * s), "MADRID", font=F(int(40 * s), "Black"), fill=(250, 246, 236), anchor="mm")
    return S(380, 336, f)


def diario88(it, t, w, h):
    im = grad(w, h, (186, 206, 222), (228, 230, 226)).copy(); d = ImageDraw.Draw(im); [d.rectangle((x, y, x + 150, 420), fill=c, outline=INK, width=6) for x, y, c in ((-40, 170, (186, 164, 146)), (110, 220, (204, 186, 164)), (600, 200, (196, 176, 156)), (730, 150, (182, 160, 144)))]; s = it.get("cae"); k = 0 if s is None else ease((t - s) / 1.0); g = _sede(); y = int(88 + 300 * k)
    if k < 1: im.paste(g, (230 + (int(6 * math.sin(t * 50)) if k else 0), y), g)
    d = ImageDraw.Draw(im); d.rectangle((-5, 416, w + 5, h + 5), fill=(128, 130, 142), outline=INK, width=7)
    if k > 0:
        if k > .5: [d.polygon([(x, 424), (x + 14, 424 - a), (x + 60, 424 - a - 12), (x + 92, 424)], fill=(206, 188, 164), outline=INK, width=5) for x, a in ((220, 40), (290, 74), (370, 60), (440, 84), (520, 44))]
        z = max(0, 1 - max(0, t - s - 1.2) / 2.5)
        for i in range(12):
            r = (30 + 34 * k + (i % 3) * 12) * z; x = 210 + i * 38 + 12 * math.sin(t * 2 + i); yy = 392 - (i % 4) * 26 * k
            if r > 6: d.ellipse((x - r, yy - r * .8, x + r, yy + r * .8), fill=(222, 214, 204), outline=INK, width=5)
    c = it.get("cierra")
    if c is not None and t > c: sello(im, "CERRADO", 420, 262, min(1, (t - c) / .25), RED, fondo=235)
    if it.get("text"): tag(im, w // 2, 458, it["text"], ease((t - .5) / .3))
    return im


def plaza88(it, t, w, h):
    im = grad(w, h, (150, 204, 230), (220, 238, 240)).copy(); d = ImageDraw.Draw(im); c = w // 2; d.rectangle((-5, 280, w + 5, h + 5), fill=(156, 194, 122), outline=INK, width=6); d.polygon([(c - 60, 280), (c + 60, 280), (c + 190, h + 5), (c - 190, h + 5)], fill=(226, 212, 184), outline=INK, width=6)
    for x in (60, 190, 640, 770): d.rectangle((x - 8, 230, x + 8, 310), fill=(140, 96, 62), outline=INK, width=5); d.ellipse((x - 54, 130, x + 54, 246), fill=(96, 154, 96), outline=INK, width=6)
    d.polygon([(c - 24, 300), (c - 13, 70), (c, 44), (c + 13, 70), (c + 24, 300)], fill=(238, 234, 224), outline=INK, width=7); d.rectangle((c - 46, 296, c + 46, 322), fill=(214, 206, 192), outline=INK, width=6)
    for y in range(330, h, 34): d.line((c, y, c, y + 20), fill=RED, width=11)
    for x, cc, n in ((c - 160, "uy", "URUGUAY"), (c + 64, "br", "BRASIL")): d.rectangle((x if cc == "br" else x + 96, 70, x + 8 if cc == "br" else x + 104, 290), fill=INK); f = _flag(cc, 96, 64); q = x + 8 if cc == "br" else x; im.paste(f, (q, 70)); d = ImageDraw.Draw(im); d.rectangle((q, 70, q + 96, 134), outline=INK, width=5); tag(im, q + 48, 40, n, 1); d = ImageDraw.Draw(im)
    for i, (x0, y, k, q) in enumerate(((-150, 372, (96, 140, 190), (90, 60, 40)), (150, 392, (206, 96, 80), (40, 32, 34)))): _gente(d, c + x0 * math.cos(t * .55 + i), y, k, q, t)
    if it.get("text"): tag(im, c, 466, it["text"], ease((t - .5) / .3))
    return im


es.SC.update(ceniza88=ceniza88, diario88=diario88, plaza88=plaza88)
