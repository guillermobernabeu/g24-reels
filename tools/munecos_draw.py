"""Trazos comunes de los muñecos (ver tools/munecos.py)."""
INK = "#1c1522"
LW = 9


# ---------------- ayudas de dibujo ----------------
def dark(c, k=0.8):
    c = c.lstrip("#")
    return "#" + "".join(f"{max(0, min(255, int(int(c[i:i + 2], 16) * k))):02x}" for i in (0, 2, 4))


def smooth(pts, closed=True, ten=0.5):
    """Curva suave que pasa por los puntos (Catmull-Rom)."""
    n = len(pts)
    d = f"M{pts[0][0]:.1f},{pts[0][1]:.1f}"
    for i in range(n if closed else n - 1):
        p = [pts[(i + j) % n] if closed else pts[max(0, min(n - 1, i + j))] for j in (-1, 0, 1, 2)]
        k = ten / 3 * 1.0
        c1 = (p[1][0] + (p[2][0] - p[0][0]) * k, p[1][1] + (p[2][1] - p[0][1]) * k)
        c2 = (p[2][0] - (p[3][0] - p[1][0]) * k, p[2][1] - (p[3][1] - p[1][1]) * k)
        d += f"C{c1[0]:.1f},{c1[1]:.1f} {c2[0]:.1f},{c2[1]:.1f} {p[2][0]:.1f},{p[2][1]:.1f}"
    return d + ("Z" if closed else "")


def P(d, fill="none", stroke=INK, w=LW, extra=""):
    return f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round" {extra}/>'


def E(x, y, rx, ry, fill, stroke=INK, w=LW, extra=""):
    return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{fill}" stroke="{stroke}" stroke-width="{w}" {extra}/>'


def mirror(s):
    return s + f'<g transform="translate(900,0) scale(-1,1)">{s}</g>'


# ---------------- cabeza ----------------
def face_pts(c):
    if c.get("contorno"):                   # contorno propio: mitad derecha, de la frente a la barbilla
        h = c["contorno"]
        return [(450, h[0][1] - 24)] + [(450 + x, y) for x, y in h] + [(450, c["cara"][4])] + [(450 - x, y) for x, y in reversed(h)]
    tw, cw, jw, qw, ch = c["cara"]          # semianchos: sien, pómulo, mandíbula, barbilla; y de la barbilla
    half = [(tw * 0.62, 172), (tw * 0.95, 240), (tw, 320), (cw, 420), (jw, 505), (qw, ch - 14)]
    return [(450, 150)] + [(450 + x, y) for x, y in half] + [(450, ch)] + [(450 - x, y) for x, y in reversed(half)]


def head(c):
    sk, sh = c["piel"], dark(c["piel"], 0.84)
    f = smooth(face_pts(c))
    tw = c["cara"][0]
    s = ""
    ear = E(450 + tw + 8, 385, 34, 50, sk) + P(f"M{450 + tw + 14},362 q18,18 2,46", w=6, stroke=sh)
    if c.get("orejas", True):
        s += mirror(ear)
    s += f'<clipPath id="cf"><path d="{f}"/></clipPath>'
    s += P(f, sk) + f'<g clip-path="url(#cf)"><path d="{f}" fill="{sh}"/><path d="{f}" fill="{sk}" transform="translate(-34,-16)"/>'
    s += E(450 - c["cara"][1] * 0.62, 455, 44, 27, c.get("colorete", "#f08a78"), "none", 0, 'opacity="0.35"')
    s += E(450 + c["cara"][1] * 0.62, 455, 44, 27, c.get("colorete", "#f08a78"), "none", 0, 'opacity="0.35"')
    s += c.get("sombra", "") + "</g>" + P(f)
    s += c.get("arrugas", "").replace("SH", dark(sk, 0.62))
    s += c.get("barba", "")
    nw, ny, nl = c.get("nariz", (34, 452, 90))         # semiancho, base, largo
    s += P(f"M{450 - nw * 0.35},{ny - nl} C{450 - nw * 0.5},{ny - nl * 0.4} {450 - nw * 1.25},{ny - 22} {450 - nw},{ny - 4} "
           f"C{450 - nw * 0.7},{ny + 14} {450 - nw * 0.3},{ny + 4} 450,{ny + 12} C{450 + nw * 0.3},{ny + 4} {450 + nw * 0.7},{ny + 14} {450 + nw},{ny - 4} "
           f"C{450 + nw * 1.15},{ny - 18} {450 + nw * 0.8},{ny - 28} {450 + nw * 0.65},{ny - 34}", c.get("nariz_col", sk), w=7)
    s += E(450 - nw * 0.35, ny - 18, nw * 0.28, 9, "#ffffff", "none", 0, 'opacity="0.35"')
    s += c.get("pelo", "")
    return s


def eyes(c, closed=False):
    ex, ey, rx, ry, lid = c.get("ojos", (68, 345, 36, 30, 0.2))
    sk = c["piel"]
    s = ""
    for sg in (-1, 1):
        x = 450 + sg * ex
        if closed:
            s += E(x, ey, rx, ry, dark(sk, 0.93), w=0, stroke="none") + P(f"M{x - rx},{ey + 6} q{rx},{ry * 0.8} {2 * rx},0", w=8)
        else:
            cid = "e%d" % (sg + 1)
            s += f'<clipPath id="{cid}"><ellipse cx="{x}" cy="{ey}" rx="{rx}" ry="{ry}"/></clipPath>'
            s += E(x, ey, rx, ry, "#ffffff", w=7) + f'<g clip-path="url(#{cid})">'
            s += E(x + 4, ey + 3, 15, 17, c.get("iris", "#5a3a20"), w=0, stroke="none") + E(x + 4, ey + 3, 9, 10, "#120d14", w=0, stroke="none")
            s += E(x - 1, ey - 4, 5, 5, "#fff", w=0, stroke="none")
            top = ey - ry + 2 * ry * lid
            s += f'<rect x="{x - rx - 5}" y="{ey - ry - 20}" width="{2 * rx + 10}" height="{top - ey + ry + 20}" fill="{dark(sk, 0.9)}"/>'
            s += "</g>" + E(x, ey, rx, ry, "none", w=7)
            if lid:
                s += P(f"M{x - rx + 2},{top} L{x + rx - 2},{top}", w=7)
    return s + c.get("gafas", "")


def brows(c):
    if c.get("cejas_d"):                    # cejas rellenas con forma propia (lado derecho)
        d, col = c["cejas_d"]
        return mirror(P(d, col, w=6))
    ex, ey, rx, ry, _ = c.get("ojos", (68, 345, 36, 30, 0.2))
    g, tilt, col = c.get("cejas", (20, 6, "#3a2a22"))   # grosor, inclinación (+ = hacia dentro abajo), color
    y = ey - ry - 26
    s = P(f"M{450 + ex - rx - 6},{y + tilt} Q{450 + ex},{y - 16} {450 + ex + rx + 14},{y + 6 - tilt * 0.4}", stroke=INK, w=g + 8)
    s += P(f"M{450 + ex - rx - 6},{y + tilt} Q{450 + ex},{y - 16} {450 + ex + rx + 14},{y + 6 - tilt * 0.4}", stroke=col, w=g)
    return mirror(s)


def mouth(c, k):
    y, w = c.get("boca", (515, 62))
    if k == "s" and c.get("labios"):        # boca cerrada con labios y comisuras marcadas
        lip = c["labios"]
        s = P(f"M{450 - w},{y - 4} Q{450 - w * 0.45},{y + 5} {450 - 13},{y - 2} Q450,{y + 3} {450 + 13},{y - 2} Q{450 + w * 0.45},{y + 5} {450 + w},{y - 4} Q{450 + w * 0.5},{y + 27} 450,{y + 28} Q{450 - w * 0.5},{y + 27} {450 - w},{y - 4}Z", lip, w=5, stroke=dark(lip, 0.6))
        s += P(f"M{450 - w - 4},{y - 9} Q{450 - w * 0.5},{y + 12} 450,{y + 11} Q{450 + w * 0.5},{y + 12} {450 + w + 4},{y - 9}", w=8)
        return s + mirror(P(f"M{450 + w - 2},{y - 18} q12,8 8,20", w=6))
    if k == "s":
        s = P(f"M{450 - w},{y - 6} Q450,{y + 34} {450 + w},{y - 6}", w=9) + P(f"M{450 - w - 8},{y - 16} q0,12 12,16", w=7) + P(f"M{450 + w + 8},{y - 16} q0,12 -12,16", w=7)
        return s + P(f"M{450 - w * 0.4},{y + 32} q{w * 0.4},9 {w * 0.8},0", stroke=dark(c["piel"], 0.7), w=5)
    if k == "a":
        d = f"M{450 - w},{y - 14} Q450,{y + 4} {450 + w},{y - 14} Q{450 + w * 0.7},{y + 46} 450,{y + 48} Q{450 - w * 0.7},{y + 46} {450 - w},{y - 14}Z"
        return (f'<clipPath id="cm"><path d="{d}"/></clipPath>' + P(d, "#5c1420") + f'<g clip-path="url(#cm)">'
                + E(450, y + 48, w * 0.55, 22, "#e0606a", "none", 0) + f'<rect x="{450 - w}" y="{y - 20}" width="{2 * w}" height="30" fill="#fff"/></g>' + P(d))
    return E(450, y + 8, w * 0.36, 24, "#5c1420") + E(450, y + 20, w * 0.2, 9, "#e0606a", "none", 0)


# ---------------- cuerpo ----------------
BODY = smooth([(450, 606), (520, 622), (600, 652), (660, 720), (672, 860), (668, 1000), (668, 1130), (450, 1140), (232, 1130), (232, 1000), (228, 860), (240, 720), (300, 652), (380, 622)])


def neck(c):
    sk = c["piel"]
    return P("M392,540 L392,650 Q450,700 508,650 L508,540Z", dark(sk, 0.8))


def suit(c, col, tie=None, shirt="#f7f5f0", pin=""):
    sh = dark(col, 0.72)
    s = neck(c) + P(BODY, col)
    s += f'<clipPath id="cb"><path d="{BODY}"/></clipPath><g clip-path="url(#cb)"><path d="M600,600 L720,600 L720,1140 L560,1140 Q640,900 600,600Z" fill="{sh}"/></g>' + P(BODY)
    s += P("M388,622 L450,900 L512,622 L508,600 L450,668 L392,600Z", shirt)
    if tie:
        s += P("M394,602 L450,668 L506,602Z", dark(c["piel"], 0.8), w=6)
        s += P("M428,664 L472,664 L464,700 L488,850 L450,896 L412,850 L436,700Z", tie) + P("M436,700 L464,700", w=6)
    else:
        s += P("M394,602 L450,690 L506,602Z", dark(c["piel"], 0.8), w=6)
        s += P("M450,690 L450,880", stroke="#c9c5bb", w=5) + E(450, 740, 6, 6, "#c9c5bb", "none", 0) + E(450, 800, 6, 6, "#c9c5bb", "none", 0)
    s += P("M392,598 L450,668 L408,712 L372,628Z", shirt) + P("M508,598 L450,668 L492,712 L528,628Z", shirt)
    s += P("M372,622 L338,740 L372,756 L352,790 L450,960 L450,905 L388,640Z", dark(col, 1.18)) + P("M528,622 L562,740 L528,756 L548,790 L450,960 L450,905 L512,640Z", dark(col, 1.18))
    s += P("M450,960 L450,1130", w=7) + E(474, 1000, 9, 9, dark(col, 0.5), w=5) + E(474, 1070, 9, 9, dark(col, 0.5), w=5)
    return s + pin


def swim(c, col="#2456a8", belly=0):
    """Bañador: torso al aire y pantalón corto alto."""
    sk = c["piel"]
    b = belly
    body = smooth([(450, 606), (520, 622), (610, 652), (652, 730), (640 + b, 860), (636 + b, 960), (640 + b, 1130), (450, 1140), (260 - b, 1130), (264 - b, 960), (260 - b, 860), (248, 730), (290, 652), (380, 622)])
    s = neck(c) + P(body, sk) + f'<clipPath id="cb"><path d="{body}"/></clipPath><g clip-path="url(#cb)">'
    s += f'<path d="M600,600 L760,600 L760,1140 L590,1140 Q650,900 600,600Z" fill="{dark(sk, 0.85)}"/>'
    s += f'<rect x="150" y="985" width="600" height="200" fill="{col}"/>' + P("M150,985 L750,985", w=LW) + P("M150,1012 L750,1012", stroke="#fff", w=8) + "</g>" + P(body)
    s += P("M340,770 Q390,800 436,776", stroke=dark(sk, 0.65), w=7) + P("M560,770 Q510,800 464,776", stroke=dark(sk, 0.65), w=7)
    s += E(362, 752, 9, 7, "#b8695c", "none", 0) + E(538, 752, 9, 7, "#b8695c", "none", 0) + P("M450,926 q8,10 0,18", w=6)
    return s


def arms(c):
    """brazo (hombro→codo) y ante (codo→mano), verticales hacia abajo. Lienzos de 200x330 con el giro en (100, 60)."""
    col, sk, cuff = c["manga"], c["piel"], c.get("puno", "#f7f5f0")
    up = P("M54,60 A46,46 0 0 1 146,60 L140,230 A40,40 0 0 1 60,230Z", col) + P("M118,40 L116,240", stroke=dark(col, 0.7), w=16, extra='opacity="0.6"')
    hand = P("M66,214 Q52,262 72,292 Q84,314 96,300 Q104,318 116,302 Q130,310 134,286 Q148,250 134,214Z", sk) + P("M88,268 L90,298 M110,268 L112,300", w=6)
    hand += P("M70,226 Q38,236 40,268 Q48,284 62,268 Q66,254 78,252", sk)
    fo = hand + P("M60,60 A40,40 0 0 1 140,60 L134,212 L66,212Z", col) + (P("M62,196 L138,196 L136,222 L64,222Z", cuff, w=7) if cuff else "")
    return up, fo


SKIN = "#f2c39b"


def hair(pts, col, streaks="", w=LW):
    return P(smooth(pts), col, w=w) + (P(streaks, stroke=dark(col, 1.35), w=7) if streaks else "")


def glasses(ex, ey, r, ry, col="#2a2a30", glass="#dff0ff"):
    s = ""
    for sg in (-1, 1):
        s += f'<rect x="{450 + sg * ex - r}" y="{ey - ry}" width="{2 * r}" height="{2 * ry}" rx="{ry * 0.6}" fill="{glass}" fill-opacity="0.18" stroke="{col}" stroke-width="11"/>'
    return s + P(f"M{450 - ex + r},{ey - 6} q{ex - r},-12 {2 * (ex - r)},0", stroke=col, w=10)
