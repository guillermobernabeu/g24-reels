"""Octogésima tanda de escenas dibujadas para el motor v7; se registran solas en escenas.SC.

pista80    estadio con atletas corriendo; con «para», cae el cartel de SUSPENDIDA                  {"para": seg, "text"}
banco80    islote de arena con dos banderas que se lo disputan; con «hunde», se lo come el mar     {"flags": [cc, cc], "hunde": bool, "text"}
plaza80    plaza de la estación con la frontera pintada; con «valla», una reja la parte en dos     {"valla": bool, "text"}
bloques80  ciudad nueva que crece bloque a bloque en un descampado                                  {"text"}
"""
import functools, math
from PIL import Image, ImageDraw

import escenas as es
from engine3 import F, ease, RED
from escenas import INK, S, grad, tag
from escenas2 import _flag
from escenas6 import _tr


@functools.lru_cache(None)
def _corredor(c, piel, pelo, f8):
    a = f8 / 8 * 2 * math.pi
    def f(d, s):
        p, R, E = _tr(s, d)
        def M(q, c, w): q = [v * s for v in q]; d.line(q, fill=INK, width=int((w + 9) * s), joint="curve"); d.line(q, fill=c, width=int(w * s), joint="curve")
        def pie(b, k): r = 46 * math.sin(b); lift = max(0, math.cos(b)) * 26; M((80, 128, 80 + r * .7 + 12, 162 - lift * .3, 80 + r - 14 * (lift > 8), 200 - lift), k, 15); E(80 + r - 14 * (lift > 8) + 7, 203 - lift, 14, 8, (244, 244, 246), 5)
        def bra(b, k): r = 34 * math.sin(b); M((84, 78, 84 + r * .7 - 8, 104, 84 + r + 14, 96 - 8 * math.sin(b)), k, 12)
        dk = tuple(int(v * .84) for v in piel); pie(a + math.pi, dk); bra(a, dk); p([(66, 62), (104, 62), (100, 122), (64, 122)], c, 6); p([(62, 118), (102, 118), (108, 146), (56, 146)], (248, 248, 248), 6); pie(a, piel); bra(a + math.pi, piel); E(94, 36, 22, 25, piel, 6); d.pieslice([v * s for v in (70, 8, 118, 58)], 160, 340, fill=pelo, outline=INK, width=int(5 * s)); E(104, 38, 3, 4, INK, 0)
    return S(170, 224, f)


@functools.lru_cache(None)
def _estadio(w, h):
    im = grad(w, h, (146, 200, 230), (214, 232, 238)).copy(); d = ImageDraw.Draw(im); d.polygon([(0, 116), (w, 76), (w, 250), (0, 250)], fill=(196, 178, 150), outline=INK)
    for r in range(4):
        for i in range(34): x = i * w / 33 + (r % 2) * 12; y = 142 + r * 26 - 34 * x / w; d.ellipse((x - 9, y - 9, x + 9, y + 9), fill=((214, 96, 80), (96, 140, 190), (236, 200, 96), (240, 226, 200))[(i * 7 + r * 3) % 4], outline=INK, width=2)
    d.rectangle((0, 236, w, 262), fill=(236, 226, 204), outline=INK, width=5); d.rectangle((-5, 262, w + 5, h + 5), fill=(196, 96, 66)); [d.line((0, y, w, y), fill=(246, 226, 208), width=5) for y in (300, 372, 456)]
    return im


def pista80(it, t, w, h):
    im = _estadio(w, h).copy(); d = ImageDraw.Draw(im); s = it.get("para"); T = min(t, s) if s is not None else t
    d.rounded_rectangle((w / 2 - 236, 26, w / 2 + 236, 88), 10, fill=(252, 246, 234), outline=INK, width=6); d.text((w / 2, 58), "OLIMPIADA POPULAR", font=F(40, "Black"), fill=RED, anchor="mm")
    for i, (c, pi, pe) in enumerate((((206, 66, 56), (236, 190, 152), (70, 48, 36)), ((74, 120, 178), (150, 102, 74), (36, 28, 28)), ((236, 190, 80), (240, 200, 166), (190, 130, 60)), ((92, 150, 98), (222, 172, 130), (44, 34, 32)))):
        g = _corredor(c, pi, pe, int(T * 13 + i * 3) % 8); im.paste(g, (int((T * (92 - 9 * i) + i * 190 - 60) % (w + 180)) - 175, 200 + 14 * i), g)
    if s is not None and t > s:
        k = ease((t - s) / .22); z = 1.7 - .7 * k; q = Image.new("RGBA", (520, 124), (0, 0, 0, 0)); o = ImageDraw.Draw(q); o.rounded_rectangle((5, 5, 515, 119), 16, fill=(252, 246, 234, 244), outline=RED, width=11); o.text((260, 63), "SUSPENDIDA", font=F(68, "Black"), fill=RED, anchor="mm")
        q = q.resize((int(520 * z), int(124 * z))).rotate(6, expand=True, resample=Image.BICUBIC); im.paste(q, (w // 2 - q.width // 2, 262 - q.height // 2), q)
    if it.get("text"): tag(im, w // 2, 456, it["text"], ease((t - .5) / .3))
    return im


def banco80(it, t, w, h):
    im = grad(w, h, (160, 200, 214), (226, 232, 220)).copy(); d = ImageDraw.Draw(im); d.rectangle((0, 226, w, h), fill=(86, 146, 164)); u = ease((t - 1) / 2.8) if it.get("hunde") else 0; y = 316 + 110 * u; c = w // 2
    d.polygon([(c - 268, y + 60), (c - 190, y + 8), (c - 60, y - 24), (c + 70, y - 18), (c + 196, y + 10), (c + 268, y + 60)], fill=(226, 200, 146), outline=INK); d.line([(c - 268, y + 60), (c - 190, y + 8), (c - 60, y - 24), (c + 70, y - 18), (c + 196, y + 10), (c + 268, y + 60)], fill=INK, width=7, joint="curve")
    for x, dy in ((c - 30, -20), (c + 22, -16)): [d.line((x, y + dy, x + a, y + dy - 30), fill=(94, 134, 76), width=6) for a in (-12, 0, 13)]
    for i, (x, dy, cc) in enumerate(zip((c - 142, c + 130), (-2, -2), it.get("flags") or ())):
        k = ease((t - .3 - .5 * i) / .5); H = 170 * k
        if H < 60: continue
        d.line((x, y + dy, x, y + dy - H), fill=INK, width=12); d.line((x, y + dy, x, y + dy - H), fill=(220, 214, 200), width=5); f = _flag(cc, 108, 70); X, Y = int(x + 5), int(y + dy - H); im.paste(f, (X, Y + int(3 * math.sin(t * 4 + i))), f if f.mode == "RGBA" else None); d.rectangle((X, Y + int(3 * math.sin(t * 4 + i)), X + 108, Y + 70 + int(3 * math.sin(t * 4 + i))), outline=INK, width=4)
    d.polygon([(0, h), (0, 354)] + [(x, 354 + 6 * math.sin(x / 46 + t * 2)) for x in range(0, w + 21, 20)] + [(w + 20, h)], fill=(64, 122, 148)); [d.arc((x + 14 * math.sin(t + x), v, x + 60 + 14 * math.sin(t + x), v + 16), 200, 340, fill=(150, 196, 208), width=5) for x, v in ((90, 390), (330, 410), (600, 386), (740, 420))]
    if it.get("text"): tag(im, w // 2, 452, it["text"], ease((t - .5) / .3))
    return im


@functools.lru_cache(None)
def _plaza(w, h):
    base = grad(w, h, (150, 202, 230), (226, 238, 240)).copy()
    def f(d, s):
        p, R, E = _tr(s, d); R(-10, 262, w + 10, h + 10, (206, 196, 180), 6); [d.line([v * s for v in (w / 2 + k * 60, 262, w / 2 + k * 190, h)], fill=(186, 174, 156), width=int(4 * s)) for k in range(-6, 7) if k]
        R(130, 96, w - 130, 264, (240, 218, 170), 7); p([(112, 100), (150, 56), (w - 150, 56), (w - 112, 100)], (176, 90, 66), 7); R(w / 2 - 92, 56, w / 2 + 92, 264, (248, 230, 188), 7); p([(w / 2 - 108, 60), (w / 2, 12), (w / 2 + 108, 60)], (176, 90, 66), 7); E(w / 2, 88, 22, 22, (252, 250, 244), 5); d.line([v * s for v in (w / 2, 74, w / 2, 88, w / 2 + 11, 93)], fill=INK, width=int(4 * s))
        for x in (166, 226, 286, w - 326, w - 266, w - 206): R(x, 124, x + 38, 170, (120, 160, 190), 5); R(x, 194, x + 38, 262, (142, 98, 66), 5)
        for x in (w / 2 - 66, w / 2 - 18, w / 2 + 30): R(x, 176, x + 36, 262, (142, 98, 66), 5)
    g = S(w, h, f); base.paste(g, (0, 0), g); return base


def _gente(d, x, y, c, k, t):
    b = 3 * math.sin(t * 3 + x); d.rounded_rectangle((x - 25, y - 70 + b, x + 25, y + 6), 15, fill=c, outline=INK, width=6); d.rectangle((x - 17, y + 2, x - 5, y + 36), fill=(66, 62, 78), outline=INK, width=4); d.rectangle((x + 5, y + 2, x + 17, y + 36), fill=(66, 62, 78), outline=INK, width=4)
    d.ellipse((x - 21, y - 112 + b, x + 21, y - 66 + b), fill=(238, 196, 160), outline=INK, width=6); d.pieslice((x - 23, y - 118 + b, x + 23, y - 74 + b), 180, 360, fill=k, outline=INK, width=5); [d.ellipse((x + q - 3, y - 91 + b, x + q + 3, y - 84 + b), fill=INK) for q in (-8, 8)]


def plaza80(it, t, w, h):
    im = _plaza(w, h).copy(); d = ImageDraw.Draw(im); c = w // 2; v = it.get("valla"); d.line((c, 264, c, h), fill=RED, width=12)
    for x, y, k, q in ((c - 230, 372, (96, 140, 190), (90, 60, 40)), (c - 96, 396, (206, 96, 80), (40, 32, 34)), (c + 104, 390, (120, 160, 104), (196, 150, 84)), (c + 236, 370, (222, 176, 84), (70, 50, 44))): _gente(d, x + (0 if v else (18 if x < c else -18) * math.sin(t * 1.2)), y, k, q, t)
    if v: [d.line((c - 40 + i * 20 - 0, 268 + abs(i - 2) * 0, c - 40 + i * 20, 442), fill=INK, width=8) for i in range(5)]; [d.line((c - 48, y, c + 48, y), fill=INK, width=9) for y in (292, 420)]
    for x, cc in ((62, "it"), (w - 62, "si")): f = _flag(cc, 84, 56); im.paste(f, (x - 42, 28), f if f.mode == "RGBA" else None); d.rectangle((x - 42, 28, x + 42, 84), outline=INK, width=5)
    if it.get("text"): tag(im, c, 466, it["text"], ease((t - .5) / .3))
    return im


def bloques80(it, t, w, h):
    im = grad(w, h, (156, 204, 230), (228, 238, 232)).copy(); d = ImageDraw.Draw(im); d.polygon([(0, 330), (0, 210), (170, 130), (330, 220), (520, 120), (700, 214), (w, 150), (w, 330)], fill=(142, 174, 140))
    for i, (x, H, a, c) in enumerate(((70, 150, 118, (236, 220, 190)), (206, 206, 104, (214, 150, 120)), (330, 130, 150, (244, 238, 222)), (500, 226, 106, (170, 190, 204)), (626, 168, 140, (236, 206, 150)))):
        k = ease((t - .25 - .4 * i) / .6); y = 386 - H * k
        if k <= .02: continue
        d.rectangle((x, y, x + a, 390), fill=c, outline=INK, width=7); [d.rectangle((u, v, u + 16, v + 18), fill=(96, 130, 160), outline=INK, width=3) for u in range(x + 16, x + a - 22, 29) for v in range(int(y) + 18, 366, 36)]
    d.rectangle((-8, 386, w + 8, h + 8), fill=(170, 186, 130), outline=INK, width=7); [(d.rectangle((x - 5, 400, x + 5, 426), fill=(112, 76, 50), outline=INK, width=3), d.ellipse((x - 24, 356, x + 24, 408), fill=(84, 142, 78), outline=INK, width=5)) for x in (40, 480, 800)]
    if it.get("text"): tag(im, w // 2, 460, it["text"], ease((t - .5) / .3))
    return im


es.SC.update(bloques80=bloques80, pista80=pista80, banco80=banco80, plaza80=plaza80)
