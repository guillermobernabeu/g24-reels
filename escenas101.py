"""Centésima primera tanda de escenas dibujadas para el motor v7; se registran solas en escenas.SC.

roca101     corte del Peñón de Gibraltar con seis hombres en una cámara secreta; con «sella», se tapia la entrada    {"sella": bool, "text"}
rendija101  cueva con una rendija por la que un vigía mira los barcos                                                {"text"}
muneca101   escaparate con una muñeca de lujo y unas niñas mirando desde la calle                                    {"text"}
toyota101   camionetas que cruzan el desierto a toda velocidad entre tanques parados                                 {"text"}
"""
import functools, math
from PIL import Image, ImageDraw

import escenas as es
from engine3 import F, ease, RED
from escenas import INK, S, grad, tag

PIEL = (238, 194, 158)


def _hombre(d, x, y, c, k=1.0, br=0):
    d.rounded_rectangle((x - 17 * k, y - 52 * k, x + 17 * k, y), 8, fill=c, outline=INK, width=4); d.ellipse((x - 16 * k, y - 84 * k, x + 16 * k, y - 52 * k), fill=PIEL, outline=INK, width=4); d.pieslice((x - 17 * k, y - 87 * k, x + 17 * k, y - 55 * k), 180, 360, fill=(70, 50, 44), outline=INK, width=3); [d.ellipse((x + q - 2, y - 70 * k, x + q + 2, y - 65 * k), fill=INK) for q in (-6 * k, 6 * k)]


def roca101(it, t, w, h):
    im = grad(w, h, (140, 196, 226), (226, 240, 240)).copy(); d = ImageDraw.Draw(im); d.rectangle((-5, 390, w + 5, h + 5), fill=(52, 128, 168), outline=INK, width=7); [d.arc((X + 12 * math.sin(t * 2 + X), Y, X + 66 + 12 * math.sin(t * 2 + X), Y + 16), 200, 340, fill=(188, 222, 236), width=5) for X, Y in ((20, 412), (180, 440), (600, 420), (740, 446))]
    p = [(80, 404), (120, 300), (176, 210), (230, 120), (300, 52), (380, 34), (450, 70), (560, 120), (680, 210), (760, 330), (800, 404)]; d.polygon(p, fill=(176, 166, 156)); d.line(p + p[:1], fill=INK, width=10, joint="curve"); [d.line(q, fill=(150, 140, 132), width=6) for q in ((210, 190, 250, 210), (320, 90, 360, 110), (600, 180, 640, 210), (130, 340, 170, 350), (700, 330, 740, 340), (470, 110, 500, 126))]; [d.ellipse((x - 26, y - 18, x + 26, y + 18), fill=(110, 150, 96), outline=INK, width=4) for x, y in ((190, 220), (520, 116), (660, 206), (726, 292))]
    d.rounded_rectangle((250, 170, 620, 356), 20, fill=(250, 222, 150), outline=INK, width=9); d.rectangle((250, 330, 620, 356), fill=(150, 116, 88), outline=INK, width=6); d.rectangle((168, 236, 256, 262), fill=(250, 222, 150), outline=INK, width=6); d.rectangle((252, 240, 262, 258), fill=(250, 222, 150)); d.line((420, 170, 420, 200), fill=INK, width=5); d.polygon([(400, 200), (440, 200), (450, 222), (390, 222)], fill=(255, 246, 200), outline=INK, width=5)
    for i in range(3): d.rectangle((560 - i * 4, 300 - i * 34, 606 - i * 4, 332 - i * 34), fill=(178, 128, 84), outline=INK, width=5)
    n = int(6 * min(1, max(0, (t - .3) / 1.4)) + .01)
    for i in range(n): _hombre(d, 288 + i * 46, 332 - 3 * abs(math.sin(t * 3 + i)), ((62, 82, 122), (236, 236, 240), (236, 236, 240), (92, 116, 82), (92, 116, 82), (92, 116, 82))[i])
    d.rectangle((616, 296, 770, 332), fill=(92, 78, 74), outline=INK, width=6); d.rectangle((612, 300, 622, 328), fill=(92, 78, 74))
    if it.get("sella"):
        k = min(1, max(0, (t - 1.4) / 1.6)); m = int(k * 18)
        for i in range(m): a, b = divmod(i, 3); d.rectangle((640 + a * 21, 298 + (2 - b) * 11, 660 + a * 21, 308 + (2 - b) * 11), fill=(206, 106, 78), outline=INK, width=3)
    if it.get("text"): tag(im, w // 2, 458, it["text"], ease((t - .5) / .3))
    return im


def rendija101(it, t, w, h):
    im = grad(w, h, (84, 76, 80), (60, 54, 60)).copy(); d = ImageDraw.Draw(im); [d.arc((x, y, x + 120, y + 60), 200, 330, fill=(104, 96, 98), width=6) for x, y in ((20, 40), (200, 400), (640, 30), (700, 380), (30, 260))]
    g = Image.new("RGB", (460, 170), (150, 204, 230)); q = ImageDraw.Draw(g); q.rectangle((0, 90, 460, 170), fill=(58, 134, 172)); q.line((0, 90, 460, 90), fill=INK, width=4)
    for i in range(3): x = (i * 210 - t * 26) % 620 - 110; q.polygon([(x, 96), (x + 110, 96), (x + 96, 122), (x + 12, 122)], fill=(112, 120, 134), outline=INK, width=4); q.rectangle((x + 40, 72, x + 72, 96), fill=(136, 144, 158), outline=INK, width=4); q.line((x + 56, 72, x + 56, 48), fill=INK, width=4)
    im.paste(g, (300, 110)); d = ImageDraw.Draw(im); d.polygon([(300, 110), (760, 110), (740, 128), (320, 128)], fill=(44, 40, 46)); d.rectangle((296, 106, 764, 284), outline=INK, width=12); d.rectangle((-5, 420, w + 5, h + 5), fill=(112, 88, 74), outline=INK, width=7)
    d.rounded_rectangle((120, 270, 300, 440), 34, fill=(62, 82, 122), outline=INK, width=8); d.ellipse((140, 130, 270, 278), fill=PIEL, outline=INK, width=8); d.pieslice((134, 112, 276, 250), 180, 360, fill=(62, 82, 122), outline=INK, width=8); d.rounded_rectangle((122, 176, 290, 196), 8, fill=(48, 64, 98), outline=INK, width=6); y = 3 * math.sin(t * 1.5); d.rounded_rectangle((222, 196 + y, 330, 238 + y), 10, fill=(44, 46, 58), outline=INK, width=6); d.rounded_rectangle((316, 190 + y, 350, 244 + y), 8, fill=(74, 78, 94), outline=INK, width=6); d.line((262, 330, 300, 290, 290, 240 + y), fill=INK, width=34, joint="curve"); d.line((262, 330, 300, 290, 290, 240 + y), fill=(62, 82, 122), width=20, joint="curve"); d.ellipse((272, 222 + y, 312, 262 + y), fill=PIEL, outline=INK, width=5)
    d.rounded_rectangle((560, 330, 740, 422), 12, fill=(92, 104, 84), outline=INK, width=8); [d.ellipse((x - 14, 350, x + 14, 378), fill=(238, 226, 180), outline=INK, width=5) for x in (596, 640)]; d.rectangle((670, 348, 720, 404), fill=(52, 58, 52), outline=INK, width=5); d.line((720, 332, 740, 296), fill=INK, width=6)
    if t % 1 < .5: d.ellipse((588, 392, 604, 408), fill=RED, outline=INK, width=4)
    if it.get("text"): tag(im, w // 2, 460, it["text"], ease((t - .5) / .3))
    return im


def _nina(d, x, y, c, p, k=1.0):
    d.rectangle((x - 16 * k, y - 26 * k, x - 6 * k, y), fill=(70, 60, 64), outline=INK, width=3); d.rectangle((x + 6 * k, y - 26 * k, x + 16 * k, y), fill=(70, 60, 64), outline=INK, width=3); d.polygon([(x - 18 * k, y - 100 * k), (x + 18 * k, y - 100 * k), (x + 36 * k, y - 22 * k), (x - 36 * k, y - 22 * k)], fill=c, outline=INK, width=6); d.ellipse((x - 32 * k, y - 160 * k, x + 32 * k, y - 96 * k), fill=p, outline=INK, width=6); [d.ellipse((x + v * 34 * k - 13 * k, y - 126 * k, x + v * 34 * k + 13 * k, y - 82 * k), fill=p, outline=INK, width=5) for v in (-1, 1)]; [d.ellipse((x + v * 31 * k - 7, y - 128 * k - 7, x + v * 31 * k + 7, y - 128 * k + 7), fill=RED, outline=INK, width=3) for v in (-1, 1)]


def muneca101(it, t, w, h):
    im = grad(w, h, (208, 186, 168), (186, 160, 144)).copy(); d = ImageDraw.Draw(im); d.rectangle((90, 60, 750, 384), fill=(120, 60, 72), outline=INK, width=10); d.rectangle((122, 100, 718, 350), fill=(252, 236, 202), outline=INK, width=8); d.rectangle((122, 300, 718, 350), fill=(206, 92, 100), outline=INK, width=6); [d.polygon([(x, 100), (x + 60, 100), (x + 30, 134)], fill=(206, 92, 100), outline=INK, width=4) for x in range(122, 700, 60)]; tag(im, 220, 78, "Juguetes", 1); d = ImageDraw.Draw(im)
    for i in range(7): a = i * math.pi * 2 / 7 + t * .5; d.line((420 + 74 * math.cos(a), 206 + 74 * math.sin(a), 420 + 108 * math.cos(a), 206 + 108 * math.sin(a)), fill=(250, 206, 100), width=9)
    x, y = 420, 322; [d.rectangle((x + q - 8, y - 40, x + q + 8, y), fill=(250, 246, 240), outline=INK, width=4) for q in (-14, 14)]; d.polygon([(x - 26, y - 116), (x + 26, y - 116), (x + 56, y - 30), (x - 56, y - 30)], fill=(238, 98, 118), outline=INK, width=6); [d.line((x - 52 + i * 4, y - 40 - i * 22, x + 52 - i * 4, y - 40 - i * 22), fill=(255, 255, 255), width=5) for i in range(3)]; b = 6 * math.sin(t * 3); [(d.line((x + v * 24, y - 108, x + v * 62, y - 84 - b), fill=INK, width=18), d.line((x + v * 24, y - 108, x + v * 62, y - 84 - b), fill=PIEL, width=9)) for v in (-1, 1)]
    d.ellipse((x - 48, y - 206, x + 48, y - 110), fill=(150, 92, 52), outline=INK, width=6); d.ellipse((x - 38, y - 194, x + 38, y - 116), fill=PIEL, outline=INK, width=5); d.pieslice((x - 42, y - 204, x + 42, y - 128), 180, 360, fill=(150, 92, 52), outline=INK, width=5); [(d.ellipse((x + q - 7, y - 162, x + q + 7, y - 146), fill=(70, 110, 170), outline=INK, width=4), d.ellipse((x + q * 1.4 - 7, y - 142, x + q * 1.4 + 7, y - 132), fill=(244, 150, 150))) for q in (-16, 16)]; d.arc((x - 11, y - 144, x + 11, y - 128), 20, 160, fill=RED, width=5); d.polygon([(x, y - 200), (x - 34, y - 222), (x - 34, y - 180)], fill=RED, outline=INK, width=4); d.polygon([(x, y - 200), (x + 34, y - 222), (x + 34, y - 180)], fill=RED, outline=INK, width=4)
    for a, c in ((200, (110, 150, 190)), (590, (130, 170, 120)), (664, (230, 190, 90))): d.polygon([(a - 14, 196), (a + 14, 196), (a + 34, 278), (a - 34, 278)], fill=c, outline=INK, width=5); d.line((a - 22, 190, a, 176, a + 22, 190), fill=INK, width=5)
    d.rectangle((-5, 400, w + 5, h + 5), fill=(150, 142, 142), outline=INK, width=7); [_nina(d, X, 470 - 4 * abs(math.sin(t * 2.4 + i)), c, p) for i, (X, c, p) in enumerate(((180, (132, 120, 112), (92, 60, 44)), (290, (112, 122, 132), (60, 46, 44)), (600, (140, 116, 96), (176, 124, 70))))]
    if it.get("text"): tag(im, w // 2 + 20, 462, it["text"], ease((t - .5) / .3))
    return im


@functools.lru_cache(None)
def _pick(c):
    im = Image.new("RGBA", (520, 300)); d = ImageDraw.Draw(im); d.rectangle((60, 130, 270, 206), fill=c, outline=INK, width=9); d.polygon([(262, 206), (262, 72), (356, 72), (400, 134), (490, 146), (496, 206)], fill=c); d.line((262, 206, 262, 72, 356, 72, 400, 134, 490, 146, 496, 206, 262, 206), fill=INK, width=10, joint="curve"); d.polygon([(284, 90), (346, 90), (376, 134), (284, 134)], fill=(176, 212, 226), outline=INK, width=6); d.ellipse((470, 154, 494, 178), fill=(255, 238, 170), outline=INK, width=5)
    [(d.ellipse((x - 42, 170, x + 42, 254), fill=(40, 40, 48), outline=INK, width=8), d.ellipse((x - 18, 194, x + 18, 230), fill=(206, 212, 222), outline=INK, width=5)) for x in (134, 412)]; d.line((164, 130, 164, 84), fill=INK, width=14); d.line((120, 92, 262, 60), fill=INK, width=17); d.rounded_rectangle((96, 58, 140, 130), 10, fill=(178, 160, 120), outline=INK, width=6); d.ellipse((96, 20, 142, 66), fill=(126, 84, 58), outline=INK, width=6); d.pieslice((90, 8, 148, 66), 160, 380, fill=(240, 234, 220), outline=INK, width=6)
    return im


@functools.lru_cache(None)
def _tanque():
    im = Image.new("RGBA", (420, 220)); d = ImageDraw.Draw(im); d.line((190, 70, 20, 60), fill=INK, width=24); d.line((190, 70, 26, 61), fill=(128, 136, 92), width=11); d.rounded_rectangle((150, 36, 310, 104), 24, fill=(128, 136, 92), outline=INK, width=8); d.polygon([(50, 142), (86, 98), (376, 98), (400, 142)], fill=(128, 136, 92), outline=INK, width=8); d.rounded_rectangle((36, 138, 408, 206), 32, fill=(74, 76, 66), outline=INK, width=8); [d.ellipse((x - 22, 150, x + 22, 194), fill=(140, 142, 122), outline=INK, width=5) for x in range(76, 390, 58)]
    return im


def toyota101(it, t, w, h):
    im = grad(w, h, (250, 206, 128), (252, 232, 180)).copy(); d = ImageDraw.Draw(im); d.ellipse((620, 40, 710, 130), fill=(255, 244, 196), outline=INK, width=6); d.polygon([(-10, 260), (150, 190), (330, 250), (520, 180), (700, 246), (w + 10, 200), (w + 10, 330), (-10, 330)], fill=(230, 178, 96), outline=INK, width=7); d.rectangle((-5, 296, w + 5, h + 5), fill=(240, 200, 124), outline=INK, width=7); g = _tanque()
    for x, y, z in ((470, 210, .62), (600, 282, .72), (90, 214, .5)): q = g.resize((int(420 * z), int(220 * z))); im.paste(q, (x, y), q)
    d = ImageDraw.Draw(im)
    for i, (y, z, v, c) in enumerate(((212, .5, 250, (238, 236, 230)), (270, .68, 330, (206, 178, 120)), (320, .56, 290, (150, 176, 190)))):
        x = (t * v + i * 330) % (w + 420) - 330; [d.ellipse((x - 20 - j * 34 - 14 - j * 5, y + 240 * z - 30 - j * 5, x - 20 - j * 34 + 14 + j * 5, y + 240 * z + j * 4), fill=(250, 226, 170)) for j in range(4)]; p = _pick(c); p = p.resize((int(520 * z), int(300 * z))); im.paste(p, (int(x), int(y + 4 * math.sin(t * 14 + i))), p); d = ImageDraw.Draw(im)
    if it.get("text"): tag(im, w // 2, 460, it["text"], ease((t - .5) / .3))
    return im


es.SC.update(roca101=roca101, rendija101=rendija101, muneca101=muneca101, toyota101=toyota101)
