"""Nonagésima primera tanda de escenas dibujadas para el motor v7; se registran solas en escenas.SC.

camion91   camión que lleva un cuadro enorme por la carretera; con «balcon», se rompe contra uno   {"balcon": seg, "text"}
sala91     sala de museo con cuadros y visitantes; con «cierra», baja una persiana con fecha      {"cierra": seg, "fecha": str, "text"}
columpio91 puente sobre un arroyo con un columpio que va de un país al otro                        {"a", "b": códigos de bandera, "na", "nb", "text"}
prole91    matrimonio con una fila de hijos que no se acaba y un contador                          {"n": int, "premio": str, "text"}
"""
import functools, math
from PIL import Image, ImageDraw

import escenas as es
from engine3 import F, ease, RED
from escenas import INK, S, grad, tag
from escenas2 import _flag
from escenas6 import _tr

ORO, PIEL = (212, 166, 80), (238, 194, 158)


def _lienzo(R, E, p, x, y, w, h, k):
    """Cuadro inventado con marco dorado: caballo, retrato o bodegón."""
    R(x, y, x + w, y + h, ORO, 6); R(x + 14, y + 14, x + w - 14, y + h - 14, ((196, 150, 106), (92, 78, 74), (140, 166, 176))[k % 3], 4); cx, cy = x + w / 2, y + h / 2; u = min(w, h) / 100
    if k % 3 == 0:
        E(cx, cy + 4 * u, 25 * u, 13 * u, (244, 238, 226), 5); [R(cx + a * u, cy + 12 * u, cx + (a + 5) * u, cy + 32 * u, (244, 238, 226), 4) for a in (-20, -10, 8, 17)]; p([(cx + 12 * u, cy - 4 * u), (cx + 22 * u, cy - 30 * u), (cx + 27 * u, cy - 38 * u), (cx + 31 * u, cy - 31 * u), (cx + 46 * u, cy - 17 * u), (cx + 41 * u, cy - 9 * u), (cx + 31 * u, cy - 15 * u), (cx + 25 * u, cy + 6 * u)], (244, 238, 226), 5); p([(cx - 23 * u, cy), (cx - 36 * u, cy + 8 * u), (cx - 33 * u, cy + 26 * u), (cx - 25 * u, cy + 12 * u)], (150, 120, 96), 4); p([(cx + 12 * u, cy - 4 * u), (cx + 22 * u, cy - 30 * u), (cx + 14 * u, cy - 24 * u), (cx + 5 * u, cy - 7 * u)], (150, 120, 96), 4)
    elif k % 3 == 1:
        p([(cx - 26 * u, y + h - 16), (cx - 14 * u, cy + 4 * u), (cx + 14 * u, cy + 4 * u), (cx + 26 * u, y + h - 16)], (206, 74, 66), 5); E(cx, cy - 10 * u, 14 * u, 17 * u, PIEL, 5)
    else:
        E(cx - 12 * u, cy + 10 * u, 13 * u, 13 * u, (206, 66, 56), 5); E(cx + 13 * u, cy + 12 * u, 12 * u, 12 * u, (230, 180, 70), 5); p([(cx - 6 * u, cy - 4 * u), (cx - 3 * u, cy - 32 * u), (cx + 5 * u, cy - 32 * u), (cx + 8 * u, cy - 4 * u)], (92, 140, 96), 5)


@functools.lru_cache(None)
def _camion():
    def f(d, s):
        p, R, E = _tr(s, d); _lienzo(R, E, p, 16, 10, 300, 200, 0); [d.line([v * s for v in (x, 6, x, 216)], fill=(120, 90, 60), width=int(7 * s)) for x in (74, 258)]
        R(4, 206, 330, 232, (120, 84, 58), 7); p([(330, 232), (330, 112), (396, 112), (420, 160), (456, 172), (456, 232)], (92, 116, 96), 7); p([(346, 124), (388, 124), (404, 160), (346, 160)], (170, 206, 220), 5); [E(x, 238, 30, 30, (52, 50, 58), 7) or E(x, 238, 12, 12, (190, 194, 202), 4) for x in (74, 256, 400)]
    return S(470, 276, f)


def camion91(it, t, w, h):
    s = it.get("balcon"); im = grad(w, h, (236, 196, 150), (246, 226, 190)).copy(); d = ImageDraw.Draw(im); v = 0 if s is not None and t > s else 1; r = t if v else s
    for i in range(6): x = (i * 220 - r * 40) % 1320 - 220; d.polygon([(x, 400), (x + 150, 250), (x + 300, 400)], fill=(206, 164, 118), outline=INK, width=5)
    d.rectangle((-5, 396, w + 5, h + 5), fill=(142, 134, 134), outline=INK, width=6); [d.rectangle((((i * 150 - r * 230) % 1050) - 110, 442, ((i * 150 - r * 230) % 1050) - 40, 452), fill=(244, 236, 214)) for i in range(7)]
    x0 = 130; y0 = 144 + (3 * math.sin(t * 22) if v else 0)
    if s is not None:
        bx = 430 + max(0, s - t) * 230
        if bx < w + 40:
            d.rectangle((bx + 60, -5, bx + 480, 398), fill=(240, 230, 212), outline=INK, width=7); d.rectangle((bx + 130, 40, bx + 210, 150), fill=(92, 130, 150), outline=INK, width=6); q = ease((t - s) / .4); dy = 26 * q
            d.polygon([(bx + 60, 150), (bx - 4, 150 + dy), (bx - 4, 170 + dy), (bx + 60, 172)], fill=(150, 142, 140), outline=INK, width=6); [d.line((bx + 54 - i * 16, 150 + dy * i / 4, bx + 54 - i * 16, 90 + dy * i / 3), fill=INK, width=6) for i in range(4)]; d.line((bx + 58, 90, bx, 90 + dy), fill=INK, width=8)
    g = _camion(); im.paste(g, (x0, int(y0)), g); d = ImageDraw.Draw(im)
    if s is not None and t > s:
        k = ease((t - s) / .35); x, y = 430, 176; d.polygon([(x + (1.0 if i % 2 else .5) * 66 * k * math.cos(i * math.pi / 8), y + (1.0 if i % 2 else .5) * 66 * k * math.sin(i * math.pi / 8)) for i in range(16)], fill=(250, 214, 90), outline=INK, width=6); d.line([(436, 172), (404, 206), (418, 226), (376, 262), (388, 288)], fill=INK, width=9)
        for i in range(6): u = min(1, (t - s) * 1.6); d.rectangle((410 + i * 24, 180 + 200 * u * u + i * 3, 424 + i * 24, 194 + 200 * u * u + i * 3), fill=(210, 202, 196), outline=INK, width=4)
    if it.get("text"): tag(im, w // 2, 464, it["text"], ease((t - .5) / .3))
    return im


@functools.lru_cache(None)
def _sala():
    def f(d, s):
        p, R, E = _tr(s, d); R(-10, -10, 860, 390, (188, 84, 78), 0); R(-10, 372, 860, 392, (244, 232, 208), 6); R(-10, 392, 860, 520, (176, 124, 82), 6); [_lienzo(R, E, p, *b) for b in ((36, 90, 210, 210, 1), (290, 70, 270, 240, 0), (604, 90, 200, 210, 2))]
    return S(840, 506, f)


def _gente(d, x, y, c, pelo, m=1.0, b=0, falda=False):
    if falda: d.polygon([(x - 13 * m, y - 52 * m), (x + 13 * m, y - 52 * m), (x + 22 * m, y - 14 * m), (x - 22 * m, y - 14 * m)], fill=c, outline=INK, width=4)
    for q in (-9, 9): d.rectangle((x + (q - 5) * m, y - 22 * m, x + (q + 5) * m, y), fill=PIEL if falda else (62, 56, 74), outline=INK, width=4)
    d.rounded_rectangle((x - 20 * m, y - 78 * m - b, x + 20 * m, y - 18 * m - b), 9 * m, fill=c, outline=INK, width=5); d.ellipse((x - 21 * m, y - 118 * m - b, x + 21 * m, y - 74 * m - b), fill=PIEL, outline=INK, width=5); d.pieslice((x - 22 * m, y - 121 * m - b, x + 22 * m, y - 76 * m - b), 180, 360, fill=pelo, outline=INK, width=4)


ROPA = ((74, 112, 168), (206, 66, 56), (110, 158, 100), (222, 164, 72), (150, 104, 160), (92, 150, 160)); PELO = ((92, 60, 42), (40, 34, 38), (190, 140, 74), (110, 66, 44))


def sala91(it, t, w, h):
    im = _sala().convert("RGB"); d = ImageDraw.Draw(im); s = it.get("cierra")
    for i in range(7): x = (i * 140 + t * (16 + 5 * (i % 3))) % (w + 120) - 60; _gente(d, x, 440 + (i % 2) * 16, ROPA[i % 6], PELO[i % 4], 1.05, 2 * abs(math.sin(t * 5 + i)))
    if s is not None and t > s:
        k = ease((t - s) / .7); y = 500 * k
        d.rectangle((-5, -5, w + 5, y), fill=(150, 156, 168), outline=INK, width=8); [d.line((0, y - q, w, y - q), fill=(112, 118, 132), width=6) for q in range(30, 520, 34) if y - q > 0]
        if k > .75: b = (150, 120, 690, 330); d.rounded_rectangle(b, 22, fill=(252, 248, 238), outline=INK, width=9); d.text((420, 172), "CERRADO", font=F(48, "Black"), fill=RED, anchor="mm"); [d.text((420, 238 + i * 48), l, font=F(36, "Black"), fill=INK, anchor="mm") for i, l in enumerate(it.get("fecha", "").split("|"))]
    if it.get("text"): tag(im, w // 2, 460, it["text"], ease((t - .5) / .3))
    return im


def columpio91(it, t, w, h):
    im = grad(w, h, (150, 206, 232), (226, 240, 238)).copy(); d = ImageDraw.Draw(im); [d.rectangle((x, y, x + 96, 330), fill=c, outline=INK, width=6) or d.polygon([(x - 12, y), (x + 48, y - 50), (x + 108, y)], fill=(176, 84, 66), outline=INK, width=6) or [d.rectangle((x + q, y + 26, x + q + 22, y + 56), fill=(250, 236, 170), outline=INK, width=4) for q in (16, 56)] for x, y, c in ((24, 190, (240, 220, 180)), (132, 214, (206, 222, 208)), (612, 214, (238, 206, 190)), (720, 190, (222, 214, 236)))]
    d.rectangle((-5, 326, w + 5, h + 5), fill=(136, 180, 112), outline=INK, width=6); d.polygon([(370, 326), (470, 326), (560, h + 5), (280, h + 5)], fill=(92, 156, 200), outline=INK, width=6); [d.line((372 + 30 * math.sin(t * 2 + i), 440 + i * 22, 436 + 30 * math.sin(t * 2 + i), 440 + i * 22), fill=(190, 222, 238), width=5) for i in range(3)]
    d.rectangle((230, 392, 610, 418), fill=(170, 116, 76), outline=INK, width=6); [d.line((x, 392, x, 418), fill=INK, width=3) for x in range(262, 600, 32)]
    for a, b in ((290, 330), (550, 510)): d.line((a, 394, b, 76), fill=INK, width=20); d.line((a, 394, b, 76), fill=(206, 66, 56), width=10)
    d.line((316, 76, 524, 76), fill=INK, width=22); d.line((320, 76, 520, 76), fill=(206, 66, 56), width=11)
    a = .62 * math.sin(t * 2.4); L = 236; x, y = 420 + L * math.sin(a), 80 + L * math.cos(a); ca, sa = math.cos(a), math.sin(a); r = lambda u, v: (x + u * ca + v * sa, y - u * sa + v * ca)
    [d.line((420 + q * .6, 80, *r(q, 0)), fill=INK, width=5) for q in (-30, 30)]; d.line((*r(-38, 0), *r(38, 0)), fill=INK, width=15); d.line((*r(4, -10), *r(34, 4), *r(40, 38)), fill=INK, width=24, joint="curve"); d.line((*r(4, -10), *r(34, 4), *r(40, 38)), fill=(62, 80, 130), width=14, joint="curve")
    d.polygon([r(-20, -4), r(20, -4), r(17, -66), r(-17, -66)], fill=(222, 164, 72), outline=INK, width=6); c = r(0, -88); d.ellipse((c[0] - 25, c[1] - 26, c[0] + 25, c[1] + 26), fill=PIEL, outline=INK, width=6); d.pieslice((c[0] - 26, c[1] - 29, c[0] + 26, c[1] + 24), 180 - math.degrees(a), 360 - math.degrees(a), fill=(110, 66, 44), outline=INK, width=5); [d.line((*r(q * .7, -50), *r(q * 1.25, -40)), fill=INK, width=12) or d.line((*r(q * .7, -50), *r(q * 1.25, -40)), fill=PIEL, width=6) for q in (-24, 24)]
    for c, x, n in ((it.get("a"), 110, it.get("na")), (it.get("b"), 730, it.get("nb"))):
        if c: g = _flag(c, 92, 58); d.line((x - 48, 128, x - 48, 20), fill=INK, width=8); im.paste(g.convert("RGB"), (x - 44, 24)); d = ImageDraw.Draw(im); d.rectangle((x - 45, 23, x - 43 + g.width, 25 + g.height), outline=INK, width=5)
        tag(im, x, 348, n, 1)
    if it.get("text"): tag(im, w // 2, 460, it["text"], ease((t - .5) / .3))
    return im


def prole91(it, t, w, h):
    im = grad(w, h, (246, 226, 196), (236, 206, 176)).copy(); d = ImageDraw.Draw(im); N = it.get("n", 19); [d.rectangle((x, 0, x + 26, 360), fill=(240, 216, 186)) for x in range(0, w, 52)]; d.rectangle((-5, 356, w + 5, h + 5), fill=(170, 118, 82), outline=INK, width=7); b = lambda i: 3 * abs(math.sin(t * 5 + i))
    _gente(d, 66, 436, (62, 70, 92), (40, 34, 38), 1.9, 0); _gente(d, 158, 436, (176, 74, 92), (92, 60, 42), 1.75, 0, True); n = 0
    for i in range(N):
        k = ease((t - .25 - i * .11) / .2)
        if k <= 0: continue
        n = i + 1; f = 0 if i % 2 == 0 else 1; m = 1.35 - .045 * i; x = 238 + i * (560 / max(1, N - 1)); y = 366 + f * 74 + 40 * (1 - k); _gente(d, x, y, ROPA[(i * 5 + f) % 6], PELO[(i * 3) % 4], max(.55, m), b(i), i % 3 == 1)
    d.rounded_rectangle((560, 30, 800, 150), 20, fill=(252, 250, 244), outline=INK, width=7); d.text((680, 74), str(n), font=F(62, "Black"), fill=RED, anchor="mm"); d.text((680, 124), "HIJOS", font=F(26, "Black"), fill=INK, anchor="mm")
    if it.get("premio"): k = ease((t - .6) / .4); d.rounded_rectangle((250, 30 - 160 * (1 - k), 536, 150 - 160 * (1 - k)), 20, fill=ORO, outline=INK, width=7); [d.text((393, 68 + i * 46 - 160 * (1 - k)), l, font=F(32, "Black"), fill=INK, anchor="mm") for i, l in enumerate(it["premio"].split("|"))]
    if it.get("text"): tag(im, w // 2, 460, it["text"], ease((t - .5) / .3))
    return im


es.SC.update(camion91=camion91, sala91=sala91, columpio91=columpio91, prole91=prole91)
