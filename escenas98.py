"""Nonagésima octava tanda de escenas dibujadas para el motor v7; se registran solas en escenas.SC.

sub98       submarino de 1888 bajo el agua; con «torpedo», dispara; con «viejo», oxidado en el fondo    {"torpedo": bool, "viejo": bool, "text"}
raya98      mapa de papel de la India británica y una pluma que lo parte en dos                        {"text"}
castanera98 calle de noche con un puesto de castañas; la vendedora grita                               {"dice": [líneas], "text"}
aula98      pizarra llena de fórmulas y un público que no entiende nada                                {"text"}
"""
import functools, math
from PIL import Image, ImageDraw

import escenas as es
from engine3 import F, ease, RED
from escenas import INK, S, grad, tag

PIEL = (238, 194, 158)


@functools.lru_cache(None)
def _sub(viejo):
    im = Image.new("RGBA", (1200, 460)); d = ImageDraw.Draw(im); C = (150, 104, 78) if viejo else (112, 126, 142); L = (182, 132, 96) if viejo else (150, 164, 178)
    d.polygon([(30, 250), (150, 150), (330, 104), (870, 104), (1050, 150), (1170, 250), (1050, 350), (870, 396), (330, 396), (150, 350)], fill=C); d.line((30, 250, 150, 150, 330, 104, 870, 104, 1050, 150, 1170, 250, 1050, 350, 870, 396, 330, 396, 150, 350, 30, 250, 150, 150), fill=INK, width=18, joint="curve"); d.polygon([(170, 176), (336, 134), (866, 134), (1030, 176), (1000, 196), (200, 196)], fill=L)
    d.rounded_rectangle((520, 28, 660, 112), 20, fill=C, outline=INK, width=16); d.rectangle((604, 0, 628, 34), fill=INK); [d.ellipse((x - 22, 40, x + 22, 84), fill=(250, 226, 140) if not viejo else (70, 60, 62), outline=INK, width=9) for x in (556, 624)]
    [d.ellipse((x - 9, y - 9, x + 9, y + 9), fill=INK) for x in range(230, 1000, 70) for y in (222, 366)]; [d.line((x, 116, x, 384), fill=(92, 104, 120) if not viejo else (124, 82, 62), width=7) for x in (330, 600, 870)]
    for y in (190, 310): d.ellipse((4, y - 46, 40, y + 6), fill=(196, 150, 70), outline=INK, width=8); d.ellipse((4, y - 2, 40, y + 50), fill=(196, 150, 70), outline=INK, width=8)
    if viejo: [d.ellipse((x, y, x + 60, y + 34), fill=(122, 74, 50)) for x, y in ((260, 260), (460, 160), (720, 300), (930, 220), (560, 330))]
    return im


def sub98(it, t, w, h):
    V = bool(it.get("viejo"))
    if V:
        im = grad(w, h, (196, 204, 206), (226, 222, 210)).copy(); d = ImageDraw.Draw(im); d.rectangle((40, 70, 800, 400), fill=(170, 142, 122), outline=INK, width=8); [d.rectangle((x, 100, x + 100, 200), fill=(120, 142, 154), outline=INK, width=6) for x in (90, 260, 480, 650)]; d.rectangle((-5, 396, w + 5, h + 5), fill=(150, 142, 134), outline=INK, width=7); [d.rectangle((x, 372, x + 60, 412), fill=(112, 78, 56), outline=INK, width=6) for x in (230, 540)]; g = _sub(True).resize((640, 245)); im.paste(g, (100, 146), g); d = ImageDraw.Draw(im); [(d.line((x, y, x + 60, y + 50), fill=(240, 240, 240), width=3), d.line((x, y + 50, x + 60, y), fill=(240, 240, 240), width=3), d.ellipse((x + 12, y + 8, x + 48, y + 42), outline=(240, 240, 240), width=3)) for x, y in ((660, 160), (120, 170))]
    else:
        im = grad(w, h, (76, 162, 184), (24, 74, 108)).copy(); d = ImageDraw.Draw(im); [d.polygon([(x, 0), (x + 60, 0), (x - 60, h), (x - 170, h)], fill=(70, 146, 172)) for x in (200, 420, 700)]; d.polygon([(-5, 440), (160, 410), (380, 446), (620, 420), (w + 5, 450), (w + 5, h + 5), (-5, h + 5)], fill=(196, 172, 122), outline=INK, width=6); y = 150 + 9 * math.sin(t * 1.6); x = 90 + 40 * ease(t / 3)
        if it.get("torpedo") and t > .8: a = (t - .8) * 210; X = x + 440 + a; Y = y + 100; d.rounded_rectangle((X, Y - 13, X + 110, Y + 13), 13, fill=(206, 70, 58), outline=INK, width=6); d.polygon([(X, Y), (X - 24, Y - 22), (X - 24, Y + 22)], fill=(110, 116, 130), outline=INK, width=5); [d.ellipse((X - 50 - i * 34 - 8, Y - 8 + 9 * math.sin(i + t * 9), X - 34 - i * 34, Y + 8 + 9 * math.sin(i + t * 9)), outline=(230, 246, 250), width=4) for i in range(5)]
        g = _sub(False).resize((560, 215)); im.paste(g, (int(x), int(y)), g); d = ImageDraw.Draw(im); [d.ellipse((x - 20 - (t * 60 + i * 40) % 160 - r, y + 110 + 26 * math.sin(i * 2) - r, x - 20 - (t * 60 + i * 40) % 160 + r, y + 110 + 26 * math.sin(i * 2) + r), outline=(230, 246, 250), width=4) for i, r in enumerate((8, 12, 7, 10))]
        for i in range(3): X = (900 - t * 40 - i * 260) % 1000 - 80; Y = 60 + i * 24; d.ellipse((X, Y, X + 54, Y + 26), fill=(250, 190, 90), outline=INK, width=4); d.polygon([(X + 50, Y + 13), (X + 74, Y), (X + 74, Y + 26)], fill=(250, 190, 90), outline=INK, width=4)
    if it.get("text"): tag(im, w // 2, 456, it["text"], ease((t - .5) / .3))
    return im


def raya98(it, t, w, h):
    im = grad(w, h, (110, 76, 58), (84, 58, 48)).copy(); d = ImageDraw.Draw(im); d.rectangle((110, 20, 730, 430), fill=(246, 236, 208), outline=INK, width=8); [d.line((x, 26, x, 424), fill=(228, 214, 180), width=3) for x in range(180, 730, 70)]; [d.line((116, y, 724, y), fill=(228, 214, 180), width=3) for y in range(80, 430, 60)]
    IN = [(300, 150), (330, 96), (380, 50), (430, 62), (446, 104), (520, 142), (580, 146), (650, 130), (664, 160), (620, 206), (570, 210), (530, 220), (480, 290), (452, 350), (430, 402), (404, 350), (380, 280), (340, 260), (310, 236), (260, 220), (180, 214), (200, 160)]
    k = ease((t - .4) / 1.6); d.polygon(IN, fill=(236, 186, 120)); A = [(392, 54), (376, 100), (392, 140), (352, 184), (336, 218), (318, 238)]; B = [(566, 152), (552, 180), (572, 206), (604, 206), (596, 172), (606, 160)]
    if t > 2.2: d.polygon([(300, 150), (330, 96), (380, 50)] + A + [(310, 236), (260, 220), (180, 214), (200, 160)], fill=(120, 172, 120)); d.polygon(B, fill=(120, 172, 120))
    d.line(IN + IN[:1], fill=INK, width=8, joint="curve"); P = [(a[0] + (b[0] - a[0]) * u / 8, a[1] + (b[1] - a[1]) * u / 8) for a, b in zip(A, A[1:]) for u in range(9)]; Q = [(a[0] + (b[0] - a[0]) * u / 8, a[1] + (b[1] - a[1]) * u / 8) for a, b in zip(B, B[1:]) for u in range(9)]; R = P + Q; n = int(len(R) * k)
    if min(n, len(P)) > 1: d.line(P[:min(n, len(P))], fill=RED, width=11, joint="curve")
    if n > len(P) + 1: d.line(Q[:n - len(P)], fill=RED, width=11, joint="curve")
    if t > 2.2: [d.text(p, s, font=F(20, "Black"), fill=INK, anchor="mm") for p, s in (((272, 184), "PAKISTÁN"), ((440, 232), "INDIA"))]
    x, y = R[max(0, min(n, len(R) - 1))]; d.polygon([(x, y), (x + 14, y - 26), (x + 118, y - 140), (x + 138, y - 122), (x + 28, y - 12)], fill=(40, 52, 92), outline=INK, width=6); d.polygon([(x, y), (x + 14, y - 26), (x + 28, y - 12)], fill=(250, 208, 90), outline=INK, width=5)
    if it.get("text"): tag(im, w // 2, 456, it["text"], ease((t - .5) / .3))
    return im


def castanera98(it, t, w, h):
    im = grad(w, h, (48, 52, 88), (92, 82, 116)).copy(); d = ImageDraw.Draw(im); [(d.rectangle((x, y, x + 180, 400), fill=c, outline=INK, width=6), [d.rectangle((x + a, y + b, x + a + 36, y + b + 50), fill=(250, 214, 120) if (a + b + x) % 3 else (60, 58, 84), outline=INK, width=4) for a in (22, 74, 126) for b in (24, 98, 172)]) for x, y, c in ((-20, 90, (96, 80, 100)), (160, 40, (112, 88, 100)), (340, 110, (90, 78, 104)), (520, 60, (108, 84, 98)), (700, 100, (94, 80, 102)))]
    d.rectangle((-5, 394, w + 5, h + 5), fill=(88, 84, 98), outline=INK, width=7); d.line((90, 420, 90, 130), fill=INK, width=14); d.polygon([(66, 130), (114, 130), (104, 78), (76, 78)], fill=(255, 226, 130), outline=INK, width=6)
    x, y = 330, 420; d.polygon([(x - 64, y), (x + 64, y), (x + 38, y - 150), (x - 38, y - 150)], fill=(92, 58, 74), outline=INK, width=7); d.rectangle((x - 40, y - 110, x + 40, y - 6), fill=(244, 238, 226), outline=INK, width=5); d.pieslice((x - 60, y - 236, x + 60, y - 96), 0, 180, fill=(140, 60, 66), outline=INK, width=6); a = .3 + .7 * abs(math.sin(t * 5)); [(d.line((x + 40 * v, y - 140, x + 84 * v, y - 170 - 46 * a), fill=INK, width=25), d.line((x + 40 * v, y - 140, x + 84 * v, y - 170 - 46 * a), fill=(140, 60, 66), width=13), d.ellipse((x + 84 * v - 14, y - 186 - 46 * a, x + 84 * v + 14, y - 158 - 46 * a), fill=PIEL, outline=INK, width=4)) for v in (-1, 1)]
    d.ellipse((x - 46, y - 254, x + 46, y - 160), fill=PIEL, outline=INK, width=6); d.pieslice((x - 52, y - 264, x + 52, y - 164), 170, 370, fill=(92, 58, 74), outline=INK, width=6); [d.ellipse((x + q - 5, y - 210, x + q + 5, y - 198), fill=INK) for q in (-16, 16)]; r = 5 + 8 * abs(math.sin(t * 9)) * (.4 < t < 3); d.ellipse((x - 13, y - 184 - r / 2, x + 13, y - 184 + r), fill=(120, 40, 46), outline=INK, width=4)
    d.polygon([(446, 326), (574, 326), (556, 424), (464, 424)], fill=(70, 72, 84), outline=INK, width=8); d.ellipse((436, 302, 584, 350), fill=(56, 48, 50), outline=INK, width=7); [d.ellipse((X - 13, Y - 10, X + 13, Y + 10), fill=(146, 84, 50), outline=INK, width=4) for X, Y in ((466, 324), (494, 316), (524, 318), (552, 326), (480, 334), (510, 334), (536, 336))]; [d.arc((480 + i * 24 + 6 * math.sin(t * 3 + i), 220 - 10 * i, 510 + i * 24 + 6 * math.sin(t * 3 + i), 292), 90, 270, fill=(196, 192, 206), width=6) for i in range(3)]; d.ellipse((494, 366, 526, 398), fill=(250, 140, 50), outline=INK, width=5)
    k = ease((t - .4) / .3); b = it.get("dice")
    if b and k > 0: z = F(28, "Black"); W = max(z.getlength(s) for s in b) + 56; H = 40 * len(b) + 30; X, Y = 560 - 0, 50; X = min(X, w - 24 - W); d.polygon([(X + 30, Y + H - 8), (X + 96, Y + H - 8), (X - 36, Y + H + 42)], fill=(255, 255, 255), outline=INK, width=6); d.rounded_rectangle((X, Y, X + W, Y + H), 24, fill=(255, 255, 255), outline=INK, width=7); d.polygon([(X + 36, Y + H - 14), (X + 88, Y + H - 14), (X + 40, Y + H + 2)], fill=(255, 255, 255)); [d.text((X + W / 2, Y + 36 + i * 40), s, font=z, fill=INK, anchor="mm") for i, s in enumerate(b)]
    if it.get("text"): tag(im, w // 2, 460, it["text"], ease((t - .5) / .3))
    return im


def aula98(it, t, w, h):
    im = grad(w, h, (206, 178, 142), (184, 152, 118)).copy(); d = ImageDraw.Draw(im); d.rectangle((90, 24, 750, 262), fill=(52, 88, 76), outline=(120, 82, 54), width=16); d.rectangle((82, 16, 758, 270), outline=INK, width=6); f = [("ds² = g dx dx", 130, 52, 32), ("E = mc²", 470, 50, 56), ("R − ½ g R = κ T", 130, 118, 38), ("t' = γ (t − v x / c²)", 380, 176, 32), ("∫ √g R d⁴x", 140, 190, 34)]
    for i, (s, x, y, z) in enumerate(f):
        n = int(len(s) * min(1, max(0, (t - i * .35) / .5)))
        if n: d.text((x, y), s[:n], font=F(z, "Bold"), fill=(240, 244, 236))
    C = ((66, 58, 72), (110, 76, 60), (52, 60, 84), (92, 88, 96), (80, 56, 50), (60, 74, 70))
    for i in range(6):
        x = 80 + i * 136; y = 400 + 14 * (i % 2); d.rounded_rectangle((x - 58, y - 4, x + 58, h + 20), 30, fill=C[i], outline=INK, width=7); d.ellipse((x - 38, y - 78, x + 38, y + 10), fill=PIEL, outline=INK, width=6); d.pieslice((x - 42, y - 86, x + 42, y + 14), 150, 390, fill=C[(i + 2) % 6], outline=INK, width=5); d.ellipse((x - 41, y - 60, x + 41, y + 8), fill=C[(i + 2) % 6], outline=INK, width=5)
        if t > 1.2 + i * .18: u = 5 * math.sin(t * 3 + i); d.text((x + 34, y - 108 + u), "?", font=F(54, "Black"), fill=RED, anchor="mm", stroke_width=5, stroke_fill=(255, 255, 255))
    if it.get("text"): tag(im, w // 2, 466, it["text"], ease((t - .5) / .3))
    return im


es.SC.update(sub98=sub98, raya98=raya98, castanera98=castanera98, aula98=aula98)
