"""Vigesimosexta tanda de escenas dibujadas para el motor v7; se registran solas en escenas.SC.

quiniela   boleto de fútbol que se rellena solo, con su sello         {"who", "sello", "text"}
premio     dos billetes: lo que se cuenta y lo que cobró              {"a", "b", "ta", "tb", "text"}
fantasma   isla en mitad del mar que se borra                         {"borra": bool, "barco": bool, "who", "text"}
mapa_viejo mapa antiguo con la isla marcada                           {"titulo", "sub", "quita": bool, "text"}
nauru      isla del Pacífico: mina rica o desierto de piedra          {"rica": bool, "who", "text"}
"""
import functools, math
from PIL import Image, ImageDraw

import escenas as es
import munecos as mu
from engine3 import F, ease, RED
from escenas import INK, S, grad, tag
from escenas6 import _tr


def quiniela(it, t, w, h):
    im = grad(w, h, (60, 116, 78), (40, 84, 58)).copy(); d = ImageDraw.Draw(im)
    for i in range(0, w, 140): d.rectangle((i, 0, i + 70, h), fill=(54, 106, 72))
    d.rounded_rectangle((338, 22, 800, 486), 12, fill=(250, 244, 226), outline=INK, width=8); d.rectangle((342, 26, 796, 82), fill=(206, 52, 50)); d.text((569, 54), "QUINIELA", font=F(36, "Black"), fill="white", anchor="mm")
    res = (0, 0, 1, 0, 2, 0, 1, 0, 2, 0)
    for i in range(10):
        y = 108 + i * 37; d.rounded_rectangle((366, y - 9, 366 + 130 + i * 37 % 50, y + 7), 5, fill=(196, 188, 168)); d.rounded_rectangle((556, y - 9, 600 + i * 29 % 36, y + 7), 5, fill=(196, 188, 168))
        for c, s in enumerate("1X2"):
            x = 668 + c * 44; d.rectangle((x - 17, y - 16, x + 17, y + 16), fill=(255, 253, 246), outline=(120, 112, 100), width=3); d.text((x, y), s, font=F(20, "Black"), fill=(160, 152, 138), anchor="mm")
        k = ease((t - .4 - i * .22) / .16); x = 668 + res[i] * 44
        if k > 0: d.line((x - 14, y - 13, x - 14 + 28 * k, y - 13 + 26 * k), fill=(36, 74, 160), width=7); d.line((x + 14, y - 13, x + 14 - 28 * k, y - 13 + 26 * k), fill=(36, 74, 160), width=7)
    if it.get("sello"):
        k = ease((t - 2.8) / .25)
        if k > 0:
            f = F(44, "Black"); l = Image.new("RGBA", (400, 90)); e = ImageDraw.Draw(l); b = e.textbbox((200, 45), it["sello"], font=f, anchor="mm"); e.rounded_rectangle((b[0] - 16, 6, b[2] + 16, 84), 10, fill=(250, 244, 226, 235), outline=RED, width=7); e.text((200, 45), it["sello"], font=f, fill=RED, anchor="mm")
            z = 1 + .6 * (1 - k); l = l.resize((int(400 * z), int(90 * z))).rotate(9, expand=True, resample=Image.BICUBIC); im.paste(l, (520 - l.width // 2, 290 - l.height // 2), l)
    mu.draw(im, it.get("who", "franco_mayor"), 168, h, h * .88, t + .3, gest=it.get("gest", "explica"), talk=t % 3 < 1.6, seed=2)
    if it.get("text"): tag(im, 170, 40, it["text"], ease((t - .5) / .3))
    return im


def premio(it, t, w, h):
    im = grad(w, h, (74, 62, 96), (46, 40, 66)).copy(); d = ImageDraw.Draw(im); d.rectangle((-5, 400, w + 5, h + 5), fill=(112, 76, 54), outline=INK, width=7)
    for cx, tt, v, col, k0, n in ((210, it.get("ta", "LO QUE SE CUENTA"), it.get("a", "900.333"), (150, 150, 160), .3, 9), (630, it.get("tb", "LO QUE COBRÓ"), it.get("b", "2.848"), (52, 150, 92), 1.6, 1)):
        d.rounded_rectangle((cx - 188, 24, cx + 188, 80), 9, fill=(250, 246, 232), outline=INK, width=5); d.text((cx, 52), tt, font=F(28, "Black"), fill=INK, anchor="mm"); k = ease((t - k0) / .5)
        for i in range(int(n * k + .99)):
            y = 372 - i * 17; x = cx + (i * 7 % 5 - 2) * 3; d.rounded_rectangle((x - 104, y, x + 104, y + 32), 5, fill=(176, 206, 170) if col[1] == 150 and n > 1 else (232, 206, 150), outline=INK, width=4); d.rectangle((x - 16, y, x + 16, y + 32), fill=(250, 246, 232), outline=INK, width=3)
        if k > 0: s = v + " pts"; f = F(int(50 * (1.4 - .4 * k)), "Black"); b = d.textbbox((cx, 150), s, font=f, anchor="mm"); d.rounded_rectangle((b[0] - 16, b[1] - 12, b[2] + 16, b[3] + 12), 12, fill=col, outline=INK, width=6); d.text((cx, 150), s, font=f, fill="white", anchor="mm")
        if n > 1 and t > 2.6: d.line((cx - 150, 150, cx - 150 + 300 * ease((t - 2.6) / .35), 150), fill=RED, width=13)
    d.line((420, 20, 420, 396), fill=(250, 246, 232), width=5)
    if it.get("text"): tag(im, w // 2, 446, it["text"], ease((t - 1.8) / .3))
    return im


def _mar(d, w, h, y0, t):
    for r in range(6):
        y = y0 + 16 + r * r * 7
        for i in range(-1, 9): x = i * 118 + r * 47 % 118 + 12 * math.sin(t * 1.4 + r); d.arc((x, y, x + 54 + r * 5, y + 16 + r * 2), 200, 340, fill=(196, 232, 240), width=4)


@functools.lru_cache(None)
def _isla(w, h):
    def f(d, s):
        p, R, E = _tr(s, d); p([(250, 330), (300, 290), (380, 268), (470, 274), (560, 300), (610, 330)], (240, 212, 150), 7); p([(320, 286), (380, 226), (450, 206), (520, 240), (560, 298), (440, 276)], (104, 160, 88), 7)
        for x, y, a in ((366, 262, -12), (500, 268, 14)):
            d.line((x * s, y * s, (x + a) * s, (y - 104) * s), fill=INK, width=17 * s); d.line((x * s, y * s, (x + a) * s, (y - 104) * s), fill=(166, 118, 76), width=9 * s)
            for q in (-160, -125, -90, -55, -20): r = math.radians(q); p([(x + a, y - 104), (x + a + 40 * math.cos(r), y - 122 + 34 * math.sin(r)), (x + a + 66 * math.cos(r), y - 88 + 26 * math.sin(r))], (70, 142, 82), 4)
    return S(w, h, f)


def fantasma(it, t, w, h):
    im = grad(w, h, (130, 198, 232), (232, 244, 244)).copy(); d = ImageDraw.Draw(im); d.rectangle((0, 316, w, h), fill=(48, 138, 176)); k = 1 - ease((t - 1.1) / 1.6) if it.get("borra") else 0 if it.get("barco") else 1
    if k > 0: l = _isla(w, h).copy(); l.putalpha(l.getchannel("A").point(lambda v: int(v * k))); im.paste(l, (0, int(26 * (1 - k))), l); d = ImageDraw.Draw(im)
    if k < 1:
        for i in range(24): a = i * math.pi / 12; r = ease((t - 1.1) / 1.6) if it.get("borra") else 1; x, y = 430 + 184 * math.cos(a), 306 + 54 * math.sin(a); d.line((x, y, x + 20 * math.cos(a + 1.6), y + 7 * math.sin(a + 1.6)), fill=(250, 250, 250) if r > .4 else (190, 226, 238), width=5)
        if t > 2.2 or it.get("barco"): d.text((430, 306), "?", font=F(84, "Black"), fill="white", stroke_width=6, stroke_fill=INK, anchor="mm")
    d.rectangle((0, 352, w, h), fill=(48, 138, 176)); _mar(d, w, h, 326, t)
    if it.get("barco"):
        X = 880 - 270 * ease(t / 2.6); b = 4 * math.sin(t * 2)
        d.polygon([(X - 150, 372 + b), (X + 150, 372 + b), (X + 122, 436 + b), (X - 108, 436 + b)], fill=(36, 74, 128)); d.line([(X - 150, 372 + b), (X + 150, 372 + b), (X + 122, 436 + b), (X - 108, 436 + b), (X - 150, 372 + b)], fill=INK, width=8, joint="curve")
        d.rectangle((X - 50, 306 + b, X + 104, 372 + b), fill=(246, 246, 240), outline=INK, width=7); d.rectangle((X - 26, 262 + b, X + 48, 306 + b), fill=(246, 246, 240), outline=INK, width=7); d.rectangle((X + 62, 268 + b, X + 88, 306 + b), fill=(214, 170, 64), outline=INK, width=6)
        for i in range(4): d.ellipse((X - 34 + i * 34, 326 + b, X - 14 + i * 34, 346 + b), fill=(120, 180, 210), outline=INK, width=4)
        d.rectangle((X - 16, 274 + b, X + 38, 292 + b), fill=(120, 180, 210), outline=INK, width=4)
        for i in range(3): r = 26 + ((t * 40 + i * 34) % 102); d.arc((X - 60 - r, 446 - r * .5, X - 60 + r, 446 + r * .5), 20, 160, fill=(250, 240, 170), width=5)
    if it.get("who"): mu.draw(im, it["who"], 150, h, h * .8, t + .3, gest=it.get("gest", "explica"), talk=t % 3 < 1.6, seed=3)
    if it.get("text"): tag(im, w // 2, 42, it["text"], ease((t - .5) / .3))
    return im


def mapa_viejo(it, t, w, h):
    im = grad(w, h, (96, 66, 46), (66, 44, 32)).copy(); d = ImageDraw.Draw(im); d.rectangle((40, 24, 800, 482), fill=(234, 210, 160), outline=INK, width=8); d.rectangle((58, 42, 782, 464), outline=(160, 120, 74), width=4)
    for i in range(12): a = i * math.pi / 6; d.line((300, 210, 300 + 700 * math.cos(a), 210 + 700 * math.sin(a)), fill=(218, 190, 138), width=2)
    d.rectangle((0, 482, w, h), fill=(66, 44, 32)); d.rectangle((0, 0, w, 22), fill=(94, 64, 45)); d.rectangle((802, 0, w, h), fill=(80, 54, 40)); d.rectangle((0, 0, 38, h), fill=(80, 54, 40)); d.rectangle((40, 24, 800, 482), outline=INK, width=8)
    Y = [(780, 462), (500, 462), (512, 400), (548, 350), (610, 318), (690, 306), (780, 322)]; d.polygon(Y, fill=(206, 172, 112)); d.line(Y[1:], fill=INK, width=6, joint="curve"); d.text((672, 396), "YUCATÁN", font=F(30, "Black"), fill=(110, 76, 46), anchor="mm")
    G = [(60, 462), (60, 60), (150, 60), (128, 140), (120, 240), (150, 340), (216, 412), (320, 440), (330, 462)]; d.polygon(G, fill=(206, 172, 112)); d.line(G[2:], fill=INK, width=6, joint="curve")
    d.text((420, 92), it.get("titulo", "GOLFO DE MÉXICO"), font=F(34, "Black"), fill=(110, 76, 46), anchor="mm")
    if it.get("sub"): d.text((420, 132), it["sub"], font=F(24, "Bold"), fill=(140, 100, 62), anchor="mm")
    k = ease((t - .5) / .4); g = ease((t - 2) / .5) if it.get("quita") else 0
    if k > 0:
        if g < 1: r = 17 * k * (1 - g); d.ellipse((400 - r * 1.3, 252 - r, 400 + r * 1.3, 252 + r), fill=(190, 84, 52), outline=INK, width=4)
        d.text((400, 298), "BERMEJA", font=F(30, "Black"), fill=RED, anchor="mm"); r = 50 + 5 * math.sin(t * 4); d.ellipse((400 - r, 252 - r * .72, 400 + r, 252 + r * .72), outline=RED, width=6)
        if g > 0: d.line((310, 298, 310 + 180 * g, 298), fill=INK, width=8)
    if it.get("text"): tag(im, 420, 436, it["text"], ease((t - .8) / .3))
    return im


@functools.lru_cache(None)
def _nauru(w, h, rica):
    im = grad(w, h, (112, 192, 232) if rica else (196, 200, 200), (236, 246, 240) if rica else (232, 222, 204)).copy()

    def f(d, s):
        p, R, E = _tr(s, d); R(-10, 262, w + 10, 306, (52, 148, 186), 5); p([(-10, 330), (120, 292), (420, 280), (700, 290), (w + 10, 320), (w + 10, h + 10), (-10, h + 10)], (232, 210, 160) if rica else (206, 196, 176), 7)
        if rica:
            p([(500, 330), (560, 222), (640, 176), (730, 214), (800, 330)], (246, 236, 208), 7); p([(560, 262), (640, 214), (742, 262)], (226, 212, 176), 0); R(420, 200, 446, 330, (150, 156, 168), 6); R(430, 196, 600, 216, (150, 156, 168), 6)
            for x in (40, 330): d.line((x * s, 316 * s, (x + 14) * s, 186 * s), fill=INK, width=18 * s); d.line((x * s, 316 * s, (x + 14) * s, 186 * s), fill=(166, 118, 76), width=10 * s); [p([(x + 14, 186), (x + 14 + 44 * math.cos(math.radians(q)), 168 + 36 * math.sin(math.radians(q))), (x + 14 + 74 * math.cos(math.radians(q)), 204 + 26 * math.sin(math.radians(q)))], (70, 142, 82), 4) for q in (-165, -130, -90, -50, -15)]
        else:
            for i in range(17): x = i * 54 - 10; k = 74 + i * 53 % 88; y = 372 + i * 31 % 52; p([(x - 26, y), (x - 15, y - k * .7), (x - 4, y - k), (x + 10, y - k * .84), (x + 26, y)], (178 - i % 3 * 12, 172 - i % 3 * 12, 160 - i % 3 * 12), 6)
            for i in range(9): x = i * 100 + 24; k = 58 + i * 37 % 40; p([(x - 30, h + 6), (x - 14, h - k), (x + 4, h - k - 14), (x + 30, h + 6)], (150, 144, 134), 6)
    l = S(w, h, f); im.paste(l, (0, 0), l); return im


def nauru(it, t, w, h):
    R = bool(it.get("rica")); im = _nauru(w, h, R).copy(); d = ImageDraw.Draw(im)
    if R:
        a = .25 * math.sin(t * 2.2); x, y = 676, 392; d.rounded_rectangle((x - 60, y + 22, x + 74, y + 58), 17, fill=(60, 60, 68), outline=INK, width=7); d.rounded_rectangle((x - 46, y - 44, x + 58, y + 24), 8, fill=(246, 184, 54), outline=INK, width=7); d.rectangle((x - 34, y - 32, x + 6, y), fill=(150, 200, 220), outline=INK, width=5)
        q = (x - 40, y - 10); m = (x - 104, y - 84 + 40 * a); e = (x - 154, y - 8 + 60 * a)
        for u, v in ((q, m), (m, e)): d.line((*u, *v), fill=INK, width=23)
        for u, v in ((q, m), (m, e)): d.line((*u, *v), fill=(246, 184, 54), width=12)
        d.polygon([(e[0] - 26, e[1]), (e[0] + 18, e[1]), (e[0] + 10, e[1] + 34), (e[0] - 18, e[1] + 34)], fill=(110, 112, 122), outline=INK)
        for i in range(8): z = (t * .55 + i / 8) % 1; X, Y = 380 + i * 52, 60 + 300 * z; r = 17; c = abs(math.cos(t * 4 + i)); d.ellipse((X - r * c - 2, Y - r, X + r * c + 2, Y + r), fill=(250, 208, 84), outline=INK, width=4)
    mu.draw(im, it.get("who", "nauruano"), 200, h, h * .84, t + .3, gest=it.get("gest", "brazos" if R else "duda"), talk=t % 3 < 1.6, seed=5)
    if it.get("text"): tag(im, 560, 42, it["text"], ease((t - .5) / .3))
    return im


es.SC.update(quiniela=quiniela, premio=premio, fantasma=fantasma, mapa_viejo=mapa_viejo, nauru=nauru)
