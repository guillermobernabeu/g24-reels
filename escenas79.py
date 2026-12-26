"""Septuagésima novena tanda de escenas dibujadas para el motor v7; se registran solas en escenas.SC.

isla79     islote del Danubio con mezquita, casas y murallas; con «hunde», el agua lo cubre        {"hunde": bool, "text"}
mesa79     mesa de tratado con un mapa y banderas; con «olvido», la lupa pasa y se deja la isla     {"text"}
billete79  fajo de billetes de la República; con «sello», cae el sello SIN VALOR                   {"sello": seg, "text"}
recibo79   mano que cambia billetes por un recibo                                                  {"text"}
aero79     terminal partida en dos, con una puerta a Suiza y otra a Francia, y un avión que pasa   {"text"}
"""
import functools, math
from PIL import Image, ImageDraw

import escenas as es
from engine3 import F, ease, RED
from escenas import INK, S, grad, tag
from escenas2 import _flag
from escenas6 import _tr


@functools.lru_cache(None)
def _isla():
    def f(d, s):
        p, R, E = _tr(s, d); L = lambda q, c, w: d.line([v * s for v in q], fill=c, width=int(w * s), joint="curve")
        p([(6, 262), (40, 226), (424, 226), (458, 262), (440, 300), (24, 300)], (104, 146, 84), 7); R(34, 214, 430, 250, (176, 150, 118), 6)
        for x in range(44, 424, 40): R(x, 202, x + 20, 218, (176, 150, 118), 5)
        for x, y in ((66, 178), (398, 178)): R(x - 6, y, x + 6, 214, (112, 76, 50), 4); E(x, y - 14, 30, 34, (74, 128, 70), 6)
        for x, c in ((98, (232, 214, 178)), (150, (222, 170, 130)), (318, (232, 214, 178))): R(x, 160, x + 48, 214, c, 5); p([(x - 7, 162), (x + 24, 130), (x + 55, 162)], (182, 84, 62), 5); R(x + 16, 180, x + 32, 200, (96, 124, 150), 4)
        R(206, 142, 302, 214, (244, 236, 216), 6); d.pieslice([v * s for v in (208, 94, 300, 190)], 180, 360, fill=(110, 156, 160), outline=INK, width=int(6 * s)); L((254, 94, 254, 76), INK, 5); d.arc([v * s for v in (244, 58, 264, 78)], 40, 320, fill=(196, 150, 50), width=int(5 * s))
        p([(240, 214), (240, 178), (254, 164), (268, 178), (268, 214)], (112, 76, 50), 5); R(372, 58, 392, 214, (244, 236, 216), 5); R(364, 96, 400, 108, (222, 206, 176), 5); p([(368, 60), (382, 18), (396, 60)], (110, 156, 160), 5)
    return S(464, 306, f)


def isla79(it, t, w, h):
    im = grad(w, h, (248, 214, 168), (232, 236, 224)).copy(); d = ImageDraw.Draw(im)
    d.polygon([(0, 250), (90, 150), (190, 230), (300, 128), (430, 236), (540, 140), (w, 250), (w, 330), (0, 330)], fill=(126, 154, 134))
    u = ease((t - .8) / 3.2) if it.get("hunde") else 0; g = _isla(); im.paste(g, (w // 2 - 232, 96), g); ov = Image.new("RGBA", (w, h), (0, 0, 0, 0)); o = ImageDraw.Draw(ov); y = 366 - 262 * u
    for k, c, a in ((0, (72, 132, 164), 236), (22, (58, 114, 150), 255)): o.polygon([(0, h), (0, y + k)] + [(x, y + k + 6 * math.sin(x / 44 + t * 2 + k)) for x in range(0, w + 21, 20)] + [(w + 20, h)], fill=c + (a if u < .1 or k == 0 else 214,))
    im.paste(ov, (0, 0), ov)
    if it.get("text"): tag(im, w // 2, 446, it["text"], ease((t - .5) / .3))
    return im


@functools.lru_cache(None)
def _lupa():
    def f(d, s):
        p, R, E = _tr(s, d); p([(92, 84), (104, 72), (158, 128), (146, 140)], (112, 76, 50), 5)
        d.ellipse([v * s for v in (8, 8, 104, 104)], outline=INK, width=int(17 * s)); d.ellipse([v * s for v in (13, 13, 99, 99)], outline=(214, 168, 86), width=int(8 * s))
    return S(166, 148, f)


def mesa79(it, t, w, h):
    im = grad(w, h, (112, 74, 52), (76, 48, 36)).copy(); d = ImageDraw.Draw(im); d.rounded_rectangle((44, 66, w - 44, 410), 10, fill=(244, 230, 196), outline=INK, width=8)
    d.polygon([(60, 82), (w - 60, 82), (w - 60, 196), (w * .7, 222), (w * .5, 190), (w * .28, 224), (60, 190)], fill=(222, 206, 140)); d.polygon([(60, 394), (w - 60, 394), (w - 60, 268), (w * .7, 292), (w * .5, 258), (w * .28, 296), (60, 262)], fill=(176, 200, 150))
    R = [(60, 226), (w * .28, 260), (w * .5, 224), (w * .7, 257), (w - 60, 232)]; d.line(R, fill=INK, width=44, joint="curve"); d.line(R, fill=(96, 160, 196), width=34, joint="curve")
    x, y = w * .5, 224; d.ellipse((x - 26, y - 10, x + 26, y + 10), fill=(104, 146, 84), outline=INK, width=4); d.text((130, 238), "DANUBIO", font=F(19, "Black"), fill=(248, 250, 252), anchor="mm")
    u = max(0, t - .5) / 2.6; X = 150 + (w - 300) * min(1, u); Y = 150 if u < .5 else 326; Y = 150 + 176 * ease((u - .35) / .3); g = _lupa(); im.paste(g, (int(X - 56), int(Y - 56)), g)
    k = ease((t - 2.2) / .35)
    if k > 0: d = ImageDraw.Draw(im); r = 60 - 16 * k; d.ellipse((x - r - 8, y - r, x + r + 8, y + r), outline=RED, width=7); d.text((x + 66, y - 32), "?", font=F(max(8, int(60 * k)), "Black"), fill=RED, anchor="mm", stroke_width=5, stroke_fill=(252, 248, 236))
    if it.get("text"): tag(im, w // 2, 446, it["text"], ease((t - .5) / .3))
    return im


@functools.lru_cache(None)
def _bill(c, n):
    def f(d, s):
        p, R, E = _tr(s, d); R(5, 5, 295, 155, c, 7); R(18, 18, 282, 142, tuple(min(255, v + 26) for v in c), 3); E(82, 80, 40, 48, (240, 230, 204), 4); E(82, 70, 15, 18, (222, 180, 146), 4); p([(56, 116), (66, 94), (98, 94), (108, 116)], (120, 96, 110), 4); p([(66, 60), (70, 46), (82, 54), (94, 46), (98, 60)], (196, 150, 50), 3)
    g = S(300, 160, f).copy(); d = ImageDraw.Draw(g); d.text((206, 72), n, font=F(50, "Black"), fill=INK, anchor="mm"); d.text((206, 112), "PESETAS", font=F(20, "Black"), fill=INK, anchor="mm"); return g


def billete79(it, t, w, h):
    im = grad(w, h, (214, 196, 160), (176, 152, 116)).copy(); d = ImageDraw.Draw(im)
    for i, (x, y, a, c, n) in enumerate(((.27, 110, 9, (170, 150, 190), "25"), (.72, 128, -8, (204, 156, 130), "100"), (.32, 290, -7, (150, 178, 150), "50"), (.7, 304, 6, (150, 170, 196), "500"))):
        k = ease((t - .12 * i) / .4); g = _bill(c, n).rotate(a, expand=True, resample=Image.BICUBIC); im.paste(g, (int(w * x - g.width / 2), int(y - g.height / 2 + 14 + 300 * (1 - k))), g)
    s = it.get("sello")
    if s is not None and t > s:
        k = ease((t - s) / .22); z = 1.7 - .7 * k; q = Image.new("RGBA", (460, 130), (0, 0, 0, 0)); o = ImageDraw.Draw(q); o.rounded_rectangle((5, 5, 455, 125), 16, fill=(252, 246, 234, 236), outline=RED, width=11); o.text((230, 66), "SIN VALOR", font=F(68, "Black"), fill=RED, anchor="mm")
        q = q.resize((int(460 * z), int(130 * z))).rotate(9, expand=True, resample=Image.BICUBIC); im.paste(q, (w // 2 - q.width // 2, 218 - q.height // 2), q)
    if it.get("text"): tag(im, w // 2, 446, it["text"], ease((t - .5) / .3))
    return im


@functools.lru_cache(None)
def _recibo():
    def f(d, s):
        p, R, E = _tr(s, d); R(5, 5, 275, 325, (252, 248, 236), 7); [d.line([v * s for v in (32, y, 248 - (y % 3) * 24, y)], fill=(168, 150, 126), width=int(6 * s)) for y in (118, 148, 178)]
    g = S(280, 330, f).copy(); d = ImageDraw.Draw(g); d.text((140, 48), "RECIBO", font=F(44, "Black"), fill=INK, anchor="mm"); d.text((140, 84), "Billetes entregados", font=F(20, "Bold"), fill=INK, anchor="mm"); d.ellipse((92, 212, 188, 308), outline=(74, 96, 150), width=7); d.text((140, 260), "BANCO", font=F(20, "Black"), fill=(74, 96, 150), anchor="mm"); return g


def recibo79(it, t, w, h):
    im = grad(w, h, (132, 96, 70), (96, 66, 50)).copy(); d = ImageDraw.Draw(im); d.line((0, 366, w, 366), fill=(74, 50, 40), width=8)
    k = ease((t - .5) / .9); g = _bill((150, 178, 150), "50")
    for i in range(3): q = g.rotate(6 - 6 * i, expand=True, resample=Image.BICUBIC); im.paste(q, (int(w * .27 - q.width / 2 - 420 * k), 170 + 22 * i), q)
    u = ease((t - .9) / .8); r = _recibo().rotate(-4, expand=True, resample=Image.BICUBIC); im.paste(r, (int(w / 2 - r.width / 2 + 520 * (1 - u)), 40), r)
    if it.get("text"): tag(im, w // 2, 446, it["text"], ease((t - .5) / .3))
    return im


@functools.lru_cache(None)
def _avion():
    def f(d, s):
        p, R, E = _tr(s, d); p([(16, 20), (46, 20), (78, 62), (40, 62)], (206, 66, 56), 5); d.rounded_rectangle([v * s for v in (24, 52, 252, 94)], 21 * s, fill=(248, 248, 250), outline=INK, width=int(6 * s))
        [E(x, 68, 5, 6, (96, 150, 190), 2) for x in range(82, 214, 18)]; p([(226, 58), (244, 66), (244, 72), (224, 72)], (96, 150, 190), 3); p([(120, 82), (158, 82), (112, 122), (92, 122)], (206, 212, 222), 5)
    return S(262, 130, f)


def aero79(it, t, w, h):
    im = grad(w, h, (150, 202, 230), (224, 238, 240)).copy(); d = ImageDraw.Draw(im); d.rectangle((-10, 376, w + 10, h + 10), fill=(120, 126, 136), outline=INK, width=7); c = w // 2
    g = _avion(); im.paste(g, (int((t * 130) % (w + 300)) - 280, 10), g)
    d.polygon([(34, 196), (c, 146), (w - 34, 196)], fill=(212, 218, 226), outline=INK, width=7); d.rectangle((50, 192, w - 50, 380), fill=(236, 238, 242), outline=INK, width=7); d.line((c, 152, c, 470), fill=RED, width=8)
    for x, f, n in (((50 + c) // 2, "ch", "SUIZA"), ((w - 50 + c) // 2, "fr", "FRANCIA")):
        fl = _flag(f, 66, 44); im.paste(fl, (x - 33, 210), fl if fl.mode == "RGBA" else None); d.rectangle((x - 33, 210, x + 33, 254), outline=INK, width=4); a = 26 * ease((math.sin(t * 1.6) + .3) / .8)
        d.rectangle((x - 52, 272, x + 52, 378), fill=(74, 92, 112), outline=INK, width=6); [d.rectangle((x + min(0, k) * 48 + k * a, 278, x + max(0, k) * 48 + k * a, 376), fill=(166, 208, 226), outline=INK, width=4) for k in (-1, 1)]; tag(im, x, 412, n, 1); d = ImageDraw.Draw(im)
    if it.get("text"): tag(im, c, 456, it["text"], ease((t - .5) / .3))
    return im


es.SC.update(isla79=isla79, mesa79=mesa79, billete79=billete79, recibo79=recibo79, aero79=aero79)
