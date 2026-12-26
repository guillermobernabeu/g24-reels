"""Octogésima séptima tanda de escenas dibujadas para el motor v7; se registran solas en escenas.SC.

laboral87  la Universidad Laboral de Gijón, con su torre; con «mide», cotas                         {"mide": bool, "text"}
carta87    una carta para Suazilandia que acaba en Suiza; con «nuevo», el letrero de Esuatini       {"nuevo": bool, "text"}
notas87    barco que lleva notas de música de una costa a otra                                      {"a", "b", "na", "nb", "text"}
"""
import functools, math
from PIL import Image, ImageDraw

import escenas as es
from engine3 import F, ease, RED
from escenas import INK, S, grad, tag
from escenas2 import _flag
from escenas6 import _tr


@functools.lru_cache(None)
def _lab():
    def f(d, s):
        p, R, E = _tr(s, d); c = (222, 200, 162); o = (200, 176, 138); v = (96, 116, 142)
        R(10, 230, 250, 330, c, 6); R(410, 230, 690, 330, c, 6); p([(4, 230), (256, 230), (244, 212), (16, 212)], (178, 92, 66), 5); p([(404, 230), (696, 230), (684, 212), (416, 212)], (178, 92, 66), 5)
        [R(x, y, x + 14, y + 22, v, 3) for x in list(range(26, 240, 30)) + list(range(428, 680, 30)) for y in (246, 288)]
        E(500, 196, 72, 60, (178, 92, 66), 6); R(428, 196, 572, 232, o, 6); R(494, 116, 506, 142, o, 4)
        R(250, 236, 410, 330, o, 6); [d.pieslice([k * s for k in (x, 252, x + 38, 300)], 180, 360, fill=v, outline=INK, width=int(4 * s)) or R(x, 276, x + 38, 330, v, 4) for x in (264, 311, 358)]
        R(290, 90, 360, 240, c, 6); [R(x, y, x + 12, y + 24, v, 3) for x in (304, 334) for y in (106, 146, 186)]; R(300, 50, 350, 92, o, 6); p([(304, 50), (346, 50), (325, 6)], (178, 92, 66), 5)
    return S(700, 336, f)


def laboral87(it, t, w, h):
    im = grad(w, h, (148, 196, 222), (216, 234, 236)).copy(); d = ImageDraw.Draw(im); d.polygon([(-10, 330), (160, 210), (330, 300), (560, 200), (740, 290), (w + 10, 230), (w + 10, 400), (-10, 400)], fill=(112, 150, 118), outline=INK, width=6); d.rectangle((-5, 396, w + 5, h + 5), fill=(142, 180, 104), outline=INK, width=6); g = _lab(); k = ease(t / .6); im.paste(g, (70, int(70 + 60 * (1 - k))), g); d = ImageDraw.Draw(im); d.rectangle((-5, 402, w + 5, h + 5), fill=(142, 180, 104), outline=INK, width=6)
    if it.get("mide"):
        k = ease((t - .8) / .5); y = 400 - 320 * k; d.line((336, 400, 336, y), fill=INK, width=15); d.line((336, 400, 336, y), fill=RED, width=8)
        if k > 0: tag(im, 216, 130, "130 METROS", k)
    if it.get("text"): tag(im, w // 2, 456, it["text"], ease((t - .5) / .3))
    return im


@functools.lru_cache(None)
def _sobre():
    def f(d, s):
        p, R, E = _tr(s, d); R(4, 4, 296, 186, (250, 244, 226), 7); p([(4, 4), (150, 104), (296, 4)], (240, 230, 206), 6); R(236, 124, 280, 172, (206, 92, 76), 5)
        d.text((40 * s, 116 * s), "Para:", font=F(int(22 * s), "Bold"), fill=INK); d.text((40 * s, 142 * s), "SUAZILANDIA", font=F(int(25 * s), "Black"), fill=INK)
    return S(300, 190, f)


def carta87(it, t, w, h):
    im = grad(w, h, (190, 216, 232), (226, 236, 238)).copy(); d = ImageDraw.Draw(im); d.rectangle((-5, 400, w + 5, h + 5), fill=(196, 178, 150), outline=INK, width=6)
    if it.get("nuevo"):
        d.rectangle((300, 210, 324, 402), fill=(120, 126, 138), outline=INK, width=5); d.rectangle((516, 210, 540, 402), fill=(120, 126, 138), outline=INK, width=5); d.rounded_rectangle((130, 74, 710, 248), 18, fill=(46, 112, 86), outline=INK, width=9); g = _flag("sz", 150, 100); im.paste(g, (156, 110)); d = ImageDraw.Draw(im); d.rectangle((156, 110, 306, 210), outline=INK, width=5); k = ease((t - .7) / .4)
        d.text((512, 126), "SUAZILANDIA", font=F(40, "Black"), fill=(250, 250, 246), anchor="mm")
        if k > 0: d.line((380, 126, 380 + 264 * k, 126), fill=RED, width=11); d.text((512, 194), "ESUATINI", font=F(int(20 + 36 * k), "Black"), fill=(250, 220, 110), anchor="mm")
    else:
        for x, c, n in ((60, "ch", "SUIZA"), (610, "sz", "SUAZILANDIA")): d.rectangle((x + 74, 240, x + 98, 402), fill=(120, 126, 138), outline=INK, width=5); d.rounded_rectangle((x, 150, x + 172, 266), 14, fill=(206, 66, 56) if c == "ch" else (74, 112, 168), outline=INK, width=8); g = _flag(c, 110, 74); im.paste(g, (x + 31, 172)); d = ImageDraw.Draw(im); d.rectangle((x + 31, 172, x + 141, 246), outline=INK, width=5); tag(im, x + 86, 110, n, 1); d = ImageDraw.Draw(im)
        c = t % 3.4; k = ease((c - .8) / 1.2); g = _sobre(); z = 1 - .5 * k; g = g.resize((int(300 * z), int(190 * z))).rotate(12 * math.sin(k * math.pi), expand=True, resample=Image.BICUBIC); im.paste(g, (int(270 - 176 * k), int(280 - 130 * math.sin(k * math.pi) - 90 * k)), g)
    if it.get("text"): tag(im, w // 2, 456, it["text"], ease((t - .5) / .3))
    return im


def notas87(it, t, w, h):
    im = grad(w, h, (250, 214, 160), (252, 236, 206)).copy(); d = ImageDraw.Draw(im); d.rectangle((-5, 300, w + 5, h + 5), fill=(72, 138, 172), outline=INK, width=6); d.ellipse((-140, 250, 190, 400), fill=(228, 206, 150), outline=INK, width=6); d.ellipse((650, 236, 1000, 400), fill=(124, 164, 104), outline=INK, width=6)
    for x, c, n in ((40, it["a"], it["na"]), (690, it["b"], it["nb"])): d.rectangle((x, 130, x + 8, 290), fill=INK); g = _flag(c, 108, 72); im.paste(g, (x + 8, 130)); d = ImageDraw.Draw(im); d.rectangle((x + 8, 130, x + 116, 202), outline=INK, width=5); tag(im, x + 60, 92, n, 1); d = ImageDraw.Draw(im)
    x = 200 + 330 * ease(min(1, t / 5)); y = 326 + 5 * math.sin(t * 3); d.polygon([(x - 60, y), (x + 150, y), (x + 124, y + 58), (x - 34, y + 58)], fill=(180, 72, 60), outline=INK, width=7); d.rectangle((x - 10, y - 44, x + 96, y), fill=(250, 246, 238), outline=INK, width=6); d.rectangle((x + 30, y - 96, x + 60, y - 44), fill=(46, 52, 70), outline=INK, width=6); [d.ellipse((x + k, y - 32, x + k + 18, y - 14), fill=(120, 170, 200), outline=INK, width=4) for k in (2, 34, 66)]
    for i in range(5):
        k = (t * .5 + i / 5) % 1; nx = x + 40 - 90 * k + 18 * math.sin(k * 9 + i); ny = y - 100 - 170 * k; d.ellipse((nx - 13, ny - 9, nx + 11, ny + 9), fill=INK); d.line((nx + 9, ny, nx + 9, ny - 46), fill=INK, width=6); d.line((nx + 9, ny - 46, nx + 28, ny - 34), fill=INK, width=7)
    [d.arc((x0 + 7 * math.sin(t * 2 + x0), y0, x0 + 54 + 7 * math.sin(t * 2 + x0), y0 + 20), 200, 340, fill=(196, 226, 238), width=5) for x0, y0 in ((230, 430), (470, 446), (90, 440), (640, 424))]
    if it.get("text"): tag(im, w // 2, 462, it["text"], ease((t - .5) / .3))
    return im


es.SC.update(laboral87=laboral87, carta87=carta87, notas87=notas87)
