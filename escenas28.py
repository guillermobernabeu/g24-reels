"""Vigesimoctava tanda de escenas dibujadas para el motor v7; se registran solas en escenas.SC.

seisruedas descapotable enorme de tres ejes, años 30                  {"lazo": bool, "museo": bool, "who", "text"}
esquiva    cruce de cuatro países en un río, con puente en curva      {"puente": bool, "text"}
balsa      transbordador cargado con un camión                        {"text"}
roca       peñasco en mitad del océano                                {"flag", "capsula": bool, "who", "text"}
"""
import functools, math
from PIL import Image, ImageDraw

import escenas as es
import munecos as mu
from engine3 import F, ease, RED
from escenas import INK, S, grad, tag
from escenas2 import _flag, bandera
from escenas6 import _tr


@functools.lru_cache(None)
def _g4(w, h):
    def f(d, s):
        p, R, E = _tr(s, d); N, G = (38, 44, 58), (62, 70, 88)
        p([(110, 372), (118, 296), (160, 270), (420, 266), (440, 226), (456, 226), (452, 272), (640, 286), (690, 300), (706, 372)], N, 8)
        p([(446, 276), (640, 290), (686, 304), (690, 322), (446, 316)], G, 0); R(452, 204, 460, 272, (180, 200, 214), 5)
        for x in (196, 300): p([(x, 270), (x + 8, 228), (x + 72, 228), (x + 84, 270)], (142, 74, 50), 6)
        for i in range(9): x = 474 + i * 17; p([(x, 292 + i), (x, 330)], N, 4)
        p([(560, 372), (576, 318), (630, 300), (712, 312), (744, 372), (716, 372), (690, 340), (620, 336), (590, 372)], G, 7); p([(104, 372), (120, 322), (190, 306), (250, 320), (296, 306), (372, 322), (398, 372), (368, 372), (340, 340), (290, 338), (250, 346), (180, 338), (140, 372)], G, 7)
        E(704, 288, 21, 21, (250, 236, 160), 6); R(706, 318, 726, 372, (190, 196, 206), 6); R(92, 356, 748, 374, (28, 30, 38), 5); R(742, 356, 770, 376, (190, 196, 206), 6); E(474, 318, 40, 40, (30, 30, 36), 6); E(474, 318, 18, 18, (190, 196, 206), 5)
        p([(118, 296), (92, 288), (96, 256), (164, 262), (160, 272)], (96, 82, 70), 6)
    return S(w, h, f)


def seisruedas(it, t, w, h):
    M = bool(it.get("museo")); im = grad(w, h, (222, 216, 204) if M else (150, 188, 214), (196, 186, 170) if M else (232, 230, 214)).copy(); d = ImageDraw.Draw(im)
    if M:
        d.rectangle((0, 392, w, h), fill=(150, 116, 86), outline=INK, width=6)
        for x in (70, 420, 770): d.rectangle((x - 26, 0, x + 26, 392), fill=(236, 230, 218), outline=INK, width=5)
    else:
        d.polygon([(0, 330), (0, 230), (140, 170), (300, 240), (480, 150), (680, 230), (w, 180), (w, 330)], fill=(128, 156, 122), outline=INK); d.rectangle((0, 322, w, h), fill=(170, 164, 150), outline=INK, width=6)
        for i in range(-1, 8): x = i * 140 - (t * 120) % 140; d.rectangle((x, 470, x + 74, 479), fill=(224, 218, 204))
    b = 0 if M or it.get("lazo") else 2 * math.sin(t * 11); X = int(-560 * (1 - ease(t / 1.1))) if not M else 0
    if it.get("who"): mu.draw(im, it["who"], 250 + X, int(330 + b), 224, t + .3, gest="saluda", talk=t % 3 < 1.6, seed=3)
    l = _g4(w, h); im.paste(l, (X, int(20 + b)), l); d = ImageDraw.Draw(im); a = 0 if M else t * 6
    for x in (176, 318, 652):
        x += X; y = 404; d.ellipse((x - 48, y - 48, x + 48, y + 48), fill=(38, 38, 44), outline=INK, width=7); d.ellipse((x - 25, y - 25, x + 25, y + 25), fill=(190, 196, 206), outline=INK, width=5)
        for i in range(3): q = a + i * math.pi / 3; d.line((x - 20 * math.cos(q), y - 20 * math.sin(q), x + 20 * math.cos(q), y + 20 * math.sin(q)), fill=(90, 96, 108), width=4)
    if it.get("lazo"):
        k = ease((t - 1.1) / .4)
        if k > 0:
            x, y = 520 + X, 262; r = 56 * k; C = (214, 48, 52)
            for sg in (1, -1): d.polygon([(x, y), (x + sg * r, y - r * .75), (x + sg * r, y + r * .35)], fill=C); d.line([(x, y), (x + sg * r, y - r * .75), (x + sg * r, y + r * .35), (x, y)], fill=INK, width=6, joint="curve"); d.line((x, y, x + sg * r * .5, y + r), fill=INK, width=17); d.line((x, y, x + sg * r * .5, y + r * .97), fill=C, width=9)
            d.ellipse((x - 14, y - 14, x + 14, y + 14), fill=C, outline=INK, width=6)
    if M:
        for x in (40, 300, 560, 810): d.rectangle((x - 6, 396, x + 6, 484), fill=(214, 176, 80), outline=INK, width=4)
        for x in (40, 300, 550): d.arc((x, 360, x + 260, 450), 10, 170, fill=(176, 40, 48), width=11)
    if it.get("text"): tag(im, w // 2, 42, it["text"], ease((t - .5) / .3))
    return im


def esquiva(it, t, w, h):
    im = Image.new("RGB", (w, h), (206, 196, 130)); d = ImageDraw.Draw(im); C = (400, 250)
    d.polygon([(0, 0), (w, 0), (w, 190), (560, 216), C, (230, 196), (0, 150)], fill=(150, 190, 120)); d.polygon([(0, 150), (230, 196), C, (240, 290), (0, 300)], fill=(224, 176, 112)); d.polygon([(w, 190), (560, 216), (470, 262), (560, 330), (w, 400)], fill=(196, 150, 160))
    for P in ([(-10, 150), (230, 200), (400, 244), (560, 222), (w + 10, 192)], [(-10, 304), (240, 292), (400, 248)]): d.line(P, fill=INK, width=46, joint="curve"); d.line(P, fill=(84, 158, 206), width=36, joint="curve")
    for i in range(5): x = (i * 170 + t * 26) % (w + 40) - 20; y = 150 + x * .235 if x < 400 else 246 - (x - 400) * .12; d.line((x - 14, y, x + 14, y + 3), fill=(170, 214, 238), width=4)
    if not it.get("puente"): d.line((470, 262, 560, 330), fill=INK, width=6); d.line((560, 330, w, 400), fill=INK, width=6)
    else:
        d.line((470, 262, 560, 330), fill=INK, width=6); d.line((560, 330, w, 400), fill=INK, width=6); k = ease((t - .7) / 1.6); pts = []
        for i in range(int(40 * k) + 1): u = i / 40; pts.append((372 + 128 * u + 27 * math.sin(math.pi * u), 330 - 186 * u))
        if len(pts) > 1: d.line(pts, fill=INK, width=34, joint="curve"); d.line(pts, fill=(236, 232, 220), width=22, joint="curve"); d.line(pts, fill=RED, width=5)
        if k >= 1: u = (t * .4) % 1; x, y = 372 + 128 * u + 27 * math.sin(math.pi * u), 330 - 186 * u; d.rounded_rectangle((x - 13, y - 21, x + 13, y + 21), 6, fill=(46, 96, 170), outline=INK, width=5)
    for f, n, x, y in (("zm", "ZAMBIA", 250, 62), ("na", "NAMIBIA", 116, 232), ("bw", "BOTSUANA", 250, 410), ("zw", "ZIMBABUE", 690, 296)):
        im.paste(_flag(f, 70, 40), (x - 35, y - 42)); d = ImageDraw.Draw(im); d.rectangle((x - 35, y - 42, x + 34, y + 5), outline=INK, width=4); d.text((x, y + 24), n, font=F(27, "Black"), fill=INK, anchor="mm")
    if it.get("text"): tag(im, 600, 446, it["text"], ease((t - .8) / .3))
    return im


def balsa(it, t, w, h):
    im = grad(w, h, (150, 206, 232), (244, 234, 204)).copy(); d = ImageDraw.Draw(im); d.polygon([(0, 250), (130, 224), (330, 240), (560, 216), (w, 236), (w, 300), (0, 300)], fill=(112, 150, 88), outline=INK); d.rectangle((0, 282, w, h), fill=(78, 148, 176)); X = 150 + 46 * t; b = 4 * math.sin(t * 2.2)
    for r in range(6):
        for i in range(-1, 8): x = i * 126 + r * 47 + 14 * math.sin(t * 1.5 + r); y = 304 + r * 34; d.arc((x, y, x + 58, y + 17), 200, 340, fill=(168, 212, 226), width=4)
    y = 380 + b; d.polygon([(X - 140, y), (X + 330, y), (X + 306, y + 52), (X - 116, y + 52)], fill=(196, 84, 60)); d.line([(X - 140, y), (X + 330, y), (X + 306, y + 52), (X - 116, y + 52), (X - 140, y)], fill=INK, width=8, joint="curve")
    d.rectangle((X - 86, y - 158, X + 160, y - 34), fill=(240, 236, 224), outline=INK, width=8); d.rounded_rectangle((X + 164, y - 112, X + 262, y - 26), 13, fill=(236, 172, 62), outline=INK, width=8); d.rectangle((X + 206, y - 98, X + 250, y - 62), fill=(168, 210, 226), outline=INK, width=5)
    for i in range(5): d.line((X - 66 + i * 50, y - 156, X - 66 + i * 50, y - 36), fill=(206, 200, 186), width=5)
    for q in (-44, 6, 116, 222): d.ellipse((X + q - 25, y - 48, X + q + 25, y + 2), fill=(44, 44, 50), outline=INK, width=6); d.ellipse((X + q - 9, y - 32, X + q + 9, y - 14), fill=(190, 194, 202), outline=INK, width=4)
    d.line((X - 126, y - 50, X - 126, y), fill=INK, width=9); d.line((X + 312, y - 50, X + 312, y), fill=INK, width=9)
    if it.get("text"): tag(im, w // 2, 42, it["text"], ease((t - .5) / .3))
    return im


@functools.lru_cache(None)
def _roca(w, h):
    def f(d, s):
        p, R, E = _tr(s, d); p([(300, 440), (326, 330), (372, 226), (420, 150), (470, 132), (512, 176), (540, 268), (590, 350), (622, 440)], (128, 128, 134), 9); p([(470, 136), (510, 178), (538, 270), (588, 352), (618, 436), (500, 436), (476, 300)], (104, 104, 112), 0)
        p([(420, 152), (470, 134), (508, 176), (486, 190), (460, 176), (438, 198), (408, 178)], (238, 238, 232), 5)
        for q in ([(372, 260), (402, 288), (392, 330)], [(440, 260), (462, 312)], [(540, 330), (522, 372)]): d.line([(x * s, y * s) for x, y in q], fill=INK, width=5 * s, joint="curve")
        d.line([(x * s, y * s) for x, y in ((508, 176), (540, 268), (590, 350), (622, 440))], fill=INK, width=9 * s, joint="curve")
    return S(w, h, f)


def roca(it, t, w, h):
    im = grad(w, h, (122, 146, 172), (206, 214, 216)).copy(); d = ImageDraw.Draw(im)
    for i in range(4): x = (i * 250 + t * 22) % (w + 260) - 130; y = 46 + i * 37 % 70; [d.ellipse((x + q - r * 1.4, y - r * .5, x + q + r * 1.4, y + r * .5), fill=(176, 186, 198)) for q, r in ((-46, 24), (0, 33), (50, 22))]
    d.rectangle((0, 336, w, h), fill=(42, 86, 116)); l = _roca(w, h); im.paste(l, (0, 0), l); d = ImageDraw.Draw(im)
    if it.get("flag"): bandera(im, it["flag"], 462, 150, 58, t, ease((t - .5) / .6)); d = ImageDraw.Draw(im)
    if it.get("capsula"):
        d.rounded_rectangle((404, 196, 492, 254), 22, fill=(246, 184, 54), outline=INK, width=7); d.ellipse((434, 210, 462, 238), fill=(150, 200, 220), outline=INK, width=5); d.line((410, 254, 398, 286), fill=INK, width=6); d.line((486, 254, 496, 286), fill=INK, width=6)
    for r in range(4):
        y = 398 + r * 30; u = 9 * math.sin(t * 2 + r); P = [(x, y + 11 * math.sin(x / 46 + t * 2.4 + r * 1.9) + u) for x in range(-10, w + 20, 14)]; d.polygon(P + [(w, h), (0, h)], fill=(42 + r * 7, 86 + r * 10, 116 + r * 11)); d.line(P, fill=(190, 216, 226), width=5)
    for i in range(4): x, y = 120 + i * 190 + 22 * math.sin(t + i), 128 + i * 47 % 90; q = 11 * math.sin(t * 6 + i); d.line([(x - 22, y - q), (x, y), (x + 22, y - q)], fill="white", width=6, joint="curve")
    if it.get("who"): mu.draw(im, it["who"], 158, h, h * .8, t + .3, gest=it.get("gest", "explica"), talk=t % 3 < 1.6, seed=3)
    if it.get("text"): tag(im, 600, 42, it["text"], ease((t - .5) / .3))
    return im


es.SC.update(seisruedas=seisruedas, esquiva=esquiva, balsa=balsa, roca=roca)
