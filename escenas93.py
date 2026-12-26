"""Nonagésima tercera tanda de escenas dibujadas para el motor v7; se registran solas en escenas.SC.

heroe93    héroe con capa inventado que cruza el cielo sobre la ciudad; con «veto», sello encima     {"veto": seg, "sello": str, "text"}
kiosco93   quiosco de prensa con tebeos; con «quita», los del héroe se caen y quedan huecos          {"quita": seg, "text"}
mastiles93 fila de mástiles con banderas; la de Nepal, distinta, en medio                           {"text"}
regla93    la bandera de Nepal trazada paso a paso con regla y compás                                {"text"}
campo93    campo agrietado con sol; con «sello», una excusa estampada                                {"sello": str, "sello_t": seg, "text"}
"""
import functools, math
from PIL import Image, ImageDraw

import escenas as es
from engine3 import F, ease, RED
from escenas import INK, S, grad, tag
from escenas2 import _flag
from escenas6 import _tr

PIEL, AZ = (238, 194, 158), (62, 96, 176)


def _sello(im, txt, x, y, k, z=52):
    if k <= 0: return
    f = F(z, "Black"); d = ImageDraw.Draw(im); w = int(d.textlength(txt, font=f)); g = Image.new("RGBA", (w + 60, z + 46)); q = ImageDraw.Draw(g); q.rounded_rectangle((4, 4, w + 55, z + 41), 14, fill=(252, 248, 240, 240), outline=RED, width=9); q.text((w / 2 + 30, z / 2 + 23), txt, font=f, fill=RED, anchor="mm"); m = 1 + .8 * (1 - k); g = g.resize((int(g.width * m), int(g.height * m))).rotate(8, expand=True, resample=Image.BICUBIC); im.paste(g, (int(x - g.width / 2), int(y - g.height / 2)), g)


@functools.lru_cache(None)
def _heroe():
    def f(d, s):
        p, R, E = _tr(s, d); p([(150, 60), (110, 34), (10, 30), (34, 74), (4, 104), (110, 120), (160, 110)], RED, 7); p([(150, 70), (90, 78), (30, 126), (44, 144), (108, 112), (160, 112)], AZ, 7); p([(30, 124), (6, 140), (20, 162), (48, 146)], RED, 6); p([(140, 58), (238, 54), (244, 112), (140, 116)], AZ, 7); p([(232, 58), (330, 36), (336, 60), (240, 88)], AZ, 7); E(338, 46, 18, 17, PIEL, 6); p([(214, 100), (264, 128), (252, 148), (196, 116)], AZ, 6); E(258, 140, 14, 13, PIEL, 5); E(264, 78, 34, 34, PIEL, 7); d.pieslice([v * s for v in (229, 42, 299, 112)], 170, 330, fill=(38, 34, 44), outline=INK, width=int(5 * s)); E(272, 80, 4, 6, INK, 1); E(290, 80, 4, 6, INK, 1); d.arc([v * s for v in (266, 82, 294, 102)], 20, 150, fill=INK, width=int(4 * s))
        p([(188 + (22 if i % 2 == 0 else 9) * math.cos(-math.pi / 2 + i * math.pi / 5), 84 + (22 if i % 2 == 0 else 9) * math.sin(-math.pi / 2 + i * math.pi / 5)) for i in range(10)], (250, 214, 90), 4)
    return S(364, 176, f)


def heroe93(it, t, w, h):
    im = grad(w, h, (96, 150, 206), (214, 232, 240)).copy(); d = ImageDraw.Draw(im); [d.ellipse((((x - t * v) % 1000) - 120, y, ((x - t * v) % 1000) + 40, y + 46), fill=(248, 250, 252)) for x, y, v in ((100, 50, 60), (520, 120, 90), (860, 30, 75), (300, 210, 110))]
    for i in range(13): x = ((i * 92 - t * 46) % 1196) - 110; b = (130, 190, 96, 160, 210, 118, 150)[i % 7]; d.rectangle((x, h - b + 30, x + 84, h + 5), fill=((106, 116, 148), (128, 130, 160), (92, 104, 138))[i % 3], outline=INK, width=6); [d.rectangle((x + 14 + c * 32, h - b + 48 + r * 34, x + 34 + c * 32, h - b + 66 + r * 34), fill=(250, 226, 130)) for c in (0, 1) for r in range(int((b - 40) // 34))]
    g = _heroe(); z = 1.32; g = g.resize((int(364 * z), int(176 * z))); im.paste(g, (170, int(104 + 14 * math.sin(t * 3))), g); s = it.get("veto")
    if s is not None: _sello(im, it.get("sello", "PROHIBIDO"), 420, 226, ease((t - s) / .25), 76)
    if it.get("text"): tag(im, w // 2, 456, it["text"], ease((t - .5) / .3))
    return im


def kiosco93(it, t, w, h):
    im = grad(w, h, (240, 214, 176), (248, 232, 206)).copy(); d = ImageDraw.Draw(im); d.rectangle((-5, 416, w + 5, h + 5), fill=(166, 158, 156), outline=INK, width=6); s = it.get("quita"); d.rectangle((120, 112, 720, 430), fill=(74, 118, 96), outline=INK, width=8); d.rectangle((146, 150, 694, 400), fill=(48, 74, 64), outline=INK, width=6); [d.line((146, y, 694, y), fill=(140, 104, 70), width=11) for y in (274, 396)]
    for i in range(10):
        x, y = 164 + (i % 5) * 106, 164 + (i // 5) * 122; he = i in (1, 3, 5, 7, 9); dy = 0
        if he and s is not None and t > s + .12 * i: u = t - s - .12 * i; dy = 700 * u * u
        if y + dy > h: continue
        c = AZ if he else ((226, 186, 90), (196, 112, 90), (150, 176, 120), (222, 206, 176), (170, 130, 160))[i // 2]; d.rectangle((x, y + dy, x + 84, y + 100 + dy), fill=c, outline=INK, width=5)
        if he: d.polygon([(x + 42 + (30 if q % 2 == 0 else 13) * math.cos(-math.pi / 2 + q * math.pi / 5), y + 60 + dy + (30 if q % 2 == 0 else 13) * math.sin(-math.pi / 2 + q * math.pi / 5)) for q in range(10)], fill=(250, 214, 90), outline=INK, width=4); d.rectangle((x + 8, y + 8 + dy, x + 76, y + 24 + dy), fill=RED)
        else: d.rectangle((x + 10, y + 10 + dy, x + 74, y + 26 + dy), fill=(250, 246, 234)); d.ellipse((x + 24, y + 42 + dy, x + 60, y + 80 + dy), fill=PIEL, outline=INK, width=4)
    [d.polygon([(100 + i * 80, 52), (180 + i * 80, 52), (172 + i * 80, 128), (92 + i * 80, 128)], fill=RED if i % 2 else (250, 246, 234), outline=INK, width=6) for i in range(8)]; d.rounded_rectangle((290, 14, 550, 66), 10, fill=(38, 42, 58), outline=INK, width=6); d.text((420, 40), "QUIOSCO", font=F(34, "Black"), fill=(250, 246, 234), anchor="mm")
    if it.get("text"): tag(im, w // 2, 456, it["text"], ease((t - .5) / .3))
    return im


@functools.lru_cache(None)
def _nepal(H):
    """Bandera de Nepal dibujada: dos picos carmesí con borde azul, luna y sol blancos."""
    def f(d, s):
        p, R, E = _tr(s, d); z = H / 122; q = lambda P: [(x * z + 6, y * z + 6) for x, y in P]; p(q([(0, 0), (98, 60), (40, 60), (98, 122), (0, 122)]), (0, 56, 147), 5); d.polygon([(x * s, y * s) for x, y in q([(5, 9), (80, 55), (29, 55), (86, 117), (5, 117)])], fill=(220, 20, 60)); W = (255, 255, 255); C = lambda x, y, r, c: d.ellipse([v * s for v in ((x - r) * z + 6, (y - r) * z + 6, (x + r) * z + 6, (y + r) * z + 6)], fill=c)
        C(25, 40, 12, W); C(25, 36, 12, (220, 20, 60)); C(25, 43, 6, W); d.polygon([((25 + (17 if i % 2 else 12) * math.cos(i * math.pi / 12)) * z * s + 6 * s, (90 + (17 if i % 2 else 12) * math.sin(i * math.pi / 12)) * z * s + 6 * s) for i in range(24)], fill=W)
    return S(int(98 * H / 122) + 14, H + 14, f)


def mastiles93(it, t, w, h):
    im = grad(w, h, (134, 190, 226), (228, 238, 242)).copy(); d = ImageDraw.Draw(im); d.polygon([(-5, 420), (130, 250), (240, 350), (400, 180), (560, 350), (690, 240), (w + 5, 400), (w + 5, h + 5), (-5, h + 5)], fill=(166, 184, 204), outline=INK, width=6); [d.polygon(P, fill=(250, 250, 252), outline=INK, width=5) for P in ([(400, 180), (352, 232), (384, 224), (404, 246), (424, 222), (448, 234)], [(130, 250), (98, 290), (130, 282), (160, 278)])]; d.rectangle((-5, 416, w + 5, h + 5), fill=(136, 172, 112), outline=INK, width=6)
    for i, c in enumerate(("fr", "jp", "np", "br", "se")):
        x = (24, 178, 348, 526, 680)[i]; k = ease((t - .1 * i) / .5); y = 96 + 210 * (1 - k); m = c == "np"; d.rectangle((x, 40 if m else 80, x + 13, 430), fill=(150, 154, 166), outline=INK, width=5); d.ellipse((x - 5, 26 if m else 66, x + 18, 49 if m else 89), fill=(230, 190, 84), outline=INK, width=4)
        if m: g = _nepal(196); im.paste(g, (x + 10, int(y - 40)), g)
        else: g = _flag(c, 126, 84); im.paste(g, (x + 14, int(y))); d.rectangle((x + 13, y, x + 15 + g.width, y + g.height + 1), outline=INK, width=5)
        d = ImageDraw.Draw(im)
    if it.get("text"): tag(im, w // 2, 456, it["text"], ease((t - .5) / .3))
    return im


def regla93(it, t, w, h):
    im = Image.new("RGB", (w, h), (244, 238, 220)); d = ImageDraw.Draw(im); [d.line((x, 0, x, h), fill=(224, 216, 196), width=2) for x in range(0, w, 34)]; [d.line((0, y, w, y), fill=(224, 216, 196), width=2) for y in range(0, h, 34)]; z = 3.2; X, Y = 80, 34; q = lambda x, y: (X + x * z, Y + y * z)
    V = [(0, 122), (98, 122), (40, 60), (98, 60), (0, 0), (0, 122)]; k = max(0, (t - .2) / .28)
    for i in range(5):
        u = min(1, max(0, k - i))
        if u > 0: a, b = V[i], V[i + 1]; c = (a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u); d.line((*q(*a), *q(*c)), fill=INK, width=9)
    for i, (P, Q) in enumerate((((-14, 61), (112, 61)), ((25, -6), (25, 130)), ((0, 122), (112, 4)), ((-10, 88), (112, 88)))):
        u = min(1, max(0, k - 5 - i * .7))
        if u > 0: d.line((*q(*P), *q(P[0] + (Q[0] - P[0]) * u, P[1] + (Q[1] - P[1]) * u)), fill=(90, 130, 190), width=4)
    for i, (x, y, r) in enumerate(((25, 38, 13), (25, 88, 17))):
        u = min(1, max(0, k - 7 - i))
        if u > 0: a, b = q(x - r, y - r), q(x + r, y + r); d.arc((*a, *b), -90, -90 + 360 * u, fill=RED, width=7)
    u = ease((k - 10) / 1.5)
    if u > 0: g = _nepal(int(122 * z)); m = Image.new("L", g.size, 0); ImageDraw.Draw(m).rectangle((0, 0, g.width, g.height * u), fill=255); im.paste(g, (X - 6, Y - 6), Image.composite(g.split()[3], Image.new("L", g.size, 0), m)); d = ImageDraw.Draw(im)
    x = 470; n = min(9, int(k)); [d.rounded_rectangle((x, 60 + i * 42, x + 330 - (i * 37) % 90, 60 + i * 42 + 18), 6, fill=(120, 124, 138) if i < n else (214, 208, 190)) for i in range(9)]
    for i in range(n): d.line([(x - 40, 68 + i * 42), (x - 30, 78 + i * 42), (x - 14, 54 + i * 42)], fill=(46, 140, 86), width=7)
    if it.get("text"): tag(im, 610, 450, it["text"], ease((t - .5) / .3))
    return im


@functools.lru_cache(None)
def _campo(w, h):
    def f(d, s):
        p, R, E = _tr(s, d); R(-10, -10, w + 10, 260, (246, 206, 140), 0); p([(-10, 262), (140, 200), (330, 244), (560, 190), (w + 10, 250), (w + 10, 280), (-10, 280)], (206, 156, 104), 6); R(-10, 262, w + 10, h + 10, (196, 144, 96), 6); L = lambda P: d.line([(x * s, y * s) for x, y in P], fill=(120, 80, 54), width=int(6 * s), joint="curve")
        for P in ([(0, 330), (90, 318), (150, 352), (260, 330), (340, 366), (470, 340), (560, 372), (700, 344), (840, 366)], [(90, 318), (120, 268)], [(260, 330), (290, 270)], [(470, 340), (440, 268)], [(700, 344), (720, 270)], [(150, 352), (110, 440), (160, 506)], [(340, 366), (300, 430), (340, 506)], [(560, 372), (600, 440), (560, 506)], [(0, 420), (110, 440), (300, 430), (460, 456), (600, 440), (760, 460), (840, 440)]): L(P)
        for x in (70, 210, 640, 780): [d.line([v * s for v in (x, 300, x + a, 262)], fill=(170, 130, 60), width=int(7 * s)) for a in (-14, 0, 13)]
    return S(w, h, f)


def campo93(it, t, w, h):
    im = _campo(w, h).convert("RGB"); d = ImageDraw.Draw(im); cx, cy = 640, 96
    for i in range(12): a = i * math.pi / 6 + t * .25; d.line((cx + 66 * math.cos(a), cy + 66 * math.sin(a), cx + 92 * math.cos(a), cy + 92 * math.sin(a)), fill=INK, width=15); d.line((cx + 68 * math.cos(a), cy + 68 * math.sin(a), cx + 90 * math.cos(a), cy + 90 * math.sin(a)), fill=(250, 214, 90), width=7)
    d.ellipse((cx - 52, cy - 52, cx + 52, cy + 52), fill=(250, 214, 90), outline=INK, width=7)
    if it.get("sello"): _sello(im, it["sello"], 420, 250, ease((t - it.get("sello_t", .8)) / .25), 60)
    if it.get("text"): tag(im, w // 2, 456, it["text"], ease((t - .5) / .3))
    return im


es.SC.update(heroe93=heroe93, kiosco93=kiosco93, mastiles93=mastiles93, regla93=regla93, campo93=campo93)
