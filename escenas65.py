"""Sexagésima quinta tanda de escenas dibujadas para el motor v7; se registran solas en escenas.SC.

avenida65   avenida enorme y vacía con el parlamento al fondo y, si acaso, un cochecito      {"noche": bool, "camiones": bool, "text"}
peseta65    peseta con un personaje dentro y la leyenda alrededor; se puede retirar          {"who", "valor", "retira": seg, "text"}
quirofano   lámpara de quirófano, monitor con pulso y un corazón latiendo                    {"who", "text"}
"""
import functools, math
from PIL import Image, ImageDraw

import escenas as es
import munecos as mu
from engine3 import F, ease, RED
from escenas import INK, S, grad, tag
from escenas6 import _tr


@functools.lru_cache(None)
def _aven(w, h, noche):
    im = grad(w, h, *(((26, 34, 74), (74, 72, 116)) if noche else ((120, 184, 226), (246, 226, 188)))).copy()

    def f(d, s):
        p, R, E = _tr(s, d); g = (56, 84, 74) if noche else (122, 178, 100); R(-10, 196, w + 10, h + 10, g, 7); c = (176, 160, 140) if noche else (244, 230, 198); t = (128, 72, 66) if noche else (190, 88, 62)
        R(250, 140, 550, 200, c, 6)
        for x, y, q in ((300, 118, 52), (400, 78, 80), (500, 118, 52)): p([(x - q, 144), (x - q * .5, y + 16), (x, y - 26), (x + q * .5, y + 16), (x + q, 144)], t, 6)
        for x in range(270, 540, 36): R(x, 156, x + 14, 198, (110, 100, 96) if noche else (180, 156, 120), 3)
        p([(330, 200), (470, 200), (w + 160, h + 10), (-160, h + 10)], (72, 74, 88) if noche else (128, 130, 140), 7)
        for i in range(-9, 10):
            if i: d.line([v * s for v in (400 + i * 7, 202, 400 + i * 56, h + 10)], fill=(214, 214, 220), width=int(3 * s))
        d.line([v * s for v in (400, 202, 400, h + 10)], fill=(236, 190, 74), width=int(8 * s))
        for x, y, r in ((60, 250, 30), (150, 214, 18), (740, 250, 30), (656, 214, 18)): R(x - 4, y, x + 4, y + r * 1.5, (106, 76, 54), 3); E(x, y, r, r, (60, 128, 84) if not noche else (38, 76, 66), 5)
    l = S(w, h, f); im.paste(l, (0, 0), l); return im


@functools.lru_cache(None)
def _camion65(k):
    def f(d, s):
        p, R, E = _tr(s, d); R(10, 20, 110, 112, (92, 112, 74), 7); R(22, 6, 98, 40, (118, 138, 92), 6); R(24, 48, 96, 76, (60, 72, 66), 5); E(26, 94, 9, 9, (255, 240, 170), 4); E(94, 94, 9, 9, (255, 240, 170), 4); R(14, 110, 36, 128, INK, 0); R(84, 110, 106, 128, INK, 0)
    g = S(120, 132, f); return g.resize((max(1, int(120 * k)), max(1, int(132 * k))))


def avenida65(it, t, w, h):
    im = _aven(w, h, bool(it.get("noche"))).copy(); d = ImageDraw.Draw(im)
    if it.get("camiones"):
        L = []
        for i in range(12): q = (t * .14 + i / 12) % 1; L.append((q, i % 3 - 1))
        for q, c in sorted(L): k = .16 + .8 * q; y = 204 + 250 * q ** 1.4; x = 400 + c * (34 + 210 * q); g = _camion65(round(k, 2)); im.paste(g, (int(x - g.width / 2), int(y - g.height * .6)), g)
    else: q = (t * .12 + .25) % 1; y = 206 + 250 * q ** 1.4; x = 400 + 26 + 150 * q; k = .15 + .75 * q; d.rounded_rectangle((x - 34 * k, y - 26 * k, x + 34 * k, y + 14 * k), 6, fill=(214, 60, 54), outline=INK, width=max(2, int(6 * k))); d.rounded_rectangle((x - 22 * k, y - 46 * k, x + 22 * k, y - 22 * k), 4, fill=(190, 224, 238), outline=INK, width=max(2, int(5 * k)))
    if it.get("text"): tag(im, w // 2, 32, it["text"], ease((t - .5) / .3))
    return im


@functools.lru_cache(None)
def _peseta(who, valor):
    N = 440; z = Image.new("RGBA", (N, N)); d = ImageDraw.Draw(z); d.ellipse((6, 6, N - 6, N - 6), fill=(206, 164, 84), outline=INK, width=9); d.ellipse((26, 26, N - 26, N - 26), outline=(150, 112, 50), width=5); d.ellipse((78, 78, N - 78, N - 78), fill=(222, 184, 104), outline=(150, 112, 50), width=5)
    c = Image.new("RGBA", (N, N), (0, 0, 0, 0)); mu.draw(c, who, N // 2, 450, 380, 3.0, gest="quieto", talk=False, seed=2); g = c.convert("LA").convert("RGBA"); tint = Image.new("RGBA", (N, N), (206, 156, 70, 255)); g = Image.blend(g, Image.composite(tint, g, c.getchannel("A")), .52); m = Image.new("L", (N, N), 0); ImageDraw.Draw(m).ellipse((82, 82, N - 82, N - 82), fill=255)
    z.paste(g, (0, 0), Image.composite(c.getchannel("A"), Image.new("L", (N, N), 0), m)); s = "CAUDILLO DE ESPAÑA POR LA G. DE DIOS"; f = F(29, "Black")
    for i, ch in enumerate(s):
        a = -218 + 256 * i / (len(s) - 1); r = math.radians(a); q = Image.new("RGBA", (44, 44)); ImageDraw.Draw(q).text((22, 22), ch, font=f, fill=INK, anchor="mm"); q = q.rotate(-a - 90, resample=Image.BICUBIC); z.alpha_composite(q, (int(N / 2 + 168 * math.cos(r) - 22), int(N / 2 + 168 * math.sin(r) - 22)))
    d = ImageDraw.Draw(z); d.text((N / 2, N - 50), valor, font=F(34, "Black"), fill=INK, anchor="mm"); return z


def peseta65(it, t, w, h):
    im = grad(w, h, (58, 92, 104), (34, 56, 70)).copy(); z = _peseta(it.get("who", "franco_mayor"), it.get("valor", "1947")); r = it.get("retira"); k = 0 if r is None else ease((t - r) / .5); e = min(1, .2 + ease(t / .45)); s = max(.06, abs(math.cos((1 - e) * 3.1))); g = z.resize((max(2, int(440 * s)), 440)).rotate(3 * math.sin(t * 1.3), resample=Image.BICUBIC, expand=True); im.paste(g, (int(400 - g.width / 2), int(232 - g.height / 2)), g)
    if k > 0: q = Image.new("RGBA", (430, 110)); d = ImageDraw.Draw(q); d.rounded_rectangle((5, 5, 425, 105), 14, fill=(252, 248, 236), outline=RED, width=10); d.text((215, 54), it.get("sello", "RETIRADA"), font=F(62, "Black"), fill=RED, anchor="mm"); m = 1.6 - .6 * k; q = q.resize((int(430 * m), int(110 * m))).rotate(-10, expand=True, resample=Image.BICUBIC); im.paste(q, (int(400 - q.width / 2), int(300 - q.height / 2)), q)
    if it.get("text"): tag(im, w // 2, 462, it["text"], ease((t - .5) / .3))
    return im


@functools.lru_cache(None)
def _quir(w, h):
    im = grad(w, h, (176, 214, 214), (128, 176, 180)).copy()

    def f(d, s):
        p, R, E = _tr(s, d)
        for x in range(0, w, 80): d.line([v * s for v in (x, 0, x, 400)], fill=(150, 196, 198), width=int(3 * s))
        for y in range(40, 400, 80): d.line([v * s for v in (0, y, w, y)], fill=(150, 196, 198), width=int(3 * s))
        R(-10, 396, w + 10, h + 10, (96, 140, 146), 8); R(470, 0, 486, 60, (150, 156, 168), 6); p([(392, 116), (430, 56), (526, 56), (564, 116)], (232, 236, 242), 8)
        for x in (420, 478, 536): E(x, 116, 21, 13, (255, 248, 206), 5)
        R(600, 170, 780, 312, (62, 66, 78), 8); R(616, 186, 764, 296, (16, 40, 36), 5); R(676, 312, 704, 398, (110, 116, 128), 6)
    l = S(w, h, f); im.paste(l, (0, 0), l); return im


def quirofano(it, t, w, h):
    im = _quir(w, h).copy(); d = ImageDraw.Draw(im); L = []
    for i in range(74): x = 618 + i * 2; u = (i / 74 * 2 - t * .9) % 1; L.append((x, 242 - (46 * math.exp(-((u - .5) / .03) ** 2) - 18 * math.exp(-((u - .58) / .03) ** 2))))
    d.line(L, fill=(96, 236, 140), width=5, joint="curve"); b = 1 + .09 * max(0, math.sin(t * 6.2)) ** 3; X, Y, r = 478, 262, 62 * b
    P = [(X + r * 1.05 * math.sin(a) ** 3, Y - r * (.92 * math.cos(a) - .36 * math.cos(2 * a) - .14 * math.cos(3 * a) - .05 * math.cos(4 * a))) for a in [i * math.pi / 30 for i in range(60)]]
    d.polygon(P, fill=(220, 54, 62)); d.line(P + P[:2], fill=INK, width=9, joint="curve"); d.arc((X - r * .72, Y - r * .72, X - r * .1, Y - r * .1), 180, 280, fill=(250, 170, 170), width=8)
    if it.get("who"): c = Image.new("RGBA", (w, h), (0, 0, 0, 0)); mu.draw(c, it["who"], 190, h + 40, 440, t, gest=it.get("gest", "explica"), talk=True, seed=3); im.paste(c, (0, 0), c)
    if it.get("text"): tag(im, w // 2 + 110, 440, it["text"], ease((t - .5) / .3))
    return im


es.SC.update(avenida65=avenida65, peseta65=peseta65, quirofano=quirofano)
