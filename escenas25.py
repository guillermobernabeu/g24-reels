"""Vigesimoquinta tanda de escenas dibujadas para el motor v7; se registran solas en escenas.SC.

cartilla   cartilla de racionamiento a la que le cortan cupones       {"quita": bool, "text"}
azucar     el mismo kilo a precio oficial y de mercado negro          {"a", "b", "text"}
trigal     granja de trigo australiana con su dueño                   {"who", "tope": bool, "flag": bool, "text"}
escolta    niño en bici con un blindado detrás, entre alambradas      {"who", "solo": bool, "para": bool, "text"}
"""
import functools, math
from PIL import Image, ImageDraw

import escenas as es
import munecos as mu
from engine3 import F, ease, RED
from escenas import INK, S, grad, tag
from escenas2 import _flag, bandera
from escenas6 import _tr


def cartilla(it, t, w, h):
    im = grad(w, h, (128, 92, 66), (92, 64, 48)).copy(); d = ImageDraw.Draw(im)
    for y in range(40, h, 86): d.line((0, y, w, y), fill=(110, 78, 56), width=5)
    d.rounded_rectangle((70, 52, 390, 440), 10, fill=(214, 190, 146), outline=INK, width=8)
    d.text((230, 108), "CARTILLA DE", font=F(32, "Black"), fill=INK, anchor="mm"); d.text((230, 146), "RACIONAMIENTO", font=F(32, "Black"), fill=INK, anchor="mm")
    d.line((110, 176, 350, 176), fill=INK, width=4); d.text((230, 214), "ESPAÑA", font=F(30, "Black"), fill=RED, anchor="mm"); d.text((230, 256), "1939", font=F(44, "Black"), fill=INK, anchor="mm")
    for i in range(3): d.line((110, 310 + i * 38, 350, 310 + i * 38), fill=(150, 126, 92), width=5)
    d.rounded_rectangle((398, 52, 736, 440), 10, fill=(238, 222, 184), outline=INK, width=8)
    names = ("PAN", "ACEITE", "AZÚCAR", "PAN", "ARROZ", "JABÓN", "PAN", "PATATAS", "TABACO"); n = 0
    for i, nm in enumerate(names):
        c, r = i % 3, i // 3; x, y = 414 + c * 104, 70 + r * 120; k = ease((t - .6 - i * .45) / .5) if it.get("quita") or i < 4 else 0
        if k >= 1: d.rectangle((x, y, x + 96, y + 110), fill=(196, 174, 132)); continue
        yy = y + 420 * k * k
        d.rectangle((x, yy, x + 96, yy + 110), fill=(250, 240, 212), outline=INK, width=4); d.text((x + 48, yy + 40), nm, font=F(19, "Black"), fill=INK, anchor="mm"); d.text((x + 48, yy + 78), "1 cupón", font=F(17, "Bold"), fill=(120, 100, 76), anchor="mm")
    j = min(8 if it.get("quita") else 3, max(0, int((t - .6) / .45))); c, r = j % 3, j // 3; sx, sy = 424 + c * 104 + 60, 70 + r * 120 + 96; a = .16 + .24 * abs(math.sin(t * 8))
    for sg in (1, -1):
        q = -math.pi / 2 + sg * a; d.line((sx, sy, sx + 86 * math.cos(q), sy + 86 * math.sin(q)), fill=INK, width=17); d.line((sx, sy, sx + 82 * math.cos(q), sy + 82 * math.sin(q)), fill=(206, 212, 222), width=9)
        ex, ey = sx - 52 * math.cos(q), sy - 52 * math.sin(q); d.line((sx, sy, ex, ey), fill=INK, width=14); d.ellipse((ex - 20, ey - 14, ex + 20, ey + 26), outline=INK, width=16); d.ellipse((ex - 17, ey - 11, ex + 17, ey + 23), outline=(206, 60, 56), width=9)
    if it.get("text"): tag(im, w // 2, 26, it["text"], ease((t - .5) / .3))
    return im


def azucar(it, t, w, h):
    im = grad(w, h, (70, 78, 98), (44, 48, 64)).copy(); d = ImageDraw.Draw(im); d.rectangle((400, 0, w, 392), fill=(34, 34, 46)); d.rectangle((0, 0, 400, 392), fill=(150, 176, 160)); d.rectangle((-5, 390, w + 5, h + 5), fill=(120, 80, 54), outline=INK, width=7); d.line((400, 0, 400, h), fill=INK, width=8)
    for cx, tt, pr, col, dt in ((200, "PRECIO OFICIAL", it.get("a", "1,90"), (40, 120, 80), .3), (605, "ESTRAPERLO", it.get("b", "20"), RED, 1.2)):
        d.rounded_rectangle((cx - 160, 24, cx + 160, 78), 9, fill=(250, 246, 232), outline=INK, width=5); d.text((cx, 51), tt, font=F(29, "Black"), fill=INK, anchor="mm")
        d.polygon([(cx - 84, 392), (cx - 96, 236), (cx - 62, 206), (cx + 62, 206), (cx + 96, 236), (cx + 84, 392)], fill=(248, 244, 232)); d.line([(cx - 84, 392), (cx - 96, 236), (cx - 62, 206), (cx + 62, 206), (cx + 96, 236), (cx + 84, 392), (cx - 84, 392)], fill=INK, width=8, joint="curve"); d.line((cx - 92, 238, cx + 92, 238), fill=INK, width=5)
        d.text((cx, 300), "AZÚCAR", font=F(32, "Black"), fill=(66, 104, 160), anchor="mm"); d.text((cx, 340), "1 kg", font=F(26, "Bold"), fill=INK, anchor="mm")
        k = ease((t - dt) / .35)
        if k > 0: q = 1 + .5 * (1 - k); f = F(int((62 if pr == it.get("b", "20") else 46) * q), "Black"); s = pr + " pts"; b = d.textbbox((cx, 146), s, font=f, anchor="mm"); d.rounded_rectangle((b[0] - 18, b[1] - 12, b[2] + 18, b[3] + 12), 12, fill=col, outline=INK, width=6); d.text((cx, 146), s, font=f, fill="white", anchor="mm")
    if it.get("text"): tag(im, w // 2, 432, it["text"], ease((t - .8) / .3))
    return im


@functools.lru_cache(None)
def _trigal(w, h):
    im = grad(w, h, (108, 176, 226), (246, 226, 180)).copy()

    def f(d, s):
        p, R, E = _tr(s, d); E(690, 80, 42, 42, (255, 226, 120), 5); p([(-10, 262), (180, 244), (420, 258), (640, 240), (w + 10, 256), (w + 10, 320), (-10, 320)], (176, 104, 66), 6)
        R(520, 178, 690, 284, (196, 74, 58), 7); p([(500, 182), (536, 126), (674, 126), (710, 182)], (150, 156, 166), 7); R(580, 216, 632, 284, (120, 44, 40), 5); R(716, 150, 766, 284, (196, 202, 210), 7); E(741, 150, 25, 18, (176, 182, 192), 6)
        R(-10, 282, w + 10, h + 10, (232, 188, 84), 6)
        for r in range(6):
            for i in range(44):
                x, y = i * 19 + r * 7, 318 + r * 32; d.line((x * s, y * s, (x + 2) * s, (y - 26) * s), fill=(196, 146, 52), width=3 * s); E(x + 2, y - 28, 4, 9, (250, 214, 110), 0)
    l = S(w, h, f); im.paste(l, (0, 0), l); return im


def trigal(it, t, w, h):
    im = _trigal(w, h).copy(); d = ImageDraw.Draw(im)
    if it.get("flag"):
        k = ease((t - .3) / .7); d.line((440, 330, 440, 70), fill=INK, width=14); d.line((440, 330, 440, 72), fill=(214, 214, 220), width=7); y = int(210 - 136 * k)
        u = 5 * math.sin(t * 5); q = [(446, y), (600, y + u), (600, y + 94 + u), (446, y + 94)]; d.polygon(q, fill=(250, 250, 246)); d.polygon([(446, y + 32), (600, y + 32 + u), (600, y + 62 + u), (446, y + 62)], fill=(48, 96, 168)); d.line(q + [q[0]], fill=INK, width=5); d.text((523, y + 47 + u / 2), "HUTT", font=F(26, "Black"), fill="white", anchor="mm")
    if it.get("tope"):
        k = ease((t - .8) / .4)
        if k > 0: x = 560; y = 520 - 190 * k; d.rectangle((x - 9, min(h, y + 60), x + 9, h), fill=(130, 92, 62), outline=INK, width=5); d.rounded_rectangle((x - 176, y - 40, x + 176, y + 70), 12, fill=(250, 246, 232), outline=INK, width=7); d.text((x, y - 6), "CUOTA DE TRIGO", font=F(32, "Black"), fill=RED, anchor="mm"); d.text((x, y + 38), "Solo una parte", font=F(27, "Bold"), fill=INK, anchor="mm")
    mu.draw(im, it.get("who", "casley"), 190, h, h * .88, t + .3, gest=it.get("gest", "brazos" if it.get("flag") else "explica"), talk=t % 3 < 1.8, seed=3)
    if it.get("text"): tag(im, 590, 446, it["text"], ease((t - .5) / .3))
    return im


@functools.lru_cache(None)
def _bosque(w, h):
    im = grad(w, h, (168, 196, 214), (222, 226, 214)).copy()

    def f(d, s):
        p, R, E = _tr(s, d)
        for i in range(11): x = 20 + i * 80; k = 60 + i % 3 * 16; R(x - 7, 180, x + 7, 262, (112, 80, 58), 4); p([(x - 46, 200), (x, 200 - k * 2.1), (x + 46, 200)], (66 + i % 2 * 12, 108 + i % 3 * 8, 78), 5)
        R(-10, 258, w + 10, h + 10, (140, 172, 104), 6); R(-10, 330, w + 10, 446, (176, 170, 158), 6)
        for i in range(9): R(i * 100 + 10, 384, i * 100 + 60, 392, (222, 216, 200), 0)
        for y0, y1 in ((226, 300), (448, 500)):
            for i in range(10): R(i * 92 + 4, y0, i * 92 + 14, y1, (100, 92, 88), 4)
            for q in range(3):
                y = y0 + 12 + q * 22; d.line((0, y * s, w * s, y * s), fill=(70, 70, 78), width=3 * s)
                for i in range(42): x = i * 20 + q * 7; d.line(((x - 4) * s, (y - 5) * s, (x + 4) * s, (y + 5) * s), fill=(70, 70, 78), width=2 * s)
    l = S(w, h, f); im.paste(l, (0, 0), l); return im


def _rueda(d, x, y, r, a, llanta=(190, 194, 204)):
    d.ellipse((x - r, y - r, x + r, y + r), outline=INK, width=8)
    for i in range(4): q = a + i * math.pi / 4; d.line((x - r * .8 * math.cos(q), y - r * .8 * math.sin(q), x + r * .8 * math.cos(q), y + r * .8 * math.sin(q)), fill=llanta, width=2)
    d.ellipse((x - 5, y - 5, x + 5, y + 5), fill=INK)


def escolta(it, t, w, h):
    im = _bosque(w, h).copy(); d = ImageDraw.Draw(im); para = bool(it.get("para")); solo = para or bool(it.get("solo")); a = t * 5 if not para else .4; b = 2 * math.sin(t * 9) if not para else 0; X = -160 + 320 * ease(t / 2.2)
    if not solo:
        G = (92, 108, 76); y = b * .7; d.polygon([(X - 150, 400 + y), (X - 132, 324 + y), (X + 80, 318 + y), (X + 146, 366 + y), (X + 140, 404 + y)], fill=G); d.line([(X - 150, 400 + y), (X - 132, 324 + y), (X + 80, 318 + y), (X + 146, 366 + y), (X + 140, 404 + y), (X - 150, 400 + y)], fill=INK, width=8, joint="curve")
        d.rounded_rectangle((X - 70, 268 + y, X + 46, 324 + y), 12, fill=G, outline=INK, width=8); d.line((X + 46, 292 + y, X + 122, 256 + y), fill=INK, width=15); d.line((X + 46, 292 + y, X + 118, 258 + y), fill=(120, 136, 102), width=7); d.rectangle((X + 72, 336 + y, X + 104, 352 + y), fill=(44, 50, 46), outline=INK, width=4)
        im.paste(_flag("gb", 56, 32), (int(X - 58), int(278 + y)))
        for q in (-92, 84): d.ellipse((X + q - 42, 372, X + q + 42, 456), fill=(50, 50, 56), outline=INK, width=7); d.ellipse((X + q - 17, 397, X + q + 17, 431), fill=G, outline=INK, width=5); d.line((X + q, 414, X + q + 16 * math.cos(a), 414 + 16 * math.sin(a)), fill=INK, width=4)
    B = 220 if para else 400 if solo else 540; r = 46; y = 404
    mu.draw(im, it.get("who", "erwin"), B - 14, 372 + b, 268, t + .2, gest=it.get("gest", "explica"), talk=t % 3 < 1.6, seed=4); d = ImageDraw.Draw(im)
    _rueda(d, B - 74, y, r, a); _rueda(d, B + 84, y, r, a); C = (206, 62, 54)
    pts = [((B - 74, y), (B - 34, 346)), ((B - 74, y), (B, y)), ((B, y), (B - 38, 340)), ((B - 34, 350), (B + 62, 346)), ((B, y), (B + 62, 346)), ((B + 84, y), (B + 56, 318))]
    for p, q in pts: d.line((*p, *q), fill=INK, width=15)
    for p, q in pts: d.line((*p, *q), fill=C, width=8)
    d.rounded_rectangle((B - 62, 328, B - 12, 344), 7, fill=(60, 50, 48), outline=INK, width=4); d.line((B + 30, 312, B + 62, 318), fill=INK, width=12)
    q = a; d.line((B, y, B + 20 * math.cos(q), y + 20 * math.sin(q)), fill=INK, width=9); d.line((B + 20 * math.cos(q) - 12, y + 20 * math.sin(q), B + 20 * math.cos(q) + 12, y + 20 * math.sin(q)), fill=INK, width=9)
    if para:
        bandera(im, "ddr", 440, 330, 96, t); mu.draw(im, it.get("who2", "guardia_ddr"), 660, h, 400, t + .5, gest="brazos", talk=t % 3 >= 1.6, seed=2); d = ImageDraw.Draw(im)
        q = -1.2 * (1 - ease((t - .3) / .6)); x0, y0 = w - 20, 440
        for i in range(10): u, v = i * 48, i * 48 + 48; d.line((x0 - u * math.cos(q), y0 + u * math.sin(q), x0 - v * math.cos(q), y0 + v * math.sin(q)), fill=(214, 50, 48) if i % 2 else (250, 250, 246), width=22)
    if it.get("text"): tag(im, w // 2, 40, it["text"], ease((t - .5) / .3))
    return im


es.SC.update(cartilla=cartilla, azucar=azucar, trigal=trigal, escolta=escolta)
