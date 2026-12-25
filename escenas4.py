"""Cuarta tanda de escenas dibujadas para el motor v7; se registran solas en escenas.SC.

emus      emús que corren por el trigo                    {"who", "n", "camion": bool, "text", "contador": [texto, texto]}
avion     biplano de los años 30 en vuelo                  {"fondo": "mar|arena|noche", "text", "who"}
futbol    campo y marcador                                 {"a", "b", "marcador": [[seg, a, b]...], "na", "nb", "text"}
pleno     ayuntamiento que declara la guerra               {"who", "titulo", "sub", "text", "paz": segundo}
"""
import functools, math
from PIL import Image, ImageDraw

import engine3 as e3
import escenas as es
import munecos as mu
from engine3 import F, tw, ease, RED
from escenas import INK, S, grad, sello, tag, waves
from escenas2 import bandera


@functools.lru_cache(None)
def _emu(fr, esc):
    def f(d, s):
        P = lambda *q: [(a * s, b * s) for a, b in q]
        A = 26 * math.sin(fr / 8 * 2 * math.pi)
        for sg, c in ((-1, (92, 82, 72)), (1, (120, 108, 94))):
            k = A * sg
            d.line(P((92, 150), (92 + k * .7, 196), (86 + k * 1.7, 240 - max(0, -k) * .6)), fill=INK, width=int(17 * s), joint="curve")
            d.line(P((92, 150), (92 + k * .7, 196), (86 + k * 1.7, 240 - max(0, -k) * .6)), fill=c, width=int(8 * s), joint="curve")
            d.line(P((86 + k * 1.7, 240 - max(0, -k) * .6), (108 + k * 1.7, 242 - max(0, -k) * .6)), fill=INK, width=int(9 * s))
        d.line(P((140, 104), (168, 70), (172, 34)), fill=INK, width=int(32 * s), joint="curve")
        d.line(P((140, 104), (168, 70), (172, 34)), fill=(112, 150, 176), width=int(20 * s), joint="curve")
        d.ellipse((18 * s, 78 * s, 162 * s, 172 * s), fill=(112, 86, 62), outline=INK, width=int(7 * s))
        for x, y in ((44, 120), (66, 104), (72, 140), (96, 116), (104, 146), (126, 120)):
            d.arc((x * s, y * s, (x + 30) * s, (y + 22) * s), 20, 160, fill=(74, 54, 40), width=int(5 * s))
        d.ellipse((150 * s, 14 * s, 200 * s, 54 * s), fill=(74, 62, 56), outline=INK, width=int(6 * s))
        d.polygon(P((192, 28), (222, 38), (190, 46)), fill=(220, 170, 80), outline=INK, width=int(5 * s))
        d.ellipse((174 * s, 22 * s, 190 * s, 38 * s), fill=(255, 190, 60), outline=INK, width=int(3 * s)); d.ellipse((179 * s, 27 * s, 185 * s, 33 * s), fill=INK)
        for x in (156, 168, 180):
            d.line(P((x, 16), (x - 4, 2)), fill=INK, width=int(5 * s))
    l = S(230, 256, f)
    return l.resize((int(230 * esc), int(256 * esc)), Image.LANCZOS)


@functools.lru_cache(None)
def _campo(w, h):
    im = grad(w, h, (246, 198, 120), (250, 226, 170)).copy()

    def f(d, s):
        d.ellipse((610 * s, 40 * s, 700 * s, 130 * s), fill=(255, 240, 180))
        d.polygon([(x * s, y * s) for x, y in ((-10, 236), (200, 206), (460, 232), (w + 10, 200), (w + 10, 300), (-10, 300))], fill=(196, 108, 62), outline=INK, width=int(5 * s))
        d.rectangle((-10, 270 * s, (w + 10) * s, (h + 10) * s), fill=(226, 180, 78), outline=INK, width=int(5 * s))
        for i in range(120):
            x, y = (i * 71) % w, 284 + (i * 37) % (h - 280)
            d.line((x * s, y * s, (x + 5) * s, (y - 22) * s), fill=(188, 138, 48), width=int(5 * s))
            d.ellipse(((x + 1) * s, (y - 34) * s, (x + 11) * s, (y - 16) * s), fill=(246, 208, 104))
    l = S(w, h, f); im.paste(l, (0, 0), l)
    return im


def emus(it, t, w, h):
    im = _campo(w, h).copy()
    B = []
    for i in range(it.get("n", 9)):
        esc = (.52, .72, .98)[i % 3]
        v = 150 + 34 * (i % 4) + 50 * esc
        B.append((esc, ((i * 197 + t * v) % (w + 320)) - 260, (196, 214, 232)[i % 3] + 6 * math.sin(t * 11 + i), i))
    for esc, x, y, i in sorted(B):
        if it.get("who") and x < 230 and esc > .9:
            continue
        e = _emu(int(t * 13 + i * 3) % 8, esc); im.paste(e, (int(x), int(y)), e)
        if esc < .9:
            d = ImageDraw.Draw(im)
            for j in range(2):
                r = 9 + 5 * j; d.ellipse((x - 14 - 26 * j - r, y + 240 * esc - r, x - 14 - 26 * j + r, y + 240 * esc + r), fill=(238, 206, 140))
    if it.get("who"):
        mu.draw(im, it["who"], 140, h + 8, 390, t, gest=it.get("gest", "brazos") if t % 4 < 2.4 else "duda", talk=t % 3 < 1.7, seed=2)
    if it.get("contador"):
        a, b = it["contador"]
        k = ease((t - .5) / .4)
        if k > 0:
            d = ImageDraw.Draw(im); y = 24 - 130 * (1 - k)
            d.rounded_rectangle((w - 380, y, w - 24, y + 110), 16, fill=(24, 28, 40), outline=INK, width=6)
            d.text((w - 202, y + 36), a, font=F(40), fill=(255, 255, 255), anchor="mm"); d.text((w - 202, y + 80), b, font=F(28), fill=(250, 206, 90), anchor="mm")
    if it.get("text"):
        tag(im, w / 2 + (90 if it.get("who") else 0), h - 54, it["text"], ease((t - .8) / .3))
    return im


@functools.lru_cache(None)
def _bip():
    def f(d, s):
        P = lambda *q: [(a * s, b * s) for a, b in q]
        d.polygon(P((30, 96), (4, 34), (52, 30), (96, 88)), fill=(196, 202, 212), outline=INK, width=int(7 * s))
        d.polygon(P((24, 104), (120, 76), (330, 66), (420, 92), (440, 118), (400, 142), (180, 152), (60, 126)), fill=(232, 236, 242), outline=INK, width=int(8 * s))
        d.polygon(P((24, 104), (120, 92), (430, 104), (440, 118), (60, 118)), fill=(64, 100, 160))
        for x in range(150, 330, 36):
            d.rounded_rectangle((x * s, 80 * s, (x + 24) * s, 98 * s), int(5 * s), fill=(120, 180, 210), outline=INK, width=int(4 * s))
        d.polygon(P((350, 72), (384, 76), (404, 96), (350, 96)), fill=(120, 180, 210), outline=INK, width=int(5 * s))
        for a, b in ((206, 190), (330, 314)):
            d.line(P((a, 34), (b, 156)), fill=INK, width=int(8 * s))
        d.rounded_rectangle((150 * s, 18 * s, 386 * s, 40 * s), int(10 * s), fill=(214, 220, 230), outline=INK, width=int(7 * s))
        d.rounded_rectangle((136 * s, 146 * s, 372 * s, 168 * s), int(10 * s), fill=(214, 220, 230), outline=INK, width=int(7 * s))
        d.rounded_rectangle((290 * s, 132 * s, 400 * s, 178 * s), int(20 * s), fill=(196, 202, 212), outline=INK, width=int(7 * s))
        d.ellipse((310 * s, 170 * s, 350 * s, 210 * s), fill=(50, 50, 58), outline=INK, width=int(6 * s))
    return S(470, 220, f)


def avion(it, t, w, h):
    f = it.get("fondo", "mar")
    if f == "mar":
        im = es.bg("mar", w, h).copy()
    elif f == "noche":
        im = grad(w, h, (22, 28, 58), (70, 62, 110)).copy(); d = ImageDraw.Draw(im)
        for i in range(40):
            x, y = (i * i * 137 + i * 61) % w, (i * i * 53 + i * 29) % 300
            r = 2 + (i + int(t * 3)) % 2; d.ellipse((x - r, y - r, x + r, y + r), fill=(250, 240, 200))
    else:
        im = grad(w, h, (120, 184, 226), (238, 222, 184)).copy()
    d = ImageDraw.Draw(im)
    for i in range(4):
        x = (i * 290 + 90 - t * (70 + 16 * i)) % (w + 260) - 200; y = 50 + (i * 83) % 200
        c = (252, 253, 255) if f != "noche" else (92, 92, 140)
        for dx, dy, r in ((0, 0, 30), (38, -12, 38), (80, 0, 28)):
            d.ellipse((x + dx - r, y + dy - r * .7, x + dx + r, y + dy + r * .7), fill=c)
    if f == "mar":
        waves(im, 396, t, (46, 138, 188, 245), 9, 1.6, 150, 1)
    else:
        q = (222, 180, 110) if f == "arena" else (40, 40, 74)
        X = [(x, 420 + 26 * math.sin((x + t * 90) / 120) + 10 * math.sin((x + t * 90) / 47)) for x in range(-10, w + 20, 14)]
        d.polygon(X + [(w + 10, h + 10), (-10, h + 10)], fill=q, outline=INK, width=6)
    x = -120 + 330 * ease(t / 1.6) + 12 * math.sin(t); y = 160 + 14 * math.sin(t * 1.7)
    b = _bip().rotate(3 + 2.5 * math.sin(t * 1.7 + .6), Image.BICUBIC, expand=True)
    im.paste(b, (int(x), int(y)), b)
    d = ImageDraw.Draw(im); r = 52 * abs(math.sin(t * 34)) + 10
    d.ellipse((x + 446, y + 116 - r, x + 460, y + 116 + r), fill=(230, 234, 240), outline=INK, width=4)
    if it.get("who"):
        mu.draw(im, it["who"], w - 130, h + 8, 330, t + .3, gest="saluda" if t % 4 < 2 else "explica", talk=t % 3 < 1.6, seed=3)
    if it.get("text"):
        tag(im, w / 2 - (90 if it.get("who") else 0), h - 54, it["text"], ease((t - .8) / .3))
    return im


@functools.lru_cache(None)
def _estadio(w, h):
    im = grad(w, h, (92, 150, 206), (190, 220, 240)).copy()

    def f(d, s):
        d.rectangle((-10, 110 * s, (w + 10) * s, 280 * s), fill=(128, 118, 124), outline=INK, width=int(5 * s))
        C = ((214, 60, 60), (240, 236, 226), (70, 116, 196), (246, 200, 80), (90, 150, 100))
        for r in range(6):
            for i in range(46):
                x, y = i * 19 + (r % 2) * 9, 124 + r * 26
                d.ellipse((x * s, y * s, (x + 14) * s, (y + 14) * s), fill=(206, 154, 112)); d.rectangle((x * s, (y + 13) * s, (x + 14) * s, (y + 24) * s), fill=C[(i * 7 + r * 3) % 5])
        for i in range(8):
            d.rectangle((i * w / 8 * s, 278 * s, (i + 1) * w / 8 * s, (h + 10) * s), fill=(76, 160, 84) if i % 2 else (88, 176, 94))
        d.line((0, 280 * s, w * s, 280 * s), fill=(255, 255, 255), width=int(6 * s)); d.line((w / 2 * s, 280 * s, w / 2 * s, h * s), fill=(255, 255, 255), width=int(5 * s))
        d.ellipse(((w / 2 - 120) * s, 350 * s, (w / 2 + 120) * s, 450 * s), outline=(255, 255, 255), width=int(5 * s))
    l = S(w, h, f); im.paste(l, (0, 0), l)
    return im


def futbol(it, t, w, h):
    im = _estadio(w, h).copy()
    ta = t % 3 < 1.5
    mu.draw(im, it.get("a", "jugador_hn"), 150, h + 10, 380, t + .2, gest="brazos" if ta else "duda", talk=ta, seed=1)
    mu.draw(im, it.get("b", "jugador_sv"), w - 150, h + 10, 380, t, gest="duda" if ta else "brazos", talk=not ta, seed=2)
    d = ImageDraw.Draw(im)
    k = (t * .7) % 2; k = k if k < 1 else 2 - k
    x, y = 270 + 300 * k, 400 - 150 * math.sin(math.pi * k); r = 27
    d.ellipse((x - 26, 440, x + 26, 454), fill=(56, 126, 66))
    d.ellipse((x - r, y - r, x + r, y + r), fill=(252, 252, 250), outline=INK, width=5)
    for i in range(3):
        a = t * 5 + i * 2.1; d.ellipse((x + 14 * math.cos(a) - 7, y + 14 * math.sin(a) - 7, x + 14 * math.cos(a) + 7, y + 14 * math.sin(a) + 7), fill=INK)
    if it.get("marcador"):
        A, B = 0, 0
        for s0, a, b in it["marcador"]:
            if t >= s0:
                A, B = a, b
        d.rounded_rectangle((w / 2 - 210, 16, w / 2 + 210, 104), 14, fill=(22, 26, 38), outline=INK, width=6)
        for fl, bx in ((it.get("fa", "hn"), w / 2 - 190), (it.get("fb", "sv"), w / 2 + 110)):
            b = e3.flag(fl).resize((80, 52)).convert("RGB"); im.paste(b, (int(bx), 34))
        d.text((w / 2, 60), f"{A} - {B}", font=F(56), fill=(250, 206, 90), anchor="mm")
    tag(im, 150, h - 52, it.get("na"), ease((t - .4) / .3)); tag(im, w - 150, h - 52, it.get("nb"), ease((t - .6) / .3))
    if it.get("text"):
        tag(im, w / 2, 124, it["text"], ease((t - .8) / .3))
    return im


@functools.lru_cache(None)
def _plaza(w, h):
    im = grad(w, h, (134, 192, 232), (238, 232, 206)).copy()

    def f(d, s):
        R = lambda a, b, c, e, col, wd=6: d.rectangle((a * s, b * s, c * s, e * s), fill=col, outline=INK, width=int(wd * s))
        d.polygon([(x * s, y * s) for x, y in ((-10, 300), (140, 190), (300, 290), (560, 180), (w + 10, 300), (w + 10, 420), (-10, 420))], fill=(168, 158, 120), outline=INK, width=int(5 * s))
        for x, y, ww in ((-20, 262, 130), (90, 292, 110), (690, 270, 170)):
            R(x, y, x + ww, 440, (250, 248, 240)); d.polygon([(a * s, b * s) for a, b in ((x - 12, y), (x + ww / 2, y - 44), (x + ww + 12, y))], fill=(190, 98, 62), outline=INK, width=int(5 * s))
            R(x + ww / 2 - 14, y + 34, x + ww / 2 + 14, y + 70, (90, 120, 140), 4)
        R(280, 130, 700, 440, (252, 250, 242)); R(262, 112, 718, 140, (196, 104, 66))
        R(440, 40, 540, 114, (252, 250, 242)); d.polygon([(a * s, b * s) for a, b in ((428, 42), (490, 0), (552, 42))], fill=(196, 104, 66), outline=INK, width=int(6 * s))
        d.ellipse((462 * s, 52 * s, 518 * s, 108 * s), fill=(255, 255, 255), outline=INK, width=int(5 * s)); d.line((490 * s, 80 * s, 490 * s, 62 * s), fill=INK, width=int(4 * s)); d.line((490 * s, 80 * s, 504 * s, 84 * s), fill=INK, width=int(4 * s))
        for x in (316, 450, 584):
            R(x, 176, x + 80, 268, (96, 70, 52)); R(x - 12, 262, x + 92, 290, (60, 60, 70), 4)
        for x in (316, 584):
            d.pieslice((x * s, 326 * s, (x + 80) * s, 406 * s), 180, 360, fill=(96, 70, 52), outline=INK, width=int(5 * s)); R(x, 366, x + 80, 440, (96, 70, 52), 5)
        R(446, 320, 534, 440, (110, 62, 40))
        R(-10, 436, w + 10, h + 10, (206, 186, 146))
    l = S(w, h, f); im.paste(l, (0, 0), l)
    return im


def pleno(it, t, w, h):
    """Ayuntamiento de pueblo blanco y pergamino con la declaración."""
    im = _plaza(w, h).copy()
    bandera(im, it.get("flag", "es"), 600, 268, 76, t)
    if it.get("who"):
        mu.draw(im, it["who"], 150, h + 8, 400, t, gest="senala" if t % 4 < 2 else "brazos", talk=t % 3 < 1.8, seed=1)
    k = ease((t - .3) / .35)
    if it.get("titulo") and k > 0:
        l = Image.new("RGBA", (470, 200)); d = ImageDraw.Draw(l)
        d.rounded_rectangle((16, 14, 454, 186), 8, fill=(250, 238, 206), outline=INK, width=6)
        for y in (6, 172):
            d.rounded_rectangle((2, y, 468, y + 24), 12, fill=(222, 188, 128), outline=INK, width=5)
        d.text((235, 66), it["titulo"], font=F(min(38, int(38 * 15 / max(1, len(it["titulo"]))))), fill=(60, 40, 30), anchor="mm"); d.text((235, 104), it.get("sub", ""), font=F(24), fill=(110, 80, 60), anchor="mm")
        l = l.resize((470, max(2, int(200 * k)))); im.paste(l, (330, 296), l)
        if it.get("sello"):
            sello(im, it["sello"], 610, 458, (t - it.get("sello_t", 1.6)) / .2, tuple(it.get("color", (206, 26, 34))), -6, 32, 240)
    if it.get("text"):
        tag(im, 560, h - 50 if not it.get("titulo") else 250, it["text"], ease((t - .8) / .3))
    return im


def baltico(it, t, w, h):
    """Croquis de Kaliningrado entre Lituania y Polonia, separada de Rusia: {"dist": bool, "text"}."""
    im = Image.new("RGB", (w, h), (70, 146, 192)); d = ImageDraw.Draw(im)
    for i in range(0, h, 44):
        d.line((0, i, w, i), fill=(80, 156, 202), width=3)
    T = [((236, 224, 188), [(214, 316), (330, 306), (452, 318), (560, 330), (620, 420), (640, 530), (-10, 530), (-10, 330), (80, 306)]),
         ((214, 226, 196), [(258, 60), (400, 70), (520, 110), (540, 220), (470, 262), (452, 318), (430, 250), (330, 214), (262, 206)]),
         ((226, 214, 226), [(270, -10), (560, -10), (600, 60), (520, 110), (400, 70), (258, 60)]),
         ((224, 216, 200), [(520, 110), (600, 60), (690, 160), (660, 330), (620, 420), (560, 330), (452, 318), (470, 262), (540, 220)])]
    d.polygon([(600, 380), (680, 300), (740, 530), (600, 530)], fill=(224, 216, 200), outline=INK, width=6)
    for c, q in T:
        d.polygon(q, fill=c, outline=INK, width=6)
    R = (222, 84, 84)
    d.polygon([(560, -10), (w + 10, -10), (w + 10, 530), (720, 530), (660, 330), (690, 160), (600, 60)], fill=R, outline=INK, width=6)
    k = mu.spring(t - .3) if t > .3 else 0
    if k > 0:
        cx, cy = 325, 262
        d.polygon([(cx + (a - cx) * k, cy + (b - cy) * k) for a, b in ((214, 316), (196, 262), (262, 206), (330, 214), (430, 250), (452, 318), (330, 306))], fill=R, outline=RED if int(t * 2) % 2 else INK, width=9)
    tag(im, 330, 274, "Kaliningrado", ease((t - .6) / .3)); tag(im, 390, 156, "Lituania", 1); tag(im, 250, 400, "Polonia", 1); tag(im, 748, 210, "Rusia", 1)
    if it.get("otan"):
        for x, y, q in ((390, 112, 1.2), (250, 446, 1.5)):
            tag(im, x, y, "OTAN", ease((t - q) / .3))
    if it.get("text"):
        tag(im, 130, 60, it["text"], ease((t - 1) / .3))
    return im


es.SC.update({f.__name__: f for f in (emus, avion, futbol, pleno, baltico)})

if __name__ == "__main__":
    T = [({"scene": "emus", "who": "mayor_meredith", "contador": ["9.860", "balas"], "text": "Campion, 1932"}, 2.2), ({"scene": "avion", "text": "Rumbo a Canarias"}, 2), ({"scene": "avion", "fondo": "arena", "who": "franco_1940", "text": "Tetuán"}, 2.6),
         ({"scene": "avion", "fondo": "noche"}, .8), ({"scene": "futbol", "na": "Honduras", "nb": "El Salvador", "marcador": [[.5, 2, 2], [1.5, 2, 3]]}, 2), ({"scene": "pleno", "who": "corregidor", "titulo": "GUERRA A DINAMARCA", "sub": "11 de noviembre de 1809", "sello": "APROBADO"}, 2.4), ({"scene": "pleno", "who": "alcalde_lijar", "text": "Líjar, 1883"}, 2), ({"scene": "pleno", "who": "corregidor", "titulo": "GUERRA A DINAMARCA", "sub": "11 de noviembre de 1809", "sello": "APROBADO"}, 3), ({"scene": "baltico", "otan": True, "text": "Mar Báltico"}, 3)]
    o = Image.new("RGB", (560 * 3, 337 * 3))
    for i, (it, t) in enumerate(T):
        o.paste(es.scene(it, t, 840, 506).resize((560, 337)), (i % 3 * 560, i // 3 * 337))
    o.save("/tmp/e4.jpg", quality=88)
