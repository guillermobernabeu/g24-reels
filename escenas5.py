"""Quinta tanda de escenas dibujadas para el motor v7; se registran solas en escenas.SC.

reloj     reloj de la Puerta del Sol y gente con uvas       {"who", "hora": bool (marca las doce), "text"}
uvas      racimo del que se comen uvas y contador            {"who", "text", "cuenta": bool}
hans      isla de roca, bandera y botella que se cambian     {"a": "ca", "b": "dk", "cambia": segundo, "mitad": bool, "text"}
corea     mapa colgado y la raya del paralelo 38             {"who", "raya": segundo, "text"}
noche     fila de soldados perdidos de noche bajo la lluvia  {"text", "who", "lluvia": bool}
iberia    croquis de la península con flechas                {"flechas": bool, "text"}
"""
import functools, math
from PIL import Image, ImageDraw

import engine3 as e3
import escenas as es
import escenas2 as e2
import munecos as mu
from engine3 import F, tw, ease, RED
from escenas import INK, S, grad, sello, tag, waves
from escenas2 import bandera, _esc


@functools.lru_cache(None)
def _sol(w, h):
    im = grad(w, h, (18, 22, 52), (72, 58, 104)).copy()

    def f(d, s):
        R = lambda a, b, c, e, col, wd=6: d.rectangle((a * s, b * s, c * s, e * s), fill=col, outline=INK, width=int(wd * s))
        for i in range(50):
            x, y = (i * i * 137 + i * 61) % w, (i * i * 53 + i * 29) % 240
            d.ellipse((x * s - 2 * s, y * s - 2 * s, x * s + 2 * s, y * s + 2 * s), fill=(240, 230, 200))
        R(60, 236, w - 60, 460, (196, 118, 88)); R(44, 222, w - 44, 246, (232, 220, 196))
        for i in range(9):
            x = 90 + i * 78
            if 340 < x + 20 < 480: continue
            for y in (266, 346):
                R(x, y, x + 40, y + 56, (255, 214, 120), 5)
        R(330, 150, 510, 460, (226, 206, 176)); R(314, 134, 526, 158, (240, 230, 208))
        R(352, 24, 488, 140, (226, 206, 176)); d.polygon([(a * s, b * s) for a, b in ((340, 26), (420, -34), (500, 26))], fill=(120, 126, 140), outline=INK, width=int(6 * s))
        R(376, 340, 464, 460, (92, 62, 48))
        d.rectangle((-10, 456 * s, (w + 10) * s, (h + 10) * s), fill=(70, 66, 84), outline=INK, width=int(5 * s))
    l = S(w, h, f); im.paste(l, (0, 0), l)
    return im


def reloj(it, t, w, h):
    im = _sol(w, h).copy(); d = ImageDraw.Draw(im)
    d.ellipse((364, 26, 476, 138), fill=(255, 250, 226), outline=INK, width=8)
    for i in range(12):
        a = i * math.pi / 6; d.ellipse((420 + 44 * math.sin(a) - 3, 82 - 44 * math.cos(a) - 3, 420 + 44 * math.sin(a) + 3, 82 - 44 * math.cos(a) + 3), fill=INK)
    m = min(0, -40 + 24 * t) if it.get("hora", True) else -90
    a = math.radians(m); b = math.radians(m / 12)
    d.line((420, 82, 420 + 40 * math.sin(a), 82 - 40 * math.cos(a)), fill=INK, width=6); d.line((420, 82, 420 + 26 * math.sin(b), 82 - 26 * math.cos(b)), fill=RED, width=8)
    if m >= 0:
        k = (t * 1.6) % 1; r = 60 + 70 * k
        l = Image.new("RGBA", (w, h)); ImageDraw.Draw(l).ellipse((420 - r, 82 - r, 420 + r, 82 + r), outline=(255, 226, 130, int(220 * (1 - k))), width=8); im.paste(l, (0, 0), l)
    for i in range(12):
        p = _esc(i, int(t * 4 + i) % 2, 1.0); im.paste(p, (int(i * 74 - 20), int(h - 122 + (i % 2) * 16 + 7 * abs(math.sin(t * 5 + i)))), p)
    if it.get("who"):
        mu.draw(im, it["who"], 150, h + 8, 400, t, gest="saluda" if t % 4 < 2 else "explica", talk=t % 3 < 1.7, seed=2)
    if it.get("text"):
        tag(im, w - 190, 190, it["text"], ease((t - .8) / .3))
    return im


@functools.lru_cache(None)
def _uva(r):
    def f(d, s):
        d.ellipse((3 * s, 3 * s, (2 * r + 3) * s, (2 * r + 3) * s), fill=(170, 206, 84), outline=INK, width=int(6 * s))
        d.ellipse((r * .5 * s, r * .45 * s, r * 1.05 * s, r * .95 * s), fill=(224, 242, 160))
    return S(2 * r + 8, 2 * r + 8, f)


def uvas(it, t, w, h):
    im = grad(w, h, (122, 44, 66), (62, 22, 44)).copy(); d = ImageDraw.Draw(im)
    for i in range(16):
        x, y = (i * 173) % w, (i * 97 + t * 26) % h; d.ellipse((x - 5, y - 5, x + 5, y + 5), fill=(250, 210, 110))
    x0 = 540 if it.get("who") else 420
    d.ellipse((x0 - 230, 392, x0 + 230, 480), fill=(240, 240, 246), outline=INK, width=8); d.ellipse((x0 - 170, 406, x0 + 170, 462), fill=(216, 218, 230))
    P = [(a, b) for b, n in enumerate((4, 3, 3, 2)) for a in [(j - (n - 1) / 2) * 78 for j in range(n)]]
    d.line((x0, 40, x0 + 6, 110), fill=INK, width=18); d.line((x0, 40, x0 + 6, 110), fill=(120, 84, 48), width=9)
    d.polygon([(x0 + 8, 66), (x0 + 90, 22), (x0 + 150, 60), (x0 + 96, 104)], fill=(92, 150, 70), outline=INK, width=6)
    n = min(12, int(max(0, t - .5) * 2.6)) if it.get("cuenta") else 0
    for i, (a, b) in enumerate(P):
        if i >= 12 - n:
            continue
        u = _uva(40); im.paste(u, (int(x0 + a - 44 + 3 * math.sin(t * 2 + i)), int(96 + b * 72)), u)
    if it.get("cuenta"):
        d = ImageDraw.Draw(im); d.rounded_rectangle((w - 170, 24, w - 24, 140), 16, fill=(24, 28, 40), outline=INK, width=6)
        d.text((w - 97, 80), str(n), font=F(76), fill=(250, 206, 90), anchor="mm")
    if it.get("who"):
        mu.draw(im, it["who"], 150, h + 8, 400, t, gest=it.get("gest", "explica"), talk=t % 3 < 1.7, seed=2)
    if it.get("text"):
        tag(im, x0, h - 44, it["text"], ease((t - .8) / .3))
    return im


@functools.lru_cache(None)
def _roca(w, h):
    im = grad(w, h, (150, 184, 214), (226, 236, 242)).copy()

    def f(d, s):
        p = lambda P, c, wd=6: d.polygon([(x * s, y * s) for x, y in P], fill=c, outline=INK, width=int(wd * s))
        p([(-10, 300), (90, 210), (190, 250), (300, 190), (400, 300)], (206, 218, 232), 5); p([(520, 300), (640, 200), (740, 240), (w + 10, 180), (w + 10, 300)], (206, 218, 232), 5)
    l = S(w, h, f); im.paste(l, (0, 0), l)
    return im


def hans(it, t, w, h):
    im = _roca(w, h).copy(); waves(im, 300, t, (74, 128, 164, 255), 5, 1, 180)
    d = ImageDraw.Draw(im)
    for x, y, r in ((80, 340, 46), (730, 352, 56), (600, 326, 30)):
        x += 12 * math.sin(t + x); d.polygon([(x - r, y), (x - r * .5, y - r * .5), (x + r * .3, y - r * .6), (x + r, y)], fill=(250, 253, 255), outline=INK, width=5)
    P = [(130, 420), (180, 330), (290, 268), (420, 250), (560, 272), (660, 336), (710, 420), (600, 460), (420, 474), (240, 458)]
    d.polygon(P, fill=(150, 142, 136), outline=INK, width=8)
    for a in ((210, 360, 270, 330), (330, 300, 400, 312), (500, 420, 580, 404), (300, 430, 360, 416), (560, 330, 620, 356)):
        d.line(a, fill=(112, 104, 100), width=8)
    a, b, c = it.get("a", "ca"), it.get("b", "dk"), it.get("cambia")
    if it.get("mitad"):
        k = ease((t - .6) / 1)
        pts = [(420, 250), (404, 300), (430, 350), (410, 410), (420, 474)]; d.line(pts[:max(2, int(1 + 4 * k + .5))], fill=RED, width=12, joint="curve")
        bandera(im, a, 250, 340, 100, t); bandera(im, b, 520, 340, 100, t + .5)
    else:
        seg = a if not c or t < c else b
        k = 1 if not c or abs(t - c) > .4 else abs(t - c) / .4
        bandera(im, seg, 380, 342 + 40 * (1 - k), 120, t, max(.05, k))
        if t > .7:
            col, et = ((196, 128, 52), "WHISKY") if seg == a else ((226, 236, 236), "SCHNAPPS")
            q = mu.spring(t - (.7 if seg == a else c + .4)) if t > (.7 if seg == a else c + .4) else 0
            if q > 0:
                B = Image.new("RGBA", (130, 200)); e = ImageDraw.Draw(B)
                e.rounded_rectangle((46, 6, 84, 80), 8, fill=col, outline=INK, width=6); e.rectangle((44, 4, 86, 26), fill=(120, 40, 40), outline=INK, width=5)
                e.rounded_rectangle((18, 64, 112, 194), 18, fill=col, outline=INK, width=7); e.rectangle((22, 104, 108, 156), fill=(255, 250, 236), outline=INK, width=4); e.text((65, 130), et, font=F(15 if len(et) < 8 else 13), fill=INK, anchor="mm")
                B = B.resize((max(1, int(130 * q)), max(1, int(200 * q)))); im.paste(B, (int(580 - B.width / 2), int(410 - B.height)), B)
    waves(im, 440, t, (56, 108, 146, 245), 8, 1.5, 150, 1)
    if it.get("text"):
        tag(im, w / 2, 40, it["text"], ease((t - .8) / .3))
    return im


def corea(it, t, w, h):
    im = grad(w, h, (110, 86, 66), (70, 52, 42)).copy(); d = ImageDraw.Draw(im)
    for i in range(6):
        d.line((i * 160, 0, i * 160, h), fill=(94, 72, 56), width=5)
    x0 = 330 if it.get("who") else 200
    d.rounded_rectangle((x0, 14, x0 + 460, h - 16), 8, fill=(158, 200, 222), outline=INK, width=9)
    X = lambda P: [(x0 + a, b) for a, b in P]
    d.polygon(X([(6, 20), (454, 20), (454, 60), (392, 84), (330, 76), (268, 116), (210, 108), (150, 142), (110, 190), (60, 176), (6, 210)]), fill=(226, 214, 186), outline=INK, width=5)
    K = [(150, 142), (210, 108), (268, 116), (330, 76), (356, 96), (322, 142), (270, 176), (262, 214), (296, 248), (324, 300), (338, 366), (318, 408), (268, 424), (214, 444), (196, 410), (212, 360), (194, 318), (206, 284), (182, 262), (142, 250), (164, 214), (148, 176)]
    d.polygon(X(K), fill=(246, 224, 160), outline=INK, width=7)
    r = it.get("raya", 1.2); k = ease((t - r) / .6)
    if k > 0:
        cl = Image.new("L", (w, h)); ImageDraw.Draw(cl).polygon(X(K), fill=255)
        for box, c in (((x0, 0, x0 + 460, 264), (226, 96, 96)), ((x0, 264, x0 + 460, h), (110, 156, 220))):
            m = Image.new("L", (w, h)); m.paste(int(200 * k), tuple(int(v) for v in box)); im.paste(c, (0, 0), Image.composite(m, Image.new("L", (w, h)), cl))
        d = ImageDraw.Draw(im); d.line(X(K + K[:1]), fill=INK, width=7, joint="curve")
        d.line((x0 + 60, 264, x0 + 60 + 350 * k, 264), fill=RED, width=11)
        lx = x0 + 60 + 350 * k
        if k < 1:
            d.polygon([(lx, 264), (lx + 14, 236), (lx + 74, 176), (lx + 92, 194), (lx + 32, 254)], fill=(250, 200, 70), outline=INK, width=5)
        tag(im, x0 + 372, 298, "Paralelo 38", ease((t - r - .7) / .3)); tag(im, x0 + 230, 190, "Norte", ease((t - r - .9) / .3)); tag(im, x0 + 262, 372, "Sur", ease((t - r - 1.1) / .3))
    if it.get("who"):
        mu.draw(im, it["who"], 160, h + 8, 410, t, gest="senala", talk=t % 3 < 1.7, seed=2)
    if it.get("text"):
        tag(im, x0 + 110, h - 52, it["text"], ease((t - .6) / .3))
    return im


def noche(it, t, w, h):
    im = grad(w, h, (20, 26, 48), (56, 66, 92)).copy(); d = ImageDraw.Draw(im)
    d.polygon([(-10, 330), (130, 130), (250, 260), (420, 80), (600, 270), (720, 160), (w + 10, 320), (w + 10, 400), (-10, 400)], fill=(38, 48, 76), outline=INK, width=6)
    d.polygon([(370, 140), (420, 80), (476, 140), (440, 128), (420, 152), (396, 130)], fill=(196, 206, 224))
    d.rectangle((-10, 372, w + 10, h + 10), fill=(46, 66, 58), outline=INK, width=6)
    # mojón de frontera
    xm = 560 - 30 * t
    d.rounded_rectangle((xm, 330, xm + 44, 440), 10, fill=(226, 226, 220), outline=INK, width=6)
    b = e3.flag("li").resize((60, 40)); im.paste(b, (int(xm - 8), 342)); d.rectangle((xm - 8, 342, xm + 52, 382), outline=INK, width=4)
    for i in range(7):
        x = -60 + i * 104 + t * 42; y = 300 + 6 * abs(math.sin(t * 6 + i)) + (i % 2) * 20; fr = 12 if int(t * 5 + i) % 2 else -12
        d.line((x + 24, y + 120, x + 24 + fr, y + 168), fill=INK, width=15); d.line((x + 42, y + 120, x + 42 - fr, y + 168), fill=INK, width=15)
        d.rounded_rectangle((x - 4, y + 60, x + 24, y + 112), 8, fill=(78, 86, 60), outline=INK, width=5)
        d.rounded_rectangle((x + 10, y + 52, x + 58, y + 132), 16, fill=(104, 122, 86), outline=INK, width=6)
        d.ellipse((x + 14, y + 8, x + 60, y + 56), fill=(236, 188, 150), outline=INK, width=6); d.pieslice((x + 8, y - 2, x + 64, y + 50), 180, 360, fill=(80, 96, 66), outline=INK, width=6)
        if i == 6:
            l = Image.new("RGBA", (w, h)); ImageDraw.Draw(l).polygon([(x + 62, y + 80), (x + 280, y + 30), (x + 280, y + 160)], fill=(255, 240, 160, 90)); im.paste(l, (0, 0), l); d = ImageDraw.Draw(im)
    if it.get("lluvia", True):
        l = Image.new("RGBA", (w, h)); e = ImageDraw.Draw(l)
        for i in range(80):
            x = (i * 97 - t * 160) % (w + 40); y = (i * i * 61 + t * 900) % h; e.line((x, y, x - 8, y + 30), fill=(190, 210, 240, 150), width=3)
        im.paste(l, (0, 0), l)
    if it.get("who"):
        mu.draw(im, it["who"], w - 130, h + 8, 360, t, gest="duda", talk=t % 3 < 1.7, seed=2)
    if it.get("text"):
        tag(im, w / 2 - (80 if it.get("who") else 0), 44, it["text"], ease((t - .8) / .3))
    return im


def iberia(it, t, w, h):
    im = Image.new("RGB", (w, h), (70, 146, 192)); d = ImageDraw.Draw(im)
    for i in range(0, h, 44):
        d.line((0, i, w, i), fill=(80, 156, 202), width=3)
    d.polygon([(180, 60), (330, 40), (470, 66), (640, 96), (760, 130), (720, 190), (650, 250), (640, 330), (580, 410), (470, 440), (390, 474), (340, 440), (270, 430), (262, 300), (290, 200), (270, 130), (180, 130)], fill=(250, 208, 84), outline=INK, width=8)
    d.polygon([(180, 130), (270, 130), (290, 200), (262, 300), (270, 430), (190, 436), (170, 360), (140, 330), (170, 230)], fill=(96, 170, 110), outline=INK, width=8)
    if it.get("flechas"):
        for i, (y, x1) in enumerate(((180, 236), (262, 212), (350, 212))):
            k = ease((t - .8 - i * .35) / .8)
            if k > 0:
                x0 = 480; x = x0 - (x0 - x1) * k
                d.line((x0, y, x + 20, y), fill=INK, width=30); d.polygon([(x - 14, y), (x + 32, y - 34), (x + 32, y + 34)], fill=RED, outline=INK, width=6); d.line((x0 - 6, y, x + 26, y), fill=RED, width=18)
    tag(im, 560, 250, "España", 1); tag(im, 120, 270, "Portugal", 1)
    d = ImageDraw.Draw(im); d.ellipse((378, 464, 402, 488), fill=RED, outline=INK, width=5); tag(im, 530, 462, "Gibraltar", ease((t - .5) / .3))
    if it.get("text"):
        tag(im, 690, 60, it["text"], ease((t - 1.6) / .3))
    return im


def velero(it, t, w, h):
    """Barco de vela: {"flag", "tierra": bool, "text"}."""
    im = es.bg("mar", w, h).copy()
    if it.get("tierra"):
        ImageDraw.Draw(im).polygon([(w, 372), (w, 210), (w - 90, 190), (w - 190, 262), (w - 270, 372)], fill=(66, 134, 78), outline=INK, width=6)
    waves(im, 350, t, (78, 160, 206, 255), 6, 1.2, 180)
    x, y, z = 200 + t * 34, 330, it.get("s", 1.9)
    e2._galeon(im, x, y, t, z)
    if it.get("flag"):
        bandera(im, it["flag"], int(x - 84 * z), int(y - 14 * z + 5 * math.sin(t * 2)), 84, t)
    waves(im, 396, t, (46, 138, 188, 245), 9, 1.6, 150, 1)
    if it.get("text"):
        tag(im, w / 2, h - 46, it["text"], ease((t - .8) / .3))
    return im


es.SC.update({f.__name__: f for f in (velero, reloj, uvas, hans, corea, noche, iberia)})

if __name__ == "__main__":
    T = [({"scene": "velero", "flag": "pt", "tierra": True}, 1), ({"scene": "velero", "flag": "pt", "tierra": True}, 4), ({"scene": "reloj", "who": "chulapo", "text": "Madrid, 1882"}, 2.4), ({"scene": "uvas", "cuenta": True, "text": "Una por campanada"}, 2.6), ({"scene": "uvas", "who": "burgues", "text": "Uvas y champán"}, 2),
         ({"scene": "hans", "text": "Isla de Hans"}, 1.6), ({"scene": "hans", "cambia": 1.5}, 3), ({"scene": "hans", "mitad": True, "text": "14 de junio de 2022"}, 2.4),
         ({"scene": "corea", "who": "dean_rusk", "text": "10 de agosto de 1945"}, 3.2), ({"scene": "noche", "text": "Marzo de 2007"}, 2), ({"scene": "iberia", "flechas": True, "text": "Plan de 1940"}, 2.4)]
    o = Image.new("RGB", (560 * 3, 337 * 4))
    for i, (it, t) in enumerate(T):
        o.paste(es.scene(it, t, 840, 506).resize((560, 337)), (i % 3 * 560, i // 3 * 337))
    o.save("/tmp/e5.jpg", quality=88)
