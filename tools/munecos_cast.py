"""Personajes de tools/munecos.py. Cada uno: piel, cara (sien, pómulo, mandíbula, barbilla, y), ojos, cejas, nariz, boca, pelo y ropa.

Solo rasgos físicos conocidos, exagerados con cariño; nada que ridiculice ni que invente hechos.
"""
from munecos_draw import E, P, SKIN, dark, glasses, hair, mirror, smooth, suit, swim, INK

NAVY, GREY, BLACK = "#23355e", "#5d6470", "#26262c"


def pin(col1, col2):
    return f'<rect x="352" y="786" width="34" height="22" fill="{col1}" stroke="{INK}" stroke-width="5"/><rect x="352" y="794" width="34" height="7" fill="{col2}"/>'


def lines(cx, y0, y1, bow=16):
    """Surcos de la sonrisa."""
    return mirror(P(f"M{450 + cx},{y0} Q{450 + cx + bow + 14},{(y0 + y1) / 2} {450 + cx + bow},{y1}", stroke="SH", w=6))


def ruff(c):
    """Traje negro del XVII con golilla blanca (Felipe IV)."""
    s = suit(c, "#201d28", None, "#201d28")
    s += P("M450,700 L450,1120", stroke="#c9a24b", w=8) + "".join(E(450, y, 9, 9, "#e8c66a", w=5) for y in range(740, 1120, 56))
    s += P("M300,700 Q450,860 600,700", stroke="#d9b14a", w=16) + E(450, 800, 26, 32, "#e8c66a")
    return s + P(smooth([(450, 588), (590, 600), (640, 640), (560, 690), (450, 706), (340, 690), (260, 640), (310, 600)]), "#fbfaf5") + P("M300,642 Q450,700 600,642", stroke="#cfcabb", w=6)


def king_fr(c):
    """Casaca azul con flores de lis y corbata de encaje (Luis XIV)."""
    s = suit(c, "#2b4bb0", None, "#f7f5f0")
    for x, y in ((300, 760), (300, 900), (320, 1040), (600, 760), (600, 900), (580, 1040), (250, 830), (650, 830)):
        s += f'<g transform="translate({x},{y})">' + P("M0,-20 Q14,-4 0,16 Q-14,-4 0,-20Z M-4,8 Q-24,8 -20,-10 M4,8 Q24,8 20,-10 M-12,12 L12,12", "#f0c84a", "#f0c84a", 5) + "</g>"
    return s + P("M392,640 Q450,690 508,640 Q540,740 500,800 Q470,780 450,812 Q430,780 400,800 Q360,740 392,640Z", "#ffffff") + P("M420,700 L416,770 M450,706 L450,780 M480,700 L484,770", stroke="#cfcabb", w=6)


def godoy_coat(c):
    s = suit(c, "#7a1f2b", None, "#f7f5f0")
    s += P("M262,700 L640,1100", stroke="#a9cdf0", w=44) + P("M262,700 L640,1100", stroke="#ffffff", w=14)
    s += mirror(P("M232,700 Q200,660 270,650 L330,662 Q330,706 232,700Z", "#e8c25a") + P("M240,704 l-6,34 M262,706 l-4,34 M286,706 l-2,34 M308,704 l0,34", stroke="#e8c25a", w=9))
    return s + P("M380,612 Q450,680 520,612 L524,668 Q450,730 376,668Z", "#ffffff") + E(590, 860, 26, 26, "#e8c25a") + E(590, 860, 11, 11, "#c94f4f", w=5)


def navy_coat(c):
    s = suit(c, "#1f2a4a", "#15151c")
    return s + "".join(E(x, y, 11, 11, "#e8c25a", w=5) for x in (400, 500) for y in (960, 1030, 1100)) + mirror(P("M250,668 L330,640 L340,664 L262,696Z", "#e8c25a"))


def shirt_f(c):
    """Camisa de cuadros de faena (pescador)."""
    s = suit(c, "#4f7d8c", None, "#e9e2cf")
    return s


def jersey(c, col, cuello):
    """Camiseta de fútbol, sin número ni escudo."""
    s = swim(dict(c), "#2f9e8f") + P("M372,612 Q450,690 528,612 L612,650 Q668,680 672,860 L668,1140 L232,1140 L228,860 Q232,680 288,650Z", col)
    return s + P("M372,612 Q450,700 528,612 L546,634 Q450,744 354,634Z", cuello) + mirror(P("M612,700 Q640,860 636,1130", stroke=dark(col, 0.8), w=12))


def hoodie(c):
    s = swim(dict(c), "#2f9e8f")
    body = "M372,612 Q450,690 528,612 L612,650 Q668,680 672,860 L668,1140 L232,1140 L228,860 Q232,680 288,650Z"
    s += P(body, "#f2b23a") + P("M372,612 Q450,730 528,612 L560,640 Q450,800 340,640Z", dark("#f2b23a", 0.85)) + P("M410,716 L406,800 M490,716 L494,800", stroke="#fff", w=9)
    return s + P("M330,960 L570,960 L600,1060 L300,1060Z", dark("#f2b23a", 0.92))


def cap_navy(col="#ffffff", badge="#e8c25a"):
    return (P("M286,250 Q250,130 450,112 Q650,130 614,250 Q450,212 286,250Z", col) + P("M286,250 Q450,212 614,250 L608,300 Q450,262 292,300Z", "#1a2036")
            + P("M296,300 Q450,262 604,300 Q590,346 450,330 Q310,346 296,300Z", "#12121a") + E(450, 214, 26, 30, badge) + P("M450,196 L450,232 M436,216 L464,216", w=6))


def tunica(c, col, tie="#3a3a34", shirt=None, extra=""):
    """Guerrera militar lisa, sin insignias políticas: hombreras, bolsillos y botones."""
    s = suit(c, col, tie, shirt or dark(col, 1.25))
    s += mirror(P("M250,668 L336,640 L344,662 L262,696Z", dark(col, 0.8)) + P("M330,800 L404,800 L400,872 L334,872Z M330,800 L367,826 L404,800", dark(col, 0.92), w=7))
    return s + "".join(E(450, y, 9, 9, "#d8b04a", w=5) for y in (985, 1055)) + extra


def medallas(x=536, y=776, n=3):
    cols = ("#c8102e", "#e8c25a", "#2b5fb0", "#3a8a4a")
    return "".join(f'<rect x="{x + i * 26}" y="{y}" width="26" height="16" fill="{cols[i % 4]}" stroke="{INK}" stroke-width="4"/>' for i in range(n))


def boina(col, badge="#e8c25a"):
    return P("M296,268 Q262,190 330,140 Q440,84 566,132 Q672,176 640,250 Q622,280 590,262 Q450,214 296,268Z", col) + P("M300,262 Q450,212 598,262 L596,288 Q450,240 304,290Z", dark(col, 0.6)) + E(352, 212, 16, 20, badge, w=5)


def gorra_plato(col, badge="#e8c25a", visera="#15151c"):
    return (P("M270,232 Q262,150 450,120 Q638,150 630,232 Q450,190 270,232Z", col) + P("M288,238 Q450,196 612,238 L606,292 Q450,252 294,292Z", dark(col, 0.72))
            + P("M298,292 Q450,254 602,292 Q590,338 450,324 Q310,338 298,292Z", visera) + E(450, 184, 24, 24, badge))


def camuflaje(c):
    s = suit(c, "#6f7a4c", None, "#4a5236")
    for x, y, r in ((300, 780, 34), (360, 930, 40), (560, 820, 36), (610, 980, 42), (290, 1040, 36), (520, 1050, 30), (400, 1060, 24)):
        s += E(x, y, r, r * 0.6, "#47502f" if x % 3 else "#a3925f", "none", 0)
    return s


def bigote(col, w=40, y0=500, h=20):
    """Bigote recortado de semiancho w."""
    return P(f"M{450 - w},{y0 + h} Q{450 - w * 0.7},{y0 - 2} 450,{y0} Q{450 + w * 0.7},{y0 - 2} {450 + w},{y0 + h} Q450,{y0 + h - 7} {450 - w},{y0 + h}Z", col, w=5)


CAST = {
    "pedro_sanchez": dict(      # cara larga y angulosa, cejas rectas y bajas, ojos hundidos, pelo hacia atrás con canas en los lados
        piel="#dfa679", cara=(124, 126, 112, 60, 622), contorno=[(66, 172), (106, 212), (120, 290), (121, 372), (125, 424), (114, 492), (99, 546), (66, 602), (34, 621)],
        ojos=(57, 356, 27, 15, 0.24), iris="#4a2f1c", nariz=(32, 482, 132), boca=(540, 58), labios="#c98468", colorete="#d9795c",
        cejas_d=("M476,330 Q478,317 494,316 Q526,309 548,315 Q562,322 568,340 Q548,327 528,328 Q498,329 477,337Z", "#2e2523"),
        sombra=mirror(P("M590,400 Q560,452 540,470 Q530,520 552,600 L620,560Z", "#b97d54", "none", 0, 'opacity="0.38"') + P("M478,330 Q500,340 530,338 L520,350 L484,352Z", "#8a5636", "none", 0, 'opacity="0.35"')),
        arrugas=mirror(P("M492,474 Q522,498 524,540", stroke="SH", w=7) + P("M552,446 Q538,474 542,506", stroke="SH", w=5) + P("M484,382 q24,13 46,0", stroke="SH", w=5) + P("M464,318 l-3,20", stroke="SH", w=5))
        + P("M396,262 Q450,254 504,262 M408,284 Q450,278 492,284", stroke="SH", w=4) + P("M424,594 Q450,584 476,594", stroke="SH", w=6),
        pelo_detras=mirror(hair([(560, 210), (584, 262), (588, 330), (582, 392), (566, 388), (560, 300)], "#8f898a")),
        pelo=mirror(P("M548,226 Q584,240 587,300 L584,384 L568,392 L566,332 Q562,286 546,258Z", "#a8a3a3") + P("M574,290 L574,366", stroke="#77706f", w=4))
        + hair([(334, 282), (318, 226), (328, 172), (362, 134), (410, 118), (428, 106), (470, 104), (492, 112), (532, 116), (572, 146), (586, 196), (582, 246), (568, 284), (556, 254), (544, 234), (504, 226), (452, 230), (400, 228), (362, 238), (346, 262)], "#3f393b")
        + P("M376,218 Q386,164 446,132 M414,206 Q424,164 486,136 M456,206 Q468,168 526,146 M498,202 Q512,176 556,176", stroke="#776f70", w=6) + P("M346,234 Q348,184 384,154 M548,216 Q566,212 572,236", stroke="#a39c9c", w=7),
        torso=lambda c: suit(c, NAVY, "#c21f2e", pin=pin("#c8102e", "#ffc400")), manga=NAVY),

    "alberto_nunez_feijoo": dict(
        piel="#efbd98", cara=(128, 134, 124, 64, 594), ojos=(60, 354, 28, 18, 0.3), cejas=(15, -2, "#7d7674"), nariz=(37, 468, 104), boca=(524, 58),
        arrugas=lines(84, 452, 546) + mirror(P("M482,394 q26,14 50,0", stroke="SH", w=5)) + P("M392,240 Q450,230 508,240 M400,264 Q450,256 500,264", stroke="SH", w=5),
        pelo=hair([(314, 340), (304, 250), (326, 168), (396, 118), (490, 106), (566, 146), (596, 236), (586, 340), (574, 274), (546, 214), (480, 188), (410, 204), (352, 226), (330, 284)], "#8f8a8d",
                  "M348,196 Q410,136 510,138 M374,212 Q440,158 540,170 M352,224 Q356,196 380,180"),
        torso=lambda c: suit(c, "#3a4d78", None, "#cfe0f5", pin("#c8102e", "#ffc400")), manga="#3a4d78"),

    "conductora": dict(
        piel=SKIN, cara=(130, 138, 112, 40, 574), ojos=(64, 356, 38, 36, 0.05), cejas=(13, -4, "#6b3a1e"), nariz=(24, 454, 60), boca=(508, 54), iris="#3f7a4a",
        pelo_detras=hair([(300, 420), (280, 260), (330, 150), (450, 106), (570, 150), (620, 260), (690, 330), (720, 470), (680, 600), (640, 560), (660, 460), (610, 400), (590, 460)], "#a4552a"),
        pelo=hair([(308, 380), (292, 260), (330, 158), (450, 108), (570, 158), (608, 260), (592, 380), (574, 290), (520, 226), (430, 262), (350, 280), (326, 330)], "#a4552a", "M360,220 Q430,150 540,176"),
        torso=hoodie, manga="#f2b23a", puno="#d99a2b"),

    "jens_stoltenberg": dict(
        piel="#f1c3a4", cara=(130, 128, 112, 50, 592), ojos=(60, 360, 30, 20, 0.3), cejas=(14, 0, "#a08a78"), nariz=(30, 474, 116), boca=(530, 52), iris="#4a78a8",
        arrugas=lines(74, 462, 546) + P("M382,236 Q450,226 518,236 M392,260 Q450,250 508,260 M402,284 Q450,276 498,284", stroke="SH", w=5) + mirror(P("M482,398 q24,14 48,2", stroke="SH", w=5)),
        pelo=hair([(316, 330), (308, 240), (330, 160), (400, 112), (500, 108), (566, 156), (592, 240), (584, 330), (570, 262), (536, 200), (450, 176), (380, 196), (342, 226), (330, 276)], "#b9a894",
                  "M356,190 Q430,132 530,150"),
        torso=lambda c: suit(c, "#26304a", "#2f6fb5", pin=pin("#1c4fa0", "#ffffff")), manga="#26304a"),

    "nuno_melo": dict(
        piel="#e6b48e", cara=(136, 146, 130, 60, 582), ojos=(64, 356, 32, 25, 0.2), cejas=(18, 2, "#3d3432"), nariz=(35, 464, 94), boca=(518, 56),
        arrugas=lines(84, 450, 532) + P("M396,244 Q450,236 504,244", stroke="SH", w=5),
        pelo=hair([(308, 350), (296, 250), (326, 160), (400, 104), (510, 100), (580, 150), (606, 240), (594, 350), (578, 276), (540, 214), (460, 214), (380, 200), (340, 236), (326, 290)], "#6f686a",
                  "M350,190 Q430,126 540,146 M400,196 Q470,150 560,186"),
        barba=P(smooth([(306, 420), (322, 510), (386, 580), (450, 592), (514, 580), (578, 510), (594, 420), (570, 470), (520, 486), (450, 484), (380, 486), (330, 470)]), "#8b8482", w=0, extra='opacity="0.5"'),
        torso=lambda c: suit(c, "#2a3a5c", "#2f7a4d", pin=pin("#046a38", "#da291c")), manga="#2a3a5c"),

    "manuel_godoy": dict(
        piel="#f6cdb0", cara=(134, 150, 132, 56, 578), ojos=(64, 358, 34, 27, 0.25), cejas=(14, -4, "#8a6a42"), nariz=(29, 462, 92), boca=(516, 48), iris="#4a78a8", colorete="#f06a6a",
        orejas=False,
        pelo_detras=hair([(296, 470), (262, 400), (276, 250), (340, 150), (450, 116), (560, 150), (624, 250), (638, 400), (604, 470)], "#e6dccb"),
        pelo=hair([(300, 330), (290, 236), (330, 140), (450, 98), (570, 140), (610, 236), (600, 330), (570, 246), (510, 208), (450, 222), (390, 208), (330, 246)], "#f1e9da", "M350,190 Q440,130 540,170")
        + mirror("".join(P(f"M270,{y} q-34,22 0,40 q46,8 48,-18 q-4,-24 -30,-14", "#f1e9da", w=7) for y in (360, 408))),
        torso=godoy_coat, manga="#7a1f2b", puno="#f7f5f0"),

    "manuel_fraga": dict(
        piel="#ecb793", cara=(146, 164, 158, 92, 582), ojos=(62, 352, 29, 21, 0.3), cejas=(22, 10, "#2f2826"), nariz=(42, 458, 86), boca=(518, 60),
        arrugas=lines(96, 446, 536, 18) + P("M384,240 Q450,230 516,240 M396,266 Q450,258 504,266", stroke="SH", w=5) + P("M392,566 Q450,592 508,566", stroke="SH", w=6),
        pelo=mirror(hair([(300, 370), (284, 290), (300, 214), (346, 176), (352, 214), (326, 270), (322, 330)], "#3a3230")) + hair([(318, 220), (340, 168), (420, 132), (510, 130), (570, 172), (584, 224), (540, 178), (450, 160), (370, 180)], "#3a3230", "M370,166 Q450,140 530,160"),
        torso=lambda c: swim(c, "#274b9b", 26), manga="#ecb793", puno=""),

    "embajador_duke": dict(
        piel="#f3c7a8", cara=(122, 124, 108, 48, 590), ojos=(58, 360, 28, 20, 0.28), cejas=(12, -4, "#b9b1a8"), nariz=(31, 474, 118), boca=(528, 50), iris="#4a78a8",
        arrugas=lines(74, 460, 546) + mirror(P("M480,398 q22,12 44,2", stroke="SH", w=5)),
        pelo=hair([(322, 340), (314, 250), (336, 170), (410, 120), (510, 118), (566, 166), (586, 250), (578, 340), (562, 260), (520, 206), (440, 190), (372, 214), (338, 260)], "#d9d4cc", "M356,196 Q430,140 526,158"),
        torso=lambda c: swim(c, "#b8323a", 0), manga="#f3c7a8", puno=""),

    "pescador": dict(
        piel="#cf9468", cara=(134, 146, 132, 64, 580), ojos=(62, 356, 28, 20, 0.3), cejas=(20, 0, "#5a5250"), nariz=(38, 464, 90), boca=(520, 54),
        arrugas=lines(86, 448, 534) + mirror(P("M540,350 l26,-12 M542,362 l28,0 M540,374 l24,12", stroke="SH", w=5)),
        barba=P(smooth([(308, 430), (330, 520), (390, 584), (450, 594), (510, 584), (570, 520), (592, 430), (560, 480), (510, 494), (450, 488), (390, 494), (340, 480)]), "#6e6664", w=0, extra='opacity="0.45"'),
        pelo=mirror(P("M306,360 Q296,300 312,268 L336,268 Q326,312 330,356Z", "#6e6664", w=6)) + P("M282,262 Q270,130 450,112 Q630,130 618,262 Q450,214 282,262Z", "#23304d") + P("M300,258 Q450,214 600,258 Q640,300 560,304 Q450,268 340,304 Q262,300 300,258Z", "#18223a"),
        torso=shirt_f, manga="#4f7d8c", puno="#40697a"),

    "felipe_iv": dict(
        piel="#f7d3bb", cara=(112, 116, 118, 74, 626), ojos=(54, 356, 28, 22, 0.38), cejas=(9, -4, "#b98a4e"), nariz=(31, 470, 120), boca=(546, 42), iris="#4a78a8", labio="#d0484a", orejas=False,
        arrugas="",
        pelo_detras=hair([(300, 560), (270, 420), (290, 250), (350, 150), (450, 116), (550, 150), (610, 250), (630, 420), (600, 560), (560, 540), (340, 540)], "#c08a48"),
        pelo=hair([(326, 380), (308, 270), (340, 160), (450, 112), (560, 160), (592, 270), (574, 380), (560, 270), (510, 206), (440, 190), (380, 216), (344, 270)], "#cf9a56", "M360,200 Q430,140 530,170 M316,300 Q306,400 322,500"),
        delante=mirror(P("M452,514 Q490,496 522,512 Q552,520 566,484 Q576,530 530,536 Q486,540 452,526Z", "#c08a48", w=6)) + P("M436,600 Q450,590 464,600 Q462,640 450,664 Q438,640 436,600Z", "#c08a48", w=6),
        torso=ruff, manga="#201d28", puno="#fbfaf5"),

    "luis_xiv": dict(
        piel="#f7cfb4", cara=(120, 126, 108, 46, 584), ojos=(60, 356, 33, 27, 0.2), cejas=(13, -4, "#3a2618"), nariz=(33, 466, 108), boca=(520, 46), labio="#d0484a", colorete="#f06a6a", orejas=False,
        pelo_detras=hair([(262, 760), (200, 640), (226, 520), (204, 400), (250, 260), (310, 140), (450, 70), (590, 140), (650, 260), (696, 400), (674, 520), (700, 640), (638, 760), (580, 700), (320, 700)], "#4a2f1e",
                          "M236,420 q40,60 0,130 q-10,60 34,120 M664,420 q-40,60 0,130 q10,60 -34,120 M276,300 q30,70 0,140 M624,300 q-30,70 0,140"),
        pelo=hair([(318, 420), (270, 300), (320, 150), (400, 82), (450, 130), (500, 82), (580, 150), (630, 300), (582, 420), (566, 290), (520, 210), (450, 176), (380, 210), (334, 290)], "#5a3a26",
                  "M340,220 Q360,150 420,130 M560,220 Q540,150 480,130 M306,300 q20,40 4,80 M594,300 q-20,40 -4,80"),
        delante=mirror(P("M452,504 Q474,496 494,506", stroke="#3a2618", w=9)),
        torso=king_fr, manga="#2b4bb0", puno="#ffffff"),

    "marino_es": dict(
        piel="#e2ab80", cara=(134, 142, 124, 56, 578), ojos=(62, 366, 32, 26, 0.12), cejas=(17, 0, "#3a2a22"), nariz=(33, 466, 74), boca=(518, 54),
        pelo=mirror(P("M308,390 Q300,330 312,290 L334,290 Q326,340 330,386Z", "#3a2a22", w=6)) + cap_navy(), arrugas=lines(80, 452, 532),
        torso=lambda c: navy_coat(c) + pin("#c8102e", "#ffc400"), manga="#1f2a4a"),

    "marino_fr": dict(
        piel="#f4c9ab", cara=(124, 130, 110, 46, 588), ojos=(58, 366, 30, 24, 0.15), cejas=(12, -4, "#a8763c"), nariz=(29, 470, 84), boca=(530, 48), iris="#4a78a8",
        pelo=mirror(P("M318,390 Q310,330 320,290 L340,290 Q334,340 338,386Z", "#b8823f", w=6)) + cap_navy(), arrugas="",
        delante=mirror(P("M452,506 Q486,492 520,514 Q490,522 452,516Z", "#b8823f", w=6)),
        torso=lambda c: navy_coat(c) + f'<rect x="352" y="786" width="12" height="22" fill="#1c3f94"/><rect x="364" y="786" width="11" height="22" fill="#fff"/><rect x="375" y="786" width="11" height="22" fill="#d8232f"/><rect x="352" y="786" width="34" height="22" fill="none" stroke="{INK}" stroke-width="5"/>', manga="#1f2a4a"),

    # ---- historia de España y del siglo XX ----
    "franco_mayor": dict(       # años 60: calvo, pelo blanco a los lados, bigote fino, mejillas caídas
        piel="#ecc0a0", cara=(130, 140, 142, 84, 590), ojos=(58, 358, 28, 20, 0.32), cejas=(11, 4, "#8f8a86"), nariz=(37, 470, 104), boca=(536, 40),
        arrugas=lines(80, 462, 560, 22) + mirror(P("M480,392 q26,18 50,2 M484,406 q22,14 42,4", stroke="SH", w=5) + P("M404,586 Q392,604 396,624", stroke="SH", w=5)) + P("M390,250 Q450,240 510,250 M398,274 Q450,266 502,274", stroke="SH", w=5),
        pelo=mirror(hair([(312, 400), (292, 330), (298, 254), (322, 222), (336, 260), (326, 320), (328, 384)], "#d8d4cf")), delante=bigote("#9a948f", 40, 500, 16),
        torso=lambda c: tunica(c, "#6d6a45", extra=medallas(530, 770, 3)), manga="#6d6a45", puno="#5a5738"),

    "franco_1940": dict(        # 47 años: cara redonda, entradas, pelo negro hacia atrás, bigote corto
        piel="#e8b792", cara=(136, 154, 144, 74, 574), ojos=(60, 354, 32, 25, 0.16), cejas=(15, 0, "#241d1c"), nariz=(35, 464, 96), boca=(530, 42),
        arrugas=lines(92, 456, 536),
        pelo=mirror(P("M306,372 Q292,300 306,236 L336,226 Q324,300 330,370Z", "#241d1c", w=6)) + hair([(312, 262), (318, 190), (370, 138), (450, 122), (530, 138), (582, 190), (588, 262), (556, 206), (500, 184), (450, 200), (400, 184), (344, 206)], "#241d1c", "M362,170 Q430,136 520,152"),
        delante=bigote("#241d1c", 44, 494, 18),
        torso=lambda c: tunica(c, "#7c7650", extra=medallas(536, 772, 2) + P("M262,700 L640,1100", stroke="#a3242f", w=26, extra='opacity="0"')), manga="#7c7650", puno="#645f3f"),

    "guillermo_velarde": dict(  # físico y general del Aire
        piel="#ecbd99", cara=(130, 134, 118, 54, 590), ojos=(62, 356, 28, 22, 0.2), cejas=(14, 0, "#4a4442"), nariz=(34, 470, 106), boca=(528, 50),
        gafas=glasses(62, 358, 46, 36, "#2a2a30"), arrugas=lines(80, 460, 540) + P("M398,262 Q450,254 502,262", stroke="SH", w=5),
        pelo=hair([(314, 350), (304, 256), (330, 170), (400, 122), (500, 116), (566, 160), (594, 250), (586, 350), (570, 280), (530, 210), (440, 196), (370, 214), (334, 280)], "#4a4442", "M352,196 Q430,138 530,154"),
        torso=lambda c: suit(c, "#e9ecef", "#2f4f8f", "#cfe0f5", P("M536,790 L600,790 L596,860 L540,860Z", "#dfe3e8", w=6) + P("M556,770 L556,810 M576,774 L576,810", stroke="#c8102e", w=8)), manga="#e9ecef", puno="#cfe0f5"),

    "jose_maria_aznar": dict(   # bigote ancho, pelo oscuro con raya, cejas marcadas
        piel="#e6b48e", cara=(128, 136, 122, 58, 584), ojos=(60, 356, 28, 20, 0.28), cejas=(17, 3, "#2a2120"), nariz=(33, 460, 98), boca=(532, 50),
        arrugas=lines(86, 452, 544),
        pelo=hair([(310, 372), (296, 262), (320, 166), (392, 110), (500, 104), (576, 152), (604, 250), (592, 372), (576, 286), (556, 222), (500, 190), (420, 202), (372, 186), (338, 240), (328, 300)], "#2f2625", "M352,190 Q420,132 540,148 M380,172 Q450,140 556,176"),
        delante=P("M380,522 Q392,480 450,484 Q508,480 520,522 Q486,512 450,512 Q414,512 380,522Z", "#2a2120", w=6),
        torso=lambda c: suit(c, "#2b3350", "#2f5fae", pin=pin("#c8102e", "#ffc400")), manga="#2b3350"),

    "federico_trillo": dict(    # cara ancha, pelo canoso hacia atrás, gafas finas
        piel="#edbb98", cara=(138, 152, 140, 74, 584), ojos=(62, 356, 28, 21, 0.24), cejas=(14, 0, "#5a5250"), nariz=(37, 464, 96), boca=(524, 56),
        gafas=glasses(62, 358, 44, 32, "#8a6a3a"), arrugas=lines(92, 454, 538),
        pelo=hair([(304, 352), (292, 250), (322, 164), (400, 116), (506, 114), (580, 164), (610, 250), (598, 352), (584, 276), (550, 206), (450, 180), (352, 206), (318, 276)], "#7a7270", "M346,192 Q430,134 548,164 M380,168 Q450,140 520,146"),
        torso=lambda c: suit(c, "#33363f", "#8a2434", pin=pin("#c8102e", "#ffc400")), manga="#33363f"),

    "colin_powell": dict(       # pelo corto canoso, gafas metálicas, traje oscuro
        piel="#b98560", cara=(136, 148, 136, 68, 584), ojos=(62, 356, 28, 21, 0.24), cejas=(14, 0, "#4a403c"), nariz=(42, 466, 90), boca=(526, 58), colorete="#a86a4a",
        gafas=glasses(62, 358, 44, 32, "#b8a067"), arrugas=lines(92, 454, 540) + P("M396,260 Q450,252 504,260", stroke="SH", w=5),
        pelo=hair([(312, 318), (306, 236), (336, 166), (410, 134), (490, 134), (564, 166), (594, 236), (588, 318), (574, 256), (536, 206), (450, 190), (364, 206), (326, 256)], "#8d8682"),
        torso=lambda c: suit(c, "#262a38", "#b02a3a", pin=pin("#2b4bb0", "#ffffff")), manga="#262a38"),

    "gendarme_ma": dict(
        piel="#cf9a6c", cara=(132, 142, 124, 56, 580), ojos=(62, 366, 32, 25, 0.14), cejas=(18, 0, "#241c1a"), nariz=(35, 466, 80), boca=(526, 50),
        pelo=mirror(P("M308,390 Q300,330 312,290 L334,290 Q326,340 330,386Z", "#241c1a", w=6)) + gorra_plato("#7d8a96"), arrugas=lines(80, 454, 534),
        delante=P("M392,508 Q450,482 508,508 Q450,502 392,508Z", "#241c1a", w=6),
        torso=lambda c: tunica(c, "#8896a3", "#22303c", extra=P("M346,792 h42 v26 h-42Z", "#c1272d", w=5) + P("M367,796 l3,9 h9 l-7,5 3,8 -8,-5 -8,5 3,-8 -7,-5 h9Z", "#0b6b3a", "#0b6b3a", 1)), manga="#8896a3", puno="#6d7a86"),

    "soldado_es": dict(         # Operaciones Especiales: boina verde
        piel="#e2ab80", cara=(134, 142, 128, 62, 580), ojos=(62, 362, 31, 24, 0.14), cejas=(17, 2, "#3a2a22"), nariz=(33, 464, 78), boca=(520, 54),
        pelo=mirror(P("M306,390 Q300,330 312,280 L334,280 Q326,340 330,386Z", "#3a2a22", w=6)) + boina("#2f6b3f"), arrugas=lines(82, 452, 532),
        torso=lambda c: camuflaje(c) + pin("#c8102e", "#ffc400"), manga="#6f7a4c", puno="#5a6440"),

    "soldado_azul": dict(       # voluntario de la División Azul: abrigo y gorro de invierno, sin insignias
        piel="#e6b390", cara=(128, 134, 116, 54, 584), ojos=(60, 362, 32, 26, 0.12), cejas=(16, -6, "#3a2a22"), nariz=(32, 466, 80), boca=(526, 46), nariz_col="#e08a78",
        pelo=P("M282,300 Q276,150 450,122 Q624,150 618,300 Q450,240 282,300Z", "#6a6d70") + P("M286,300 Q450,238 614,300 L622,410 L584,410 L576,322 Q450,282 324,322 L316,410 L278,410Z", "#555a5e"),
        torso=lambda c: tunica(c, "#7b8288", "#4a4f55", extra=P("M352,786 h40 v24 h-40Z", "#c8102e", w=5) + f'<rect x="354" y="794" width="36" height="8" fill="#ffc400"/>'), manga="#7b8288", puno="#5e646a"),

    "hassan_ii": dict(          # traje claro, pelo negro corto y entradas, cejas arqueadas
        piel="#cf9a70", cara=(122, 126, 108, 48, 590), ojos=(60, 356, 32, 23, 0.24), cejas=(15, -6, "#1d1716"), nariz=(35, 472, 112), boca=(532, 50),
        arrugas=lines(76, 462, 544) + P("M400,262 Q450,254 500,262", stroke="SH", w=5),
        pelo=mirror(P("M318,376 Q306,310 316,244 L340,236 Q332,310 336,374Z", "#1d1716", w=6)) + hair([(322, 268), (324, 196), (368, 144), (450, 124), (532, 144), (576, 196), (578, 268), (548, 214), (504, 190), (450, 184), (396, 190), (352, 214)], "#1d1716", "M364,176 Q440,140 520,158"),
        torso=lambda c: suit(c, "#e4dccb", "#1f6b45", "#ffffff", P("M346,786 h42 v26 h-42Z", "#c1272d", w=5)), manga="#e4dccb"),

    "juan_carlos": dict(        # 1975: alto, rubio oscuro con raya, uniforme
        piel="#f0c09c", cara=(126, 130, 118, 60, 600), ojos=(60, 356, 29, 21, 0.24), cejas=(14, -2, "#8a6a42"), nariz=(35, 478, 122), boca=(538, 54), iris="#4a78a8",
        arrugas=lines(80, 470, 556),
        pelo=hair([(312, 372), (300, 258), (324, 164), (398, 106), (506, 102), (576, 150), (602, 252), (590, 372), (576, 288), (554, 220), (500, 180), (400, 196), (346, 232), (328, 300)], "#a37a48", "M350,186 Q430,126 548,146 M392,176 Q470,140 566,186"),
        torso=lambda c: tunica(c, "#77784f", "#5c5a38", extra=medallas(530, 770, 2)), manga="#77784f", puno="#5f6040"),

    "fraga_traje": dict(        # Fraga de ministro, con traje
        piel="#ecb793", cara=(146, 164, 158, 92, 582), ojos=(62, 352, 29, 21, 0.3), cejas=(22, 10, "#2f2826"), nariz=(42, 458, 86), boca=(518, 60),
        arrugas=lines(96, 446, 536, 18) + P("M384,240 Q450,230 516,240 M396,266 Q450,258 504,266", stroke="SH", w=5) + P("M392,566 Q450,592 508,566", stroke="SH", w=6),
        pelo=mirror(hair([(300, 370), (284, 290), (300, 214), (346, 176), (352, 214), (326, 270), (322, 330)], "#3a3230")) + hair([(318, 220), (340, 168), (420, 132), (510, 130), (570, 172), (584, 224), (540, 178), (450, 160), (370, 180)], "#3a3230", "M370,166 Q450,140 530,160"),
        torso=lambda c: suit(c, "#2c2f3a", "#4a4f5c"), manga="#2c2f3a"),

    "francisco_macias": dict(
        piel="#6b4630", cara=(130, 138, 122, 56, 586), ojos=(62, 358, 31, 24, 0.18), cejas=(15, 2, "#17110f"), nariz=(44, 470, 84), boca=(530, 54), colorete="#8a4a36",
        arrugas=lines(86, 460, 542),
        pelo=hair([(314, 316), (306, 236), (334, 162), (410, 126), (490, 126), (566, 162), (594, 236), (586, 316), (572, 256), (530, 208), (450, 196), (370, 208), (328, 256)], "#17110f"),
        torso=lambda c: suit(c, "#3b3f4c", "#8a2434"), manga="#3b3f4c"),

    "teodoro_obiang": dict(     # pelo muy corto, cara delgada, gafas
        piel="#7a5138", cara=(124, 130, 114, 50, 590), ojos=(60, 358, 29, 21, 0.26), cejas=(12, 0, "#2a201c"), nariz=(42, 474, 92), boca=(534, 52), colorete="#8f5038",
        gafas=glasses(60, 360, 44, 32, "#c0a468"), arrugas=lines(80, 464, 548) + P("M398,262 Q450,254 502,262", stroke="SH", w=5),
        pelo=hair([(320, 306), (314, 236), (342, 170), (412, 138), (488, 138), (558, 170), (586, 236), (580, 306), (566, 252), (528, 210), (450, 198), (372, 210), (334, 252)], "#3a3230"),
        torso=lambda c: suit(c, "#20242f", "#2f5fae"), manga="#20242f"),

    "adolf_hitler": dict(       # solo contexto histórico: uniforme gris liso, SIN símbolos
        piel="#eec3a6", cara=(126, 130, 114, 52, 584), ojos=(60, 356, 29, 21, 0.24), cejas=(14, 6, "#2a2120"), nariz=(37, 470, 104), boca=(534, 42), iris="#5a86a8",
        arrugas=lines(80, 460, 544) + mirror(P("M484,390 q24,14 44,2", stroke="SH", w=5)),
        pelo=hair([(312, 372), (300, 262), (322, 168), (392, 116), (500, 110), (574, 158), (602, 256), (590, 372), (576, 290), (556, 226), (520, 196), (470, 220), (400, 290), (346, 306), (330, 300)], "#2a2120", "M350,200 Q410,140 530,144 M352,250 Q410,190 520,166"),
        delante=P("M424,488 L476,488 L480,518 L420,518Z", "#2a2120", w=5),
        torso=lambda c: tunica(c, "#8a8c80", "#26262c", "#ece8dc"), manga="#8a8c80", puno="#6f7167"),

    "benito_mussolini": dict(   # calvo, mandíbula muy ancha; sin símbolos
        piel="#e2ae88", cara=(136, 158, 166, 98, 592), ojos=(62, 352, 33, 27, 0.08), cejas=(19, 8, "#2a2120"), nariz=(40, 462, 92), boca=(528, 58),
        arrugas=lines(98, 452, 544, 14) + P("M396,574 Q450,596 504,574", stroke="SH", w=6) + P("M392,246 Q450,238 508,246", stroke="SH", w=5),
        pelo=mirror(P("M312,380 Q300,330 310,282 L330,280 Q324,330 328,378Z", "#6a5e58", w=6, extra='opacity="0.8"')),
        torso=lambda c: tunica(c, "#4c5344", "#26262c", "#d9d5c5"), manga="#4c5344", puno="#3c4236"),

    "felipe_ii": dict(          # negro austero, gola pequeña, barba rubia corta
        piel="#f4d0b6", cara=(116, 120, 112, 58, 606), ojos=(56, 356, 29, 22, 0.3), cejas=(11, -2, "#a5763c"), nariz=(31, 470, 110), boca=(536, 42), iris="#4a78a8", labio="#d0484a",
        barba=P(smooth([(326, 420), (340, 520), (394, 600), (450, 622), (506, 600), (560, 520), (574, 420), (546, 486), (506, 500), (450, 494), (394, 500), (354, 486)]), "#b98a4e", w=6),
        pelo=P("M322,300 Q318,170 450,140 Q582,170 578,300 Q560,236 450,226 Q340,236 322,300Z", "#a5763c") + P("M300,246 Q310,96 450,84 Q590,96 600,246 Q450,196 300,246Z", "#1c1a22") + P("M296,240 Q450,190 604,240 L606,272 Q450,226 294,272Z", "#2a2733") + E(560, 176, 14, 18, "#f7f5f0", w=5),
        delante=P("M392,516 Q450,490 508,516 Q450,508 392,516Z", "#a5763c", w=5),
        torso=ruff, manga="#201d28", puno="#fbfaf5"),

    "dwight_eisenhower": dict(  # calvo, sonrisa ancha, ojos azules
        piel="#f2c3a4", cara=(136, 142, 126, 62, 588), ojos=(62, 360, 29, 21, 0.24), cejas=(11, -4, "#c9b9a4"), nariz=(35, 470, 100), boca=(522, 68), iris="#3f7fc0",
        arrugas=lines(94, 452, 548) + P("M386,240 Q450,230 514,240 M396,264 Q450,256 504,264", stroke="SH", w=5) + mirror(P("M548,372 l24,-10 M550,384 l26,0", stroke="SH", w=5)),
        pelo=mirror(hair([(306, 392), (292, 330), (300, 262), (322, 234), (334, 270), (324, 322), (326, 380)], "#ddd2c2")),
        torso=lambda c: suit(c, "#4a5060", "#2b4a86", pin=pin("#2b4bb0", "#ffffff")), manga="#4a5060"),

    "juan_negrin": dict(        # cara redonda y carnosa, gafas redondas, pelo negro peinado hacia atrás
        piel="#dca27a", cara=(142, 158, 152, 84, 588), ojos=(62, 356, 28, 21, 0.24), cejas=(16, 2, "#211c1c"), nariz=(40, 462, 92), boca=(524, 58),
        gafas=glasses(62, 358, 50, 46, "#3a2c22"), arrugas=lines(96, 452, 540),
        pelo=hair([(306, 336), (294, 240), (326, 158), (400, 116), (500, 114), (574, 156), (606, 240), (594, 336), (578, 262), (540, 206), (450, 184), (360, 206), (322, 262)], "#211c1c", "M352,190 Q440,130 548,186 M390,176 Q460,142 540,178"),
        torso=lambda c: suit(c, "#3f3a40", "#7a2230"), manga="#3f3a40"),

    "iosif_stalin": dict(       # pelo gris espeso hacia atrás, bigote ancho, guerrera lisa sin insignias
        piel="#e0aa82", cara=(128, 138, 126, 58, 586), ojos=(58, 356, 28, 19, 0.3), cejas=(19, 4, "#2e2826"), nariz=(42, 464, 96), boca=(540, 44),
        arrugas=lines(88, 456, 544) + mirror(P("M484,390 q22,12 42,0", stroke="SH", w=5)),
        pelo=hair([(312, 340), (300, 240), (320, 150), (390, 98), (500, 92), (574, 140), (604, 236), (590, 340), (576, 270), (546, 214), (450, 190), (356, 214), (326, 270)], "#4a4444", "M344,196 Q420,112 540,140 M384,190 Q460,126 560,186"),
        delante=P("M372,524 Q382,494 450,498 Q518,494 528,524 Q500,536 450,520 Q400,536 372,524Z", "#3a3230", w=6),
        torso=lambda c: tunica(c, "#8d8a78", None, "#8d8a78"), manga="#8d8a78", puno="#726f5e"),

    "felipe_gonzalez": dict(    # 1982: pelo negro largo y con volumen, labios gruesos, patillas
        piel="#d99c72", cara=(132, 142, 128, 60, 588), ojos=(60, 358, 31, 22, 0.26), cejas=(18, 0, "#1c1717"), nariz=(40, 468, 100), boca=(528, 66), labio="#b8604e",
        arrugas=lines(88, 456, 546),
        pelo_detras=hair([(300, 440), (278, 320), (290, 200), (350, 120), (450, 96), (550, 120), (612, 200), (624, 320), (602, 440)], "#1c1717"),
        pelo=hair([(312, 420), (294, 300), (300, 200), (360, 116), (460, 90), (560, 116), (610, 200), (608, 300), (590, 420), (578, 320), (560, 256), (510, 240), (440, 200), (380, 250), (336, 276), (326, 330)], "#1c1717", "M344,200 Q420,120 540,146 M400,196 Q470,140 570,196"),
        torso=lambda c: suit(c, "#6a5a48", "#7a2230"), manga="#6a5a48"),

    "antonio_tejero": dict(     # tricornio y bigote
        piel="#dba27c", cara=(130, 142, 134, 66, 586), ojos=(60, 362, 28, 19, 0.28), cejas=(19, 6, "#231d1c"), nariz=(38, 468, 96), boca=(540, 50),
        arrugas=lines(88, 460, 546),
        pelo=mirror(P("M308,380 Q298,320 306,280 L330,280 Q326,330 330,376Z", "#231d1c", w=6)) + P("M250,250 Q300,120 450,112 Q600,120 650,250 Q560,226 450,226 Q340,226 250,250Z", "#17171d")
        + P("M236,262 Q330,214 450,214 Q570,214 664,262 L650,306 Q560,262 450,262 Q340,262 250,306Z", "#26262e") + P("M300,196 Q360,146 440,140", stroke="#5a5a68", w=10),
        delante=P("M388,520 Q396,496 450,502 Q504,496 512,520 Q480,526 450,516 Q420,526 388,520Z", "#231d1c", w=6),
        torso=lambda c: tunica(c, "#5f7350", "#2c3426", "#7d9068"), manga="#5f7350", puno="#4a5a3e"),

    "adolfo_suarez": dict(      # pelo negro con raya al lado, mandíbula marcada, sonrisa
        piel="#dda47c", cara=(126, 134, 124, 62, 596), ojos=(58, 358, 29, 20, 0.26), cejas=(17, 0, "#1d1919"), nariz=(35, 472, 104), boca=(532, 60),
        arrugas=lines(84, 460, 550) + P("M448,580 l0,12", stroke="SH", w=6),
        pelo=hair([(314, 356), (302, 256), (322, 164), (390, 112), (500, 106), (574, 152), (600, 250), (588, 356), (574, 280), (556, 214), (500, 196), (420, 176), (356, 216), (328, 286)], "#1d1919", "M350,190 Q420,126 540,146 M396,170 Q480,136 566,190"),
        torso=lambda c: suit(c, "#2e3a52", "#5a6a8c"), manga="#2e3a52"),

    "gutierrez_mellado": dict(  # mayor, delgado, pelo blanco escaso, gafas; de paisano
        piel="#ecbf9e", cara=(118, 122, 106, 46, 594), ojos=(57, 360, 27, 18, 0.32), cejas=(12, -2, "#b9b2ac"), nariz=(33, 474, 114), boca=(536, 46),
        gafas=glasses(58, 362, 46, 34, "#4a4038"), arrugas=lines(76, 462, 550) + P("M390,246 Q450,236 510,246 M398,270 Q450,262 502,270", stroke="SH", w=5),
        pelo=mirror(hair([(318, 384), (302, 330), (306, 262), (336, 212), (350, 246), (334, 290), (334, 372)], "#d8d3cf")) + hair([(330, 236), (360, 180), (450, 158), (540, 180), (570, 236), (520, 204), (450, 194), (380, 204)], "#d8d3cf"),
        torso=lambda c: suit(c, "#474d5a", "#23262e"), manga="#474d5a"),

    "santiago_carrillo": dict(  # 1981: gafas grandes, entradas, cara redonda
        piel="#e8b591", cara=(134, 148, 140, 74, 580), ojos=(62, 358, 29, 20, 0.28), cejas=(14, 0, "#6a5f5a"), nariz=(42, 460, 88), boca=(522, 58),
        gafas=glasses(63, 360, 54, 42, "#3a2c22"), arrugas=lines(92, 450, 538) + P("M392,250 Q450,240 508,250", stroke="SH", w=5),
        pelo=mirror(hair([(306, 384), (290, 320), (296, 246), (330, 196), (350, 226), (328, 280), (326, 372)], "#7a6f6a")) + hair([(326, 232), (356, 178), (450, 156), (544, 178), (574, 232), (520, 196), (450, 186), (380, 196)], "#7a6f6a"),
        torso=lambda c: suit(c, "#5b4a3e", "#2f3a4c"), manga="#5b4a3e"),

    "stanislav_petrov": dict(   # 44 años, uniforme gris azulado liso
        piel="#eebd9c", cara=(124, 130, 116, 54, 592), ojos=(58, 358, 29, 20, 0.28), cejas=(13, -2, "#6a5240"), nariz=(36, 472, 104), boca=(536, 50), iris="#5a86a8",
        arrugas=lines(80, 462, 546) + P("M394,256 Q450,248 506,256", stroke="SH", w=5),
        pelo=hair([(316, 340), (304, 250), (326, 166), (400, 114), (500, 112), (570, 156), (596, 246), (584, 340), (570, 268), (536, 208), (450, 188), (376, 206), (334, 270)], "#7a5f48", "M350,190 Q430,130 540,160"),
        torso=lambda c: tunica(c, "#5d6b7c", "#26262c", "#cfd8df"), manga="#5d6b7c", puno="#4a5563"),

    "yupik": dict(              # vecino de Diómedes Menor, con parka
        piel="#d09a6c", cara=(138, 154, 138, 66, 578), ojos=(62, 360, 28, 17, 0.26), cejas=(12, 0, "#1d1919"), nariz=(34, 458, 84), boca=(518, 60), colorete="#d8684e",
        arrugas=lines(90, 448, 530),
        pelo_detras=P(smooth([(230, 420), (240, 220), (330, 110), (450, 84), (570, 110), (660, 220), (670, 420), (620, 600), (450, 660), (280, 600)]), "#e9e0cf", w=11),
        pelo=hair([(312, 340), (300, 250), (330, 170), (450, 136), (570, 170), (600, 250), (588, 340), (566, 256), (500, 222), (450, 228), (400, 222), (334, 256)], "#1d1919"),
        torso=lambda c: swim(dict(c), "#2f5f8f") + P("M372,612 Q450,690 528,612 L612,650 Q668,680 672,860 L668,1140 L232,1140 L228,860 Q232,680 288,650Z", "#2f6f9f") + P("M450,660 L450,1140", stroke=INK, w=8) + P("M300,650 Q450,760 600,650 L590,612 Q450,700 310,612Z", "#e9e0cf"), manga="#2f6f9f", puno="#e9e0cf"),

    "massiel": dict(            # 1968: melena corta castaña con volumen, vestido claro
        piel="#eebc98", cara=(126, 134, 108, 40, 580), ojos=(64, 356, 38, 32, 0.08), cejas=(11, -4, "#4a2f20"), nariz=(27, 460, 72), boca=(516, 58), iris="#5a3a22", labio="#d0444e",
        pelo_detras=hair([(296, 440), (262, 300), (290, 150), (450, 78), (610, 150), (638, 300), (610, 440), (640, 520), (570, 500), (330, 500), (260, 520)], "#5a3826"),
        pelo=hair([(306, 400), (286, 270), (320, 150), (450, 92), (580, 150), (614, 270), (594, 400), (578, 310), (540, 240), (470, 262), (390, 226), (336, 290), (324, 340)], "#5a3826", "M340,210 Q430,120 560,176 M380,200 Q460,150 570,220"),
        torso=lambda c: swim(dict(c), "#f3ece0") + P("M330,650 Q450,760 570,650 L640,690 Q668,860 700,1140 L200,1140 Q232,860 260,690Z", "#f6f1e6") + "".join(E(x, y, 13, 13, c2, w=4) for x, y, c2 in ((330, 800, "#e86a8a"), (400, 880, "#f2b23a"), (500, 830, "#6aa8d8"), (570, 900, "#e86a8a"), (360, 980, "#6aa8d8"), (470, 1000, "#f2b23a"), (590, 1030, "#6aa8d8"))),
        manga="#eebc98", puno=""),

    "joan_manuel_serrat": dict( # 1968: joven, melena castaña, jersey de cuello alto
        piel="#e9b48e", cara=(122, 128, 114, 50, 590), ojos=(58, 358, 30, 21, 0.26), cejas=(14, 0, "#4a3426"), nariz=(35, 470, 104), boca=(532, 54),
        arrugas=lines(80, 462, 544),
        pelo_detras=hair([(308, 450), (282, 320), (296, 190), (360, 112), (450, 90), (540, 112), (606, 190), (620, 320), (592, 450)], "#5a3f2c"),
        pelo=hair([(318, 420), (300, 290), (312, 184), (376, 110), (470, 92), (560, 122), (602, 200), (602, 300), (584, 420), (572, 320), (556, 250), (490, 268), (410, 236), (350, 280), (332, 330)], "#5a3f2c", "M350,196 Q430,124 540,150"),
        torso=lambda c: suit(c, "#3b4456", None, "#1f242e") + P("M384,600 Q450,640 516,600 L520,660 Q450,700 380,660Z", "#1f242e"), manga="#3b4456"),

    "boris_skossyreff": dict(   # 1934: pelo oscuro engominado con raya, monóculo, traje claro
        piel="#efc09c", cara=(122, 128, 114, 50, 590), ojos=(58, 358, 29, 20, 0.26), cejas=(12, -6, "#3a2a22"), nariz=(33, 472, 108), boca=(530, 52), iris="#5a86a8",
        arrugas=lines(76, 462, 542),
        pelo=hair([(322, 330), (314, 240), (336, 166), (400, 128), (500, 124), (564, 160), (588, 240), (580, 330), (566, 254), (530, 196), (420, 172), (366, 206), (336, 262)], "#33241c", "M396,150 Q470,150 556,216 M420,144 Q500,146 566,200"),
        delante=E(508, 360, 46, 46, "none", "#d8b04a", 8) + P("M552,374 Q596,470 560,640", stroke="#d8b04a", w=5),
        torso=lambda c: suit(c, "#cfc4ac", "#7a2230"), manga="#cfc4ac"),

    "obispo_urgell": dict(      # obispo: solideo morado, sotana negra con botones morados y cruz
        piel="#eab891", cara=(134, 146, 136, 70, 584), ojos=(60, 358, 28, 19, 0.28), cejas=(14, 0, "#8d8682"), nariz=(38, 464, 90), boca=(526, 50),
        gafas=glasses(60, 360, 46, 40, "#4a4038"), arrugas=lines(90, 456, 542),
        pelo=mirror(hair([(310, 380), (296, 320), (308, 250), (340, 206), (346, 250), (332, 300), (330, 370)], "#a8a19c")) + P("M330,214 Q350,120 450,112 Q550,120 570,214 Q450,168 330,214Z", "#7a2a6e") + P("M450,112 L450,98", stroke=INK, w=9),
        torso=lambda c: suit(c, "#26222c", None, "#26222c") + P("M380,612 Q450,668 520,612 L524,650 Q450,706 376,650Z", "#ffffff") + "".join(E(450, y, 9, 9, "#a03a8e", w=5) for y in range(730, 1120, 48))
        + P("M330,650 Q450,900 570,650", stroke="#d8b04a", w=8) + P("M450,800 L450,892 M420,826 L480,826", stroke=INK, w=26) + P("M450,804 L450,888 M424,826 L476,826", stroke="#e8c25a", w=14), manga="#26222c", puno="#7a2a6e"),

    "guardia_civil": dict(      # años 30: tricornio, sin parecido con nadie
        piel="#e0aa82", cara=(130, 138, 122, 58, 582), ojos=(62, 362, 31, 24, 0.16), cejas=(16, 0, "#3a2a22"), nariz=(34, 464, 82), boca=(524, 52),
        arrugas=lines(82, 454, 534),
        pelo=mirror(P("M308,380 Q298,320 306,280 L330,280 Q326,330 330,376Z", "#3a2a22", w=6)) + P("M250,250 Q300,120 450,112 Q600,120 650,250 Q560,226 450,226 Q340,226 250,250Z", "#17171d")
        + P("M236,262 Q330,214 450,214 Q570,214 664,262 L650,306 Q560,262 450,262 Q340,262 250,306Z", "#26262e") + P("M300,196 Q360,146 440,140", stroke="#5a5a68", w=10),
        torso=lambda c: tunica(c, "#5f7350", None, "#5f7350") + P("M262,690 L640,1090", stroke="#d8b04a", w=26), manga="#5f7350", puno="#4a5a3e"),

    "alejandro_ii": dict(       # zar: pelo corto, bigote unido a patillas anchas, uniforme azul oscuro
        piel="#f0c6a4", cara=(128, 134, 118, 56, 588), ojos=(60, 358, 32, 24, 0.22), cejas=(14, -2, "#4a3426"), nariz=(34, 468, 102), boca=(540, 44), iris="#5a86a8",
        arrugas=lines(84, 460, 530),
        pelo=hair([(314, 330), (304, 244), (328, 168), (400, 124), (500, 122), (570, 164), (598, 244), (586, 330), (570, 266), (536, 212), (450, 190), (370, 212), (334, 266)], "#4a3426", "M352,192 Q430,140 540,166"),
        delante=P("M314,392 L338,392 Q346,470 392,506 Q420,496 450,506 Q480,496 508,506 Q554,470 562,392 L586,392 Q598,500 540,556 Q510,548 490,526 Q470,520 450,526 Q430,520 410,526 Q390,548 360,556 Q302,500 314,392Z", "#5a4030", w=7),
        torso=lambda c: tunica(c, "#26365c", None, "#26365c") + P("M390,612 Q450,650 510,612 L516,660 Q450,700 384,660Z", "#b8323a") + mirror(P("M232,700 Q200,660 270,650 L330,662 Q330,706 232,700Z", "#e8c25a") + P("M240,704 l-6,34 M262,706 l-4,34 M286,706 l-2,34 M308,704 l0,34", stroke="#e8c25a", w=9)), manga="#26365c", puno="#b8323a"),

    "william_seward": dict(     # mayor, nariz grande, pelo blanco revuelto, pajarita
        piel="#f0c4a6", cara=(122, 128, 112, 48, 592), ojos=(56, 356, 27, 18, 0.32), cejas=(18, 0, "#d8d0c6"), nariz=(42, 484, 126), boca=(544, 48),
        arrugas=lines(78, 470, 556) + P("M396,250 Q450,240 504,250 M404,276 Q450,268 496,276", stroke="SH", w=5) + mirror(P("M480,394 q22,12 44,2", stroke="SH", w=5)),
        pelo=hair([(312, 400), (286, 330), (300, 270), (280, 216), (330, 196), (346, 140), (410, 146), (460, 108), (510, 144), (566, 140), (578, 200), (620, 220), (598, 276), (614, 336), (588, 400), (572, 300), (540, 226), (450, 200), (366, 226), (332, 300)], "#e2dcd2", "M350,196 Q420,160 540,180"),
        torso=lambda c: suit(c, "#2b2a33", None) + P("M450,640 L388,606 L388,680Z M450,640 L512,606 L512,680Z", "#1c1b22"), manga="#2b2a33"),

    "evo_morales": dict(        # flequillo negro, chaqueta oscura con franjas andinas
        piel="#b87a50", cara=(138, 150, 136, 68, 580), ojos=(62, 358, 28, 18, 0.28), cejas=(15, 2, "#17141a"), nariz=(44, 464, 92), boca=(526, 58), labio="#8f4a3c",
        arrugas=lines(94, 452, 540),
        pelo_detras=hair([(300, 420), (284, 300), (300, 180), (370, 108), (450, 92), (530, 108), (600, 180), (616, 300), (600, 420)], "#17141a"),
        pelo=hair([(312, 390), (292, 280), (306, 170), (380, 100), (470, 88), (570, 116), (612, 200), (606, 300), (588, 390), (578, 300), (552, 250), (470, 268), (390, 246), (346, 262), (326, 310)], "#17141a", "M350,180 Q430,116 550,150 M390,176 Q470,132 570,196"),
        torso=lambda c: suit(c, "#26262e", None, "#f3ece0") + "".join(mirror(P(f"M{y0},700 L{y0},1130", stroke=k, w=12)) for y0, k in ((556, "#c8102e"), (572, "#e8c25a"), (588, "#3a8a4a"))), manga="#26262e"),

    "roy_bates": dict(          # Sealand: pelo cano hacia atrás, mandíbula fuerte, chaqueta azul de marino
        piel="#e8a988", cara=(132, 140, 130, 62, 588), ojos=(60, 358, 29, 19, 0.3), cejas=(17, 0, "#a59c94"), nariz=(38, 470, 106), boca=(532, 56), iris="#5a86a8",
        arrugas=lines(86, 460, 550) + P("M392,250 Q450,240 508,250 M402,274 Q450,266 498,274", stroke="SH", w=5),
        pelo=hair([(312, 340), (302, 246), (326, 160), (400, 110), (500, 106), (572, 150), (600, 242), (588, 340), (572, 262), (536, 204), (450, 184), (370, 204), (332, 266)], "#cfc8bf", "M350,188 Q430,124 542,156 M384,186 Q460,140 566,190"),
        torso=lambda c: navy_coat(c), manga="#1f2a4a"),

    "marinero_is": dict(        # guardacostas islandés: barba rubia, gorro de lana
        piel="#f2c4a4", cara=(134, 142, 126, 58, 584), ojos=(62, 360, 30, 21, 0.24), cejas=(17, 0, "#c79a55"), nariz=(36, 464, 88), boca=(526, 52), iris="#4a88b8", colorete="#e8806a",
        barba=P(smooth([(312, 410), (322, 510), (376, 590), (450, 616), (524, 590), (578, 510), (588, 410), (560, 470), (520, 484), (450, 478), (380, 484), (340, 470)]), "#d6a85c", w=8),
        pelo=P("M296,300 Q286,150 450,120 Q614,150 604,300 Q450,250 296,300Z", "#2b5fa0") + P("M290,306 Q450,244 610,306 L606,260 Q450,204 294,260Z", "#e9e4da") + E(450, 118, 26, 24, "#e9e4da"),
        torso=lambda c: suit(c, "#e08a2c", None, "#2b3a55"), manga="#e08a2c", puno="#2b3a55"),

    "marino_uk": dict(          # oficial de la Marina británica
        piel="#efc0a0", cara=(124, 130, 114, 52, 590), ojos=(58, 360, 28, 19, 0.28), cejas=(13, -2, "#6a4a34"), nariz=(34, 470, 104), boca=(532, 48), iris="#5a86a8", arrugas=lines(78, 460, 544),
        pelo=mirror(P("M308,390 Q300,330 312,280 L334,280 Q326,340 330,386Z", "#6a4a34", w=6)) + cap_navy(),
        torso=navy_coat, manga="#1f2a4a"),

    "isabel_catolica": dict(    # toca blanca y vestido granate con cruz
        piel="#f6cfb4", cara=(120, 132, 114, 48, 576), ojos=(60, 358, 33, 25, 0.16), cejas=(9, -4, "#a8703c"), nariz=(28, 460, 86), boca=(512, 44), iris="#4a88a8", labio="#c8504e",
        pelo_detras=P(smooth([(262, 700), (256, 420), (286, 220), (380, 118), (450, 104), (520, 118), (614, 220), (644, 420), (638, 700), (450, 740)]), "#f4efe4", w=11),
        pelo=hair([(322, 350), (314, 260), (350, 190), (450, 164), (550, 190), (586, 260), (578, 350), (556, 256), (450, 210), (344, 256)], "#b8763c") + P("M300,300 Q306,160 450,136 Q594,160 600,300 Q570,196 450,176 Q330,196 300,300Z", "#fffaf0")
        + P("M352,176 L366,96 L404,140 L450,76 L496,140 L534,96 L548,176 Q450,136 352,176Z", "#f0c44a"),
        torso=lambda c: suit(c, "#7a1f34", None, "#f4efe4") + P("M340,640 Q450,860 560,640", stroke="#e8c25a", w=9) + P("M450,752 L450,832 M422,782 L478,782", stroke="#e8c25a", w=14), manga="#7a1f34", puno="#e8c25a"),

    "fernando_catolico": dict(  # melena castaña recta con flequillo, gorra negra
        piel="#eebd98", cara=(130, 138, 124, 60, 586), ojos=(60, 360, 30, 20, 0.24), cejas=(14, -2, "#4a3020"), nariz=(35, 466, 96), boca=(526, 50), arrugas=lines(82, 456, 540),
        pelo_detras=hair([(300, 540), (272, 420), (280, 260), (340, 150), (450, 120), (560, 150), (620, 260), (628, 420), (600, 540)], "#4a3020"),
        pelo=hair([(314, 470), (298, 340), (310, 240), (450, 190), (590, 240), (602, 340), (586, 470), (570, 340), (556, 288), (450, 276), (344, 288), (330, 340)], "#4a3020", "M360,220 L356,280 M420,206 L418,272 M480,206 L482,272 M540,220 L544,280")
        + P("M286,250 Q290,130 450,112 Q610,130 614,250 Q450,190 286,250Z", "#1f1c26") + E(536, 178, 18, 18, "#e8c25a", w=6),
        torso=lambda c: suit(c, "#3b2a4a", None, "#1f1c26") + P("M330,650 Q450,880 570,650", stroke="#e8c25a", w=16), manga="#3b2a4a", puno="#e8c25a"),

    "juan_ii_portugal": dict(   # barba castaña, bonete rojo, collar
        piel="#e4ac84", cara=(130, 138, 124, 58, 588), ojos=(60, 360, 28, 19, 0.28), cejas=(17, 2, "#33221a"), nariz=(37, 468, 100), boca=(530, 46), arrugas=lines(84, 458, 530),
        barba=P(smooth([(314, 420), (326, 520), (384, 600), (450, 626), (516, 600), (574, 520), (586, 420), (560, 476), (520, 490), (450, 484), (380, 490), (340, 476)]), "#4a3024", w=8),
        pelo=mirror(P("M306,430 Q288,340 306,270 L336,270 Q324,350 330,420Z", "#4a3024", w=7)) + P("M284,276 Q276,150 450,122 Q624,150 616,276 Q450,214 284,276Z", "#a82a34") + P("M284,276 Q450,214 616,276 L610,308 Q450,250 290,308Z", "#6f1a24"),
        torso=lambda c: suit(c, "#2f5a3c", None, "#a82a34") + P("M330,650 Q450,880 570,650", stroke="#e8c25a", w=16), manga="#2f5a3c", puno="#e8c25a"),

    "directivo_tv": dict(       # directivo de televisión de los 60, sin parecido con nadie
        piel="#eec09c", cara=(130, 138, 126, 60, 586), ojos=(62, 358, 29, 20, 0.24), cejas=(15, 0, "#5a3f2c"), nariz=(35, 466, 90), boca=(526, 54),
        gafas=glasses(62, 358, 50, 40, "#26262c"), arrugas=lines(84, 456, 540),
        pelo=hair([(312, 340), (300, 246), (326, 160), (400, 112), (500, 108), (572, 152), (602, 244), (590, 340), (574, 262), (530, 200), (400, 176), (350, 210), (330, 266)], "#5a3f2c", "M352,190 Q430,130 542,158"),
        torso=lambda c: suit(c, "#6d5a78", "#d8a030"), manga="#6d5a78"),

    "alfonso_xii": dict(        # joven, pelo negro ondulado, patillas largas y bigote, uniforme azul con banda
        piel="#f0c6a6", cara=(120, 126, 108, 48, 584), ojos=(56, 358, 32, 23, 0.2), cejas=(14, -2, "#1f1a1c"), nariz=(35, 470, 104), boca=(538, 42),
        pelo=hair([(312, 340), (302, 246), (322, 160), (396, 108), (500, 104), (574, 150), (602, 244), (590, 340), (570, 262), (530, 206), (420, 184), (356, 214), (332, 266)], "#1f1a1c", "M350,190 Q420,130 480,176 Q520,140 560,190"),
        delante=mirror(P("M560,380 L590,372 Q600,470 560,544 Q528,540 524,512 Q552,460 560,380Z", "#241d1f", w=7)) + P("M390,504 Q420,482 450,494 Q480,482 510,504 Q480,520 450,512 Q420,520 390,504Z", "#241d1f", w=6),
        torso=lambda c: tunica(c, "#22315c", None, "#22315c") + P("M262,690 L640,1090", stroke="#c8303a", w=40) + mirror(P("M232,700 Q200,660 270,650 L330,662 Q330,706 232,700Z", "#e8c25a")), manga="#22315c", puno="#c8303a"),

    "alcalde_lijar": dict(      # alcalde de pueblo, 1883, sin parecido con nadie: bigote grande, faja y vara
        piel="#d9a078", cara=(138, 150, 136, 68, 582), ojos=(62, 360, 31, 22, 0.2), cejas=(19, 4, "#3a2a22"), nariz=(42, 466, 90), boca=(544, 50), arrugas=lines(94, 456, 540),
        pelo=mirror(P("M306,410 Q290,330 308,270 L334,270 Q324,340 332,404Z", "#3a2a22", w=7)) + P("M250,262 Q450,206 650,262 L640,292 Q450,240 260,292Z", "#1f1c22") + P("M320,250 Q316,110 450,100 Q584,110 580,250 Q450,208 320,250Z", "#2a262e") + P("M320,236 Q450,196 580,236 L580,254 Q450,212 320,254Z", "#a82a34"),
        delante=P("M346,520 Q360,484 410,488 Q436,488 450,502 Q464,488 490,488 Q540,484 554,520 Q520,536 480,524 Q460,520 450,514 Q440,520 420,524 Q380,536 346,520Z", "#3a2a22", w=7),
        torso=lambda c: suit(c, "#3f352f", None, "#f3ece0") + P("M262,690 L640,1090", stroke="#c8303a", w=30) + P("M262,690 L640,1090", stroke="#e8c25a", w=10), manga="#3f352f"),

    "corregidor": dict(         # corregidor de Huescar, 1809: patillas, casaca marron, corbatin, bicornio
        piel="#e4b08a", cara=(130, 138, 122, 58, 588), ojos=(60, 360, 29, 20, 0.26), cejas=(16, 2, "#6b5a4c"), nariz=(38, 468, 104), boca=(532, 48), arrugas=lines(84, 458, 542),
        pelo=mirror(P("M306,440 Q288,340 308,270 L336,270 Q326,360 340,450Z", "#7d6b5c", w=7)) + P("M216,268 Q300,96 450,92 Q600,96 684,268 Q600,214 450,210 Q300,214 216,268Z", "#26222c") + P("M216,268 Q300,214 450,210 Q600,214 684,268", stroke="#e8c25a", w=9) + E(450, 156, 26, 26, "#c8303a") + E(450, 156, 11, 11, "#f3d24a", w=5),
        torso=lambda c: suit(c, "#6a4630", None, "#f0e6cf") + P("M380,612 Q450,680 520,612 L524,668 Q450,730 376,668Z", "#ffffff"), manga="#6a4630", puno="#e8c25a"),

    "archivero": dict(          # archivero de 1981, sin parecido con nadie: gafas, jersey de pico
        piel="#eebc98", cara=(126, 132, 116, 54, 586), ojos=(60, 360, 28, 20, 0.22), cejas=(13, 0, "#6e655f"), nariz=(35, 468, 98), boca=(530, 50), arrugas=lines(80, 458, 542), gafas=glasses(60, 360, 50, 42, "#5a3f2c"),
        pelo=mirror(hair([(310, 390), (292, 320), (304, 240), (346, 196), (352, 240), (334, 300), (332, 380)], "#8a817b")) + P("M340,206 Q440,150 560,206 Q450,176 340,206Z", "#8a817b", w=6),
        torso=lambda c: suit(c, "#3f6a58", "#8a3a34", "#f6f2e8"), manga="#3f6a58"),

    "embajador_dk": dict(       # embajador danes, sin parecido con nadie
        piel="#f6cdb2", cara=(122, 130, 112, 50, 588), ojos=(58, 358, 29, 20, 0.22), cejas=(13, 0, "#c79a55"), nariz=(32, 466, 92), boca=(528, 54), iris="#4a88b8", colorete="#ee8f80", arrugas=lines(78, 458, 542),
        pelo=hair([(312, 340), (300, 240), (330, 150), (420, 104), (520, 110), (584, 160), (602, 246), (588, 340), (572, 262), (520, 196), (400, 206), (344, 236), (330, 280)], "#e2bf74", "M350,190 Q440,120 556,170"),
        torso=lambda c: suit(c, "#2c3a58", "#c8102e"), manga="#2c3a58"),

    "mayor_meredith": dict(     # artillero australiano, 1932, sin parecido buscado
        piel="#e6a67e", cara=(130, 138, 126, 62, 586), ojos=(60, 362, 28, 18, 0.28), cejas=(15, 1, "#7a4f30"), nariz=(37, 468, 94), boca=(540, 48), arrugas=lines(84, 458, 546),
        pelo=mirror(P("M308,400 Q298,340 308,290 L332,290 Q326,346 330,396Z", "#7a4f30", w=6)) + P("M196,286 Q300,196 450,204 Q600,196 700,250 Q640,300 450,282 Q300,280 196,286Z", "#a88a58") + P("M314,250 Q310,96 400,96 Q450,124 500,96 Q590,96 586,250 Q450,212 314,250Z", "#b99a66") + P("M314,222 Q450,184 586,222 L586,252 Q450,212 314,252Z", "#6e5432") + P("M600,232 L700,250 L676,150 Q620,150 600,232Z", "#a88a58"),
        delante=P("M388,508 Q420,488 450,498 Q480,488 512,508 Q480,524 450,516 Q420,524 388,508Z", "#7a4f30", w=6),
        torso=lambda c: tunica(c, "#9a8450", "#6e5c38", "#c4b083"), manga="#9a8450"),

    "granjero_au": dict(        # granjero con sombrero de paja
        piel="#dc9a72", cara=(132, 142, 128, 60, 584), ojos=(62, 362, 30, 20, 0.22), cejas=(17, 2, "#a8703c"), nariz=(40, 466, 88), boca=(530, 56), colorete="#e07a62", arrugas=lines(88, 456, 542),
        pelo=mirror(P("M306,410 Q292,340 306,290 L332,290 Q324,350 332,404Z", "#a8703c", w=7)) + P("M190,290 Q300,226 450,226 Q600,226 710,290 Q600,320 450,300 Q300,320 190,290Z", "#e0b85c") + P("M320,266 Q320,110 450,106 Q580,110 580,266 Q450,232 320,266Z", "#ecc870") + P("M320,240 Q450,206 580,240 L580,268 Q450,234 320,268Z", "#a8432e"),
        torso=lambda c: shirt_f(dict(c)) + mirror(P("M530,640 L566,650 L574,1130 L536,1130Z", "#7a4f30")), manga="#4f7d8c"),

    "luis_bolin": dict(         # periodista, 1936: pelo hacia atras, bigotito, traje claro
        piel="#eebd98", cara=(122, 130, 112, 50, 590), ojos=(58, 358, 28, 19, 0.28), cejas=(13, 0, "#2a2226"), nariz=(35, 470, 104), boca=(536, 46), arrugas=lines(78, 460, 544),
        pelo=hair([(312, 330), (304, 240), (330, 160), (400, 118), (500, 116), (570, 156), (596, 240), (586, 330), (566, 256), (520, 196), (450, 178), (380, 196), (334, 256)], "#2a2226", "M356,186 Q440,136 544,176"),
        delante=P("M400,506 Q428,492 450,500 Q472,492 500,506 Q474,514 450,510 Q426,514 400,506Z", "#2a2226", w=5),
        torso=lambda c: suit(c, "#a08a68", "#3a5a7a"), manga="#a08a68"),

    "cecil_bebb": dict(         # piloto britanico, 1936: gorro de cuero y gafas de vuelo
        piel="#f2c2a2", cara=(124, 132, 116, 54, 588), ojos=(60, 366, 29, 20, 0.2), cejas=(13, 0, "#a8703c"), nariz=(34, 470, 94), boca=(530, 56), iris="#5a86a8", colorete="#e8907c", arrugas=lines(80, 460, 544),
        pelo=P("M296,470 Q270,300 300,210 Q350,104 450,102 Q550,104 600,210 Q630,300 604,470 L574,470 Q590,360 566,300 Q520,262 450,262 Q380,262 334,300 Q310,360 326,470Z", "#7a4a2c")
        + P("M296,226 Q450,176 604,226", stroke=INK, w=20) + mirror(E(512, 214, 54, 38, "#a9d6e6", w=11)),
        torso=lambda c: suit(c, "#6e4a30", None, "#f3ece0") + P("M372,612 Q450,690 528,612 L560,690 Q450,770 340,690Z", "#fffaf0"), manga="#6e4a30"),

    "jugador_sv": dict(         # futbolista generico, camiseta azul
        piel="#d09a70", cara=(126, 134, 118, 54, 582), ojos=(60, 360, 32, 24, 0.14), cejas=(15, 0, "#17141a"), nariz=(36, 462, 82), boca=(524, 56), labio="#b06050",
        pelo=hair([(312, 330), (300, 246), (326, 170), (400, 122), (500, 110), (576, 156), (602, 240), (590, 330), (572, 264), (530, 216), (450, 200), (370, 216), (332, 264)], "#17141a", "M360,170 Q440,120 540,156"),
        torso=lambda c: jersey(c, "#2456b8", "#ffffff"), manga="#2456b8", puno="#ffffff"),

    "jugador_hn": dict(         # futbolista generico, camiseta blanca
        piel="#c08a60", cara=(130, 138, 122, 58, 584), ojos=(62, 360, 31, 23, 0.16), cejas=(17, 1, "#17141a"), nariz=(39, 462, 80), boca=(526, 58), labio="#a85a4a",
        pelo=hair([(308, 340), (296, 246), (316, 172), (390, 124), (510, 122), (584, 170), (606, 246), (594, 340), (576, 270), (536, 226), (450, 214), (364, 226), (326, 270)], "#1c1719"),
        torso=lambda c: jersey(c, "#f4f4f2", "#3a8ad0"), manga="#f4f4f2", puno="#3a8ad0"),

    "oliveira_salazar": dict(   # Portugal, 1940: pelo corto peinado a un lado, nariz larga, gesto serio, traje oscuro
        piel="#ecbc98", cara=(118, 126, 108, 48, 592), ojos=(56, 360, 26, 17, 0.34), cejas=(14, 2, "#3f3a3c"), nariz=(38, 478, 112), boca=(538, 44), arrugas=lines(76, 466, 552) + P("M400,262 Q450,252 500,262", stroke="SH", w=5),
        pelo=hair([(314, 344), (304, 250), (328, 172), (396, 126), (500, 122), (572, 164), (596, 248), (586, 344), (570, 270), (536, 210), (450, 190), (380, 206), (336, 268)], "#6a6468", "M356,196 Q440,146 548,186"),
        torso=lambda c: suit(c, "#2a2a34", "#4a4a58"), manga="#2a2a34"),

    "dean_rusk": dict(          # coronel estadounidense, 1945: cara redonda, pelo claro ralo
        piel="#f2c4a4", cara=(136, 146, 132, 66, 584), ojos=(60, 362, 27, 18, 0.28), cejas=(12, 0, "#a8886a"), nariz=(36, 466, 92), boca=(528, 54), iris="#5a86a8", arrugas=lines(92, 456, 542),
        pelo=hair([(310, 340), (302, 260), (330, 190), (400, 150), (500, 148), (570, 186), (600, 260), (592, 340), (574, 270), (530, 220), (450, 202), (372, 218), (330, 270)], "#b8946a", "M360,206 Q440,164 540,196"),
        torso=lambda c: tunica(c, "#6e6a44", "#3e3a28", "#b8ad84"), manga="#6e6a44"),

    "soldado_suizo": dict(      # recluta suizo, generico, con casco
        piel="#f4c8aa", cara=(124, 132, 116, 54, 584), ojos=(60, 364, 33, 25, 0.12), cejas=(13, -4, "#a8703c"), nariz=(33, 466, 86), boca=(526, 50), iris="#5a9a78", colorete="#ee8f80",
        pelo=P("M288,330 Q280,130 450,112 Q620,130 612,330 Q600,300 590,290 Q450,250 310,290 Q298,300 288,330Z", "#5f7050") + P("M284,300 Q450,232 616,300 L614,324 Q450,262 286,324Z", "#4a5a3e") + mirror(P("M590,320 L560,560", stroke=INK, w=9)),
        torso=lambda c: tunica(c, "#6f7f58", None, "#6f7f58") + P("M286,740 L340,740 L340,794 L286,794Z", "#c8202e") + P("M313,748 L313,786 M294,767 L332,767", stroke="#ffffff", w=10), manga="#6f7f58"),

    "soldado_li": dict(         # soldado de Liechtenstein, 1866: chaco y guerrera azul oscuro
        piel="#eebc98", cara=(126, 134, 118, 54, 586), ojos=(60, 366, 30, 21, 0.2), cejas=(14, 0, "#5a3f2c"), nariz=(35, 468, 92), boca=(542, 46), arrugas=lines(80, 458, 548),
        pelo=mirror(P("M308,410 Q298,350 308,300 L332,300 Q326,356 332,406Z", "#5a3f2c", w=6)) + P("M308,300 L330,90 L570,90 L592,300 Q450,254 308,300Z", "#26262e") + P("M300,296 Q450,246 600,296 L606,330 Q450,276 294,330Z", "#17171d") + E(450, 178, 34, 34, "#e8c25a") + P("M326,120 L574,120", stroke="#c8303a", w=16),
        delante=P("M384,510 Q418,484 450,498 Q482,484 516,510 Q540,502 552,486 Q540,532 496,526 Q470,522 450,514 Q430,522 404,526 Q360,532 348,486 Q360,502 384,510Z", "#5a3f2c", w=6),
        torso=lambda c: tunica(c, "#2f3f6a", None, "#2f3f6a") + mirror(P("M232,700 Q200,660 270,650 L330,662 Q330,706 232,700Z", "#c8303a")), manga="#2f3f6a", puno="#c8303a"),

    "granjero_it": dict(        # el soldado 81, sin parecido con nadie
        piel="#dca27a", cara=(134, 144, 128, 60, 584), ojos=(62, 362, 32, 24, 0.14), cejas=(18, 0, "#2a2020"), nariz=(42, 468, 92), boca=(540, 56), colorete="#e07a62",
        pelo=mirror(P("M306,410 Q292,340 306,280 L334,280 Q324,344 332,404Z", "#2a2020", w=7)) + P("M286,290 Q300,130 460,116 Q620,130 634,250 Q640,296 600,300 Q450,240 286,290Z", "#7a6a52"),
        delante=P("M362,516 Q400,484 450,500 Q500,484 538,516 Q500,530 450,516 Q400,530 362,516Z", "#2a2020", w=7),
        torso=lambda c: suit(c, "#8a5a3a", None, "#f3ece0") + P("M372,612 Q450,700 528,612 L550,650 Q450,760 350,650Z", "#c8303a"), manga="#8a5a3a"),

    "militar_ca": dict(         # canadiense con parka y gorro de piel
        piel="#f2c4a4", cara=(130, 138, 122, 58, 586), ojos=(60, 362, 30, 21, 0.2), cejas=(15, 0, "#7a4f30"), nariz=(36, 468, 90), boca=(530, 56), colorete="#ee8070", arrugas=lines(84, 458, 544),
        barba=P(smooth([(316, 420), (326, 516), (384, 594), (450, 616), (516, 594), (574, 516), (584, 420), (558, 478), (520, 494), (450, 488), (380, 494), (342, 478)]), "#9a6238", w=8),
        pelo=P("M276,450 Q262,300 300,240 L336,300 Q318,380 324,450Z M624,450 Q638,300 600,240 L564,300 Q582,380 576,450Z", "#8a6a4a") + P("M286,300 Q276,130 450,112 Q624,130 614,300 Q450,236 286,300Z", "#a8845c") + P("M306,286 Q312,190 450,180 Q588,190 594,286 Q450,232 306,286Z", "#c8a67c"),
        torso=lambda c: suit(c, "#c8303a", None, "#c8303a") + P("M372,606 Q450,700 528,606 L570,650 Q450,780 330,650Z", "#e8d8bc"), manga="#c8303a", puno="#e8d8bc"),

    "militar_dk": dict(         # danes con gorro de lana y anorak azul
        piel="#f6cdb2", cara=(126, 134, 116, 52, 586), ojos=(60, 362, 30, 21, 0.2), cejas=(13, 0, "#d8b878"), nariz=(33, 466, 88), boca=(528, 58), iris="#4a88b8", colorete="#ee8f80", arrugas=lines(80, 458, 542),
        pelo=mirror(P("M308,400 Q300,346 308,300 L330,300 Q326,350 330,396Z", "#e2bf74", w=6)) + P("M296,304 Q286,140 450,116 Q614,140 604,304 Q450,252 296,304Z", "#24406e") + P("M290,310 Q450,248 610,310 L606,262 Q450,204 294,262Z", "#ffffff") + E(450, 112, 28, 26, "#ffffff"),
        torso=lambda c: suit(c, "#2f5f9e", None, "#2f5f9e") + P("M372,606 Q450,700 528,606 L570,650 Q450,780 330,650Z", "#dfe6ee"), manga="#2f5f9e", puno="#dfe6ee"),

    "chulapo": dict(            # chulapo madrileno, sin parecido con nadie
        piel="#e8b48e", cara=(126, 134, 118, 54, 586), ojos=(60, 362, 31, 22, 0.18), cejas=(16, -2, "#1f1a1c"), nariz=(37, 468, 94), boca=(530, 58), arrugas=lines(80, 458, 542),
        pelo=mirror(P("M308,430 Q296,350 308,290 L334,290 Q328,360 344,440Z", "#1f1a1c", w=7)) + P("M284,280 Q300,136 450,120 Q610,132 622,262 Q640,300 588,296 Q450,226 284,280Z", "#8a8a92") + P("M560,220 L664,290 Q610,326 560,294Z", "#5f5f68") + "".join(P(f"M{x},{150 + abs(x - 450) // 5} L{x - 14},{246 + abs(x - 450) // 9}", stroke="#5f5f68", w=5) for x in range(350, 580, 38)),
        torso=lambda c: suit(c, "#4a4a54", None, "#ffffff") + P("M372,612 Q450,690 528,612 L546,646 Q450,744 354,646Z", "#ffffff") + E(306, 742, 24, 22, "#c8202e"), manga="#8a8a92"),

    "burgues": dict(            # caballero con chistera, sin parecido con nadie
        piel="#f0c4a6", cara=(134, 146, 130, 62, 586), ojos=(60, 364, 27, 18, 0.3), cejas=(14, -3, "#6a5a50"), nariz=(36, 468, 94), boca=(544, 44), colorete="#ee8f80", arrugas=lines(90, 458, 548),
        pelo=mirror(P("M304,430 Q290,350 304,290 L334,290 Q326,360 340,440Z", "#6a5a50", w=7)) + P("M322,280 L306,60 L594,60 L578,280 Q450,236 322,280Z", "#1f1c24") + P("M318,250 Q450,208 582,250 L580,282 Q450,238 320,282Z", "#7a2a3a") + P("M226,296 Q450,216 674,296 Q560,262 450,262 Q340,262 226,296Z", "#2a262e"),
        delante=P("M350,520 Q340,480 372,486 Q410,512 450,498 Q490,512 528,486 Q560,480 550,520 Q500,536 450,516 Q400,536 350,520Z", "#6a5a50", w=7),
        torso=lambda c: suit(c, "#1f1c24", None, "#ffffff") + P("M450,640 L388,606 L388,680Z M450,640 L512,606 L512,680Z", "#ffffff"), manga="#1f1c24"),

    "albert_von_filek": dict(   # estafador austriaco, 1940: entradas, pelo gris hacia atras, monoculo y pajarita
        piel="#f0c6a8", cara=(126, 132, 114, 50, 590), ojos=(60, 362, 27, 18, 0.3), cejas=(12, -5, "#7a736c"), nariz=(35, 470, 94), boca=(534, 56), iris="#6a8fae", arrugas=lines(82, 456, 546),
        pelo=hair([(312, 390), (300, 300), (318, 210), (380, 150), (450, 138), (520, 150), (582, 210), (600, 300), (588, 390), (570, 300), (548, 236), (500, 214), (450, 224), (400, 214), (352, 236), (330, 300)], "#8d8780", "M352,200 Q450,152 548,200"),
        delante=E(510, 362, 42, 42, "none", w=7) + P("M548,384 Q580,470 566,590", stroke="#d8b45a", w=5) + P("M392,506 Q420,490 450,502 Q480,490 508,506 Q480,514 450,510 Q420,514 392,506Z", "#7a736c", w=6),
        torso=lambda c: suit(c, "#5a4a5e", None, "#ffffff") + P("M450,640 L384,604 L384,680Z M450,640 L516,604 L516,680Z", "#a02838"), manga="#5a4a5e"),

    "hiroo_onoda": dict(        # teniente japones, 1974: gorra remendada, perilla rala y uniforme gastado
        piel="#d9a57c", cara=(118, 130, 112, 48, 584), ojos=(58, 364, 25, 14, 0.34), cejas=(13, 2, "#1d1a1c"), nariz=(34, 468, 88), boca=(534, 44), iris="#2a1c18", arrugas=lines(82, 452, 546),
        pelo=mirror(P("M318,400 Q308,340 316,290 L340,290 Q332,344 338,396Z", "#26221f", w=6)) + P("M302,296 Q298,150 450,134 Q602,150 598,296 Q450,250 302,296Z", "#7c7a52") + P("M290,300 Q450,244 610,300 Q560,336 450,318 Q340,336 290,300Z", "#5f5d3e") + P("M400,196 L446,190 L450,232 L404,238Z", "#94905f", w=4) + P("M520,190 l30,8 l-6,34 l-30,-6Z", "#6a6844", w=4),
        delante=P("M420,574 Q450,560 480,574 Q474,622 450,630 Q426,622 420,574Z", "#26221f", w=6),
        torso=lambda c: tunica(c, "#7c7a52", None, "#7c7a52") + P("M286,730 l54,-8 l6,44 l-54,8Z", "#94905f", w=4), manga="#7c7a52"),

    "norio_suzuki": dict(       # explorador japones de 24 anos, 1974: melena y camiseta
        piel="#f0c096", cara=(124, 132, 114, 50, 584), ojos=(58, 364, 28, 18, 0.2), cejas=(12, -2, "#1c181a"), nariz=(32, 466, 82), boca=(530, 60), iris="#2a1c18", colorete="#ee9a80",
        pelo=hair([(300, 470), (284, 350), (300, 220), (370, 142), (450, 126), (540, 140), (604, 220), (618, 350), (600, 470), (580, 400), (580, 310), (540, 262), (470, 290), (400, 256), (338, 300), (322, 400)], "#1c181a", "M350,220 Q430,160 520,190"),
        torso=lambda c: suit(c, "#d8643c", None, "#f6ead2"), manga="#d8643c"),

    "max_keith": dict(          # directivo aleman, 1940: pelo oscuro engominado, cara ancha, sin bigote
        piel="#f2c4a6", cara=(138, 150, 138, 70, 592), ojos=(62, 362, 28, 20, 0.22), cejas=(18, -4, "#3a2c26"), nariz=(38, 468, 92), boca=(536, 60), iris="#5a86a8", arrugas=lines(92, 456, 546),
        pelo=hair([(300, 390), (288, 300), (300, 210), (360, 146), (450, 128), (550, 142), (604, 206), (614, 300), (602, 390), (584, 300), (556, 236), (480, 218), (392, 206), (334, 246), (316, 310)], "#3a2c26", "M372,190 Q460,152 556,196"),
        torso=lambda c: suit(c, "#3f4a58", "#d28a2c", "#ffffff"), manga="#3f4a58"),

    "max_arbez": dict(          # hotelero del Jura, 1940: boina, bigote y chaleco
        piel="#eebc98", cara=(134, 142, 126, 58, 586), ojos=(60, 362, 30, 21, 0.18), cejas=(15, 0, "#5a4632"), nariz=(38, 468, 94), boca=(544, 52), colorete="#e88a74", arrugas=lines(88, 458, 548),
        pelo=mirror(P("M304,410 Q292,346 304,286 L332,286 Q324,346 330,404Z", "#5a4632", w=7)) + P("M280,276 Q250,190 380,146 Q520,110 622,170 Q664,214 610,284 Q450,222 280,276Z", "#26303e") + P("M446,128 l8,-26", stroke=INK, w=10),
        delante=P("M368,516 Q410,488 450,500 Q490,488 532,516 Q492,528 450,516 Q408,528 368,516Z", "#5a4632", w=7),
        torso=lambda c: suit(c, "#6a4a34", "#2f6a4a", "#ffffff"), manga="#f4eee0"),

    "vladimir_putin": dict(     # frente ancha, poco pelo rubio ceniza peinado de lado, ojos claros y estrechos
        piel="#f2cab0", cara=(134, 142, 122, 48, 582), ojos=(58, 364, 25, 13, 0.36), cejas=(9, 3, "#b59a78"), nariz=(36, 468, 92), boca=(532, 48), iris="#6f97ae", arrugas=lines(86, 460, 546),
        pelo=hair([(306, 380), (296, 300), (310, 226), (370, 166), (450, 148), (540, 162), (592, 226), (604, 300), (594, 380), (580, 306), (556, 244), (500, 208), (430, 204), (362, 226), (326, 300)], "#b7a083", "M356,212 Q450,166 548,214"),
        torso=lambda c: suit(c, "#2a2f42", "#7a2436", "#ffffff"), manga="#2a2f42"),

    "shinzo_abe": dict(         # pelo negro abundante hacia un lado, cejas caidas, traje azul
        piel="#f0c8a0", cara=(130, 142, 130, 58, 588), ojos=(60, 364, 27, 15, 0.32), cejas=(13, 6, "#26222a"), nariz=(35, 468, 92), boca=(536, 58), iris="#2a1c18", arrugas=lines(88, 458, 548),
        pelo=hair([(304, 390), (288, 300), (296, 206), (360, 136), (460, 118), (560, 138), (610, 206), (614, 300), (598, 390), (586, 304), (566, 240), (500, 232), (420, 214), (350, 240), (322, 306)], "#2a272e", "M350,200 Q450,146 560,196"),
        torso=lambda c: suit(c, "#2b3a5c", "#3f74b8", "#ffffff"), manga="#2b3a5c"),

    "soldado_uk14": dict(       # soldado britanico generico, 1914: gorra de plato y bufanda
        piel="#f4c8ac", cara=(126, 134, 118, 54, 584), ojos=(60, 362, 31, 22, 0.16), cejas=(14, -2, "#9a5f34"), nariz=(34, 466, 88), boca=(534, 58), iris="#5a86a8", colorete="#ec8878",
        pelo=mirror(P("M308,410 Q298,350 308,300 L332,300 Q326,352 332,404Z", "#9a5f34", w=6)) + P("M290,276 Q262,180 450,150 Q638,180 610,276 Q450,226 290,276Z", "#8a7a4e") + P("M298,286 Q450,232 602,286 L606,314 Q450,262 294,314Z", "#6e603a") + P("M322,306 Q450,264 578,306 Q560,346 450,330 Q340,346 322,306Z", "#4a3a26"),
        delante=P("M384,508 Q418,486 450,500 Q482,486 516,508 Q484,520 450,512 Q416,520 384,508Z", "#9a5f34", w=6),
        torso=lambda c: tunica(c, "#8a7a4e", None, "#8a7a4e") + P("M360,600 Q450,680 540,600 L562,650 Q450,750 338,650Z M500,690 L560,680 L580,860 L516,866Z", "#b04a3a"), manga="#8a7a4e"),

    "soldado_de14": dict(       # soldado aleman generico, 1914: gorra redonda gris y bigote rubio
        piel="#f2cab0", cara=(130, 138, 124, 58, 586), ojos=(60, 362, 30, 21, 0.18), cejas=(14, 0, "#c8a058"), nariz=(36, 468, 92), boca=(542, 56), iris="#5a8a9a", colorete="#ec8878",
        pelo=mirror(P("M304,410 Q294,350 304,300 L330,300 Q324,352 330,404Z", "#d0aa62", w=6)) + P("M288,290 Q276,160 450,146 Q624,160 612,290 Q450,232 288,290Z", "#7e8a80") + P("M290,292 Q450,234 610,292 L612,326 Q450,268 288,326Z", "#a83a3a") + E(450, 212, 17, 17, "#f4f0e4", w=5),
        delante=P("M366,518 Q408,486 450,502 Q492,486 534,518 Q492,528 450,516 Q408,528 366,518Z", "#d0aa62", w=7),
        torso=lambda c: tunica(c, "#7e8a80", None, "#7e8a80") + P("M360,600 Q450,680 540,600 L562,650 Q450,750 338,650Z", "#4a5a7a"), manga="#7e8a80"),

    "eva_peron": dict(          # 1947: rubia, mono bajo trenzado, pendientes y traje sastre claro
        piel="#f8d6c2", cara=(114, 122, 104, 44, 578), ojos=(56, 362, 31, 22, 0.16), cejas=(8, -5, "#a8783e"), nariz=(29, 462, 76), boca=(526, 56), iris="#6a4a34", colorete="#f0a090", labios="#c8303a",
        pelo_detras=E(450, 470, 132, 92, "#dcb25a") + mirror(P("M560,470 Q600,520 566,556", stroke="#b0863a", w=8)),
        pelo=hair([(318, 400), (302, 300), (312, 206), (370, 146), (450, 128), (530, 146), (588, 206), (598, 300), (582, 400), (572, 310), (546, 246), (490, 216), (450, 206), (410, 216), (354, 246), (328, 310)], "#e6be66", "M356,212 Q450,160 544,212"),
        delante=mirror(E(574, 478, 15, 17, "#f6f0e2", w=5)),
        torso=lambda c: suit(c, "#dfe6ee", None, "#ffffff") + P("M360,612 Q450,664 540,612", stroke="#f4eee0", w=13), manga="#dfe6ee"),

    "chirigotero": dict(        # coplero de Cadiz, generico: sombrero de paja, coloretes y chaqueta de colores
        piel="#e8b48e", cara=(132, 142, 126, 58, 586), ojos=(60, 362, 32, 24, 0.1), cejas=(17, -6, "#231c1c"), nariz=(38, 468, 94), boca=(532, 62), colorete="#e8402e", arrugas=lines(86, 458, 544),
        pelo=mirror(P("M304,420 Q292,346 304,286 L334,286 Q326,350 338,420Z", "#231c1c", w=7)) + P("M330,266 L340,140 Q450,112 560,140 L570,266Z", "#f0cf72") + P("M332,232 L568,232 L570,266 L330,266Z", "#c8303a") + P("M214,276 Q450,214 686,276 Q560,310 450,304 Q340,310 214,276Z", "#e2b954"),
        torso=lambda c: suit(c, "#2f8a78", None, "#f6ead2") + P("M450,640 L380,600 L380,684Z M450,640 L520,600 L520,684Z", "#e8a030") + "".join(E(x, y, 20, 20, q, w=5) for x, y, q in ((330, 780, "#e8a030"), (570, 780, "#c8303a"), (310, 900, "#c8303a"), (590, 900, "#e8a030"))), manga="#2f8a78", puno="#e8a030"),

    "juan_peron": dict(         # 1946: pelo negro hacia atras con brillo, sonrisa ancha y uniforme claro
        piel="#eab996", cara=(134, 144, 130, 62, 590), ojos=(60, 362, 28, 18, 0.24), cejas=(15, -3, "#1d181a"), nariz=(39, 470, 96), boca=(536, 70), arrugas=lines(92, 456, 546),
        pelo=hair([(304, 390), (294, 300), (308, 206), (366, 144), (450, 126), (536, 144), (594, 206), (606, 300), (596, 390), (580, 300), (556, 232), (500, 198), (450, 190), (400, 198), (346, 232), (322, 300)], "#1d181a", "M360,196 Q450,142 540,196"),
        torso=lambda c: tunica(c, "#d8cfb4", "#3a3a34", "#ffffff", extra=medallas()), manga="#d8cfb4"),

    "tuilaepa": dict(           # primer ministro de Samoa en 2011: cara ancha, pelo canoso corto y camisa de flores
        piel="#b57f58", cara=(140, 156, 146, 78, 592), ojos=(62, 362, 28, 19, 0.24), cejas=(14, -2, "#6a625e"), nariz=(46, 470, 92), boca=(538, 66), iris="#2a1c18", arrugas=lines(96, 456, 546),
        pelo=hair([(298, 370), (286, 290), (302, 206), (366, 150), (450, 134), (540, 150), (598, 206), (614, 290), (602, 370), (586, 292), (556, 236), (450, 212), (344, 236), (314, 292)], "#a8a29c", "M356,196 Q450,150 544,196"),
        torso=lambda c: suit(c, "#2f7fa8", None, "#2f7fa8") + "".join(E(x, y, 26, 24, "#f4d06a", w=5) + E(x, y, 9, 9, "#c8503a", w=3) for x, y in ((320, 760), (580, 770), (350, 900), (550, 910), (450, 840))), manga="#2f7fa8"),

    "lyman_cutlar": dict(       # colono estadounidense, 1859: sombrero ancho, barba y tirantes
        piel="#eebf9c", cara=(126, 134, 118, 56, 586), ojos=(60, 362, 30, 21, 0.18), cejas=(15, -3, "#8a5a34"), nariz=(36, 468, 92), boca=(532, 56), iris="#5a86a8", arrugas=lines(80, 458, 542),
        barba=P(smooth([(320, 430), (330, 520), (386, 596), (450, 618), (514, 596), (570, 520), (580, 430), (556, 482), (520, 496), (450, 490), (380, 496), (344, 482)]), "#8a5a34", w=8),
        pelo=mirror(P("M306,430 Q294,350 306,290 L332,290 Q324,360 334,430Z", "#8a5a34", w=7)) + P("M330,262 Q330,130 450,122 Q570,130 570,262Z", "#b48a56") + P("M330,236 L570,236 L570,266 L330,266Z", "#5a3a26") + P("M190,276 Q450,200 710,276 Q580,316 450,304 Q320,316 190,276Z", "#a67c4a"),
        torso=lambda c: suit(c, "#c8503a", None, "#c8503a") + mirror(P("M536,650 L576,650 L566,1090 L526,1090Z", "#4a5a7a", w=6)), manga="#c8503a"),

    "pedro_zaragoza": dict(     # alcalde de Benidorm, anos 50: joven, bigote fino, pelo negro y traje claro
        piel="#e8b48e", cara=(126, 134, 116, 52, 584), ojos=(60, 362, 30, 21, 0.18), cejas=(14, -4, "#1f1a1c"), nariz=(36, 468, 92), boca=(538, 62), arrugas=lines(82, 458, 544),
        pelo=hair([(312, 390), (298, 300), (312, 206), (368, 142), (450, 124), (540, 142), (592, 206), (604, 300), (590, 390), (576, 300), (552, 236), (490, 212), (410, 200), (348, 240), (326, 310)], "#1f1a1c", "M366,190 Q456,146 540,196"),
        delante=P("M392,508 Q420,494 450,502 Q480,494 508,508 Q480,514 450,510 Q420,514 392,508Z", "#1f1a1c", w=5),
        torso=lambda c: suit(c, "#e2d6b8", "#3f74b8", "#ffffff"), manga="#e2d6b8"),

    "harry_truman": dict(       # gafas redondas, pelo blanco corto con raya y traje cruzado
        piel="#f4cbb2", cara=(126, 132, 116, 52, 584), ojos=(58, 364, 26, 17, 0.26), cejas=(9, 2, "#c4beb8"), nariz=(36, 472, 98), boca=(536, 54), iris="#5a86a8", arrugas=lines(82, 458, 546),
        pelo=hair([(312, 380), (302, 300), (314, 216), (372, 160), (450, 146), (530, 160), (586, 216), (598, 300), (588, 380), (574, 300), (548, 240), (480, 216), (400, 212), (350, 240), (326, 306)], "#dcd8d2", "M360,206 Q450,160 540,206"),
        gafas=glasses(58, 360, 42, 34, "#7a7466"),
        torso=lambda c: suit(c, "#6a7486", "#7a2436", "#ffffff"), manga="#6a7486"),

    "jorge_videla": dict(       # Argentina, 1978: cara muy delgada, bigote negro poblado, pelo hacia atras y uniforme
        piel="#e6b694", cara=(108, 114, 92, 40, 588), ojos=(52, 360, 27, 18, 0.28), cejas=(15, 2, "#231d1d"), nariz=(38, 474, 98), boca=(546, 46), arrugas=lines(66, 466, 554) + mirror(P("M530,470 Q520,520 530,560", stroke="SH", w=6)),
        pelo=hair([(330, 390), (318, 300), (328, 210), (380, 152), (450, 134), (520, 152), (572, 210), (582, 300), (570, 390), (560, 300), (536, 232), (490, 200), (450, 192), (410, 200), (364, 232), (340, 300)], "#2a2324", "M372,200 Q450,152 528,200"),
        delante=P("M382,520 Q400,488 450,492 Q500,488 518,520 Q484,526 450,518 Q416,526 382,520Z", "#231d1d", w=6),
        torso=lambda c: tunica(c, "#6c6b48", "#3a3a2c", "#d6cda6", extra=medallas(530, 770, 2)), manga="#6c6b48"),

    "augusto_pinochet": dict(   # Chile, 1978: cara ancha, pelo canoso peinado atras, bigote gris y guerrera clara
        piel="#edbb9c", cara=(138, 150, 142, 78, 588), ojos=(60, 360, 28, 18, 0.28), cejas=(14, 3, "#8a8480"), nariz=(40, 470, 98), boca=(540, 50), iris="#5a80a0", arrugas=lines(96, 460, 550),
        pelo=hair([(302, 390), (290, 300), (304, 210), (362, 150), (450, 132), (538, 150), (596, 210), (610, 300), (598, 390), (582, 300), (556, 238), (500, 206), (450, 200), (400, 206), (344, 238), (318, 300)], "#b4aeaa", "M358,204 Q450,152 542,204"),
        delante=P("M392,518 Q410,490 450,494 Q490,490 508,518 Q480,522 450,516 Q420,522 392,518Z", "#8a8480", w=6),
        torso=lambda c: tunica(c, "#8f9a9e", "#2e3440", "#ffffff", extra=medallas(530, 770, 3)), manga="#8f9a9e"),

    "juan_pablo_ii": dict(      # 1978, 58 anos: cara ancha, solideo y sotana blanca, cruz al pecho
        piel="#f4cab0", cara=(136, 146, 136, 74, 590), ojos=(60, 362, 27, 17, 0.28), cejas=(13, 2, "#b8a898"), nariz=(42, 470, 98), boca=(536, 62), iris="#5a86a8", arrugas=lines(92, 458, 548),
        pelo=mirror(hair([(308, 390), (292, 320), (306, 240), (340, 200), (346, 250), (330, 310), (328, 380)], "#d2c8ba")) + P("M326,214 Q350,122 450,114 Q550,122 574,214 Q450,170 326,214Z", "#fdfbf6") + P("M450,114 L450,100", stroke=INK, w=9),
        torso=lambda c: suit(c, "#faf8f2", None, "#faf8f2") + P("M250,680 Q450,600 650,680 L640,860 Q450,760 260,860Z", "#ffffff") + "".join(E(450, y, 8, 8, "#e4dfd2", w=4) for y in range(700, 1120, 48))
        + P("M340,650 Q450,900 560,650", stroke="#d8b04a", w=8) + P("M450,800 L450,892 M420,826 L480,826", stroke=INK, w=26) + P("M450,804 L450,888 M424,826 L476,826", stroke="#e8c25a", w=14), manga="#faf8f2", puno="#ffffff"),

    "camarera": dict(           # trabajadora actual, generica: coleta, camisa blanca y delantal
        piel="#f0c2a2", cara=(118, 126, 108, 46, 578), ojos=(58, 362, 32, 24, 0.12), cejas=(9, -4, "#4a2f26"), nariz=(29, 462, 78), boca=(526, 58), iris="#5a7a4a", colorete="#f0a090",
        pelo_detras=P("M540,220 Q690,240 660,470 Q640,560 590,570 Q630,430 560,330Z", "#5a3628"),
        pelo=hair([(316, 390), (300, 300), (312, 206), (370, 146), (450, 128), (530, 146), (588, 206), (600, 300), (584, 390), (570, 300), (530, 226), (450, 208), (370, 240), (330, 310)], "#6a4030", "M356,212 Q450,160 544,212"),
        torso=lambda c: suit(c, "#ffffff", None, "#ffffff") + P("M340,720 L560,720 L590,1120 L310,1120Z", "#2f6f5a", w=8) + mirror(P("M548,722 L520,612", stroke="#2f6f5a", w=16)), manga="#ffffff"),

    "pensionista": dict(        # jubilado actual, generico: boina, gafas y jersey de punto
        piel="#edbea0", cara=(130, 138, 126, 66, 588), ojos=(58, 364, 25, 16, 0.3), cejas=(14, 3, "#d6d0ca"), nariz=(42, 474, 100), boca=(540, 58), arrugas=lines(88, 460, 550) + P("M396,300 Q450,290 504,300", stroke="SH", w=5),
        pelo=mirror(P("M306,430 Q292,360 306,290 L334,290 Q324,360 336,430Z", "#dcd8d2", w=7)) + P("M288,264 Q280,150 450,136 Q636,140 630,250 Q540,232 450,236 Q350,238 288,264Z", "#3a4048") + P("M452,138 L456,112", stroke=INK, w=12),
        gafas=glasses(58, 362, 42, 34, "#5a4a3a"),
        torso=lambda c: suit(c, "#8a5a44", None, "#e8e0cc") + "".join(P(f"M{x},760 l24,30 l-24,30 l-24,-30Z", "#c89a5a", w=5) for x in (320, 450, 580)), manga="#8a5a44"),

    "don_juan": dict(           # Juan de Borbon, 1948-1969: ancho, entradas, pelo peinado atras, cejas gruesas y chaqueta marinera
        piel="#e2a986", cara=(134, 146, 134, 74, 596), ojos=(58, 360, 27, 17, 0.28), cejas=(17, 2, "#3a3030"), nariz=(42, 478, 112), boca=(546, 58), arrugas=lines(92, 466, 558) + P("M396,286 Q450,274 504,286", stroke="SH", w=5),
        pelo=hair([(304, 390), (294, 300), (308, 210), (366, 150), (450, 132), (534, 150), (592, 210), (606, 300), (596, 390), (580, 300), (562, 238), (530, 196), (450, 206), (370, 196), (338, 238), (320, 300)], "#4c4242", "M368,216 Q450,180 532,216"),
        torso=lambda c: suit(c, "#22304e", "#8a2a34", "#ffffff") + "".join(E(x, y, 11, 11, "#e8c25a", w=5) for y in (850, 930, 1010) for x in (400, 500)), manga="#22304e", puno="#ffffff"),

    "juan_carlos_69": dict(     # 31 anos: cara alargada, pelo rubio oscuro con raya, nariz larga y traje
        piel="#f0c4a2", cara=(114, 120, 106, 50, 598), ojos=(55, 358, 28, 18, 0.24), cejas=(13, 0, "#8a6a42"), nariz=(37, 478, 112), boca=(548, 60), iris="#5a86a8", arrugas=lines(74, 470, 560),
        pelo=hair([(318, 400), (302, 300), (316, 206), (372, 146), (460, 124), (546, 148), (594, 214), (604, 300), (584, 400), (572, 310), (556, 250), (520, 206), (440, 218), (370, 200), (342, 250), (328, 310)], "#a8834e", "M372,190 Q460,150 556,204"),
        torso=lambda c: suit(c, "#39465c", "#2a5a9a", "#ffffff"), manga="#39465c"),

    "escolar_us": dict(         # estudiante, generico: gorra y chaqueta de instituto
        piel="#d69a72", cara=(120, 128, 112, 48, 576), ojos=(58, 362, 32, 25, 0.08), cejas=(12, -4, "#2e221e"), nariz=(30, 462, 80), boca=(526, 60),
        pelo=mirror(P("M312,410 Q302,340 312,280 L342,280 Q334,350 344,410Z", "#2e221e", w=7)) + P("M316,278 Q310,136 450,130 Q590,136 584,278Z", "#c8303a") + P("M300,270 Q450,226 600,270 Q610,304 580,306 Q450,266 320,306 Q290,304 300,270Z", "#a0222c") + E(450, 204, 34, 30, "#ffffff", w=6),
        torso=lambda c: suit(c, "#2a4a8a", None, "#f2f0ea") + mirror(P("M560,690 L596,684 L600,1100 L566,1100Z", "#f0d060", w=6)), manga="#f2f0ea", puno="#2a4a8a"),

    "emilia_pardo_bazan": dict( # escritora, hacia 1900: cara redonda, mono alto oscuro, quevedos y vestido con cuello alto
        piel="#f2cbb0", cara=(138, 150, 144, 84, 582), ojos=(58, 364, 27, 18, 0.24), cejas=(12, 1, "#4a3a34"), nariz=(36, 466, 88), boca=(530, 54), colorete="#f0a090", arrugas=lines(94, 458, 546),
        pelo_detras=E(450, 130, 84, 66, "#3e302c"),
        pelo=hair([(304, 390), (290, 300), (304, 206), (364, 150), (450, 134), (536, 150), (596, 206), (610, 300), (596, 390), (584, 300), (548, 234), (490, 208), (450, 204), (410, 208), (352, 234), (316, 300)], "#4a3a34", "M356,204 Q450,156 544,204"),
        gafas=glasses(58, 364, 36, 28, "#c8a04a"),
        torso=lambda c: suit(c, "#5a2a4a", None, "#f4ecdc") + P("M380,600 Q450,640 520,600 L526,660 Q450,700 374,660Z", "#f4ecdc") + E(450, 684, 18, 22, "#5a9a8a", w=6), manga="#5a2a4a", puno="#f4ecdc"),

    "juez_coto": dict(          # juez del Coto Mixto, siglo XIX, generico: sombrero de ala, patillas y capa
        piel="#e6b28e", cara=(128, 138, 124, 60, 586), ojos=(60, 362, 29, 20, 0.2), cejas=(16, 0, "#6a625c"), nariz=(40, 470, 98), boca=(536, 56), arrugas=lines(88, 458, 546),
        pelo=mirror(P("M302,470 Q286,380 304,286 L336,286 Q326,380 352,476 Q330,500 302,470Z", "#8a8078", w=7)) + P("M328,266 L342,130 Q450,104 558,130 L572,266Z", "#2c2a34") + P("M331,236 L569,236 L572,268 L328,268Z", "#7a2a34") + P("M222,280 Q450,222 678,280 Q560,312 450,306 Q340,312 222,280Z", "#2c2a34"),
        torso=lambda c: suit(c, "#4a3a2e", "#7a2a34", "#efe6d0") + mirror(P("M590,640 Q700,700 690,1100 L600,1100 Q640,860 560,660Z", "#33404e", w=7)), manga="#4a3a2e"),

    "miguel_gila": dict(        # humorista, 1957: boina, cara larga, bigotillo no; camisa roja y telefono al lado
        piel="#eebc98", cara=(118, 124, 108, 50, 598), ojos=(58, 362, 31, 21, 0.2), cejas=(16, -8, "#2a2220"), nariz=(40, 478, 116), boca=(548, 66), arrugas=lines(78, 470, 566),
        pelo=mirror(P("M316,430 Q302,350 316,280 L342,280 Q332,360 344,430Z", "#2a2220", w=7)) + P("M296,262 Q286,156 450,142 Q628,144 624,250 Q540,232 450,238 Q350,240 296,262Z", "#1f1f28") + P("M452,144 L456,116", stroke=INK, w=12),
        torso=lambda c: suit(c, "#c8303a", None, "#c8303a") + "".join(E(450, y, 9, 9, "#ffffff", w=5) for y in (740, 830, 920, 1010)), manga="#c8303a"),

    "carmen_sevilla": dict(     # actriz y cantante, 1957: melena morena ondulada, labios rojos y vestido de lunares
        piel="#f4c8a8", cara=(114, 122, 106, 46, 578), ojos=(60, 360, 33, 25, 0.12), cejas=(11, -8, "#2a1c1a"), nariz=(28, 460, 76), boca=(526, 62), iris="#5a3a24", colorete="#f09a8a", labios="#d02a34",
        pelo_detras=P(smooth([(300, 260), (262, 400), (276, 540), (340, 600), (560, 600), (626, 540), (640, 400), (600, 260), (450, 200)]), "#2a1c1a", w=9),
        pelo=hair([(320, 400), (304, 300), (314, 206), (372, 146), (450, 128), (530, 146), (590, 206), (600, 300), (582, 400), (574, 316), (556, 250), (500, 214), (420, 232), (360, 270), (332, 330)], "#3a2622", "M356,206 Q450,150 548,212"),
        delante=mirror(E(576, 482, 14, 20, "#e8c25a", w=5)),
        torso=lambda c: suit(c, "#2f6fae", None, "#f4c8a8") + "".join(E(x, y, 15, 15, "#ffffff", w=4) for x, y in ((330, 760), (400, 840), (330, 920), (400, 1000), (500, 840), (570, 760), (570, 920), (500, 1000))), manga="#2f6fae"),
}


def _beatle(pelo, cara, traza, nariz, ojos, boca):
    """Los cuatro de 1965: flequillo hasta las cejas, traje oscuro sin parecido fotográfico."""
    return dict(
        piel="#f2c8a8", cara=cara, ojos=ojos, cejas=(12, -4, pelo), nariz=nariz, boca=boca,
        pelo_detras=P(smooth([(300, 250), (284, 380), (310, 470), (590, 470), (616, 380), (600, 250), (450, 170)]), pelo, w=9),
        pelo=hair([(318, 440), (290, 340), (298, 230), (364, 150), (450, 128), (536, 150), (602, 230), (610, 340), (582, 440), (574, 356), (556, 322), (500, 336), (450, 324), (400, 336), (344, 322), (326, 356)], pelo, traza),
        torso=lambda c: suit(c, "#2c2e3c", "#1c1c26", "#f4f2ec"), manga="#2c2e3c")


for _n, _a in {
    "john_lennon": ("#6a4630", (118, 122, 106, 50, 586), "M356,220 Q450,166 544,220", (36, 474, 104), (58, 374, 27, 18, 0.26), (540, 58)),
    "paul_mccartney": ("#3a2824", (126, 130, 112, 48, 576), "M366,214 Q460,164 548,226", (30, 464, 84), (60, 374, 34, 25, 0.16), (530, 62)),
    "george_harrison": ("#46302a", (114, 118, 100, 44, 592), "M350,232 Q440,176 540,214", (34, 476, 106), (56, 372, 29, 21, 0.18), (546, 56)),
    "ringo_starr": ("#2e2322", (122, 126, 110, 52, 580), "M356,214 Q450,172 544,214", (50, 474, 112), (60, 374, 32, 22, 0.3), (540, 60)),
}.items():
    CAST[_n] = _beatle(_a[0], _a[1], _a[2], _a[3], _a[4], _a[5])

CAST.update({
    "carmen_polo": dict(        # 1951: moño oscuro, cara alargada y collar de perlas
        piel="#f2ceb4", cara=(112, 122, 104, 46, 590), ojos=(56, 364, 28, 18, 0.24), cejas=(10, -6, "#2c2224"), nariz=(32, 472, 104), boca=(540, 56), arrugas=lines(84, 460, 550), labios="#b8383e",
        pelo_detras=E(450, 150, 104, 76, "#2c2224"),
        pelo=hair([(318, 400), (302, 300), (314, 210), (372, 152), (450, 136), (528, 152), (586, 210), (598, 300), (582, 400), (570, 310), (540, 244), (450, 216), (360, 244), (330, 310)], "#3a2c2e", "M356,206 Q450,160 544,206"),
        torso=lambda c: suit(c, "#2c2c38", None, "#f2ceb4") + "".join(E(450 + x, 640 + y, 13, 13, "#fbf6ea", w=4) for x, y in ((-72, 0), (-50, 24), (-26, 40), (0, 46), (26, 40), (50, 24), (72, 0))), manga="#2c2c38"),

    "felipe_vi": dict(          # hacia 2024: barba canosa, pelo corto y corbata azul
        piel="#eabf9c", cara=(122, 128, 116, 54, 606), ojos=(58, 356, 29, 19, 0.24), cejas=(14, -2, "#6a5a4c"), nariz=(36, 466, 104), boca=(536, 60), iris="#4a7aa8", arrugas=lines(86, 452, 530),
        barba=P(smooth([(326, 440), (336, 540), (386, 614), (450, 630), (514, 614), (564, 540), (574, 440), (540, 500), (500, 498), (450, 492), (400, 498), (360, 500)]), "#a89c90", w=8),
        pelo=hair([(322, 370), (308, 280), (324, 200), (380, 152), (450, 140), (526, 152), (580, 200), (592, 280), (578, 370), (568, 290), (534, 236), (450, 220), (372, 240), (332, 290)], "#8a7a6a", "M356,206 Q450,166 546,212"),
        torso=lambda c: suit(c, "#26324c", "#3a6ab0", "#f4f6fa"), manga="#26324c"),

    "chiang_kai_shek": dict(    # hacia 1949: rapado, bigote corto y uniforme pardo cerrado
        piel="#e6b98e", cara=(120, 126, 112, 52, 592), ojos=(56, 364, 25, 14, 0.28), cejas=(12, -4, "#3a3432"), nariz=(36, 468, 92), boca=(544, 58), arrugas=lines(84, 458, 548),
        pelo=mirror(P("M322,350 Q314,280 334,232 L352,250 Q336,300 340,350Z", "#8a837c", w=5)),
        delante=P("M408,508 Q450,490 492,508 Q486,524 450,518 Q414,524 408,508Z", "#4a4442", w=6),
        torso=lambda c: suit(c, "#8a7a52", None, "#8a7a52") + mirror(P("M360,626 L440,640 L440,684 L356,666Z", "#75663f", w=6)) + "".join(E(450, y, 10, 10, "#e0b84a", w=5) for y in (740, 840, 940)), manga="#8a7a52"),

    "alejandro_lerroux": dict(  # 1935: canoso, bigote ancho y cuello duro
        piel="#eebc98", cara=(136, 142, 134, 72, 592), ojos=(58, 364, 27, 16, 0.3), cejas=(20, 2, "#b8b0a8"), nariz=(42, 472, 100), boca=(552, 58), arrugas=lines(96, 460, 556),
        pelo=mirror(P("M312,400 Q298,310 322,250 L346,262 Q330,320 340,400Z", "#d4cec8", w=7)) + P("M330,250 Q360,176 450,170 Q540,176 570,250 Q510,212 450,212 Q390,212 330,250Z", "#d4cec8"),
        delante=P("M372,520 Q410,484 450,500 Q490,484 528,520 Q492,536 450,522 Q408,536 372,520Z", "#c8c0b8", w=7),
        torso=lambda c: suit(c, "#33303c", "#4a4a5a", "#f6f2e8"), manga="#33303c"),

    "crupier": dict(            # socio de la ruleta, 1934, sin parecido con nadie: gomina, monóculo no, pajarita
        piel="#f0c4a0", cara=(116, 122, 108, 48, 588), ojos=(58, 362, 29, 20, 0.22), cejas=(12, -10, "#2a2226"), nariz=(32, 468, 92), boca=(536, 66),
        pelo=hair([(322, 390), (308, 290), (324, 206), (380, 156), (450, 142), (526, 156), (580, 206), (592, 290), (578, 390), (568, 300), (530, 246), (450, 252), (380, 226), (334, 300)], "#2a2226", "M372,196 Q470,170 552,232"),
        delante=P("M398,512 Q424,496 450,504 Q476,496 502,512 L450,516Z", "#2a2226", w=5),
        torso=lambda c: suit(c, "#7a2436", None, "#f8f4ea") + P("M450,650 L396,622 L396,682Z M450,650 L504,622 L504,682Z", "#1f1c26", w=6), manga="#f8f4ea", puno="#7a2436"),
})

CAST.update({
    "gail_halvorsen": dict(     # piloto, 1948: gorra de plato caqui, sonrisa y cazadora de cuero
        piel="#f2c6a2", cara=(120, 126, 112, 50, 590), ojos=(58, 366, 31, 22, 0.16), cejas=(13, -6, "#8a6440"), nariz=(32, 470, 92), boca=(536, 72), iris="#5a86a8", colorete="#f0a890",
        pelo=mirror(P("M316,420 Q304,360 314,306 L340,306 Q332,360 344,424Z", "#9a7048", w=7)) + P("M286,262 Q280,170 450,156 Q620,170 614,262 Q540,236 450,236 Q360,236 286,262Z", "#b09a68") + P("M306,262 Q450,232 594,262 L590,296 Q450,268 310,296Z", "#8a7648") + P("M306,292 Q450,262 594,292 Q560,330 450,326 Q340,330 306,292Z", "#4a3428") + E(450, 214, 24, 20, "#e8c25a", w=5),
        torso=lambda c: suit(c, "#7a4e32", "#8a7a52", "#cdbb8a"), manga="#7a4e32", puno="#5a3824"),

    "censor": dict(             # censor, años 50, sin parecido con nadie: gafas redondas, bigotillo y traje negro
        piel="#eabb98", cara=(118, 126, 112, 52, 592), ojos=(58, 364, 25, 15, 0.32), cejas=(14, 10, "#2a2428"), nariz=(36, 472, 98), boca=(546, 46), arrugas=lines(84, 460, 550),
        pelo=mirror(P("M316,410 Q304,320 322,256 L346,262 Q332,330 344,410Z", "#2a2428", w=7)) + P("M330,262 Q360,186 450,180 Q540,186 570,262 Q500,216 400,224 Q350,232 330,262Z", "#2a2428"),
        gafas=glasses(58, 364, 40, 38, "#2c2a34"), delante=P("M404,510 Q450,498 496,510 L490,520 Q450,510 410,520Z", "#2a2428", w=4),
        torso=lambda c: suit(c, "#26242c", "#1a181e", "#f4f2ec"), manga="#26242c"),

    "grace_kelly": dict(        # 1953: melena rubia corta ondulada y camisa de safari
        piel="#f8d2b8", cara=(112, 120, 104, 46, 580), ojos=(58, 362, 32, 23, 0.18), cejas=(9, -8, "#a47c4c"), nariz=(27, 464, 84), boca=(530, 60), iris="#5a8ab8", colorete="#f4a898", labios="#d23a40",
        pelo_detras=P(smooth([(310, 230), (274, 330), (280, 450), (326, 500), (574, 500), (620, 450), (626, 330), (590, 230), (450, 160)]), "#e2b660", w=9),
        pelo=hair([(322, 410), (302, 310), (314, 210), (376, 150), (460, 134), (538, 154), (590, 214), (600, 310), (578, 410), (572, 320), (548, 256), (480, 220), (400, 250), (346, 300)], "#f0ca78", "M362,206 Q460,158 546,214"),
        torso=lambda c: suit(c, "#c8b080", None, "#f4ecd8"), manga="#c8b080"),

    "casco_azul": dict(         # soldado de la ONU, generico: casco azul claro y chaleco
        piel="#e4b48c", cara=(122, 128, 114, 54, 588), ojos=(58, 368, 30, 21, 0.18), cejas=(14, -2, "#3a2c26"), nariz=(34, 470, 92), boca=(536, 62),
        pelo=P("M284,320 Q276,160 450,146 Q624,160 616,320 Q540,284 450,284 Q360,284 284,320Z", "#5aa4dc") + P("M280,300 Q450,262 620,300 L622,330 Q450,290 278,330Z", "#4488c0") + mirror(P("M318,326 L342,328 L372,560 L356,566Z", "#3a4a5a", w=5)),
        torso=lambda c: suit(c, "#6a7a5a", None, "#6a7a5a") + P("M350,690 L550,690 L560,1100 L340,1100Z", "#5aa4dc", w=8), manga="#6a7a5a"),
})

_l14 = CAST["luis_xiv"]
CAST["felipe_v"] = dict(        # nieto de Luis XIV: peluca empolvada, cara larga y casaca roja
    _l14, cara=(112, 118, 102, 44, 598), ojos=(56, 358, 31, 23, 0.24), cejas=(12, -2, "#8a7a6a"), nariz=(36, 474, 116), boca=(538, 48), iris="#5a80a8", manga="#a8323a",
    pelo_detras=_l14["pelo_detras"].replace("#4a2f1e", "#cfc8bc"), pelo=_l14["pelo"].replace("#5a3a26", "#e8e2d6"), delante="",
    torso=lambda c: king_fr(c).replace("#2b4bb0", "#a8323a"))

CAST.update({
    "santa_anna": dict(         # general mexicano, 1838: pelo oscuro con tupé, casaca azul con charreteras
        piel="#e8b890", cara=(116, 122, 108, 48, 594), ojos=(58, 364, 29, 18, 0.3), cejas=(14, 2, "#2c2222"), nariz=(34, 472, 104), boca=(542, 54), arrugas=lines(82, 460, 550),
        pelo=hair([(318, 440), (300, 330), (308, 220), (370, 146), (450, 126), (534, 144), (592, 216), (602, 330), (582, 440), (572, 330), (540, 236), (470, 206), (398, 232), (342, 300)], "#2c2222", "M362,206 Q430,150 546,200"),
        torso=lambda c: suit(c, "#26406e", None, "#26406e") + P("M392,606 L508,606 L520,660 Q450,684 380,660Z", "#b02a34") + mirror(E(610, 680, 56, 26, "#e8c25a") + "".join(P(f"M{566 + i * 18},690 l0,40", stroke="#e8c25a", w=10) for i in range(6))) + mirror("".join(E(500, y, 10, 10, "#e8c25a", w=5) for y in (740, 820, 900))), manga="#26406e", puno="#b02a34"),

    "pastelero": dict(          # cocinero frances, siglo XIX, generico: gorro alto y bigote rizado
        piel="#f4c6a4", cara=(130, 140, 130, 72, 590), ojos=(60, 366, 29, 21, 0.18), cejas=(14, -6, "#5a3e2c"), nariz=(40, 474, 94), boca=(546, 58), colorete="#f09a88",
        pelo=mirror(P("M308,430 Q298,350 312,280 L338,280 Q328,360 342,436Z", "#5a3e2c", w=7)) + P("M326,250 Q250,210 296,140 Q320,84 390,100 Q450,50 512,100 Q584,84 606,140 Q650,210 574,250Z", "#fbfaf6") + P("M322,238 L578,238 L584,300 Q450,276 316,300Z", "#f0ede4"),
        delante=mirror(P("M452,508 Q500,488 540,512 Q572,520 576,488 Q590,530 548,536 Q496,540 452,520Z", "#5a3e2c", w=5)),
        torso=lambda c: suit(c, "#f6f4ee", None, "#f6f4ee") + P("M384,604 L516,604 L470,668 L430,668Z", "#c8303a") + mirror("".join(E(490, y, 11, 11, "#2c2a34", w=4) for y in (740, 820, 900))), manga="#f6f4ee"),
})

CAST.update({
    "goicoechea": dict(         # ingeniero vasco, años 40: pelo peinado atrás con entradas, gafas redondas, bigote fino
        piel="#f0c4a2", cara=(124, 128, 112, 58, 590), ojos=(58, 368, 27, 19, 0.22), cejas=(12, 0, "#4a3a30"), nariz=(36, 474, 98), boca=(544, 54), arrugas=lines(86, 460, 548),
        pelo=hair([(320, 430), (306, 340), (318, 240), (372, 176), (450, 158), (530, 176), (584, 240), (596, 340), (580, 430), (570, 330), (548, 262), (490, 226), (450, 246), (408, 226), (352, 262), (330, 330)], "#4a3a30", "M372,206 Q450,174 530,206"),
        delante=mirror('<circle cx="508" cy="368" r="46" fill="none" stroke="#3a3030" stroke-width="9"/>') + '<path d="M462,366 Q450,356 438,366" fill="none" stroke="#3a3030" stroke-width="9"/>' + P("M398,514 Q450,494 502,514 Q450,522 398,514Z", "#4a3a30", w=4),
        torso=lambda c: suit(c, "#6a5a48", "#3c4a6a"), manga="#6a5a48"),
})

CAST.update({
    "jugador_es": dict(CAST["jugador_sv"], piel="#e4b48c", torso=lambda c: jersey(c, "#c8262e", "#f2c230"), manga="#c8262e", puno="#f2c230"),
    "jugador_su": dict(CAST["jugador_hn"], piel="#f4cba8", cejas=(15, 1, "#a8783e"),
        pelo=hair([(308, 340), (296, 246), (316, 172), (390, 124), (510, 122), (584, 170), (606, 246), (594, 340), (576, 270), (536, 226), (450, 214), (364, 226), (326, 270)], "#c89a52"),
        torso=lambda c: jersey(c, "#e8e8ea", "#c8262e"), manga="#e8e8ea", puno="#c8262e"),
})

CAST.update({
    "monje": dict(              # monje ortodoxo generico: gorro negro cilindrico y barba larga gris
        piel="#ecc4a2", cara=(120, 124, 106, 48, 584), ojos=(56, 364, 26, 18, 0.24), cejas=(16, 0, "#a8a29a"), nariz=(34, 470, 92), boca=(540, 44), arrugas=lines(82, 440, 500),
        pelo=P("M330,262 L322,96 Q450,72 578,96 L570,262 Q450,240 330,262Z", "#26262e") + P("M312,254 Q450,226 588,254 L588,284 Q450,256 312,284Z", "#17171d") + mirror(P("M330,284 Q302,340 318,430 L342,430 Q332,350 346,284Z", "#b4aea6", w=7)),
        delante=mirror(P("M452,508 Q500,490 546,520 Q520,536 452,524Z", "#c4beb6", w=5)) + P("M334,440 Q346,520 402,532 Q420,574 450,574 Q480,574 498,532 Q554,520 566,440 Q590,560 548,660 Q500,740 450,756 Q400,740 352,660 Q310,560 334,440Z", "#c4beb6"),
        torso=lambda c: suit(c, "#2a2a32", None, "#2a2a32"), manga="#2a2a32"),
})

CAST.update({
    "ramon_franco": dict(       # aviador, 1926-1930: gorro de cuero y gafas en la frente
        piel="#ecbc94", cara=(122, 128, 114, 56, 586), ojos=(58, 372, 29, 21, 0.18), cejas=(15, 2, "#2c2220"), nariz=(36, 476, 94), boca=(544, 58),
        pelo=P("M298,470 L292,300 Q300,150 450,132 Q600,150 608,300 L602,470 Q586,520 566,500 L570,330 Q450,276 330,330 L334,500 Q314,520 298,470Z", "#7a5236") + mirror(E(516, 236, 52, 36, "#c6dee6", w=9)) + '<path d="M470,234 L430,234" stroke="#231b20" stroke-width="12"/>',
        torso=lambda c: suit(c, "#8a6040", "#f0ece0", "#8a6040"), manga="#8a6040"),

    "lyndon_johnson": dict(     # presidente de EE. UU., años 60: orejas grandes, frente alta, pelo gris hacia atras
        piel="#eebf9c", cara=(126, 134, 122, 62, 598), ojos=(58, 370, 26, 16, 0.32), iris="#6a5444", cejas=(12, -4, "#8a8078"), nariz=(48, 484, 100), boca=(556, 66), arrugas=lines(92, 456, 560) + lines(60, 300, 320),
        pelo=hair([(312, 420), (300, 330), (314, 236), (372, 176), (450, 160), (530, 176), (588, 236), (602, 330), (588, 420), (574, 320), (544, 250), (450, 214), (356, 250), (326, 320)], "#a49c94", "M368,206 Q450,172 534,206"),
        torso=lambda c: suit(c, "#3c4254", "#a83a40"), manga="#3c4254"),

    "medico_es": dict(          # medico militar espanol, 1966: gorra de faena, bata blanca
        piel="#e6b48c", cara=(122, 128, 112, 54, 586), ojos=(58, 368, 29, 21, 0.16), cejas=(14, 0, "#2c2220"), nariz=(36, 474, 92), boca=(542, 60),
        pelo=mirror(P("M308,420 Q298,350 310,290 L334,290 Q328,350 338,424Z", "#2c2220", w=6)) + P("M300,300 Q292,190 360,156 Q450,126 540,156 Q608,190 600,300 Q450,256 300,300Z", "#7a8258") + P("M330,292 Q450,250 570,292 Q560,326 450,308 Q340,326 330,292Z", "#69704a"),
        torso=lambda c: suit(c, "#f4f4f0", "#7a8258", "#f4f4f0") + '<path d="M392,618 Q380,760 440,780 M508,618 Q520,760 460,780" fill="none" stroke="#3a3a44" stroke-width="9"/>' + E(450, 786, 20, 20, "#b8bcc6"), manga="#f4f4f0"),
})

CAST.update({
    "casley": dict(             # Leonard Casley, granjero australiano que se proclamo principe de Hutt River
        piel="#ecb894", cara=(124, 132, 118, 58, 594), ojos=(58, 370, 26, 17, 0.28), iris="#5a7894", cejas=(13, -2, "#c8c4bc"), nariz=(46, 480, 98), boca=(552, 64), arrugas=lines(92, 452, 556),
        pelo=hair([(314, 420), (302, 330), (316, 240), (372, 184), (450, 168), (530, 184), (586, 240), (600, 330), (586, 420), (572, 320), (542, 258), (450, 226), (358, 258), (328, 320)], "#dcd8d0", "M372,214 Q450,184 530,214"),
        torso=lambda c: suit(c, "#7c6248", "#3a6a8c", "#f0ece0"), manga="#7c6248"),

    "casley_rey": dict(         # el mismo, con corona
        piel="#ecb894", cara=(124, 132, 118, 58, 594), ojos=(58, 370, 26, 17, 0.24), iris="#5a7894", cejas=(13, 2, "#c8c4bc"), nariz=(46, 480, 98), boca=(552, 70), arrugas=lines(92, 452, 556),
        pelo=mirror(P("M310,420 Q300,350 312,280 L336,280 Q330,350 340,424Z", "#dcd8d0", w=6)) + P("M312,268 L300,130 L372,196 L450,104 L528,196 L600,130 L588,268 Q450,238 312,268Z", "#f2c14a") + E(450, 214, 14, 14, "#c83c3c") + E(372, 226, 10, 10, "#3c78b4") + E(528, 226, 10, 10, "#3c78b4"),
        torso=lambda c: suit(c, "#6a2a52", "#f2c14a", "#f0ece0"), manga="#6a2a52"),

    "erwin": dict(              # nino berlines de doce anos, 1961
        piel="#f6cba6", cara=(122, 120, 98, 44, 572), ojos=(56, 378, 33, 27, 0.06), iris="#4a7ca8", cejas=(9, 4, "#c09a56"), nariz=(26, 474, 60), boca=(530, 58),
        pelo=hair([(312, 410), (298, 320), (310, 224), (368, 160), (450, 142), (534, 160), (592, 224), (604, 320), (588, 410), (572, 324), (540, 296), (470, 270), (400, 300), (356, 286), (328, 324)], "#e2bc66", "M360,206 Q440,160 540,206"),
        torso=lambda c: suit(c, "#3f6f9c", "#e8dcc0", "#e8dcc0"), manga="#3f6f9c"),
})

CAST.update({
    "guardia_ddr": dict(        # guardia fronterizo de la Alemania comunista, 1961: gorra de plato verde grisacea
        piel="#efc2a0", cara=(128, 138, 126, 62, 590), ojos=(58, 368, 28, 17, 0.3), cejas=(16, -4, "#5a4632"), nariz=(42, 476, 96), boca=(552, 60),
        pelo=mirror(P("M306,410 Q298,350 308,300 L332,300 Q326,352 332,404Z", "#5a4632", w=6)) + P("M264,262 Q300,150 450,146 Q600,150 636,262 Q450,220 264,262Z", "#8a9286") + P("M298,258 Q450,218 602,258 L600,308 Q450,268 300,308Z", "#3f6a50") + P("M296,306 Q450,264 604,306 Q560,344 450,330 Q340,344 296,306Z", "#2a2a30") + E(450, 200, 17, 17, "#d8b850", w=5),
        torso=lambda c: tunica(c, "#8a9286", None, "#3f6a50"), manga="#8a9286"),
})

CAST.update({
    "oceanografo_mx": dict(     # investigador mexicano en alta mar: barba corta, gorra azul, chaleco naranja
        piel="#c98d62", cara=(128, 138, 126, 62, 590), ojos=(58, 368, 29, 20, 0.16), cejas=(15, 0, "#2a201c"), nariz=(42, 474, 98), boca=(546, 62),
        pelo=mirror(P("M306,430 Q296,350 308,290 L334,290 Q328,350 340,430Z", "#2a201c", w=6)) + P("M298,300 Q290,160 450,144 Q610,160 602,300 Q450,256 298,300Z", "#2f5c94") + P("M330,292 Q450,250 570,292 Q590,340 450,326 Q310,340 330,292Z", "#24487a"),
        delante=P("M384,522 Q416,494 450,506 Q484,494 516,522 Q484,530 450,520 Q416,530 384,522Z", "#2a201c", w=6),
        torso=lambda c: suit(c, "#ee7a30", "#f4f4ee", "#f4f4ee"), manga="#4a6a94"),

    "nauruano": dict(           # vecino de Nauru: camisa de flores
        piel="#a8704a", cara=(134, 142, 134, 66, 592), ojos=(60, 368, 30, 22, 0.12), cejas=(15, 2, "#1e1816"), nariz=(54, 478, 92), boca=(550, 74),
        pelo=hair([(306, 410), (292, 320), (304, 226), (362, 162), (450, 144), (540, 162), (598, 226), (610, 320), (594, 410), (580, 318), (548, 256), (450, 226), (352, 256), (320, 318)], "#1e1816", "M364,200 Q450,164 536,200"),
        torso=lambda c: suit(c, "#2f8f9c", "#2f8f9c", "#f6e4b0") + "".join(E(x, y, 17, 17, "#f6c244", w=4) + E(x, y, 6, 6, "#e0523c", w=0) for x, y in ((344, 720), (384, 820), (556, 716), (518, 826), (330, 860), (574, 880))), manga="#2f8f9c"),
})

CAST.update({
    "ibn_saud": dict(           # Abdulaziz ibn Saud, 1922: panuelo claro con cordon negro y dorado, perilla y bigote
        piel="#c08a62", cara=(126, 134, 116, 56, 604), ojos=(58, 364, 28, 18, 0.26), cejas=(16, -3, "#1c1614"), nariz=(42, 478, 106), boca=(548, 54),
        pelo=P("M316,300 Q290,430 296,620 Q300,690 250,740 L214,560 Q216,300 280,200 Q350,108 450,104 Q550,108 620,200 Q684,300 686,560 L650,740 Q600,690 604,620 Q610,430 584,300 Q450,236 316,300Z", "#f2ead8") + P("M288,236 Q450,150 612,236 L606,276 Q450,196 294,276Z", "#1f1b1c") + P("M300,250 Q450,170 600,250", None, "#d8a840", 6),
        delante=P("M392,524 Q420,496 450,508 Q480,496 508,524 Q480,530 450,522 Q420,530 392,524Z", "#1c1614", w=6) + P("M414,584 Q450,572 486,584 L472,632 Q450,646 428,632Z", "#1c1614", w=6),
        torso=lambda c: suit(c, "#6a4a34", None, "#f2ead8"), manga="#6a4a34"),

    "percy_cox": dict(          # Percy Cox, alto comisionado britanico, 1922: canoso, bigote y nariz larga
        piel="#efc0a0", cara=(118, 124, 106, 48, 604), ojos=(54, 362, 26, 17, 0.28), iris="#5f7f98", cejas=(13, -3, "#a8a29a"), nariz=(42, 486, 128), boca=(556, 48), arrugas=lines(82, 460, 556),
        pelo=hair([(322, 410), (312, 320), (322, 232), (376, 172), (450, 156), (526, 172), (580, 232), (588, 320), (578, 410), (564, 310), (536, 246), (450, 210), (364, 246), (336, 310)], "#b4aea6", "M372,204 Q450,170 530,206"),
        delante=P("M380,530 Q414,498 450,512 Q486,498 520,530 Q486,540 450,526 Q414,540 380,530Z", "#b4aea6", w=6),
        torso=lambda c: suit(c, "#e8e2d0", "#2c3e64", "#ffffff"), manga="#e8e2d0"),
})

CAST.update({
    "salvador_madariaga": dict( # Salvador de Madariaga, 1962: 75 anos, calvo con pelo blanco a los lados, cara fina
        piel="#eec0a0", cara=(116, 122, 100, 44, 604), ojos=(54, 366, 25, 16, 0.32), iris="#5a5048", cejas=(17, -5, "#d8d4cc"), nariz=(42, 490, 128), boca=(560, 58), arrugas=lines(80, 462, 564) + lines(58, 286, 308),
        pelo=mirror(P("M326,420 Q296,392 304,316 Q310,268 338,256 Q346,300 338,344 Q336,384 344,416Z", "#e4e0d8", w=7)) + P("M372,196 Q450,160 528,196", None, "#d8b496", 5),
        torso=lambda c: suit(c, "#4a4640", "#7a2f36", "#f4f2ec"), manga="#4a4640"),

    "gil_robles": dict(         # Jose Maria Gil-Robles, 1962: cara redonda, calvo, gafas de pasta
        piel="#ecba98", cara=(138, 146, 138, 74, 590), ojos=(58, 368, 25, 15, 0.3), cejas=(15, 0, "#5e5650"), nariz=(46, 478, 96), boca=(546, 60), arrugas=lines(94, 458, 550),
        pelo=mirror(P("M308,420 Q284,384 292,308 Q300,266 324,252 Q332,300 324,344 Q320,384 328,416Z", "#6e665e", w=7)) + P("M350,206 Q450,166 550,206 M366,190 Q450,154 534,190", None, "#6e665e", 5),
        gafas=glasses(58, 368, 44, 36, "#2c2a30"),
        torso=lambda c: suit(c, "#39404e", "#33363e", "#f4f2ec"), manga="#39404e"),

    "lucius_clay": dict(        # general Lucius Clay, 1961, ya de paisano: cejas muy negras, nariz grande, sombrero
        piel="#e8b48e", cara=(120, 128, 110, 50, 602), ojos=(56, 370, 28, 17, 0.3), iris="#3a2c26", cejas=(26, 4, "#1c1818"), nariz=(50, 492, 124), boca=(560, 58), arrugas=lines(84, 466, 562),
        pelo=mirror(P("M316,414 Q304,350 314,290 L338,290 Q332,350 340,412Z", "#4a4644", w=6)) + P("M318,282 Q318,150 386,140 Q450,164 514,140 Q582,150 582,282Z", "#6a6660") + P("M316,250 Q450,222 584,250 L584,286 Q450,258 316,286Z", "#33302e", w=6) + P("M236,300 Q450,232 664,300 Q560,322 450,304 Q340,322 236,300Z", "#6a6660"),
        torso=lambda c: suit(c, "#5c5852", "#28304a", "#f4f2ec"), manga="#5c5852"),

    "rick": dict(               # el dueno del bar de Casablanca (1942): esmoquin blanco, pajarita, pelo negro hacia atras
        piel="#e8bc9c", cara=(116, 126, 106, 48, 604), ojos=(56, 370, 28, 15, 0.38), iris="#3c302a", cejas=(16, 6, "#1e1a1c"), nariz=(40, 484, 104), boca=(554, 58), arrugas=lines(80, 462, 558) + lines(54, 304, 324),
        pelo=hair([(318, 404), (306, 320), (316, 230), (372, 168), (450, 150), (528, 168), (584, 230), (594, 320), (582, 404), (570, 306), (532, 232), (450, 204), (368, 232), (330, 306)], "#1e1a1e", "M366,200 Q450,164 536,200"),
        torso=lambda c: suit(c, "#f2ece0", None, "#ffffff") + P("M450,668 L404,644 L404,694Z M450,668 L496,644 L496,694Z", "#1a181e", w=6), manga="#f2ece0"),
})

CAST.update({
    "fidel_castro": dict(       # Fidel Castro, enero de 1960: barba negra, gorra y uniforme verde olivo
        piel="#e6b48e", cara=(120, 126, 112, 56, 590), ojos=(56, 368, 28, 17, 0.28), iris="#2e2420", cejas=(15, 3, "#1c1614"), nariz=(38, 486, 118), boca=(552, 56),
        barba=P(smooth([(312, 440), (318, 540), (360, 634), (420, 690), (450, 698), (480, 690), (540, 634), (582, 540), (588, 440), (560, 494), (520, 516), (450, 506), (380, 516), (340, 494)]), "#231c1a", w=8) + E(450, 556, 44, 20, "#c98870", w=5),
        pelo=mirror(P("M306,440 Q296,350 308,290 L334,290 Q328,360 338,450Z", "#231c1a", w=6)) + P("M300,270 Q306,158 450,150 Q594,158 600,270 L596,304 Q450,268 304,304Z", "#5e6a44") + P("M320,296 Q450,254 580,296 Q600,338 450,322 Q300,338 320,296Z", "#4a5436"),
        torso=lambda c: tunica(c, "#5e6a44", None, "#4a5436"), manga="#5e6a44"),

    "lojendio": dict(           # Juan Pablo de Lojendio, embajador de Espana en Cuba, 1960: corpulento, entradas, traje oscuro
        piel="#efbf9e", cara=(142, 152, 146, 82, 594), ojos=(58, 368, 25, 15, 0.28), cejas=(17, 4, "#3a322e"), nariz=(46, 482, 96), boca=(552, 64), arrugas=lines(96, 460, 556), colorete="#e88a78",
        pelo=hair([(300, 410), (288, 320), (298, 230), (356, 168), (450, 150), (544, 168), (602, 230), (612, 320), (600, 410), (588, 306), (560, 226), (450, 188), (340, 226), (312, 306)], "#4a423e", "M366,186 Q450,160 536,186"),
        torso=lambda c: suit(c, "#2a2e3c", "#8a2f36", "#f4f2ec"), manga="#2a2e3c"),

    "frances_1648": dict(       # soldado frances, 1648: sombrero de ala con pluma, bigote y casaca azul
        piel="#f0c4a2", cara=(116, 124, 106, 48, 594), ojos=(56, 368, 28, 19, 0.2), cejas=(13, -2, "#5a3e28"), nariz=(38, 480, 110), boca=(552, 56),
        pelo=mirror(P("M322,300 Q286,380 300,500 Q306,560 340,570 Q330,470 344,400Z", "#6e4a2e", w=8)) + P("M330,270 Q336,150 450,146 Q564,150 570,270Z", "#2c3a60") + P("M212,290 Q450,214 688,290 Q560,322 450,300 Q340,322 212,290Z", "#2c3a60") + P("M548,250 Q640,120 742,170 Q690,190 660,240 Q610,272 548,250Z", "#f4f0e4", w=7),
        delante=P("M386,532 Q414,500 450,514 Q486,500 514,532 L532,516 Q490,548 450,528 Q410,548 368,516Z", "#6e4a2e", w=5),
        torso=lambda c: suit(c, "#3458a8", None, "#f4f0e4"), manga="#3458a8"),

    "holandes_1648": dict(      # soldado holandes, 1648: rubio, sombrero negro alto, gorguera y casaca naranja
        piel="#f6cdb0", cara=(134, 140, 132, 68, 588), ojos=(58, 368, 28, 19, 0.24), iris="#5a8ab0", cejas=(12, 0, "#c0904a"), nariz=(46, 480, 98), boca=(548, 64), colorete="#ee8c7a",
        pelo=mirror(P("M304,300 Q276,380 292,480 Q300,520 330,520 Q322,440 334,390Z", "#dcae5c", w=8)) + P("M308,276 L330,130 Q450,108 570,130 L592,276Z", "#2a2a30") + P("M314,236 Q450,208 586,236 L590,268 Q450,240 310,268Z", "#c89a3c", w=6) + P("M250,284 Q450,232 650,284 Q560,314 450,296 Q340,314 250,284Z", "#2a2a30"),
        torso=lambda c: suit(c, "#e07a2c", None, "#ffffff"), manga="#e07a2c"),
})

CAST.update({
    "erich_honecker": dict(     # Erich Honecker, 1972: gafas de pasta, pelo gris peinado a un lado, traje gris claro
        piel="#eec2a4", cara=(116, 124, 108, 50, 592), ojos=(56, 366, 25, 16, 0.28), iris="#5a7a94", cejas=(12, 0, "#8a8480"), nariz=(36, 480, 108), boca=(550, 56), arrugas=lines(80, 460, 552),
        pelo=hair([(320, 404), (308, 316), (318, 226), (372, 166), (452, 150), (530, 164), (584, 226), (594, 316), (582, 404), (570, 312), (546, 262), (470, 216), (396, 214), (340, 262), (330, 312)], "#a8a29c", "M372,196 Q450,160 540,206"),
        gafas=glasses(56, 366, 45, 36, "#2c2a30"),
        torso=lambda c: suit(c, "#8a8e98", "#7a2a34", "#f4f2ec"), manga="#8a8e98"),
})

CAST.update({
    "javier_marias": dict(      # Javier Marias, escritor y rey de Redonda: pelo ralo hacia atras, cejas marcadas, corona de papel
        piel="#efc4a4", cara=(122, 128, 114, 56, 592), ojos=(58, 368, 29, 17, 0.32), iris="#4a3a30", cejas=(17, 5, "#4a3e38"), nariz=(40, 480, 104), boca=(550, 62), arrugas=lines(84, 460, 554),
        pelo=hair([(316, 408), (302, 320), (312, 236), (364, 180), (450, 162), (536, 180), (588, 236), (598, 320), (584, 408), (572, 310), (540, 238), (450, 204), (360, 238), (328, 310)], "#6e6058", "M372,206 Q450,174 530,206"),
        delante=P("M330,214 L322,96 L386,150 L450,78 L514,150 L578,96 L570,214 Q450,180 330,214Z", "#f4cc58", w=9),
        torso=lambda c: suit(c, "#34384a", "#5a2a34", "#f4f2ec"), manga="#34384a"),
})

CAST.update({
    "manuel_cortes": dict(      # Manuel Cortes, ultimo alcalde republicano de Mijas: barbero, camisa clara y chaleco, pelo canoso
        piel="#eecab0", cara=(120, 126, 112, 54, 592), ojos=(58, 368, 29, 19, 0.2), iris="#4a382c", cejas=(15, 0, "#6a5e56"), nariz=(40, 480, 104), boca=(550, 58), arrugas=lines(82, 460, 552),
        pelo=hair([(316, 408), (304, 320), (314, 232), (368, 172), (450, 154), (532, 172), (586, 232), (596, 320), (584, 408), (572, 312), (544, 246), (450, 214), (356, 246), (328, 312)], "#8c827a", "M370,200 Q450,168 532,200"),
        torso=lambda c: suit(c, "#7a6a52", None, "#f6f0e2"), manga="#f6f0e2"),

    "sanz_briz": dict(          # Angel Sanz Briz, 1944, 34 anos: diplomatico joven, pelo oscuro con brillantina, traje gris
        piel="#f0c6a6", cara=(114, 122, 104, 46, 590), ojos=(56, 366, 29, 20, 0.16), iris="#4a3a30", cejas=(15, 0, "#2c2420"), nariz=(36, 476, 100), boca=(544, 58),
        pelo=hair([(320, 406), (308, 316), (316, 228), (370, 166), (450, 150), (532, 164), (586, 228), (594, 316), (582, 406), (572, 312), (552, 256), (480, 212), (398, 218), (342, 258), (330, 312)], "#2c2422", "M368,198 Q450,160 540,200"),
        torso=lambda c: suit(c, "#5a6474", "#2f4a78", "#f4f2ec"), manga="#5a6474"),

    "jose_maldonado": dict(     # Jose Maldonado, ultimo presidente de la Republica en el exilio, 1977: mayor, calvo, gafas
        piel="#efc4a6", cara=(124, 132, 118, 60, 594), ojos=(58, 368, 25, 15, 0.3), cejas=(15, -2, "#c8c2ba"), nariz=(44, 484, 106), boca=(552, 58), arrugas=lines(86, 462, 556) + lines(58, 290, 310),
        pelo=mirror(P("M318,416 Q290,386 298,312 Q304,268 332,254 Q340,300 332,344 Q328,384 338,414Z", "#d8d2ca", w=7)),
        gafas=glasses(58, 368, 45, 38, "#3a3236"),
        torso=lambda c: suit(c, "#3a3e4a", "#6a3a78", "#f4f2ec"), manga="#3a3e4a"),
})

CAST.update({
    "ingeniero_es": dict(       # tecnico de la estacion de Fresnedillas, 1969: camisa blanca, corbata fina, auriculares
        piel="#ecc09c", cara=(122, 130, 114, 56, 590), ojos=(58, 368, 29, 20, 0.16), cejas=(16, 0, "#2c2220"), nariz=(40, 476, 98), boca=(546, 62),
        pelo=hair([(312, 414), (298, 318), (308, 226), (366, 164), (450, 146), (536, 164), (594, 226), (604, 318), (590, 414), (576, 316), (552, 262), (470, 232), (400, 246), (342, 268), (326, 318)], "#2c2220", "M368,198 Q450,162 536,200"),
        gafas=glasses(58, 368, 44, 36, "#2a2830"),
        delante=mirror(E(304, 384, 28, 44, "#3a3e4a", w=8)) + P("M300,344 Q300,132 450,128 Q600,132 600,344", None, "#3a3e4a", 16) + P("M306,424 Q320,540 398,556", None, "#3a3e4a", 9),
        torso=lambda c: suit(c, "#f4f2ec", "#22242c", "#f4f2ec"), manga="#f4f2ec"),
})

CAST.update({
    "jose_maria_peman": dict(   # Jose Maria Peman, escritor, hacia 1940: cara larga, pelo negro hacia atras con canas en las sienes, traje oscuro
        piel="#efc5a4", cara=(114, 122, 106, 50, 600), ojos=(56, 366, 27, 17, 0.28), iris="#4a3628", cejas=(15, -1, "#2a2224"), nariz=(42, 486, 104), boca=(552, 58), arrugas=lines(84, 462, 556),
        pelo=mirror(P("M322,410 Q302,376 310,320 L332,308 Q336,356 332,404Z", "#9a9490", w=6)) + hair([(326, 318), (314, 262), (338, 196), (400, 158), (450, 150), (500, 158), (562, 196), (586, 262), (574, 318), (548, 250), (450, 208), (352, 250)], "#2a2426", "M382,196 Q450,160 518,196"),
        torso=lambda c: suit(c, "#2c3040", "#7a2a36", "#f4f2ec"), manga="#2c3040"),
    "jaime_i": dict(            # Jaime I el Conquistador: melena y barba rubias, corona, tunica con barras de Aragon
        piel="#f0c4a0", cara=(128, 136, 122, 60, 590), ojos=(60, 362, 30, 20, 0.2), iris="#4a7aa0", cejas=(15, 0, "#b07c34"), nariz=(36, 468, 96), boca=(530, 50),
        pelo_detras=hair([(296, 560), (268, 430), (278, 260), (340, 156), (450, 126), (560, 156), (622, 260), (632, 430), (604, 560)], "#d29a48"),
        pelo=hair([(312, 470), (296, 340), (308, 246), (450, 190), (592, 246), (604, 340), (588, 470), (570, 344), (548, 280), (450, 256), (352, 280), (330, 344)], "#d29a48", "M370,226 L362,276 M530,226 L538,276")
        + P("M306,236 L296,110 L352,166 L398,88 L450,156 L502,88 L548,166 L604,110 L594,236 Q450,196 306,236Z", "#efc244") + E(450, 188, 15, 15, "#c8323a", w=6) + E(372, 200, 11, 11, "#3a7ac0", w=5) + E(528, 200, 11, 11, "#3a7ac0", w=5),
        torso=lambda c: suit(c, "#f0c23c", None, "#c8323a") + "".join(P(f"M{x},{700} L{x},1130", stroke="#c8323a", w=26) for x in (360, 420, 480, 540)), manga="#c8323a", puno="#efc244"),
})

CAST.update({
    "salome": dict(             # Salome, Madrid 1969: morena, pelo recogido con flequillo, mono turquesa de flecos y collares
        piel="#eebb96", cara=(124, 132, 106, 40, 582), ojos=(64, 358, 38, 31, 0.08), cejas=(11, -4, "#3a2620"), nariz=(28, 462, 74), boca=(518, 60), iris="#4a3020", labio="#d8505a",
        pelo_detras=hair([(306, 380), (290, 250), (330, 130), (380, 74), (450, 50), (520, 74), (570, 130), (610, 250), (594, 380)], "#3a2822"),
        pelo=hair([(312, 420), (292, 290), (320, 170), (450, 112), (580, 170), (608, 290), (588, 420), (574, 316), (548, 262), (450, 284), (352, 262), (326, 316)], "#3a2822", "M350,220 Q440,150 550,220 M400,150 Q450,130 500,150"),
        torso=lambda c: suit(dict(c), "#3ec0c8", None, "#3ec0c8") + P("M330,650 Q450,860 570,650", stroke="#f4f2ec", w=16) + P("M350,650 Q450,780 550,650", stroke="#f4f2ec", w=12) + "".join(P(f"M{x},{y} L{x},{y + 58}", stroke="#d8f6f6", w=8) for y in (800, 890, 980, 1060) for x in range(290, 630, 30)),
        manga="#3ec0c8", puno="#d8f6f6"),
})

CAST.update({
    "heinrich_himmler": dict(   # solo contexto historico: uniforme gris liso, SIN simbolos; gafas redondas y bigote corto
        piel="#eec6ac", cara=(130, 134, 112, 44, 580), ojos=(58, 360, 24, 15, 0.3), cejas=(11, 0, "#4a3a32"), nariz=(34, 468, 92), boca=(536, 40), iris="#7a8a96", arrugas=lines(84, 458, 544),
        pelo=hair([(318, 352), (308, 280), (326, 200), (392, 150), (490, 146), (566, 186), (592, 270), (584, 352), (574, 286), (550, 236), (470, 216), (380, 236), (340, 286)], "#3a2e2a", "M370,196 Q450,160 540,190"),
        gafas=glasses(58, 360, 38, 36, "#3a3a40"), delante=P("M410,494 Q450,476 490,494 L484,512 L416,512Z", "#3a2e2a", w=5),
        torso=lambda c: tunica(c, "#80847e", "#26262c", "#ece8dc"), manga="#80847e", puno="#666a64"),
    "monje_montserrat": dict(   # monje benedictino joven, 1940: habito negro, tonsura
        piel="#efc6a4", cara=(118, 126, 112, 50, 588), ojos=(58, 364, 29, 20, 0.16), cejas=(12, 0, "#4a3426"), nariz=(34, 470, 96), boca=(536, 52), iris="#5a4632",
        pelo=mirror(hair([(318, 400), (300, 330), (308, 262), (346, 232), (356, 262), (336, 310), (334, 390)], "#4a3426")),
        torso=lambda c: suit(c, "#24222a", None, "#24222a") + P("M330,640 Q450,760 570,640 L600,700 Q450,850 300,700Z", "#2e2c36") + P("M450,820 L450,1130", stroke="#38363f", w=60), manga="#24222a", puno="#24222a"),
})

CAST.update({
    "napoleon": dict(           # Napoleon, 1797: joven general, pelo castano hasta la nuca, casaca azul y bicornio
        piel="#f0caac", cara=(116, 122, 104, 46, 586), ojos=(56, 372, 29, 19, 0.22), iris="#6a8494", cejas=(13, 2, "#4a3426"), nariz=(35, 482, 98), boca=(544, 48),
        pelo_detras=hair([(318, 530), (292, 430), (296, 300), (450, 220), (604, 300), (608, 430), (582, 530)], "#4a3426"),
        pelo=hair([(322, 460), (308, 370), (308, 236), (450, 190), (592, 236), (592, 370), (578, 460), (568, 370), (540, 312), (478, 346), (440, 306), (390, 340), (346, 312), (332, 370)], "#4a3426")
        + P("M212,276 Q300,96 450,92 Q600,96 688,276 Q560,214 450,214 Q340,214 212,276Z", "#24242e") + P("M236,258 Q340,196 450,196 Q560,196 664,258", None, "#e8c25a", 9) + E(520, 164, 20, 20, "#ffffff", w=6) + E(520, 164, 11, 11, "#c8323a", w=5) + E(520, 164, 5, 5, "#2f5aa0", w=0),
        torso=lambda c: suit(c, "#2c4a86", None, "#f4f2ec") + P("M380,640 L450,860 L520,640 L560,1130 L340,1130Z", "#f4f2ec") + P("M352,646 L420,1130 M548,646 L480,1130", stroke="#e8c25a", w=11), manga="#2c4a86", puno="#c8323a"),
    "garibaldi": dict(          # Giuseppe Garibaldi, 1849: melena y barba rojizas, camisa roja y panuelo
        piel="#ecc09a", cara=(124, 130, 118, 60, 590), ojos=(58, 362, 29, 19, 0.24), iris="#5a7a96", cejas=(15, 2, "#8a5a34"), nariz=(37, 470, 96), boca=(536, 44),
        pelo_detras=hair([(306, 560), (276, 430), (284, 270), (450, 150), (616, 270), (624, 430), (594, 560)], "#a86a3c"),
        pelo=hair([(320, 440), (304, 330), (318, 230), (450, 166), (582, 230), (596, 330), (580, 440), (566, 330), (530, 256), (450, 234), (370, 256), (334, 330)], "#a86a3c")
        + P("M318,184 Q330,96 450,90 Q570,96 582,184 Q450,146 318,184Z", "#4a3a5a") + P("M316,190 Q450,150 584,190", None, "#e8c25a", 9),
        delante=P("M330,440 Q334,600 450,640 Q566,600 570,440 Q548,512 496,508 Q450,496 404,508 Q352,512 330,440Z", "#a86a3c", w=7) + P("M408,536 Q450,556 492,536", None, "#5a2a26", 8),
        torso=lambda c: suit(c, "#c43a34", None, "#c43a34") + P("M352,630 Q450,730 548,630 L520,700 L450,790 L380,700Z", "#3a6a9a"), manga="#c43a34"),
})

CAST.update({
    "winston_churchill": dict(  # Winston Churchill, 1941: cara redonda, casi calvo, papada, pajarita de lunares y traje oscuro
        piel="#f4c4ac", cara=(136, 156, 148, 74, 596), ojos=(58, 380, 27, 15, 0.34), iris="#6a8aa4", cejas=(9, 12, "#c8b8a4"), nariz=(42, 484, 88), boca=(552, 46), colorete="#ec9a88",
        pelo=P("M306,330 Q300,220 380,176 Q340,230 332,330Z M594,330 Q600,220 520,176 Q560,230 568,330Z", "#d8ccb8", w=7) + P("M392,196 Q450,176 512,200", None, "#c8b8a4", 7),
        delante=P("M386,312 Q450,298 514,312", None, "#d09a84", 6),
        torso=lambda c: suit(c, "#2c2e3a", None, "#f8f6f0") + P("M450,672 L374,636 L374,716Z M450,672 L526,636 L526,716Z", "#2a3a6a") + E(396, 668, 6, 6, "#ffffff", w=0) + E(396, 692, 6, 6, "#ffffff", w=0) + E(504, 668, 6, 6, "#ffffff", w=0) + E(504, 692, 6, 6, "#ffffff", w=0), manga="#2c2e3a"),
    "rita_hayworth": dict(      # Rita Hayworth en 1946: melena larga ondulada pelirroja, vestido negro de cuello alto y guantes
        piel="#f8d0b4", cara=(112, 120, 104, 46, 580), ojos=(58, 362, 32, 22, 0.24), cejas=(9, -10, "#7a3a24"), nariz=(27, 464, 82), boca=(530, 62), iris="#7a5a3a", colorete="#f4a08c", labios="#c8262e",
        pelo_detras=P(smooth([(300, 220), (242, 340), (228, 500), (250, 640), (330, 700), (570, 700), (650, 640), (672, 500), (658, 340), (600, 220), (450, 140)]), "#a8442a", w=9),
        pelo=hair([(322, 430), (292, 320), (306, 200), (376, 134), (470, 120), (556, 144), (606, 214), (612, 320), (580, 430), (578, 320), (540, 246), (440, 196), (372, 262), (340, 330)], "#c4583a", "M352,206 Q440,140 552,206"),
        torso=lambda c: suit(c, "#22222e", None, "#22222e"), manga="#22222e", puno="#22222e"),
})

CAST.update({
    "vit_jedlicka": dict(       # Vit Jedlicka, 2015: pelo castano claro corto, traje azul
        piel="#f4ceb0", cara=(118, 126, 112, 54, 588), ojos=(57, 368, 30, 20, 0.2), iris="#5a84a8", cejas=(12, -2, "#8a6238"), nariz=(34, 474, 94), boca=(540, 58),
        pelo=hair([(324, 410), (308, 320), (322, 226), (380, 168), (464, 152), (544, 176), (588, 236), (594, 320), (576, 410), (570, 330), (546, 270), (480, 238), (400, 256), (344, 300), (332, 350)], "#b0824a", "M366,214 Q460,168 552,220"),
        torso=lambda c: suit(c, "#2c4470", None, "#f8f8f6") + P("M432,650 L468,650 L478,860 L450,900 L422,860Z", "#e8c040"), manga="#2c4470"),
})

CAST.update({
    "salvador_dali": dict(      # Salvador Dali, 1972: bigote en punta hacia arriba, melena oscura peinada atras, ojos muy abiertos
        piel="#eec0a0", cara=(116, 122, 100, 44, 604), ojos=(58, 366, 35, 28, 0.06), iris="#4a3a2c", cejas=(13, -16, "#2c2422"), nariz=(36, 482, 104), boca=(566, 46), arrugas=lines(80, 470, 556),
        pelo_detras=P(smooth([(306, 250), (272, 360), (270, 480), (300, 580), (350, 610), (550, 610), (600, 580), (630, 480), (628, 360), (594, 250), (450, 170)]), "#2c2628", w=9),
        pelo=hair([(322, 430), (300, 330), (314, 230), (376, 168), (450, 154), (524, 168), (586, 230), (600, 330), (578, 430), (572, 330), (540, 246), (450, 216), (360, 246), (328, 330)], "#3a3234", "M356,214 Q450,166 544,214"),
        delante=P("M446,536 Q404,548 374,522 Q350,496 354,418 Q370,482 394,500 Q420,512 446,518Z M454,536 Q496,548 526,522 Q550,496 546,418 Q530,482 506,500 Q480,512 454,518Z", "#241e20", w=4),
        torso=lambda c: suit(c, "#5a2a4a", None, "#f6ecd8") + P("M404,648 Q450,690 496,648 L516,760 L450,730 L384,760Z", "#d8a83a"), manga="#5a2a4a"),
})

CAST.update({
    "alfredo_di_stefano": dict( # Alfredo Di Stefano, 1963: entradas grandes, pelo rubio corto, camiseta blanca
        piel="#f0bc94", cara=(120, 128, 114, 54, 592), ojos=(57, 368, 28, 18, 0.26), iris="#6a8494", cejas=(13, 2, "#a07c4c"), nariz=(38, 480, 104), boca=(546, 60), arrugas=lines(86, 466, 556) + lines(60, 292, 312),
        pelo=hair([(326, 420), (304, 340), (308, 262), (346, 214), (392, 196), (450, 150), (512, 196), (556, 214), (592, 262), (596, 340), (574, 420), (572, 340), (560, 268), (504, 236), (450, 204), (396, 236), (340, 268), (328, 340)], "#c89e5c"),
        torso=lambda c: jersey(c, "#fafafa", "#8a7ab8"), manga="#fafafa", puno="#8a7ab8"),
    "carlos_iii": dict(         # Carlos III, 1769: cara larga y morena, nariz enorme, peluca blanca y tricornio
        piel="#d89c74", cara=(108, 114, 96, 42, 606), ojos=(52, 362, 26, 17, 0.26), iris="#5a7a9a", cejas=(11, 2, "#8a7460"), nariz=(60, 508, 140), boca=(566, 56), arrugas=lines(76, 480, 566),
        pelo_detras=P(smooth([(320, 260), (290, 340), (286, 460), (310, 540), (360, 550), (540, 550), (590, 540), (614, 460), (610, 340), (580, 260), (450, 200)]), "#e6e2da", w=9),
        pelo=mirror(P("M330,300 Q296,330 298,400 Q300,470 330,486 Q348,440 340,390 Q338,340 350,300Z", "#f2eee6", w=7)) + P("M328,250 Q340,130 450,126 Q560,130 572,250Z", "#2c2a34") + P("M222,196 Q262,206 318,190 Q450,250 582,190 Q638,206 678,196 Q640,300 450,304 Q260,300 222,196Z", "#38353f") + P("M226,200 Q266,214 318,198 Q450,258 582,198 Q634,214 674,200", None, "#e8c25a", 9),
        torso=lambda c: suit(c, "#5a4a36", None, "#f6f0e2") + P("M356,640 L450,830 L544,640 L580,1130 L320,1130Z", "#d8b05a") + P("M336,650 L560,1000", None, "#6aa0d0", 30), manga="#5a4a36", puno="#f6f0e2"),
})

CAST.update({
    "ava_gardner": dict(        # Ava Gardner, 1961: melena corta oscura ondulada, ojos verdes, hoyuelo y jersey claro
        piel="#f4c8aa", cara=(114, 122, 104, 44, 582), ojos=(58, 362, 32, 22, 0.24), cejas=(12, -10, "#2a1e1e"), nariz=(27, 464, 84), boca=(530, 60), iris="#5a9a78", colorete="#ec9c88", labios="#c42a3a",
        pelo_detras=P(smooth([(300, 230), (258, 330), (264, 450), (300, 520), (600, 520), (636, 450), (642, 330), (600, 230), (450, 150)]), "#2c2022", w=9),
        pelo=hair([(322, 420), (296, 330), (304, 214), (372, 140), (466, 122), (556, 142), (606, 212), (610, 330), (580, 420), (578, 320), (536, 240), (430, 206), (366, 262), (338, 330)], "#3e2c2c", "M356,206 Q450,140 552,210"),
        delante=P("M446,566 Q450,574 454,566", None, "#b8806a", 6),
        torso=lambda c: suit(c, "#f0e4d0", None, "#f0e4d0"), manga="#f0e4d0"),
    "peron_paisano": dict(CAST["juan_peron"], arrugas=lines(92, 456, 546) + lines(62, 286, 306),   # 1961, en Madrid: de paisano
        torso=lambda c: suit(c, "#4a5266", "#7a2f36", "#f8f6f0"), manga="#4a5266"),
    "fabiola": dict(            # Fabiola de Mora y Aragon, 1960: peinado alto y abombado castano, vestido azul claro
        piel="#f6d0b6", cara=(110, 116, 98, 42, 592), ojos=(56, 366, 29, 20, 0.26), cejas=(10, -4, "#4a342a"), nariz=(34, 478, 104), boca=(540, 58), iris="#5a4636", colorete="#f0a898", labios="#d0484e",
        pelo=hair([(326, 440), (284, 380), (282, 270), (320, 168), (400, 110), (500, 110), (580, 168), (618, 270), (616, 380), (574, 440), (572, 340), (538, 262), (450, 232), (362, 262), (328, 340)], "#5e4234", "M346,190 Q450,120 554,190"),
        torso=lambda c: suit(c, "#a8c4de", None, "#f8f6f0"), manga="#a8c4de"),
})

CAST.update({
    "sabater_pi": dict(         # Jordi Sabater Pi, 1966: naturalista, entradas, gafas de pasta y camisa de explorador
        piel="#eab890", cara=(116, 122, 108, 50, 592), ojos=(56, 370, 27, 18, 0.26), iris="#5a4636", cejas=(12, 0, "#3a2e28"), nariz=(36, 480, 108), boca=(548, 58), arrugas=lines(80, 470, 556),
        pelo=hair([(328, 430), (304, 350), (306, 266), (348, 200), (420, 168), (500, 168), (560, 200), (594, 266), (596, 350), (572, 430), (568, 330), (556, 266), (500, 226), (420, 218), (350, 262), (332, 330)], "#4a3a30"),
        delante=P("M338,340 L446,340 L440,402 L350,402Z M454,340 L562,340 L550,402 L460,402Z", None, "#2a2226", 10) + P("M446,356 L454,356", None, "#2a2226", 10),
        torso=lambda c: suit(c, "#b49a6a", None, "#d8c08c"), manga="#b49a6a", puno="#b49a6a"),
    "monja": dict(              # carmelita de Ronda, generica: toca blanca, velo negro y habito marron
        piel="#f0c8a8", cara=(108, 112, 98, 46, 586), ojos=(54, 372, 28, 19, 0.26), iris="#5a4636", cejas=(9, 0, "#6a5040"), nariz=(32, 478, 100), boca=(542, 54), arrugas=lines(74, 468, 552), colorete="#eea898",
        pelo_detras=P(smooth([(300, 200), (250, 340), (236, 560), (214, 780), (450, 830), (686, 780), (664, 560), (650, 340), (600, 200), (450, 110)]), "#26222c", w=9),
        pelo=P("M326,640 Q296,520 304,380 Q316,212 450,206 Q584,212 596,380 Q604,520 574,640 Q560,600 566,500 Q572,400 556,330 Q524,280 450,278 Q376,280 344,330 Q328,400 334,500 Q340,600 326,640Z", "#fbf8f0") + P("M300,420 Q290,196 450,186 Q610,196 600,420 Q640,300 604,206 Q540,120 450,116 Q360,120 296,206 Q260,300 300,420Z", "#2c2834"),
        torso=lambda c: suit(c, "#6a4a34", None, "#fbf8f0") + P("M330,624 Q450,740 570,624 L584,700 Q450,800 316,700Z", "#fbf8f0"), manga="#6a4a34", puno="#6a4a34"),
})

CAST.update({
    "pablo_picasso": dict(      # Picasso, hacia 1968: casi calvo, pelo blanco a los lados, ojos grandes y negros, camiseta de rayas
        piel="#e0a878", cara=(120, 128, 116, 54, 582), ojos=(58, 370, 34, 26, 0.34), iris="#2a1c18", cejas=(12, -2, "#8a8078"), nariz=(42, 482, 112), boca=(552, 62), arrugas=lines(84, 470, 560),
        pelo=P(smooth([(318, 440), (296, 390), (300, 310), (330, 290), (342, 350), (338, 430)]), "#ece8e2") + P(smooth([(582, 440), (604, 390), (600, 310), (570, 290), (558, 350), (562, 430)]), "#ece8e2"),
        torso=lambda c: suit(c, "#f4f2ec", None, "#f4f2ec") + "".join(P(f"M{300 - i * 7},{742 + i * 46} L{600 + i * 7},{742 + i * 46}", None, "#2c4a86", 17) for i in range(5)), manga="#f4f2ec", puno="#2c4a86"),
})

CAST.update({
    "jose_figueres": dict(      # Jose Figueres, 1948: bajito, nariz grande, pelo oscuro hacia atras, traje claro
        piel="#dca67c", cara=(118, 126, 114, 52, 582), ojos=(56, 372, 27, 19, 0.3), iris="#3a2a20", cejas=(16, 3, "#241c1a"), nariz=(46, 486, 114), boca=(552, 60), arrugas=lines(80, 472, 558),
        pelo=hair([(322, 420), (304, 350), (304, 270), (340, 200), (410, 164), (500, 164), (566, 202), (598, 272), (598, 350), (578, 420), (570, 330), (552, 262), (480, 226), (416, 226), (350, 262), (332, 330)], "#241c1a"),
        torso=lambda c: suit(c, "#c8b48c", "#7a2c34", "#fbf8f0"), manga="#c8b48c", puno="#fbf8f0"),
    "carmen_franco": dict(      # Carmen Franco Polo, 1964: melena corta castaña y cardada, collar y chaqueton verde de caza
        piel="#f0c4a0", cara=(108, 110, 94, 42, 590), ojos=(54, 372, 30, 22, 0.2), iris="#5a4636", cejas=(11, 2, "#3a2a22"), nariz=(34, 480, 102), boca=(548, 58), colorete="#ec9f8e",
        pelo_detras=P(smooth([(300, 230), (262, 340), (272, 470), (330, 548), (450, 560), (570, 548), (628, 470), (638, 340), (600, 230), (450, 130)]), "#4a3226", w=9),
        pelo=hair([(316, 430), (290, 340), (300, 236), (360, 168), (450, 146), (540, 168), (600, 236), (610, 340), (584, 430), (574, 340), (540, 272), (470, 250), (400, 262), (346, 300), (328, 350)], "#5a3e30"),
        torso=lambda c: suit(c, "#5e6e46", None, "#e8dcc0"), manga="#5e6e46", puno="#5e6e46"),
})

CAST.update({
    "dolores_ibarruri": dict(   # la Pasionaria, hacia 1960: pelo canoso recogido en moño, siempre de negro
        piel="#ecc09c", cara=(118, 124, 112, 52, 586), ojos=(56, 372, 27, 19, 0.28), iris="#3a2a22", cejas=(13, 0, "#6a6260"), nariz=(40, 482, 108), boca=(552, 58), arrugas=lines(82, 470, 558),
        pelo_detras=E(450, 122, 74, 54, "#b8b4b2"), pelo=hair([(316, 430), (298, 350), (304, 262), (350, 190), (420, 162), (490, 162), (552, 190), (598, 262), (604, 350), (586, 430), (576, 336), (540, 258), (452, 224), (362, 258), (328, 336)], "#cbc7c4"),
        torso=lambda c: suit(c, "#26242c", None, "#3a3640"), manga="#26242c", puno="#26242c"),
    "leo_caprivi": dict(        # el canciller Caprivi, 1890: calvo, gran bigote blanco, uniforme azul oscuro
        piel="#f0c4a4", cara=(130, 138, 128, 60, 586), ojos=(58, 366, 26, 18, 0.24), iris="#5a86a8", cejas=(17, 0, "#e4e0da"), nariz=(42, 478, 108), boca=(566, 50), arrugas=lines(86, 460, 540),
        pelo=P(smooth([(312, 430), (290, 380), (296, 306), (326, 286), (338, 350), (334, 424)]), "#e4e0da") + P(smooth([(588, 430), (610, 380), (604, 306), (574, 286), (562, 350), (566, 424)]), "#e4e0da"),
        delante=P("M450,508 Q392,492 340,540 Q326,566 352,574 Q400,572 450,540 Q500,572 548,574 Q574,566 560,540 Q508,492 450,508Z", "#f2efe9", w=9),
        torso=lambda c: suit(c, "#2a3654", None, "#c89a3a") + E(400, 720, 11, 11, "#e2b84a") + E(400, 780, 11, 11, "#e2b84a") + E(500, 720, 11, 11, "#e2b84a") + E(500, 780, 11, 11, "#e2b84a"), manga="#2a3654", puno="#c89a3a"),
})

CAST.update({
    "eleuterio_sanchez": dict(  # El Lute, hacia 1971: pelo negro revuelto, patillas, camisa clara y chaqueta de pana
        piel="#d49a70", cara=(110, 118, 100, 44, 592), ojos=(54, 372, 28, 20, 0.24), iris="#2e201a", cejas=(16, 2, "#1c1618"), nariz=(38, 482, 104), boca=(550, 60),
        pelo=hair([(322, 470), (300, 380), (296, 270), (326, 196), (390, 150), (470, 142), (552, 164), (600, 216), (606, 300), (598, 390), (578, 470), (572, 350), (560, 280), (520, 262), (470, 284), (420, 254), (366, 282), (336, 330)], "#1c1618"),
        torso=lambda c: suit(c, "#7a5a3c", None, "#efe6d2"), manga="#7a5a3c", puno="#efe6d2"),
})

CAST.update({
    "telmo_zarra": dict(        # Zarra, 1950: pelo negro hacia atras con entradas, cejas pobladas, camiseta de la seleccion
        piel="#e6b48c", cara=(114, 122, 108, 48, 588), ojos=(56, 370, 28, 20, 0.24), iris="#3a2a20", cejas=(17, 2, "#1e181a"), nariz=(42, 484, 112), boca=(552, 62),
        pelo=hair([(320, 420), (302, 346), (304, 262), (346, 194), (420, 160), (500, 162), (564, 200), (598, 268), (598, 346), (580, 420), (572, 330), (560, 250), (500, 214), (452, 236), (400, 212), (340, 250), (330, 330)], "#1e181a"),
        torso=lambda c: jersey(c, "#c8262e", "#f2c230"), manga="#c8262e", puno="#f2c230"),
    "periodista_75": dict(      # redactor de agencia, 1975, generico: patillas, gafas, camisa y corbata ancha
        piel="#e8b890", cara=(112, 118, 104, 46, 588), ojos=(56, 370, 27, 19, 0.28), iris="#4a3a2a", cejas=(12, 0, "#4a3426"), nariz=(36, 480, 104), boca=(548, 58),
        pelo=hair([(316, 480), (296, 380), (298, 262), (344, 188), (420, 154), (500, 154), (568, 190), (604, 262), (604, 380), (584, 480), (574, 350), (556, 270), (480, 250), (400, 276), (344, 300), (328, 350)], "#5a4030"),
        delante=P("M342,342 L442,342 L434,404 L354,404Z M458,342 L558,342 L546,404 L466,404Z", None, "#2a2226", 9) + P("M442,356 L458,356", None, "#2a2226", 9),
        torso=lambda c: suit(c, "#8fa6bc", "#8a3a2e", "#f4f2ec"), manga="#8fa6bc", puno="#f4f2ec"),
})

CAST.update({
    "jugador_uk50": dict(CAST["jugador_sv"], piel="#f2caa8", torso=lambda c: jersey(c, "#f6f6f4", "#2a3a6a"), manga="#f6f6f4", puno="#2a3a6a"),   # Inglaterra, 1950, generico
})

CAST.update({
    "nicolas_franco": dict(     # Nicolas Franco, 1972: mayor, calvo con pelo blanco a los lados, papada, traje cruzado
        piel="#ecb890", cara=(138, 150, 144, 72, 588), ojos=(60, 366, 26, 17, 0.32), iris="#3a2a20", cejas=(14, 0, "#b8b0a8"), nariz=(42, 482, 110), boca=(556, 60), arrugas=lines(92, 466, 562),
        pelo=P(smooth([(306, 430), (282, 380), (288, 300), (320, 276), (334, 350), (330, 424)]), "#dcd8d2") + P(smooth([(594, 430), (618, 380), (612, 300), (580, 276), (566, 350), (570, 424)]), "#dcd8d2"),
        torso=lambda c: suit(c, "#3c4654", "#6a2a38", "#f6f4ee"), manga="#3c4654", puno="#f6f4ee"),
    "chofer": dict(             # chofer de Madrid, 1924, generico: gorra de plato, bigote y gafas de conducir en la gorra
        piel="#e6b48c", cara=(114, 120, 106, 48, 588), ojos=(56, 374, 27, 19, 0.24), iris="#4a3a2a", cejas=(13, 0, "#3a2a22"), nariz=(38, 482, 106), boca=(562, 50),
        delante=P("M450,512 Q404,498 372,528 Q400,548 450,532 Q500,548 528,528 Q496,498 450,512Z", "#3a2a22", w=7),
        pelo=mirror(P("M322,430 Q310,360 322,300 L344,300 Q340,360 348,424Z", "#3a2a22", w=6)) + P("M298,286 Q288,170 450,160 Q612,170 602,286Z", "#4a4a58") + P("M296,262 L604,262 L604,300 L296,300Z", "#2e2e3a") + P("M330,300 Q450,268 570,300 Q540,340 450,338 Q360,340 330,300Z", "#22222a"),
        torso=lambda c: suit(c, "#4a4a58", None, "#f6f4ee"), manga="#4a4a58", puno="#f6f4ee"),
})

CAST.update({
    "alvaro_laiglesia": dict(   # Alvaro de Laiglesia, director de La Codorniz, anos 60: pelo negro repeinado, frente ancha, traje y pajarita
        piel="#ecbc96", cara=(116, 118, 104, 46, 590), ojos=(56, 370, 28, 20, 0.26), iris="#3a2a20", cejas=(14, 4, "#221c1c"), nariz=(38, 484, 108), boca=(552, 64),
        pelo=hair([(318, 440), (300, 360), (300, 262), (344, 188), (420, 154), (506, 156), (572, 198), (602, 270), (602, 360), (582, 440), (572, 340), (554, 250), (490, 214), (420, 220), (356, 256), (332, 340)], "#221c1c"),
        torso=lambda c: suit(c, "#5a4a62", "#c03a3a", "#f6f4ee"), manga="#5a4a62", puno="#f6f4ee"),
    "estudiante_de": dict(      # estudiante aleman, 1950, generico: pelo rubio con raya, gafas redondas y jersey
        piel="#f4cca8", cara=(110, 114, 100, 44, 588), ojos=(56, 370, 28, 20, 0.2), iris="#5a86a8", cejas=(11, 0, "#b08a4a"), nariz=(34, 480, 104), boca=(550, 60),
        pelo=hair([(322, 440), (302, 360), (300, 258), (346, 184), (430, 148), (512, 156), (574, 196), (602, 268), (600, 360), (580, 440), (570, 330), (548, 262), (470, 246), (400, 200), (372, 262), (336, 330)], "#d8b060"),
        torso=lambda c: suit(c, "#3f6a5a", None, "#f0ead8"), manga="#3f6a5a", puno="#f0ead8"),
})

CAST.update({
    "general_40": dict(         # general espanol, 1940, generico: gorra de plato y bigote gris; no es nadie en concreto
        piel="#e2b08a", cara=(120, 128, 116, 54, 588), ojos=(56, 374, 26, 17, 0.32), iris="#3a2a20", cejas=(15, 0, "#6a5c54"), nariz=(40, 482, 108), boca=(562, 52),
        delante=P("M450,516 Q412,504 384,526 Q408,542 450,532 Q492,542 516,526 Q488,504 450,516Z", "#7a6c62", w=7),
        pelo=mirror(P("M326,430 Q312,360 324,304 L346,304 Q342,360 350,424Z", "#7a6c62", w=6)) + P("M292,270 Q280,176 450,164 Q620,176 608,270Z", "#8a7a4e") + P("M300,252 L600,252 L600,300 L300,300Z", "#a8342e") + P("M332,300 Q450,270 568,300 Q538,342 450,340 Q362,342 332,300Z", "#22222a"),
        torso=lambda c: suit(c, "#8a7a4e", "#3a3a30", "#ded6b8"), manga="#8a7a4e", puno="#a8342e"),
    "juan_march": dict(         # Juan March, banquero, 1940: calvo, cara larga, gafas redondas de concha, orejas grandes
        piel="#eabf9c", cara=(114, 122, 106, 50, 600), ojos=(54, 372, 25, 16, 0.3), iris="#4a3a2a", cejas=(9, 0, "#5a4c44"), nariz=(46, 492, 110), boca=(562, 54), arrugas=lines(92, 470, 566),
        pelo=mirror(P("M326,430 Q304,372 316,300 Q330,280 340,310 Q336,370 348,424Z", "#6a5c52", w=6)),
        delante=E(396, 374, 44, 44, "none", "#3a2622", 10) + E(504, 374, 44, 44, "none", "#3a2622", 10) + P("M440,370 Q450,362 460,370", None, "#3a2622", 9),
        torso=lambda c: suit(c, "#34343e", "#5a2a34", "#f6f4ee"), manga="#34343e", puno="#f6f4ee"),
    "victor_manuel": dict(      # Victor Manuel III de Italia, 1931: gran bigote blanco, uniforme verde gris y gorra alta
        piel="#ecba96", cara=(118, 124, 110, 48, 588), ojos=(54, 376, 26, 17, 0.28), iris="#5a7a92", cejas=(14, 0, "#d8d4cc"), nariz=(38, 480, 104), boca=(566, 46),
        delante=P("M450,508 Q396,490 344,526 Q330,508 326,520 Q340,556 400,548 Q436,542 450,530 Q464,542 500,548 Q560,556 574,520 Q570,508 556,526 Q504,490 450,508Z", "#e6e2da", w=7),
        pelo=mirror(P("M326,430 Q312,360 324,304 L346,304 Q342,360 350,424Z", "#e0dcd4", w=6)) + P("M316,290 L322,168 Q450,130 578,168 L584,290Z", "#6e7a68") + P("M314,254 L586,254 L586,298 L314,298Z", "#4a5446") + P("M334,298 Q450,268 566,298 Q536,340 450,338 Q364,340 334,298Z", "#22222a") + E(450, 214, 24, 24, "#e2b84a"),
        torso=lambda c: suit(c, "#6e7a68", None, "#e8e2d0"), manga="#6e7a68", puno="#c8a24a"),
})

CAST.update({
    "vicente_tarancon": dict(   # cardenal Vicente Enrique y Tarancon, 1974: cara redonda, calva, solideo rojo y muceta
        piel="#ecba98", cara=(128, 142, 134, 64, 592), ojos=(56, 374, 26, 17, 0.3), iris="#4a3a2a", cejas=(13, 2, "#8a8078"), nariz=(42, 484, 104), boca=(554, 58), arrugas=lines(92, 468, 562),
        pelo=P(smooth([(312, 430), (290, 380), (296, 306), (324, 284), (336, 350), (332, 424)]), "#cfc8c0") + P(smooth([(588, 430), (610, 380), (604, 306), (576, 284), (564, 350), (568, 424)]), "#cfc8c0") + P("M360,206 Q450,140 540,206 Q450,232 360,206Z", "#c0262e"),
        torso=lambda c: suit(c, "#26242c", None, "#c0262e") + P("M450,660 L450,760", None, "#e2b84a", 8), manga="#26242c", puno="#c0262e"),
    "antonio_anoveros": dict(   # Antonio Anoveros, obispo de Bilbao, 1974: canoso, gafas de pasta, traje negro y alzacuellos
        piel="#ecba98", cara=(118, 126, 112, 52, 592), ojos=(56, 372, 25, 17, 0.28), iris="#4a3a2a", cejas=(13, 0, "#a09890"), nariz=(40, 484, 106), boca=(552, 58), arrugas=lines(90, 468, 562),
        pelo=hair([(316, 430), (298, 360), (300, 274), (346, 210), (420, 180), (500, 182), (566, 214), (602, 274), (602, 360), (584, 430), (572, 330), (540, 262), (450, 240), (360, 262), (330, 330)], "#c4beb8"),
        delante=P("M346,344 L442,344 L434,404 L356,404Z M458,344 L554,344 L544,404 L466,404Z", None, "#2a2226", 10) + P("M442,358 L458,358", None, "#2a2226", 9),
        torso=lambda c: suit(c, "#24222a", None, "#f6f4ee"), manga="#24222a", puno="#24222a"),
    "carlos_arias": dict(       # Carlos Arias Navarro, 1974: pelo negro peinado atras, orejas grandes, bigote fino, traje
        piel="#e6b28c", cara=(118, 124, 112, 52, 594), ojos=(56, 374, 25, 16, 0.34), iris="#3a2a20", cejas=(16, 4, "#2a2424"), nariz=(42, 484, 106), boca=(560, 58), arrugas=lines(92, 468, 566),
        delante=P("M392,532 Q450,514 508,532 Q450,540 392,532Z", "#3a3230", w=5),
        pelo=hair([(316, 430), (300, 350), (306, 264), (354, 202), (430, 174), (506, 178), (564, 212), (598, 268), (600, 350), (584, 430), (572, 330), (540, 250), (450, 226), (366, 250), (330, 330)], "#4a4444"),
        torso=lambda c: suit(c, "#3a4252", "#22242e", "#f6f4ee"), manga="#3a4252", puno="#f6f4ee"),
    "andre_gardes": dict(       # Andre Gardes, 1990: fisico frances; pelo revuelto, barba corta y chaqueta de campana
        piel="#eebe9a", cara=(112, 118, 106, 48, 592), ojos=(56, 372, 29, 22, 0.16), iris="#5a7a5a", cejas=(13, 6, "#4a3426"), nariz=(38, 482, 106), boca=(554, 60),
        pelo=hair([(314, 470), (292, 380), (286, 270), (326, 190), (380, 168), (400, 140), (452, 158), (508, 136), (532, 172), (586, 200), (614, 276), (608, 380), (586, 470), (574, 350), (548, 266), (490, 240), (430, 264), (370, 246), (334, 320)], "#5a4030"),
        torso=lambda c: suit(c, "#5e6a4a", None, "#d8d2b8"), manga="#5e6a4a", puno="#d8d2b8"),
})

CAST.update({
    "botiquin_1880": dict(      # licorero valenciano, 1885, generico: patillas, bigote de puntas, chaleco y pajarita
        piel="#e8b48c", cara=(116, 124, 110, 50, 588), ojos=(56, 372, 27, 19, 0.24), iris="#4a3a2a", cejas=(14, 0, "#3a2a22"), nariz=(38, 482, 106), boca=(564, 50),
        delante=P("M450,512 Q404,496 366,524 Q338,520 336,498 Q326,540 372,546 Q420,548 450,530 Q480,548 528,546 Q574,540 564,498 Q562,520 534,524 Q496,496 450,512Z", "#3a2a22", w=7),
        pelo=hair([(312, 480), (296, 380), (298, 262), (344, 192), (424, 160), (450, 184), (480, 158), (560, 192), (604, 262), (604, 380), (588, 480), (572, 350), (552, 262), (450, 226), (350, 262), (330, 350)], "#3a2a22"),
        torso=lambda c: suit(c, "#6a4a34", "#2a5a4a", "#f6f0e0"), manga="#f6f0e0", puno="#f6f0e0"),
})

CAST.update({
    "samuel_bronston": dict(    # Samuel Bronston, productor de cine, 1962: pelo oscuro hacia atras con canas, cejas gruesas, traje claro
        piel="#e8b48e", cara=(122, 130, 118, 56, 590), ojos=(56, 374, 26, 17, 0.28), iris="#4a3426", cejas=(17, 0, "#2e2624"), nariz=(44, 486, 104), boca=(556, 62), arrugas=lines(92, 470, 562),
        pelo=hair([(314, 430), (298, 350), (304, 262), (354, 198), (430, 168), (508, 172), (568, 208), (600, 268), (602, 350), (586, 430), (572, 330), (544, 252), (450, 222), (362, 250), (328, 330)], "#5a504c"),
        torso=lambda c: suit(c, "#b8a888", "#7a2a2a", "#f8f4ea"), manga="#b8a888", puno="#f8f4ea"),
    "marcelino_64": dict(CAST["telmo_zarra"], pelo=hair([(320, 430), (302, 350), (302, 262), (346, 190), (424, 156), (508, 160), (570, 200), (600, 268), (598, 350), (580, 430), (570, 330), (548, 262), (470, 236), (380, 250), (332, 320)], "#2a2020"), cejas=(12, 0, "#2a2020")),   # Marcelino, delantero, 1964
})

CAST.update({
    "ladislao_kubala": dict(    # Ladislao Kubala, 1950: rubio ondulado, cara ancha, camiseta azulgrana
        piel="#f0c49e", cara=(124, 130, 120, 58, 590), ojos=(56, 370, 28, 20, 0.22), iris="#6a9ac0", cejas=(13, 0, "#b8904c"), nariz=(42, 484, 104), boca=(554, 64),
        pelo=hair([(312, 430), (294, 350), (296, 262), (336, 190), (396, 156), (440, 170), (490, 146), (556, 168), (602, 226), (610, 300), (604, 360), (588, 430), (576, 330), (552, 256), (490, 240), (430, 256), (380, 226), (330, 320)], "#d8b468"),
        torso=lambda c: jersey(c, "#a02a4a", "#2a4a9a"), manga="#2a4a9a", puno="#a02a4a"),
})

CAST.update({
    "ernest_hemingway": dict(   # Ernest Hemingway, 1953: ancho, pelo y barba blancos, camisa a cuadros y chaleco
        piel="#eeb898", cara=(136, 148, 144, 76, 592), ojos=(58, 372, 27, 16, 0.28), iris="#5a4a3a", cejas=(14, 2, "#8a8078"), nariz=(42, 486, 100), boca=(556, 52), colorete="#e8927e",
        barba=P(smooth([(306, 440), (312, 530), (350, 606), (410, 644), (450, 650), (490, 644), (550, 606), (588, 530), (594, 440), (562, 494), (520, 514), (450, 506), (380, 514), (338, 494)]), "#e6e2da", w=8) + E(450, 556, 42, 17, "#c97f6c", w=5),
        pelo=hair([(306, 440), (290, 340), (300, 240), (360, 176), (450, 160), (544, 172), (602, 238), (612, 340), (594, 440), (580, 320), (544, 240), (450, 214), (356, 244), (320, 320)], "#d8d2c8", "M352,214 Q450,176 548,212"),
        torso=lambda c: suit(c, "#8a7a5a", None, "#c25a4a"), manga="#8a7a5a"),
})

CAST.update({
    "joven_50": dict(           # chica española de los 50, genérica: media melena castaña ondulada y vestido azul de cuello blanco
        piel="#f4c8a8", cara=(112, 122, 104, 46, 580), ojos=(58, 364, 32, 23, 0.14), iris="#5a4028", cejas=(8, -4, "#4a2e22"), nariz=(27, 462, 78), boca=(528, 58), colorete="#f0a090", labios="#c84a4a",
        pelo_detras=P(smooth([(306, 220), (262, 340), (262, 470), (300, 560), (380, 580), (520, 580), (600, 560), (638, 470), (638, 340), (594, 220), (450, 150)]), "#5a3626", w=9),
        pelo=hair([(326, 420), (300, 320), (312, 210), (384, 146), (470, 136), (556, 156), (600, 224), (606, 320), (576, 420), (572, 320), (530, 250), (430, 214), (370, 270), (344, 330)], "#6e4430", "M360,214 Q446,154 544,210"),
        torso=lambda c: suit(c, "#5a86b8", None, "#5a86b8") + P("M372,622 L450,700 L528,622 L560,656 L470,742 L450,722 L430,742 L340,656Z", "#fbf8f0"), manga="#5a86b8"),
})

CAST.update({
    "than_shwe": dict(          # Than Shwe, general birmano, 2005: gorra de plato verde, gafas finas, cara ancha
        piel="#d8a274", cara=(132, 144, 134, 66, 588), ojos=(56, 374, 24, 13, 0.34), iris="#2a201a", cejas=(10, 0, "#4a423e"), nariz=(42, 478, 92), boca=(548, 54), arrugas=lines(94, 462, 552),
        delante=E(394, 376, 42, 34, "none", "#8a7a4a", 7) + E(506, 376, 42, 34, "none", "#8a7a4a", 7) + P("M436,372 Q450,364 464,372", None, "#8a7a4a", 7),
        pelo=mirror(P("M322,430 Q304,360 316,304 L338,304 Q334,360 344,424Z", "#4a4440", w=6)) + P("M286,270 Q274,172 450,158 Q626,172 614,270Z", "#5a6a44") + P("M296,252 L604,252 L604,300 L296,300Z", "#a8342e") + P("M330,300 Q450,268 570,300 Q540,344 450,340 Q360,344 330,300Z", "#22222a") + E(450, 214, 20, 20, "#e8c25a", w=6),
        torso=lambda c: suit(c, "#5a6a44", "#2e3a2a", "#c8c8a4"), manga="#5a6a44", puno="#a8342e"),
    "martinez_bordiu": dict(    # Cristobal Martinez-Bordiu, 1968: pelo negro engominado, bronceado, bata blanca y corbata
        piel="#e8b48c", cara=(118, 124, 112, 54, 590), ojos=(56, 368, 28, 18, 0.24), iris="#3a2a20", cejas=(15, -2, "#231c1c"), nariz=(38, 478, 100), boca=(548, 66),
        pelo=hair([(318, 420), (302, 340), (306, 244), (356, 176), (450, 156), (546, 176), (596, 244), (600, 340), (584, 420), (572, 320), (536, 236), (450, 212), (368, 240), (330, 320)], "#241e22", "M350,212 Q450,164 552,214"),
        torso=lambda c: suit(c, "#f4f6f8", "#7a2a34", "#dfe8f2"), manga="#f4f6f8", puno="#dfe8f2"),
})

CAST.update({
    "cirujana_84": dict(        # cirujana generica, 1984: gorro y bata verdes de quirofano
        piel="#f0c2a2", cara=(116, 124, 108, 48, 580), ojos=(58, 366, 31, 22, 0.14), iris="#4a6a4a", cejas=(9, -2, "#5a3a28"), nariz=(29, 464, 82), boca=(530, 58), colorete="#f0a090",
        pelo=mirror(P("M326,420 Q306,350 318,290 L342,290 Q336,350 348,410Z", "#6a4430", w=6)) + P("M298,300 Q284,150 450,140 Q616,150 602,300 Q450,240 298,300Z", "#5aa08c") + P("M300,298 Q450,240 600,298", None, "#3f7a6a", 10),
        torso=lambda c: suit(c, "#5aa08c", None, "#5aa08c"), manga="#5aa08c"),
})

CAST.update({
    "franco_1907": dict(        # Francisco Franco con 14 años, 1907: cadete delgado, orejas grandes, pelo negro con raya
        piel="#f0c4a0", cara=(106, 116, 98, 42, 568), ojos=(58, 362, 34, 25, 0.12), iris="#3a2a20", cejas=(12, 2, "#2a2222"), nariz=(30, 462, 88), boca=(526, 46),
        pelo=hair([(330, 410), (308, 330), (316, 236), (370, 178), (450, 164), (536, 176), (584, 236), (592, 330), (572, 410), (560, 310), (512, 252), (420, 244), (366, 284), (344, 330)], "#2a2226", "M392,250 Q400,210 436,176"),
        torso=lambda c: suit(c, "#3a4a72", None, "#3a4a72") + P("M372,630 L528,630 L528,676 L372,676Z", "#b83a36") + "".join(E(450, y, 9, 9, "#e8c25a", w=5) for y in range(720, 1120, 58)), manga="#3a4a72", puno="#b83a36"),
})

CAST.update({
    "omar_sharif": dict(        # Omar Sharif en «Doctor Zhivago» (1965): gorro de piel, ojos oscuros, bigote fino, abrigo con cuello de piel
        piel="#d9a679", cara=(112, 126, 116, 50, 570), ojos=(58, 366, 36, 27, 0.14), iris="#33211a", cejas=(17, 4, "#1f1a1c"), nariz=(34, 468, 92), boca=(530, 50),
        pelo=hair([(318, 330), (306, 236), (340, 170), (410, 138), (500, 138), (566, 170), (596, 240), (584, 330), (560, 290), (450, 268), (340, 290)], "#4a3830", "M340,232 Q450,196 560,232") + P("M392,500 Q450,478 508,500 L502,512 Q450,494 398,512Z", "#1f1a1c", w=4),
        torso=lambda c: suit(c, "#3c4654", None, "#3c4654") + P("M330,640 Q450,590 570,640 L590,720 Q450,680 310,720Z", "#4a3830"), manga="#3c4654", puno="#4a3830"),
})

CAST.update({
    "pablo_neruda": dict(       # Pablo Neruda, 1939: cara ancha, entradas marcadas, pelo oscuro hacia atras, ojos caidos, traje y corbata
        piel="#e6bb94", cara=(128, 138, 128, 64, 588), ojos=(56, 372, 27, 16, 0.32), iris="#33261e", cejas=(11, -4, "#2a2222"), nariz=(44, 484, 98), boca=(548, 58),
        pelo=hair([(322, 420), (302, 350), (306, 270), (350, 206), (450, 180), (550, 206), (594, 270), (598, 350), (578, 420), (572, 330), (556, 262), (500, 214), (450, 226), (400, 214), (344, 262), (328, 330)], "#2e2628"),
        torso=lambda c: suit(c, "#5c5a52", "#7a3a34", "#f0ece0"), manga="#5c5a52", puno="#f0ece0"),
    "preso_48": dict(           # estudiante preso, 1948, generico: joven, pelo oscuro corto, gafas redondas y mono gris de trabajo
        piel="#eec09a", cara=(112, 122, 106, 48, 576), ojos=(58, 368, 30, 21, 0.14), iris="#3f2c20", cejas=(12, 1, "#2f2520"), nariz=(33, 468, 92), boca=(534, 52),
        delante=E(392, 370, 44, 42, "none", "#2f2a2a", 7) + E(508, 370, 44, 42, "none", "#2f2a2a", 7) + P("M436,366 Q450,358 464,366", None, "#2f2a2a", 7),
        pelo=hair([(326, 400), (306, 320), (320, 226), (380, 176), (450, 164), (530, 178), (582, 230), (594, 320), (574, 400), (564, 306), (520, 250), (450, 240), (380, 250), (338, 306)], "#33282a"),
        torso=lambda c: suit(c, "#8a8d92", None, "#8a8d92"), manga="#8a8d92"),
})

CAST.update({
    "fernando_arrabal": dict(   # Fernando Arrabal, 1967: bajito, barba corrida oscura, gafas, pelo corto y jersey de cuello vuelto
        piel="#e8bc96", cara=(118, 126, 114, 52, 578), ojos=(58, 370, 31, 21, 0.16), iris="#33261e", cejas=(13, 0, "#2a2222"), nariz=(36, 470, 92), boca=(536, 50),
        delante=E(390, 372, 50, 44, "none", "#241e1e", 10) + E(510, 372, 50, 44, "none", "#241e1e", 10) + P("M440,368 Q450,360 460,368", None, "#241e1e", 9),
        pelo_detras=P(smooth([(322, 420), (320, 500), (352, 580), (410, 632), (450, 642), (490, 632), (548, 580), (580, 500), (578, 420), (450, 380)]), "#2a2224", w=8),
        pelo=hair([(322, 420), (302, 330), (314, 236), (372, 182), (450, 168), (530, 182), (586, 236), (598, 330), (578, 420), (568, 322), (530, 262), (450, 246), (370, 262), (334, 322)], "#2a2224"),
        torso=lambda c: suit(c, "#3a3e48", None, "#3a3e48") + P("M376,612 Q450,644 524,612 L530,672 Q450,704 370,672Z", "#3a3e48"), manga="#3a3e48"),
    "juliana": dict(            # Juliana de los Paises Bajos, 1943: pelo castano recogido con ondas, cara redonda, traje azul y perlas
        piel="#f6d0b2", cara=(118, 130, 116, 54, 580), ojos=(58, 366, 31, 21, 0.16), iris="#5a86a8", cejas=(8, -2, "#7a5838"), nariz=(31, 466, 84), boca=(530, 60), colorete="#f0a090", labios="#c25a5a",
        pelo_detras=P(smooth([(306, 220), (256, 330), (250, 460), (290, 560), (380, 590), (520, 590), (610, 560), (650, 460), (644, 330), (594, 220), (450, 150)]), "#75502f", w=9),
        pelo=hair([(322, 410), (292, 330), (300, 226), (364, 166), (450, 150), (538, 166), (602, 226), (608, 330), (578, 410), (572, 320), (522, 254), (450, 240), (376, 254), (330, 320)], "#8a6040", "M340,232 Q396,176 450,214 Q506,176 560,232"),
        torso=lambda c: suit(c, "#4a6a96", None, "#4a6a96") + "".join(E(x, y, 9, 9, "#fbf6ea", w=4) for x, y in ((388, 634), (408, 652), (429, 664), (450, 668), (471, 664), (492, 652), (512, 634))), manga="#4a6a96"),
})

CAST.update({
    "giron_velasco": dict(      # Jose Antonio Giron de Velasco, ministro de Trabajo, anos 40: corpulento, cara ancha, pelo negro hacia atras, chaqueta oscura y corbata
        piel="#e6b48e", cara=(134, 148, 142, 74, 594), ojos=(58, 372, 26, 16, 0.26), iris="#33241c", cejas=(17, 4, "#231c1e"), nariz=(40, 480, 98), boca=(552, 62),
        pelo=hair([(312, 420), (290, 330), (304, 230), (368, 172), (450, 156), (536, 170), (598, 230), (612, 330), (590, 420), (582, 320), (544, 240), (450, 214), (360, 240), (320, 320)], "#262024", "M350,206 Q450,170 552,208"),
        torso=lambda c: suit(c, "#34384a", "#22242e", "#e8ecf2"), manga="#34384a", puno="#e8ecf2"),
})

# Vecino turco de la isla de Ada Kaleh: fez rojo con borla y bigote negro
CAST.update(isleno_tr=dict(CAST["giron_velasco"], piel="#dca47c", manga="#34384a", pelo='<path d="M312,400 C300,360 296,320 300,292 L600,292 C604,320 600,360 588,400 L578,330 L322,330Z" fill="#231c1e" stroke="#1c1522" stroke-width="9" stroke-linejoin="round"/><path d="M318,300 L346,128 Q450,104 554,128 L582,300 Q450,330 318,300Z" fill="#b8322e" stroke="#1c1522" stroke-width="10" stroke-linejoin="round"/><path d="M450,118 Q540,120 566,170 L570,226" fill="none" stroke="#1c1522" stroke-width="8"/><path d="M558,222 L582,222 L586,266 L554,266Z" fill="#1c1522"/><path d="M450,508 C420,496 384,506 356,536 C392,540 428,536 450,526 C472,536 508,540 544,536 C516,506 480,496 450,508Z" fill="#231c1e" stroke="#1c1522" stroke-width="6" stroke-linejoin="round"/>'))

# Pescador del golfo de Bengala
CAST.update(pescador_bd=dict(CAST["pescador"], piel="#a8714a"))

CAST.update({
    "luis_bunuel": dict(        # Luis Bunuel, 1961: calvo con pelo corto gris a los lados, ojos saltones, nariz ancha, chaqueta y camisa abierta
        piel="#e2ae86", cara=(126, 138, 130, 64, 588), ojos=(60, 372, 34, 25, 0.24), iris="#4a5a3c", cejas=(15, 3, "#3a3436"), nariz=(42, 482, 98), boca=(550, 58),
        pelo=hair([(316, 430), (292, 372), (296, 306), (322, 286), (338, 330), (334, 410)], "#77727a") + hair([(584, 430), (608, 372), (604, 306), (578, 286), (562, 330), (566, 410)], "#77727a"),
        delante=P("M392,290 Q450,278 508,290", None, "#c48c66", 6) + P("M402,264 Q450,254 498,264", None, "#c48c66", 5),
        torso=lambda c: suit(c, "#5a5048", None, "#eef0f2"), manga="#5a5048"),
})

CAST.update({
    "vila_reyes": dict(         # Juan Vila Reyes, empresario de Matesa, 1969: pelo oscuro engominado hacia atras, gafas de pasta y traje
        piel="#e9bd97", cara=(122, 134, 122, 58, 584), ojos=(58, 370, 29, 20, 0.2), iris="#33241c", cejas=(13, 1, "#2a2222"), nariz=(35, 472, 92), boca=(540, 58),
        delante=E(392, 372, 46, 38, "none", "#241e1e", 10) + E(508, 372, 46, 38, "none", "#241e1e", 10) + P("M438,366 Q450,358 462,366", None, "#241e1e", 9),
        pelo=hair([(318, 414), (296, 326), (310, 230), (370, 174), (450, 160), (534, 174), (592, 230), (604, 326), (582, 414), (572, 316), (536, 244), (450, 222), (364, 244), (328, 316)], "#2c2426", "M352,212 Q450,176 548,212"),
        torso=lambda c: suit(c, "#454c5e", "#8a2f38", "#eef0f2"), manga="#454c5e", puno="#eef0f2"),
    "alcalde_kw": dict(         # alcalde de Key West, 1982, generico: pelo castano con raya, bigote y camisa clara
        piel="#e8b48c", cara=(120, 130, 118, 54, 580), ojos=(58, 370, 29, 20, 0.18), iris="#4a6a8a", cejas=(13, 0, "#6a4a30"), nariz=(34, 470, 88), boca=(544, 54),
        delante=P(smooth([(392, 516), (420, 498), (450, 504), (480, 498), (508, 516), (480, 524), (450, 518), (420, 524)]), "#7a5636", w=6),
        pelo=hair([(320, 424), (298, 330), (308, 232), (368, 176), (450, 162), (534, 176), (594, 232), (602, 330), (580, 424), (570, 320), (530, 256), (420, 236), (362, 270), (330, 330)], "#8a6040"),
        torso=lambda c: suit(c, "#dfe6ea", None, "#f6f8f8"), manga="#dfe6ea"),
    "charlton_heston": dict(    # Charlton Heston como el Cid, 1961: pelo corto oscuro, barba recortada, mandibula ancha, cota gris y capa
        piel="#dda67e", cara=(124, 142, 136, 70, 590), ojos=(58, 370, 27, 18, 0.26), iris="#4a6a8a", cejas=(15, 3, "#3a2a22"), nariz=(37, 476, 100), boca=(548, 60),
        pelo_detras=P(smooth([(318, 440), (322, 520), (356, 590), (410, 624), (450, 630), (490, 624), (544, 590), (578, 520), (582, 440), (450, 400)]), "#4a3428", w=8),
        pelo=hair([(316, 420), (294, 330), (308, 232), (370, 176), (450, 160), (534, 176), (594, 232), (606, 330), (584, 420), (574, 322), (530, 262), (450, 250), (370, 262), (328, 322)], "#4a3428"),
        torso=lambda c: suit(c, "#8d939e", None, "#8d939e") + P("M376,616 Q450,650 524,616 L530,672 Q450,704 370,672Z", "#767c88"), manga="#8d939e"),
})

CAST.update({
    "mswati_iii": dict(         # Mswati III, rey de Esuatini, 2018: pelo muy corto, cara redonda, perilla fina, traje oscuro y corbata roja
        piel="#8a5a3c", cara=(124, 136, 128, 62, 584), ojos=(58, 370, 29, 20, 0.2), iris="#2a1c18", cejas=(11, 0, "#1f1719"), nariz=(42, 474, 88), boca=(542, 60), colorete="#a0603f", labios="#a45c50",
        delante=P(smooth([(418, 574), (450, 566), (482, 574), (474, 596), (450, 602), (426, 596)]), "#1f1719", w=5),
        pelo=hair([(320, 396), (302, 326), (318, 246), (376, 194), (450, 182), (526, 194), (582, 246), (598, 326), (580, 396), (568, 320), (528, 268), (450, 252), (372, 268), (332, 320)], "#1f1719"),
        torso=lambda c: suit(c, "#2c3148", "#b8322e", "#f2f4f6"), manga="#2c3148", puno="#f2f4f6"),
    "ignacio_pineiro": dict(    # Ignacio Pineiro, musico cubano del Septeto Nacional, 1927: pelo corto, cara alargada, traje claro y corbata oscura
        piel="#7a4c34", cara=(116, 126, 116, 54, 582), ojos=(58, 370, 29, 20, 0.2), iris="#241815", cejas=(11, 1, "#1f1719"), nariz=(42, 474, 88), boca=(542, 60), colorete="#8f5638", labios="#97554a",
        pelo=hair([(324, 400), (306, 322), (322, 240), (378, 188), (450, 176), (524, 188), (578, 240), (594, 322), (576, 400), (564, 314), (524, 260), (450, 244), (376, 260), (336, 314)], "#1f1719", "M372,214 Q450,186 528,214"),
        torso=lambda c: suit(c, "#e6dcc4", "#3a3240", "#fbfaf6"), manga="#e6dcc4", puno="#fbfaf6"),
})

CAST.update({
    "calvo_serer": dict(        # Rafael Calvo Serer, presidente del diario Madrid, 1968: calvo con pelo oscuro a los lados, gafas gruesas y traje
        piel="#e8bd98", cara=(122, 134, 122, 58, 584), ojos=(58, 372, 28, 19, 0.22), iris="#33241c", cejas=(12, 0, "#2f2728"), nariz=(35, 474, 92), boca=(542, 56),
        pelo=hair([(320, 430), (298, 372), (302, 300), (328, 262), (344, 320), (338, 410)], "#3a3236") + hair([(580, 430), (602, 372), (598, 300), (572, 262), (556, 320), (562, 410)], "#3a3236"),
        delante=E(392, 374, 47, 39, "none", "#241e1e", 11) + E(508, 374, 47, 39, "none", "#241e1e", 11) + P("M439,368 Q450,360 461,368", None, "#241e1e", 10),
        torso=lambda c: suit(c, "#3c4452", "#4a5a8a", "#eef0f2"), manga="#3c4452", puno="#eef0f2"),
})
# Vecina de Montserrat y vecino de Rivera, sin parecido con nadie
CAST.update(vecina_ms=dict(CAST["joven_50"], piel="#8a5a3c", colorete="#a0603f"), vecino_uy=dict(CAST["granjero_it"], piel="#e2b08a"))

# «Elena Francis», personaje inventado de la radio: sin parecido con nadie, traje rosa
CAST.update(elena_francis=dict(CAST["joven_50"], torso=lambda c: suit(c, "#c86a8a", None, "#fbf6ea"), manga="#c86a8a", puno="#fbf6ea"),
            nino_hero=dict(CAST["escolar_us"]), guia_nm=dict(CAST["chofer"], piel="#c98f63", torso=lambda c: suit(c, "#a8763c", None, "#f2e6cc"), manga="#a8763c"))

# Celador del Prado y coronel británico de 1920, genéricos, sin parecido con nadie
CAST.update(celador_pr=dict(CAST["chofer"], torso=lambda c: suit(c, "#39507a", "#2c2f3a", "#f2f0ea"), manga="#39507a", puno="#f2f0ea"), coronel_uk=dict(CAST["soldado_uk14"]))

CAST.update({
    "emilio_mola": dict(        # Emilio Mola, general sublevado, 1936: cara larga, entradas, pelo negro hacia atras, gafas redondas, uniforme
        piel="#e4b48e", cara=(116, 124, 110, 52, 596), ojos=(55, 372, 26, 18, 0.24), iris="#33241c", cejas=(12, 0, "#2a2428"), nariz=(38, 484, 100), boca=(558, 54),
        pelo=hair([(330, 400), (316, 322), (324, 232), (376, 160), (450, 138), (526, 160), (578, 232), (584, 322), (570, 400), (560, 306), (528, 236), (470, 226), (450, 244), (428, 226), (372, 236), (340, 306)], "#2a2428"),
        delante=E(395, 374, 42, 40, "none", "#2a2428", 9) + E(505, 374, 42, 40, "none", "#2a2428", 9) + P("M437,370 Q450,362 463,370", None, "#2a2428", 8),
        torso=lambda c: suit(c, "#8a7a4e", "#3a3a30", "#ded6b8"), manga="#8a7a4e", puno="#a8342e"),
    "alexis_tsipras": dict(     # Alexis Tsipras, primer ministro griego, 2018: pelo negro abundante peinado de lado, cejas marcadas, camisa sin corbata
        piel="#e0ab84", cara=(124, 130, 116, 58, 584), ojos=(57, 370, 28, 18, 0.26), iris="#33241c", cejas=(15, -2, "#231e20"), nariz=(38, 476, 94), boca=(544, 58),
        pelo=hair([(318, 400), (302, 316), (316, 226), (366, 162), (450, 140), (540, 154), (592, 222), (600, 320), (582, 400), (570, 318), (546, 262), (480, 250), (400, 268), (348, 262), (332, 318)], "#2a2628", "M350,226 Q430,166 550,206"),
        torso=lambda c: suit(c, "#2a3350", None, "#f4f6f8"), manga="#2a3350", puno="#f4f6f8"),
    "zoran_zaev": dict(         # Zoran Zaev, primer ministro macedonio, 2018: pelo corto castano canoso con entradas, cara ancha, traje azul y corbata
        piel="#ecc09c", cara=(130, 138, 130, 64, 586), ojos=(58, 372, 27, 18, 0.24), iris="#5a6a74", cejas=(11, 1, "#6a5648"), nariz=(42, 478, 92), boca=(546, 62), colorete="#dc9a7c",
        pelo=hair([(318, 398), (302, 326), (312, 232), (362, 160), (450, 138), (540, 160), (590, 232), (598, 326), (582, 398), (570, 312), (544, 246), (500, 232), (450, 248), (402, 232), (356, 246), (330, 312)], "#7a6858"),
        torso=lambda c: suit(c, "#344a74", "#a8343a", "#f2f4f6"), manga="#344a74", puno="#f2f4f6"),
})

CAST.update({
    "rey_mahendra": dict(       # Mahendra, rey de Nepal, 1962: gorro topi estampado, gafas oscuras de pasta y chaqueta sobre tunica clara
        piel="#c08a62", cara=(118, 126, 114, 56, 584), ojos=(56, 372, 26, 17, 0.26), iris="#2a1c18", cejas=(11, 0, "#241e20"), nariz=(38, 476, 96), boca=(546, 54), colorete="#b07a56",
        pelo=mirror(P("M326,420 Q310,360 320,296 L346,296 Q340,356 350,414Z", "#241e20", w=6)) + P("M318,300 L340,176 Q450,128 566,196 L584,300 Q450,268 318,300Z", "#a8343a") + P("M352,262 L380,206 L408,254 L436,196 L464,250 L494,200 L520,254 L548,220", None, "#f0d8a0", 9),
        delante=P("M346,350 L438,350 Q440,410 392,412 Q346,410 346,350Z", "#26242c", w=7) + P("M462,350 L554,350 Q554,410 508,412 Q460,410 462,350Z", "#26242c", w=7) + P("M438,358 Q450,352 462,358", None, "#1f1719", 9),
        torso=lambda c: suit(c, "#3a4256", None, "#ece6d8"), manga="#3a4256", puno="#ece6d8"),
})

CAST.update({
    "luis_berlanga": dict(      # Luis Garcia Berlanga, director de cine, 1963: cara larga, nariz grande, pelo oscuro ondulado con entradas, chaqueta de pana
        piel="#ecbf9a", cara=(116, 124, 108, 52, 596), ojos=(55, 372, 27, 16, 0.34), iris="#3a2c24", cejas=(12, 4, "#33292a"), nariz=(44, 490, 106), boca=(560, 54),
        pelo=hair([(328, 404), (310, 322), (318, 232), (370, 156), (450, 136), (532, 156), (584, 232), (592, 322), (572, 404), (560, 306), (540, 226), (490, 214), (450, 196), (404, 216), (360, 226), (340, 306)], "#3a2f30", "M362,206 Q420,160 456,188 M476,176 Q520,176 552,214"),
        torso=lambda c: suit(c, "#8a6a4a", "#4a5a4a", "#f0ead8"), manga="#8a6a4a", puno="#f0ead8"),
    "james_buchanan": dict(     # James Buchanan, presidente de EE. UU., 1858: pelo blanco alto peinado hacia arriba, cuello blanco subido y pajarita
        piel="#f0c8a8", cara=(126, 132, 120, 62, 588), ojos=(57, 372, 27, 17, 0.28), iris="#5a86a8", cejas=(11, 2, "#d8d6d0"), nariz=(39, 482, 98), boca=(548, 52),
        pelo=hair([(322, 412), (296, 330), (302, 232), (350, 150), (420, 122), (470, 108), (548, 142), (598, 232), (604, 330), (578, 412), (568, 312), (544, 240), (490, 214), (440, 226), (370, 232), (334, 312)], "#eceae4", "M364,210 Q420,142 470,168 M490,150 Q540,170 564,222"),
        delante=P("M352,600 L372,560 Q450,604 528,560 L548,600 Q450,650 352,600Z", "#fbfaf6", w=7) + P("M450,622 L396,600 L396,650Z M450,622 L504,600 L504,650Z", "#fbfaf6", w=6),
        torso=lambda c: suit(c, "#26262e", "#fbfaf6", "#fbfaf6"), manga="#26262e", puno="#fbfaf6"),
})

CAST.update({
    "alfonso_xiii": dict(       # Alfonso XIII, 1918: cara muy larga y delgada, bigote fino con puntas arriba, pelo oscuro liso, uniforme azul
        piel="#efc7a6", cara=(108, 118, 100, 44, 606), ojos=(52, 372, 25, 15, 0.32), iris="#4a3a2c", cejas=(10, 3, "#3a2c28"), nariz=(42, 492, 112), boca=(572, 48),
        pelo=hair([(338, 398), (322, 318), (330, 232), (376, 156), (450, 138), (524, 156), (570, 232), (580, 318), (562, 398), (552, 302), (530, 226), (480, 206), (400, 216), (362, 232), (348, 302)], "#33282a", "M376,200 Q440,160 520,196"),
        delante=P("M450,526 Q414,514 388,528 Q366,530 356,506 Q362,546 392,546 Q424,546 450,538 Q476,546 508,546 Q538,546 544,506 Q534,530 512,528 Q486,514 450,526Z", "#33282a", w=5),
        torso=lambda c: tunica(c, "#2c3c66", None, "#2c3c66"), manga="#2c3c66", puno="#b8323a"),
    "joan_pujol": dict(         # Joan Pujol, «Garbo», 1944: cara delgada, frente ancha con entradas, pelo negro hacia atras, ojos vivos, traje gris
        piel="#e8b892", cara=(118, 126, 108, 50, 586), ojos=(56, 372, 29, 20, 0.2), iris="#33241c", cejas=(12, 2, "#2a2224"), nariz=(37, 482, 98), boca=(550, 58),
        pelo=hair([(328, 398), (312, 318), (322, 228), (374, 154), (450, 136), (528, 154), (580, 228), (590, 318), (574, 398), (562, 300), (552, 232), (512, 194), (450, 210), (388, 194), (350, 232), (340, 300)], "#2a2224", "M372,186 Q450,146 530,184"),
        torso=lambda c: suit(c, "#6a6e7c", "#7a2c3a", "#f2f0ea"), manga="#6a6e7c", puno="#f2f0ea"),
})

CAST.update({
    "che_guevara": dict(        # Ernesto «Che» Guevara, 1959: boina negra con estrella, melena corta, barba rala y bigote, uniforme verde
        piel="#e2b08a", cara=(120, 128, 116, 58, 586), ojos=(57, 372, 28, 17, 0.28), iris="#4a3a2c", cejas=(14, 1, "#2e2422"), nariz=(39, 478, 96), boca=(550, 54),
        pelo=mirror(P("M330,300 Q286,330 290,430 Q292,500 324,520 Q340,470 336,400 Q338,350 352,310Z", "#33282a", w=7)) + P("M286,296 Q262,190 380,150 Q500,112 604,176 Q654,214 616,292 Q450,236 286,296Z", "#26262e") + P("M298,300 Q450,244 604,296 L600,318 Q450,268 302,322Z", "#1c1c24") + P("M450,182 L459,206 L485,206 L464,221 L472,246 L450,231 L428,246 L436,221 L415,206 L441,206Z", "#f0c84a", w=4),
        delante=P("M450,520 Q412,508 382,530 Q376,548 388,552 Q420,532 450,536 Q480,532 512,552 Q524,548 518,530 Q488,508 450,520Z", "#33282a", w=5) + P("M348,506 Q360,590 416,612 Q450,624 484,612 Q540,590 552,506 Q534,560 500,578 Q474,570 450,572 Q426,570 400,578 Q366,560 348,506Z", "#33282a", w=6),
        torso=lambda c: tunica(c, "#66764e", None, "#66764e"), manga="#66764e", puno="#66764e"),
    "otto_skorzeny": dict(      # Otto Skorzeny, Madrid, 1955, de paisano y sin simbolos: cara ancha, cicatriz larga en la mejilla, bigote fino, pelo gris hacia atras
        piel="#e8b894", cara=(130, 140, 136, 70, 592), ojos=(58, 372, 25, 15, 0.34), iris="#5a6a74", cejas=(14, 4, "#5a504c"), nariz=(42, 482, 98), boca=(556, 58), arrugas=lines(92, 470, 540),
        pelo=hair([(316, 398), (300, 320), (308, 230), (360, 156), (450, 136), (542, 156), (594, 230), (602, 320), (586, 398), (574, 304), (556, 234), (506, 204), (450, 216), (394, 204), (346, 234), (328, 304)], "#6a625e", "M368,190 Q450,148 534,188"),
        delante=P("M404,522 Q450,506 496,522 L490,532 Q450,520 410,532Z", "#5a504c", w=4) + P("M508,428 Q540,462 536,520 M512,452 L530,444 M524,480 L542,474", None, "#a8604a", 8),
        torso=lambda c: suit(c, "#4a5262", "#3a2c34", "#f0eee8"), manga="#4a5262", puno="#f0eee8"),
})

CAST.update({
    "leon_trotsky": dict(       # León Trotsky, 1916: melena negra rizada hacia arriba, gafas redondas, bigote y perilla, traje oscuro
        piel="#ecc4a4", cara=(122, 128, 114, 56, 590), ojos=(56, 376, 26, 16, 0.24), iris="#4a6a80", cejas=(13, 3, "#2a2428"), nariz=(38, 480, 92), boca=(552, 50),
        pelo=P("M322,400 Q286,340 296,262 Q262,214 312,182 Q318,122 384,132 Q420,86 470,120 Q530,96 560,146 Q622,150 606,214 Q640,262 604,320 Q600,364 580,400 Q584,310 552,254 Q500,232 450,240 Q400,232 348,254 Q318,310 322,400Z", "#2c262c") + P("M340,190 Q380,150 420,166 M470,150 Q520,140 552,184", None, "#5a505a", 6),
        gafas=glasses(57, 376, 40, 38, "#2a2a32"),
        delante=P("M450,520 Q410,502 380,530 Q374,546 388,548 Q420,532 450,538 Q480,532 512,548 Q526,546 520,530 Q490,502 450,520Z", "#2c262c", w=5) + P("M418,576 Q450,566 482,576 Q478,632 450,652 Q422,632 418,576Z", "#2c262c", w=5),
        torso=lambda c: suit(c, "#34343e", "#5a2630", "#f0ece0"), manga="#34343e", puno="#f0ece0"),
    "orson_welles": dict(       # Orson Welles, años sesenta y setenta: cara muy ancha, barba canosa, pelo gris hacia atrás, traje negro
        piel="#ecba98", cara=(144, 164, 164, 92, 600), ojos=(60, 370, 27, 16, 0.26), iris="#5a4632", cejas=(15, -6, "#4a4446"), nariz=(42, 474, 90), boca=(544, 56),
        pelo=hair([(302, 398), (286, 320), (294, 226), (352, 154), (450, 134), (550, 154), (606, 226), (614, 320), (598, 398), (588, 310), (562, 244), (508, 212), (450, 220), (392, 212), (338, 244), (312, 310)], "#6e686c", "M362,190 Q450,146 540,188"),
        delante=P("M296,440 Q300,590 372,634 Q450,668 528,634 Q600,590 604,440 Q584,500 540,516 Q500,500 450,512 Q400,500 360,516 Q316,500 296,440Z M396,540 Q450,528 504,540 Q498,572 450,574 Q402,572 396,540Z", "#8a8488", w=6, extra='fill-rule="evenodd"'),
        torso=lambda c: suit(c, "#2c2c36", "#7a2630", "#f4f0e6"), manga="#2c2c36", puno="#f4f0e6"),
})

CAST.update({
    "isaac_peral": dict(        # Isaac Peral, 1889: pelo oscuro corto peinado hacia atrás, barba recortada y bigote de puntas, uniforme azul de marino
        piel="#eac0a0", cara=(126, 132, 122, 62, 592), ojos=(57, 374, 26, 16, 0.24), iris="#4a3a2c", cejas=(14, 2, "#33282a"), nariz=(38, 478, 88), boca=(550, 52),
        pelo=hair([(320, 398), (304, 320), (312, 226), (362, 156), (450, 138), (540, 156), (592, 226), (598, 320), (582, 398), (570, 306), (546, 238), (504, 214), (450, 222), (396, 214), (352, 238), (330, 306)], "#33282a", "M376,186 Q450,150 526,186"),
        delante=P("M322,440 Q328,570 386,612 Q450,640 516,612 Q574,570 580,440 Q560,516 524,528 Q490,512 450,522 Q410,512 376,528 Q340,516 322,440Z M400,542 Q450,530 500,542 Q492,572 450,574 Q408,572 400,542Z", "#3a2e2e", w=6, extra='fill-rule="evenodd"') + P("M450,516 Q400,498 350,512 Q392,540 450,530 Q508,540 552,512 Q500,498 450,516Z", "#33282a", w=5),
        torso=lambda c: tunica(c, "#2a3452", None, "#2a3452"), manga="#2a3452", puno="#e0b84a"),
    "albert_einstein": dict(    # Albert Einstein, 1923: pelo oscuro con canas, revuelto; bigote ancho; traje marrón
        piel="#ecc2a0", cara=(128, 134, 126, 66, 594), ojos=(58, 374, 28, 17, 0.26), iris="#5a4430", cejas=(16, -8, "#4a4042"), nariz=(46, 480, 96), boca=(560, 50), arrugas=lines(88, 470, 548),
        pelo=P("M322,400 Q292,380 296,340 Q256,320 282,276 Q246,236 296,214 Q292,158 350,160 Q374,112 426,130 Q470,96 508,130 Q560,112 580,164 Q632,168 616,224 Q654,254 616,290 Q640,334 602,350 Q600,386 580,400 Q588,310 548,250 Q500,216 450,224 Q398,216 352,250 Q314,310 322,400Z", "#5e5658") + P("M330,214 Q370,168 420,176 M480,172 Q540,168 574,218 M306,268 Q318,240 336,232 M594,270 Q584,244 566,234", None, "#a49c9c", 6),
        delante=P("M450,516 Q404,500 362,536 Q360,556 384,556 Q420,544 450,546 Q480,544 516,556 Q540,556 538,536 Q496,500 450,516Z", "#5e5658", w=6),
        torso=lambda c: suit(c, "#6e5a48", "#3a3a4a", "#f2ecdc"), manga="#6e5a48", puno="#f2ecdc"),
    "cyril_radcliffe": dict(    # Cyril Radcliffe, 1947: abogado inglés, cara redonda, gafas redondas, pelo oscuro con raya, traje claro
        piel="#f0c8ae", cara=(128, 138, 132, 72, 594), ojos=(57, 374, 25, 15, 0.26), iris="#5a6a74", cejas=(12, 0, "#4a3e3c"), nariz=(38, 480, 90), boca=(550, 54), arrugas=lines(92, 470, 540),
        gafas=glasses(58, 374, 44, 40, "#3a3238"),
        pelo=hair([(316, 398), (300, 320), (308, 226), (360, 156), (450, 138), (542, 156), (594, 226), (602, 320), (586, 398), (574, 306), (552, 244), (500, 206), (430, 226), (380, 232), (346, 246), (328, 306)], "#4a3e3c", "M360,196 Q430,150 530,186"),
        torso=lambda c: suit(c, "#c8bca4", "#34406a", "#fbf8f0"), manga="#c8bca4", puno="#fbf8f0"),
})

CAST.update({
    "clark_gable": dict(        # Clark Gable, 1939: pelo negro brillante con raya, cejas muy arqueadas, bigote fino, orejas grandes, traje de época
        piel="#eabd9a", cara=(124, 134, 124, 66, 590), ojos=(57, 372, 26, 15, 0.34), iris="#5a5a50", cejas=(14, -10, "#26222a"), nariz=(40, 476, 90), boca=(552, 60), arrugas=lines(88, 470, 540),
        pelo=hair([(318, 398), (300, 320), (308, 226), (360, 154), (450, 136), (542, 154), (594, 226), (602, 320), (584, 398), (572, 302), (548, 230), (500, 198), (420, 214), (376, 220), (346, 238), (330, 304)], "#26222a", "M356,196 Q430,146 536,190 M350,222 Q400,176 470,176"),
        delante=P("M450,520 Q410,508 380,526 L388,534 Q420,526 446,532 L454,532 Q480,526 512,534 L520,526 Q490,508 450,520Z", "#26222a", w=4),
        torso=lambda c: suit(c, "#3c3a48", "#c8a24a", "#f8f4ea"), manga="#3c3a48", puno="#f8f4ea"),
    "eden_pastora": dict(       # Edén Pastora, 2010: pelo canoso hacia atrás, barba canosa corta, camisa verde
        piel="#c99468", cara=(126, 132, 122, 62, 592), ojos=(56, 374, 25, 15, 0.28), iris="#3a2a20", cejas=(14, 3, "#8a8486"), nariz=(42, 480, 92), boca=(552, 54), arrugas=lines(88, 466, 536),
        pelo=hair([(320, 398), (304, 320), (312, 226), (362, 156), (450, 138), (540, 156), (592, 226), (598, 320), (582, 398), (570, 300), (544, 226), (502, 198), (450, 206), (398, 198), (352, 226), (330, 300)], "#c4c0c2", "M372,186 Q450,148 530,186"),
        delante=P("M322,452 Q330,574 388,612 Q450,636 514,612 Q572,574 580,452 Q560,524 520,532 Q490,514 450,524 Q410,514 380,532 Q340,524 322,452Z M400,542 Q450,530 500,542 Q492,572 450,574 Q408,572 400,542Z", "#c4c0c2", w=6, extra='fill-rule="evenodd"'),
        torso=lambda c: tunica(c, "#5e7050", None, "#5e7050"), manga="#5e7050", puno="#5e7050"),
})

CAST.update({
    "agatha_christie": dict(    # Agatha Christie, 1927 (36 años): pelo rubio ondulado y corto, collar de perlas, chaqueta malva
        piel="#f2ceb4", cara=(120, 124, 114, 56, 588), ojos=(56, 376, 28, 17, 0.2), iris="#6a7a8a", cejas=(9, 4, "#8a6a48"), nariz=(36, 476, 88), boca=(550, 46),
        pelo=P("M318,470 Q282,440 296,392 Q270,340 298,300 Q286,222 344,176 Q396,132 454,136 Q530,130 574,182 Q620,226 604,302 Q632,344 606,394 Q618,440 582,470 Q590,400 572,350 Q560,290 520,262 Q440,300 352,268 Q326,310 328,360 Q310,410 318,470Z", "#b88a56") + P("M330,230 Q400,184 470,196 M318,320 Q330,284 350,268 M590,330 Q576,290 548,266", None, "#94683c", 6),
        torso=lambda c: suit(c, "#8a6a8e", None, "#f6efe4"), manga="#8a6a8e", puno="#f6efe4"),
    "wifredo_ricart": dict(     # Wifredo Ricart, ingeniero, 1951: cara redonda, pelo negro hacia atrás, gafas y bigote fino, traje gris
        piel="#eac0a0", cara=(130, 142, 138, 76, 594), ojos=(57, 374, 25, 15, 0.26), iris="#4a3a2c", cejas=(13, 2, "#2c262c"), nariz=(42, 482, 94), boca=(556, 52), arrugas=lines(94, 474, 542), gafas=glasses(58, 374, 44, 38, "#2c262c"),
        pelo=hair([(312, 398), (296, 320), (304, 226), (358, 156), (450, 138), (544, 156), (598, 226), (606, 320), (590, 398), (578, 296), (552, 220), (506, 190), (450, 198), (394, 190), (350, 220), (324, 296)], "#2c262c", "M368,182 Q450,146 534,182"),
        delante=P("M450,524 Q412,514 392,528 L398,536 Q426,532 450,536 Q474,532 502,536 L508,528 Q488,514 450,524Z", "#2c262c", w=4),
        torso=lambda c: suit(c, "#6a6e7a", "#7a2c34", "#f8f4ea"), manga="#6a6e7a", puno="#f8f4ea"),
    "rey_butan": dict(          # Jigme Singye Wangchuck, 1999: pelo negro corto, traje tradicional naranja y ocre
        piel="#d8a67a", cara=(126, 134, 126, 64, 590), ojos=(56, 378, 25, 12, 0.3), iris="#2c2220", cejas=(13, 2, "#22202a"), nariz=(42, 478, 92), boca=(550, 54), arrugas=lines(90, 470, 540),
        pelo=hair([(316, 398), (300, 320), (306, 222), (360, 152), (450, 134), (542, 152), (596, 222), (602, 320), (586, 398), (574, 312), (554, 256), (504, 232), (450, 238), (396, 232), (348, 256), (328, 312)], "#22202a", "M368,186 Q450,146 536,186"),
        torso=lambda c: suit(c, "#c8782e", None, "#f6efe0"), manga="#c8782e", puno="#f6efe0"),
})

CAST.update({
    "muamar_gadafi": dict(      # Muamar el Gadafi, 1987: pelo negro rizado y abundante, mandíbula ancha, uniforme verde caqui
        piel="#cf9c72", cara=(124, 134, 130, 68, 590), ojos=(56, 378, 25, 12, 0.36), iris="#33261e", cejas=(14, 2, "#26222a"), nariz=(42, 480, 90), boca=(552, 58), arrugas=lines(88, 466, 540),
        pelo=P("M322,404 Q288,390 296,344 Q258,322 286,280 Q254,238 302,214 Q298,160 356,158 Q382,114 430,130 Q474,100 510,130 Q562,116 578,164 Q630,170 614,224 Q652,254 614,292 Q638,334 602,352 Q606,392 578,404 Q588,320 556,262 Q504,236 450,242 Q396,236 346,262 Q314,320 322,404Z", "#26222a") + P("M340,212 Q380,164 430,176 M486,170 Q540,170 570,216", None, "#4c4652", 6),
        torso=lambda c: tunica(c, "#8a7c54", None, "#8a7c54"), manga="#8a7c54", puno="#8a7c54"),
})

CAST.update({
    "erna_solberg": dict(       # Erna Solberg, primera ministra de Noruega, 2016: melena corta rubia ladeada, cara redonda, chaqueta azul
        piel="#f4d0b8", cara=(136, 150, 146, 84, 596), ojos=(57, 376, 27, 16, 0.24), iris="#5a82a6", cejas=(9, 3, "#a98a58"), nariz=(40, 480, 92), boca=(556, 56), arrugas=lines(96, 476, 544),
        pelo=P("M306,480 Q272,458 278,400 Q256,330 288,262 Q300,184 372,150 Q450,118 530,150 Q602,184 614,266 Q642,330 620,402 Q626,458 592,480 Q600,410 588,352 Q572,290 520,248 Q470,216 410,214 Q400,270 332,308 Q314,360 312,410 Q312,450 306,480Z", "#e2c07c") + P("M410,214 Q360,240 326,300 M420,168 Q520,164 578,250", None, "#bd9a58", 6),
        torso=lambda c: suit(c, "#2f5f9a", None, "#f6f2ea"), manga="#2f5f9a", puno="#f6f2ea"),
})

CAST.update({
    "alejandro_finisterre": dict(   # Alejandro Finisterre, poeta gallego de 17-18 años, 1937: pelo castaño ondulado, cara delgada, camisa clara y chaleco
        piel="#f0c8a6", cara=(112, 116, 108, 56, 588), ojos=(54, 378, 27, 17, 0.2), iris="#5a4632", cejas=(12, 3, "#4a3426"), nariz=(38, 478, 88), boca=(552, 50),
        pelo=hair([(336, 396), (318, 316), (318, 226), (360, 160), (450, 132), (548, 150), (592, 214), (590, 316), (570, 396), (560, 300), (530, 250), (470, 232), (420, 252), (376, 232), (348, 300)], "#5a3e2a", "M356,206 Q420,150 480,196 M490,190 Q540,170 572,232"),
        torso=lambda c: suit(c, "#7a6a52", None, "#f4efe2"), manga="#f4efe2", puno="#f4efe2"),
    "robert_lansing": dict(     # Robert Lansing, secretario de Estado de EE. UU., 1917: pelo blanco con raya en medio, bigote canoso, traje gris
        piel="#eec6a8", cara=(120, 126, 120, 62, 594), ojos=(56, 376, 25, 15, 0.26), iris="#5a7286", cejas=(12, 2, "#a8a4a2"), nariz=(42, 482, 92), boca=(562, 48), arrugas=lines(92, 474, 544),
        pelo=hair([(326, 398), (306, 316), (314, 224), (366, 160), (440, 146), (450, 176), (460, 146), (540, 160), (590, 224), (596, 316), (576, 398), (566, 300), (540, 226), (450, 196), (362, 226), (338, 300)], "#dcd9d6", "M450,176 L450,200 M380,186 Q414,160 442,170 M520,186 Q488,160 458,170"),
        delante=P("M450,520 Q408,506 380,530 Q396,546 450,538 Q504,546 520,530 Q492,506 450,520Z", "#cfcac6", w=5),
        torso=lambda c: suit(c, "#565c68", "#26344e", "#f8f4ea"), manga="#565c68", puno="#f8f4ea"),
})

CAST.update({
    "jose_escobar": dict(       # José Escobar, dibujante, años 50: pelo oscuro hacia atrás con entradas, gafas redondas, bigotillo, bata clara
        piel="#edc4a4", cara=(122, 130, 122, 62, 592), ojos=(56, 376, 25, 15, 0.24), iris="#4a382a", cejas=(11, 2, "#3a3230"), nariz=(42, 480, 92), boca=(558, 50), arrugas=lines(92, 474, 542), gafas=glasses(57, 376, 40, 36, "#3a3230"),
        pelo=hair([(322, 396), (306, 318), (316, 236), (366, 176), (450, 160), (536, 176), (586, 236), (594, 318), (578, 396), (566, 300), (528, 226), (476, 216), (450, 206), (424, 216), (372, 226), (334, 300)], "#3a3230", "M380,202 Q450,170 522,202"),
        delante=P("M450,526 Q414,518 396,530 Q424,538 450,536 Q476,538 504,530 Q486,518 450,526Z", "#3a3230", w=4),
        torso=lambda c: suit(c, "#cfd3d8", "#3a4a6a", "#f8f6f0"), manga="#cfd3d8", puno="#f8f6f0"),
    "martin_rubio": dict(       # Eugenio Martín Rubio, hombre del tiempo de TVE, años 60: pelo negro peinado a un lado, bigote espeso, traje oscuro
        piel="#ecc2a0", cara=(124, 134, 128, 66, 592), ojos=(56, 376, 25, 15, 0.26), iris="#46342a", cejas=(14, 2, "#2c2628"), nariz=(42, 480, 92), boca=(564, 52), arrugas=lines(92, 476, 544),
        pelo=hair([(320, 398), (302, 318), (310, 226), (362, 162), (450, 142), (546, 158), (594, 226), (602, 318), (582, 398), (570, 296), (548, 232), (500, 212), (420, 226), (380, 206), (350, 236), (330, 300)], "#2c2628", "M372,196 Q460,146 552,206"),
        delante=P("M450,518 Q404,506 372,534 Q398,548 450,540 Q502,548 528,534 Q496,506 450,518Z", "#2c2628", w=5),
        torso=lambda c: suit(c, "#3e4456", "#8a3a3e", "#f8f6f0"), manga="#3e4456", puno="#f8f6f0"),
})

CAST.update({
    "jorge_anaya": dict(        # Jorge Anaya, almirante argentino, 1982: cara alargada, cejas espesas, pelo gris oscuro bajo la gorra de marino
        piel="#e8b898", cara=(120, 124, 112, 56, 592), ojos=(56, 364, 26, 16, 0.3), cejas=(16, 0, "#3a3434"), nariz=(42, 476, 100), boca=(548, 48), iris="#3c2e26", arrugas=lines(84, 464, 550),
        pelo=mirror(P("M308,390 Q300,330 312,280 L334,280 Q326,340 330,386Z", "#6a6462", w=6)) + cap_navy(),
        torso=navy_coat, manga="#1f2a4a"),
})

CAST.update({
    "arturito_pomar": dict(     # Arturo Pomar, niño prodigio del ajedrez, 12 años, 1944: pelo moreno con raya, cara redonda, chaqueta y corbata
        piel="#f4ccae", cara=(122, 130, 120, 56, 574), ojos=(56, 372, 30, 22, 0.14), iris="#4a3628", cejas=(9, 4, "#2e2522"), nariz=(28, 462, 84), boca=(520, 46),
        pelo=hair([(328, 392), (308, 316), (312, 224), (364, 162), (450, 142), (546, 158), (592, 224), (596, 316), (576, 392), (566, 306), (540, 252), (478, 244), (400, 266), (372, 238), (346, 300)], "#2e2522", "M372,200 Q450,150 548,210"),
        torso=lambda c: suit(c, "#5a5048", "#7a2c34", "#f8f4ea"), manga="#5a5048", puno="#f8f4ea"),
    "alexander_alekhine": dict( # Alexander Alekhine, campeón del mundo de ajedrez, 1944: pelo rubio canoso hacia atrás, ojos claros, traje oscuro
        piel="#eec4a6", cara=(126, 136, 132, 70, 594), ojos=(56, 372, 26, 15, 0.28), iris="#6a92a8", cejas=(11, 2, "#b09a70"), nariz=(42, 480, 92), boca=(556, 50), arrugas=lines(96, 474, 544),
        pelo=hair([(318, 396), (302, 316), (310, 226), (362, 164), (450, 144), (540, 162), (592, 226), (600, 316), (582, 396), (570, 296), (540, 224), (490, 196), (450, 192), (410, 196), (360, 224), (332, 296)], "#cdb888", "M370,196 Q450,150 532,196"),
        torso=lambda c: suit(c, "#3c4252", "#5a3a3e", "#f6f2e8"), manga="#3c4252", puno="#f6f2e8"),
    "bahamontes": dict(         # Federico Martín Bahamontes, ciclista, años 50: cara muy delgada, nariz grande, pelo negro rizado hacia atrás, maillot claro
        piel="#dda880", cara=(110, 112, 98, 46, 594), ojos=(52, 370, 25, 15, 0.26), iris="#3e2c22", cejas=(14, 2, "#241e20"), nariz=(46, 488, 90), boca=(558, 54), arrugas=lines(76, 470, 552),
        pelo=hair([(338, 392), (322, 312), (326, 222), (372, 156), (450, 134), (530, 152), (576, 222), (580, 312), (564, 392), (554, 300), (526, 232), (486, 206), (450, 202), (412, 208), (370, 234), (348, 300)], "#241e20", "M376,196 Q414,160 446,186 Q482,158 526,198"),
        torso=lambda c: tunica(c, "#e8c64a", None, "#e8c64a"), manga="#e8c64a", puno="#e8c64a"),
})

CAST.update({
    "papa_palmar": dict(        # Clemente Domínguez («Gregorio XVII»), El Palmar de Troya, 1978: cara redonda, pelo oscuro, mitra y sotana blanca con cruz
        piel="#e6b492", cara=(138, 146, 140, 78, 588), ojos=(60, 372, 26, 16, 0.26), iris="#3c2c24", cejas=(15, 2, "#2c2426"), nariz=(40, 474, 88), boca=(546, 56), arrugas=lines(98, 470, 544),
        pelo=mirror(hair([(308, 392), (296, 326), (308, 262), (344, 250), (342, 300), (330, 386)], "#2c2426")) + P("M318,262 L330,150 Q380,70 450,34 Q520,70 570,150 L582,262 Q450,222 318,262Z", "#fbf6e6") + P("M318,262 Q450,222 582,262 L578,228 Q450,190 322,228Z", "#d8a840") + P("M450,60 L450,204", None, "#d8a840", 14) + P("M412,128 L488,128", None, "#d8a840", 12),
        torso=lambda c: suit(c, "#faf6ea", None, "#faf6ea") + P("M250,680 Q450,600 650,680 L640,860 Q450,760 260,860Z", "#fffdf6") + P("M340,650 Q450,900 560,650", None, "#d8b04a", 8) + P("M450,800 L450,892 M420,826 L480,826", None, "#d8a840", 16), manga="#faf6ea", puno="#ffffff"),
    "sultan_khalid": dict(      # Khalid bin Barghash, Zanzíbar, 1896: turbante, barba negra corta y túnica oscura con ribete dorado
        piel="#a8714c", cara=(120, 128, 114, 52, 596), ojos=(56, 372, 28, 17, 0.24), iris="#2c1e18", cejas=(14, -2, "#1c1614"), nariz=(38, 474, 96), boca=(544, 50),
        pelo=P("M318,286 Q292,190 340,130 Q400,80 450,84 Q500,80 560,130 Q608,190 582,286 Q450,214 318,286Z", "#f4ead0") + P("M322,262 Q420,150 566,150 M334,214 Q440,120 540,112 M578,262 Q520,196 440,190", None, "#c2934a", 9),
        delante=mirror(P("M452,512 Q496,498 530,522 Q500,532 452,526Z", "#1c1614", w=5)) + P("M330,440 Q344,520 398,560 Q424,580 450,580 Q476,580 502,560 Q556,520 570,440 Q584,560 530,618 Q490,650 450,652 Q410,650 370,618 Q316,560 330,440Z", "#1c1614"),
        torso=lambda c: suit(c, "#2e3a4e", None, "#f4ead0"), manga="#2e3a4e"),
})

CAST.update({
    "sergio_leone": dict(       # Sergio Leone, director, 1966: cara ancha, pelo castaño oscuro hacia atrás, gafas y barba
        piel="#ecc0a0", cara=(136, 146, 142, 80, 592), ojos=(58, 372, 26, 16, 0.24), iris="#46342a", cejas=(14, 2, "#3a2c26"), nariz=(42, 476, 90), boca=(546, 58),
        pelo=hair([(312, 396), (292, 318), (302, 226), (358, 160), (450, 138), (546, 156), (600, 226), (608, 318), (588, 396), (576, 300), (546, 236), (490, 212), (440, 210), (390, 218), (346, 244), (328, 300)], "#3a2c26", "M366,196 Q450,146 546,202"),
        delante=mirror(P("M452,512 Q500,498 536,524 Q504,536 452,528Z", "#3a2c26", w=5)) + P("M312,430 Q322,520 384,566 Q414,588 450,588 Q486,588 516,566 Q578,520 588,430 Q604,560 540,626 Q498,656 450,658 Q402,656 360,626 Q296,560 312,430Z", "#3a2c26") + mirror(P("M462,372 Q464,338 508,338 Q556,338 556,374 Q554,410 508,410 Q466,410 462,372Z", None, INK, 9)) + P("M438,366 Q450,358 462,366", None, INK, 9),
        torso=lambda c: suit(c, "#8a6a48", None, "#e8dcc4"), manga="#8a6a48", puno="#e8dcc4"),
    "bunau_varilla": dict(      # Philippe Bunau-Varilla, ingeniero francés, 1902: frente alta, pelo oscuro corto y bigote largo de puntas hacia arriba
        piel="#f0c8aa", cara=(118, 126, 112, 52, 594), ojos=(56, 368, 26, 16, 0.24), iris="#5a4634", cejas=(13, 2, "#3a2e2a"), nariz=(38, 472, 94), boca=(556, 46), arrugas=lines(84, 466, 550),
        pelo=hair([(330, 384), (318, 312), (326, 236), (372, 176), (450, 152), (532, 174), (574, 236), (582, 312), (570, 384), (562, 296), (536, 236), (450, 206), (364, 236), (342, 296)], "#3a2e2a", "M380,206 Q450,166 520,206"),
        delante=P("M450,514 Q410,502 372,520 Q340,530 326,494 Q328,546 378,546 Q420,546 450,532 Q480,546 522,546 Q572,546 574,494 Q560,530 528,520 Q490,502 450,514Z", "#3a2e2a", w=5),
        torso=lambda c: suit(c, "#2c2e3a", "#5a2a34", "#fbf8f0"), manga="#2c2e3a", puno="#fbf8f0"),
    "al_capone": dict(          # Al Capone, años 20: cara redonda y ancha, sombrero claro con cinta oscura, traje de rayas
        piel="#f0c4a4", cara=(140, 152, 150, 84, 586), ojos=(60, 378, 28, 17, 0.26), iris="#5a5f5a", cejas=(17, -3, "#2a2226"), nariz=(42, 474, 86), boca=(538, 64),
        pelo=mirror(P("M308,392 Q296,330 306,290 L330,290 Q322,340 328,388Z", "#2a2226", w=6)) + P("M318,276 L334,150 Q360,96 450,112 Q540,96 566,150 L582,276 Q450,240 318,276Z", "#e8e0d0") + P("M322,250 Q450,212 578,250 L582,284 Q450,246 318,284Z", "#2a2a34") + P("M232,296 Q340,240 450,240 Q560,240 668,296 Q560,304 450,284 Q340,304 232,296Z", "#e8e0d0"),
        torso=lambda c: suit(c, "#33364a", "#b03038", "#fbf8f0") + mirror("".join(P(f"M{x},760 L{x},1200", None, "#6a6e84", 4) for x in (560, 600, 640))), manga="#33364a", puno="#fbf8f0"),
})
