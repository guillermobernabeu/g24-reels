"""Nonagésima novena tanda de escenas dibujadas para el motor v7; se registran solas en escenas.SC.

husos99     tira de China con cinco relojes; con «una», todos marcan la misma hora          {"una": bool, "text"}
manana99    dormitorio a oscuras con un reloj que marca las diez y el sol aún sin salir     {"text"}
pantalla99  mapa en una pantalla: la raya cambia de sitio y una isla cambia de color        {"arregla": bool, "text"}
draga99     draga en un río de selva sacando barro                                          {"text"}
"""
import functools, math
from PIL import Image, ImageDraw

import escenas as es
from engine3 import F, ease, RED
from escenas import INK, S, grad, tag


def _reloj(d, x, y, r, hh, mm, c=(255, 252, 244)):
    d.ellipse((x - r, y - r, x + r, y + r), fill=c, outline=INK, width=max(4, int(r * .13))); [d.line((x + r * .72 * math.sin(a), y - r * .72 * math.cos(a), x + r * .84 * math.sin(a), y - r * .84 * math.cos(a)), fill=INK, width=4) for a in (i * math.pi / 6 for i in range(12))]
    a = 2 * math.pi * (hh % 12 + mm / 60) / 12; d.line((x, y, x + r * .46 * math.sin(a), y - r * .46 * math.cos(a)), fill=INK, width=max(6, int(r * .15))); a = 2 * math.pi * mm / 60; d.line((x, y, x + r * .7 * math.sin(a), y - r * .7 * math.cos(a)), fill=RED, width=max(4, int(r * .09))); d.ellipse((x - 6, y - 6, x + 6, y + 6), fill=INK)


def husos99(it, t, w, h):
    U = bool(it.get("una")); k = ease((t - 1.0) / .8) if U else 0; im = grad(w, h, (176, 214, 232), (232, 238, 226)).copy(); d = ImageDraw.Draw(im); C = ((250, 200, 110), (246, 176, 104), (236, 146, 100), (222, 116, 96), (206, 84, 84))
    for i in range(5):
        x = 24 + i * 159; c = tuple(int(a + (b - a) * k) for a, b in zip(C[i], (206, 70, 66))); top = 150 + 24 * math.sin(i * 1.7); d.polygon([(x, 180 + 20 * math.sin(i * 2)), (x + 60, top), (x + 159, 180 + 20 * math.sin(i * 2 + 2)), (x + 159, 400 - 16 * math.sin(i * 3 + 3)), (x + 70, 420), (x, 400 - 16 * math.sin(i * 3))], fill=c); d.line((x, 180 + 20 * math.sin(i * 2), x + 60, top, x + 159, 180 + 20 * math.sin(i * 2 + 2)), fill=INK, width=8, joint="curve"); d.line((x, 400 - 16 * math.sin(i * 3), x + 70, 420, x + 159, 400 - 16 * math.sin(i * 3 + 3)), fill=INK, width=8, joint="curve")
        if i and k < 1: [d.line((x, y, x, y + 14), fill=INK, width=5) for y in range(196, 392, 28)]
    d.line((24, 180, 24, 400), fill=INK, width=8); d.line((819, 188, 819, 392), fill=INK, width=8)
    for i in range(5): x = 104 + i * 159; H = 8 + i + (4 - i) * k; _reloj(d, x, 274, 62 + (5 * math.sin(t * 6) if .9 < t < 2 and U else 0), int(H), (H % 1) * 60)
    d.ellipse((730, 20, 812, 102), fill=(255, 214, 96), outline=INK, width=6)
    if U and k > .9: tag(im, 422, 78, "La misma hora para todos", ease((t - 1.9) / .3))
    if it.get("text"): tag(im, w // 2, 456, it["text"], ease((t - .5) / .3))
    return im


def manana99(it, t, w, h):
    im = grad(w, h, (62, 58, 92), (46, 42, 72)).copy(); d = ImageDraw.Draw(im); d.rectangle((70, 40, 370, 270), fill=(28, 30, 62), outline=INK, width=10); k = ease((t - 1.5) / 3); [d.ellipse((x - 3, y - 3, x + 3, y + 3), fill=(250, 244, 214)) for x, y in ((110, 80), (170, 120), (240, 70), (320, 100), (290, 150), (130, 170))]; r = 40; Y = 300 - 40 * k
    g = Image.new("RGB", (280, 210), (28, 30, 62)); q = ImageDraw.Draw(g); [q.ellipse((140 - R, 210 + 60 - 40 * k - R, 140 + R, 210 + 60 - 40 * k + R), fill=c) for R, c in ((150, (70, 52, 84)), (110, (120, 70, 84)), (72, (240, 160, 80)))]; [q.ellipse((x - 3, y - 3, x + 3, y + 3), fill=(250, 244, 214)) for x, y in ((30, 30), (90, 60), (160, 24), (240, 50))]; q.polygon([(0, 210), (0, 170), (70, 130), (130, 176), (200, 120), (280, 168), (280, 210)], fill=(30, 28, 44)); im.paste(g, (80, 50)); d = ImageDraw.Draw(im); d.line((220, 44, 220, 266), fill=INK, width=9); d.rectangle((58, 262, 382, 284), fill=(120, 84, 64), outline=INK, width=6)
    _reloj(d, 640, 150, 104, 10, 0); d.rectangle((-5, 420, w + 5, h + 5), fill=(74, 54, 60), outline=INK, width=6); d.rounded_rectangle((60, 340, 700, 446), 24, fill=(122, 86, 66), outline=INK, width=8); d.rounded_rectangle((80, 300, 230, 372), 26, fill=(236, 234, 242), outline=INK, width=7); d.ellipse((150, 286, 226, 362), fill=(238, 194, 158), outline=INK, width=6); d.pieslice((146, 280, 230, 364), 150, 330, fill=(40, 34, 40), outline=INK, width=5); [d.arc((x, 322, x + 16, 334), 0, 180, fill=INK, width=4) for x in (176, 200)]; b = 6 * math.sin(t * 2); d.polygon([(216, 356), (330, 304 - b), (560, 300 - b), (690, 344), (690, 420), (216, 420)], fill=(88, 120, 172)); d.line((216, 420, 216, 356, 330, 304 - b, 560, 300 - b, 690, 344, 690, 420), fill=INK, width=7, joint="curve")
    for i in range(3): u = (t * .5 + i / 3) % 1; d.text((236 + 70 * u, 280 - 90 * u), "Z", font=F(int(24 + 26 * u), "Black"), fill=(236, 234, 250), anchor="mm")
    if it.get("text"): tag(im, w // 2, 464, it["text"], ease((t - .5) / .3))
    return im


def pantalla99(it, t, w, h):
    im = grad(w, h, (208, 214, 226), (180, 188, 206)).copy(); d = ImageDraw.Draw(im); d.rounded_rectangle((60, 14, 780, 430), 22, fill=(52, 54, 68), outline=INK, width=8); d.rectangle((380, 430, 460, 462), fill=(110, 114, 130), outline=INK, width=6); d.rectangle((300, 458, 540, 478), fill=(110, 114, 130), outline=INK, width=6)
    k = ease((t - 1.0) / .9); k = 1 - k if it.get("arregla") else k; N, C, A = (240, 226, 180), (196, 222, 178), (150, 200, 226); g = Image.new("RGB", (680, 376), N); q = ImageDraw.Draw(g); q.polygon([(560, -5), (600, 90), (590, 200), (640, 300), (690, 380), (690, -5)], fill=A); S1 = [(0, 250), (120, 214), (230, 226), (330, 170), (430, 120), (520, 66), (572, 30)]; S2 = [(0, 250), (120, 214), (230, 226), (330, 200), (430, 214), (520, 200), (590, 196)]; q.polygon(S1 + [(600, 90), (590, 200), (640, 300), (690, 380), (0, 380)], fill=C); isla = S1[3:] + [(600, 90), (590, 196), (520, 200), (430, 214), (330, 200)]
    q.polygon(isla, fill=tuple(int(a + (b - a) * k) for a, b in zip(C, N))); q.polygon([(600, 86), (692, 60), (692, 376), (640, 300), (592, 200)], fill=A); q.line(S1, fill=(110, 176, 214), width=15, joint="curve"); q.line(S2[3:], fill=(110, 176, 214), width=9, joint="curve"); L = [(a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k) for a, b in zip(S1, S2)]
    for (x0, y0), (x1, y1) in zip(L, L[1:]): n = 7; [q.line((x0 + (x1 - x0) * i / n, y0 + (y1 - y0) * i / n, x0 + (x1 - x0) * (i + .55) / n, y0 + (y1 - y0) * (i + .55) / n), fill=(52, 44, 60), width=7) for i in range(n)]
    q.text((170, 110), "NICARAGUA", font=F(32, "Black"), fill=INK, anchor="mm"); q.text((250, 306), "COSTA RICA", font=F(32, "Black"), fill=INK, anchor="mm"); q.text((464, 158), "ISLA", font=F(22, "Black"), fill=RED, anchor="mm"); q.rounded_rectangle((16, 14, 330, 56), 18, fill=(255, 255, 255), outline=INK, width=4); q.ellipse((28, 24, 48, 44), outline=(110, 114, 130), width=5); q.line((45, 41, 54, 50), fill=(110, 114, 130), width=5); q.text((66, 35), "¿de quién es esta isla?", font=F(19, "Bold"), fill=(90, 94, 110), anchor="lm"); im.paste(g, (80, 34)); d = ImageDraw.Draw(im); d.rectangle((80, 34, 760, 410), outline=INK, width=5)
    x, y = 560 + 20 * math.sin(t * 1.3), 260 - 60 * k; P = [(0, 0), (0, 44), (11, 34), (20, 54), (30, 49), (21, 30), (36, 29)]; P = [(x + a, y + b) for a, b in P]; d.polygon(P, fill=(255, 255, 255)); d.line(P + P[:1], fill=INK, width=5, joint="curve")
    if it.get("text"): tag(im, w // 2, 462, it["text"], ease((t - .5) / .3))
    return im


def draga99(it, t, w, h):
    im = grad(w, h, (170, 214, 220), (224, 238, 214)).copy(); d = ImageDraw.Draw(im)
    for f, (y, c) in enumerate(((210, (84, 140, 92)), (250, (58, 112, 74)))): [d.ellipse((x - 62, y - 62 - 20 * ((x // 53) % 3), x + 62, y + 70), fill=c, outline=INK, width=6) for x in range(-20 + f * 40, w + 60, 88)]
    d.rectangle((-5, 292, w + 5, h + 5), fill=(136, 122, 84), outline=INK, width=7); [d.arc((X + 12 * math.sin(t * 2 + X), Y, X + 70 + 12 * math.sin(t * 2 + X), Y + 18), 200, 340, fill=(180, 166, 122), width=5) for X, Y in ((40, 320), (640, 330), (90, 430), (400, 440), (700, 420))]; b = 4 * math.sin(t * 2)
    d.polygon([(210, 326 + b), (610, 326 + b), (584, 396 + b), (236, 396 + b)], fill=(226, 150, 50)); d.line((210, 326 + b, 610, 326 + b, 584, 396 + b, 236, 396 + b, 210, 326 + b), fill=INK, width=8, joint="curve"); d.rectangle((250, 234 + b, 372, 326 + b), fill=(250, 246, 234), outline=INK, width=8); d.rectangle((270, 252 + b, 316, 290 + b), fill=(120, 160, 182), outline=INK, width=5); d.rectangle((236, 218 + b, 386, 238 + b), fill=(206, 70, 58), outline=INK, width=6)
    a = .5 + .5 * math.sin(t * 1.6); X, Y = 700, 300 + 70 * (1 - a); d.line((450, 320 + b, 560, 180 + b, X, Y - 40), fill=INK, width=26, joint="curve"); d.line((450, 320 + b, 560, 180 + b, X, Y - 40), fill=(250, 196, 70), width=13, joint="curve"); d.pieslice((X - 46, Y - 66, X + 46, Y + 26), 0, 180, fill=(92, 96, 112), outline=INK, width=7)
    if math.cos(t * 1.6) > 0: d.pieslice((X - 38, Y - 44, X + 38, Y + 4), 180, 360, fill=(112, 84, 54), outline=INK, width=5); [d.ellipse((X + q - 6, Y + 30 + (t * 90 + q * 3) % 60, X + q + 6, Y + 42 + (t * 90 + q * 3) % 60), fill=(112, 84, 54)) for q in (-24, 0, 22)]
    if it.get("text"): tag(im, w // 2, 458, it["text"], ease((t - .5) / .3))
    return im


es.SC.update(husos99=husos99, manana99=manana99, pantalla99=pantalla99, draga99=draga99)
