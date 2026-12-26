"""Octogésima tercera tanda de escenas dibujadas para el motor v7; se registran solas en escenas.SC.

pantalla83 sala de cine con una estrella que habla; el bocadillo está en inglés o en español          {"who", "en", "es": seg, "text"}
hyder83    calle de un pueblo de madera entre montañas, con la raya de la frontera y dos banderas     {"text"}
everest83  la montaña partida entre dos países, con su altura; con «nieve» se mide el gorro            {"cifra", "nieve": bool, "text"}
"""
import functools, math, sys
from PIL import Image, ImageDraw

sys.path.insert(0, "tools")
import escenas as es
import munecos as mu
from engine3 import F, ease, RED
from escenas import INK, S, grad, tag
from escenas2 import _flag
from escenas6 import _tr


def _bandera(im, cc, x, y, a=96, b=64):
    f = _flag(cc, a, b); im.paste(f, (int(x), int(y)), f if f.mode == "RGBA" else None); ImageDraw.Draw(im).rectangle((x, y, x + a, y + b), outline=INK, width=5)


def pantalla83(it, t, w, h):
    im = Image.new("RGB", (w, h), (48, 30, 42)); c = w // 2; q = grad(560, 324, (236, 226, 204), (206, 190, 162)).copy(); mu.draw(q, it.get("who", "ava_gardner"), 170, 330, 300, t, gest="explica", talk=t % 3 < 1.9, seed=1); s = it.get("es"); on = s is not None and t > s
    d = ImageDraw.Draw(q); k = ease((t - (s if on else .4)) / .3)
    if k > .05:
        X, Y, a, b = 418, 104, 118 * k, 56 * k; d.polygon([(X - 66, Y + 26), (X - 128, Y + 84), (X - 20, Y + 44)], fill=(252, 250, 244), outline=INK); d.ellipse((X - a, Y - b, X + a, Y + b), fill=(252, 250, 244), outline=INK, width=6); d.polygon([(X - 60, Y + 22), (X - 108, Y + 68), (X - 24, Y + 40)], fill=(252, 250, 244)); d.text((X, Y), "¡Te quiero!" if on else it.get("en", "I love you!"), font=F(max(8, int(34 * k)), "Black"), fill=RED if on else INK, anchor="mm")
    im.paste(q, (c - 280, 28)); d = ImageDraw.Draw(im); d.rectangle((c - 284, 24, c + 284, 356), outline=INK, width=9)
    for x0, x1, m in ((0, c - 288, 1), (c + 288, w, -1)): d.rectangle((x0, 0, x1, 380), fill=(156, 44, 50)); [d.line((x, 0, x, 380), fill=(118, 30, 40), width=9) for x in range(int(x0) + 14, int(x1), 30)]
    for r in range(2):
        for i in range(10): x = 26 + i * 90 + r * 42; y = 414 + r * 56; d.ellipse((x - 24, y - 44, x + 24, y + 8), fill=(30, 22, 34)); d.rounded_rectangle((x - 40, y - 2, x + 40, y + 90), 14, fill=(98, 34, 46), outline=INK, width=5)
    if it.get("text"): tag(im, c, 384, it["text"], ease((t - .5) / .3))
    return im


@functools.lru_cache(None)
def _hyder(w, h):
    base = grad(w, h, (150, 190, 214), (222, 232, 232)).copy()
    def f(d, s):
        p, R, E = _tr(s, d)
        for q, c in (([(-20, 270), (120, 60), (240, 200), (330, 100), (470, 270)], (120, 142, 156)), ([(380, 270), (540, 70), (640, 180), (740, 40), (w + 30, 270)], (134, 156, 168))): p(q, c, 6)
        for x, y, a in ((120, 60, 40), (540, 70, 44), (740, 40, 46)): p([(x, y), (x + a, y + a * 1.3), (x + 8, y + a * .8), (x - 12, y + a * 1.3), (x - a, y + a * 1.35)], (248, 250, 252), 5)
        for x in range(-10, w + 20, 46): p([(x, 286), (x + 24, 200 + (x * 7) % 34), (x + 48, 286)], (70, 112, 88), 5)
        R(-10, 282, w + 10, h + 10, (178, 166, 146), 6)
        for x, a, H, c, m in ((40, 130, 116, (176, 110, 78), 1), (188, 110, 96, (206, 176, 130), 0), (w - 330, 130, 112, (126, 150, 156), 1), (w - 180, 120, 98, (196, 122, 90), 0)):
            R(x, 344 - H, x + a, 344, c, 6); [d.line([v * s for v in (x + 4, y, x + a - 4, y)], fill=tuple(int(v * .82) for v in c), width=int(4 * s)) for y in range(int(344 - H) + 16, 340, 16)]
            if m: R(x - 8, 344 - H - 30, x + a + 8, 344 - H + 6, c, 6)
            else: p([(x - 10, 346 - H), (x + a / 2, 306 - H), (x + a + 10, 346 - H)], (96, 74, 66), 6)
            R(x + 16, 344 - 58, x + 46, 344, (84, 58, 44), 4); R(x + 62, 344 - 62, x + 98, 344 - 30, (240, 220, 150), 4)
    g = S(w, h, f); base.paste(g, (0, 0), g); return base


def hyder83(it, t, w, h):
    im = _hyder(w, h).copy(); d = ImageDraw.Draw(im); c = w // 2; [d.line((c - 4 * k, y, c - 4 * k - 3, y + 16), fill=RED, width=12) for k, y in enumerate(range(292, h, 30))]
    for x, cc, n in ((c - 62, "us", "ALASKA"), (c + 62, "ca", "CANADÁ")): d.line((x, 420, x, 160), fill=INK, width=12); d.line((x, 420, x, 160), fill=(226, 220, 206), width=5); _bandera(im, cc, x - 96 if cc == "us" else x, 164 + 3 * math.sin(t * 3 + x)); tag(im, int(x + (-104 if cc == "us" else 104)), 400, n, 1); d = ImageDraw.Draw(im)
    if it.get("text"): tag(im, c, 460, it["text"], ease((t - .5) / .3))
    return im


@functools.lru_cache(None)
def _ever(w, h):
    base = grad(w, h, (112, 164, 206), (214, 230, 238)).copy()
    def f(d, s):
        p, R, E = _tr(s, d); c = w / 2; p([(-20, h + 10), (110, 260), (200, 330), (330, h + 10)], (128, 146, 164), 6); p([(w - 330, h + 10), (w - 210, 300), (w - 120, 240), (w + 20, h + 10)], (128, 146, 164), 6)
        p([(60, h + 10), (190, 340), (262, 300), (c, 92), (c + 128, 262), (c + 210, 330), (w - 50, h + 10)], (106, 118, 138), 8); p([(c, 92), (c + 128, 262), (c + 210, 330), (w - 50, h + 10), (c, h + 10)], (86, 96, 118), 0)
        p([(c, 78), (c + 62, 176), (c + 28, 164), (c + 8, 212), (c - 20, 168), (c - 62, 204), (c - 84, 194)], (250, 252, 255), 7)
    g = S(w, h, f); base.paste(g, (0, 0), g); return base


def everest83(it, t, w, h):
    im = _ever(w, h).copy(); d = ImageDraw.Draw(im); c = w // 2; [d.line((c, y, c, min(h, y + 18)), fill=RED, width=9) for y in range(222, h, 32)]
    for x, cc, n in ((128, "np", "NEPAL"), (w - 128, "cn", "CHINA")): _bandera(im, cc, x - (30 if cc == "np" else 48), 286, 60 if cc == "np" else 96, 74 if cc == "np" else 64) if cc != "np" else im.paste(_flag(cc, 60, 74), (x - 30, 278), _flag(cc, 60, 74) if _flag(cc, 60, 74).mode == "RGBA" else None); tag(im, x, 384, n, 1); d = ImageDraw.Draw(im)
    if it.get("nieve"):
        k = ease((t - .5) / .4)
        for y, n, m in ((76, "CON NIEVE", 1), (124, "SOLO ROCA", 0)): X = c + 40; d.line((c, y, c + 168 * k, y), fill=RED if m else INK, width=6); tag(im, c + 250, y, n, k); d = ImageDraw.Draw(im)
    if it.get("cifra"): k = ease((t - .4) / .4); d.rounded_rectangle((36, 36, 36 + 270, 106), 12, fill=(252, 246, 234), outline=INK, width=6); d.text((171, 72), it["cifra"], font=F(max(8, int(42 * k)), "Black"), fill=RED, anchor="mm")
    if it.get("text"): tag(im, c, 456, it["text"], ease((t - .5) / .3))
    return im


es.SC.update(pantalla83=pantalla83, hyder83=hyder83, everest83=everest83)
