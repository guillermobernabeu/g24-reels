"""Motor v3: guion en JSON -> vídeo vertical con globo, titulares que se subrayan al leerlos,
iconos de medio, citas, animaciones de mapa y voz Kokoro.
Uso: python3 engine3.py <spec.json> audio | still t... | part i n | final
"""
import json, math, os, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont
Image.MAX_IMAGE_PIXELS = None

W, H, FPS = 1080, 1920, 30
BASE = os.path.dirname(os.path.abspath(__file__))
A = lambda p: os.path.join(BASE, "assets", p)
F = lambda s, w="Bold": ImageFont.truetype(f"/usr/share/fonts/opentype/inter/Inter-{w}.otf", s)
RED = (235, 52, 52)
LABEL_BG, LABEL_FG = (255, 200, 40), (15, 15, 15)   # rótulos de foto: amarillo, distinto de los subtítulos
GAP, FLY = 0.06, 1.6

# ---------------- texturas ----------------
GLOBAL = np.asarray(Image.open(A("bm_global.jpg")).convert("RGB"))
REGIONS = [  # (textura, lon0, lon1, lat0, lat1)
    (np.asarray(Image.open(A("europe.jpg")).convert("RGB")), -20.0, 50.0, 30.0, 66.0),
    (np.asarray(Image.open(A("reg_me.jpg")).convert("RGB")), 40.0, 64.0, 18.0, 36.0),
    (np.asarray(Image.open(A("reg_ea.jpg")).convert("RGB")), 105.0, 135.0, 28.0, 46.0),
]
COUNTRIES = json.load(open(A("countries.json")))
_flags = {}


def flag(code):
    if code not in _flags:
        f = Image.open(A(f"flag_{code}.png")).convert("RGBA")          # Nepal no es rectangular: el hueco va en blanco
        _flags[code] = Image.alpha_composite(Image.new("RGBA", f.size, "white"), f).convert("RGB")
    return _flags[code]


yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
_rng = np.random.default_rng(7)
BG = np.zeros((H, W, 3), np.float32)
BG += (np.clip(1 - np.hypot(xx - W / 2, yy - H / 2) / (H * 0.8), 0, 1) ** 2 * 26)[..., None] * np.array([0.5, 0.7, 1.0], np.float32)
for _ in range(900):
    BG[_rng.integers(0, H), _rng.integers(0, W)] = _rng.uniform(70, 230)


def bilinear(tex, u, v):
    h, w = tex.shape[:2]
    u = np.clip(u, 0, w - 1.001); v = np.clip(v, 0, h - 1.001)
    x0 = u.astype(np.int32); y0 = v.astype(np.int32)
    fx = (u - x0)[:, None]; fy = (v - y0)[:, None]
    a = tex[y0, x0].astype(np.float32); b = tex[y0, x0 + 1].astype(np.float32)
    c = tex[y0 + 1, x0].astype(np.float32); d = tex[y0 + 1, x0 + 1].astype(np.float32)
    return (a * (1 - fx) + b * fx) * (1 - fy) + (c * (1 - fx) + d * fx) * fy


try:                                                          # la misma cuenta compilada: unas 10 veces más rápida (pip install numba)
    import numba

    @numba.njit(cache=True, fastmath=True)
    def _bil(tex, u, v, out):
        h, w = tex.shape[0], tex.shape[1]
        for i in range(u.shape[0]):
            a = min(max(u[i], 0.0), w - 1.001); b = min(max(v[i], 0.0), h - 1.001)
            x, y = int(a), int(b)
            fx, fy = a - x, b - y
            for c in range(3):
                out[i, c] = (tex[y, x, c] * (1 - fx) + tex[y, x + 1, c] * fx) * (1 - fy) + (tex[y + 1, x, c] * (1 - fx) + tex[y + 1, x + 1, c] * fx) * fy
        return out

    _bilinear_np = bilinear

    def bilinear(tex, u, v):
        return _bil(tex, u, v, np.empty((len(u), 3), np.float32))
except ImportError:
    pass


def globe(lon0, lat0, R):
    X = (xx - W / 2) / R
    Y = (H / 2 - yy) / R
    rho2 = X * X + Y * Y
    m = rho2 <= 1
    out = BG.copy()
    Xm, Ym = X[m], Y[m]
    Z = np.sqrt(1 - rho2[m])
    p0, l0 = math.radians(lat0), math.radians(lon0)
    lat = np.degrees(np.arcsin(np.clip(Z * math.sin(p0) + Ym * math.cos(p0), -1, 1)))
    lon = (np.degrees(l0 + np.arctan2(Xm, Z * math.cos(p0) - Ym * math.sin(p0))) + 180) % 360 - 180
    col = np.empty((len(lon), 3), np.float32)
    done = np.zeros(len(lon), bool)
    for tex, lo0, lo1, la0, la1 in REGIONS:
        s = (~done) & (lon > lo0 + 0.05) & (lon < lo1 - 0.05) & (lat > la0 + 0.05) & (lat < la1 - 0.05)
        if s.any():
            th, tw_ = tex.shape[:2]
            col[s] = bilinear(tex, (lon[s] - lo0) / (lo1 - lo0) * tw_ - 0.5, (la1 - lat[s]) / (la1 - la0) * th - 0.5)
            done |= s
    g = ~done
    gh, gw = GLOBAL.shape[:2]
    col[g] = bilinear(GLOBAL, (lon[g] + 180) / 360 * gw - 0.5, (90 - lat[g]) / 180 * gh - 0.5)
    col *= (0.62 + 0.38 * Z)[:, None]
    out[m] = col
    d = np.sqrt(rho2)
    out += (np.clip(1 - (d - 1) * R / 22, 0, 1) * (d > 1))[..., None] * np.array([70, 120, 210], np.float32) * 0.55
    return Image.fromarray(np.clip(out, 0, 255).astype(np.uint8))


def project(lon, lat, cam, clamp=True):
    lon0, lat0, R = cam
    p0, l0 = math.radians(lat0), math.radians(lon0)
    la, lo = math.radians(lat), math.radians(lon)
    cosc = math.sin(p0) * math.sin(la) + math.cos(p0) * math.cos(la) * math.cos(lo - l0)
    x = R * math.cos(la) * math.sin(lo - l0)
    y = R * (math.cos(p0) * math.sin(la) - math.sin(p0) * math.cos(la) * math.cos(lo - l0))
    if cosc < 0 and clamp:
        n = math.hypot(x, y) or 1
        x, y = x / n * R, y / n * R
    return (W / 2 + x, H / 2 - y)


def rings(code):
    g = COUNTRIES[code]
    polys = g["coordinates"] if g["type"] == "MultiPolygon" else [g["coordinates"]]
    return [p[0] for p in polys]


def area(pts):
    return abs(sum(x0 * y1 - x1 * y0 for (x0, y0), (x1, y1) in zip(pts, pts[1:] + pts[:1]))) / 2


def draw_country(img, code, cam, fl=None, tint=None, alpha=1.0, outline=True):
    if alpha <= 0:
        return
    mask = Image.new("L", (W, H), 0)
    md = ImageDraw.Draw(mask)
    polys = [p for p in ([project(lo, la, cam) for lo, la in r] for r in rings(code)) if len(p) > 2]
    for p in polys:
        md.polygon(p, fill=255)
    if alpha < 1:
        mask = mask.point(lambda v: int(v * alpha))
    if fl:
        f0 = flag(fl)
        main = max(polys, key=area)
        if code == "FR" and cam[0] < -30:                  # mapa centrado en América: la bandera va sobre la Guayana
            main = [project(lo, la, cam) for lo, la in max((r for r in rings(code) if -56 < r[0][0] < -50), key=len)]
        xs, ys = [p[0] for p in main], [p[1] for p in main]
        bx0, by0, bw, bh = min(xs), min(ys), max(xs) - min(xs), max(ys) - min(ys)
        s = max(bw / f0.size[0], bh / f0.size[1])
        f = f0.resize((max(1, int(f0.size[0] * s)), max(1, int(f0.size[1] * s))), Image.LANCZOS)
        layer = Image.new("RGB", (W, H), f0.getpixel((f0.size[0] // 2, f0.size[1] // 2)))
        layer.paste(f, (int(bx0 + bw / 2 - f.size[0] / 2), int(by0 + bh / 2 - f.size[1] / 2)))
        img.paste(layer, (0, 0), mask)
    if tint:
        img.paste(Image.new("RGB", (W, H), tuple(tint)), (0, 0), mask.point(lambda v: int(v * 0.5)))
    if outline:
        d = ImageDraw.Draw(img)
        for p in polys:
            d.line(p + [p[0]], fill=(255, 255, 255), width=4, joint="curve")


def ease(t):
    t = min(max(t, 0), 1)
    return t * t * (3 - 2 * t)


def tw(d, s, f):
    return d.textlength(s, font=f)


def word_starts(text, dur):
    words = text.split()
    total = sum(len(w) + 1 for w in words)
    acc, st = 0, []
    for w in words:
        st.append(acc / total * dur * 0.97)
        acc += len(w) + 1
    return words, st


def caption(img, text, keys, t, dur, y=330):
    words0, st0 = word_starts(text, dur)
    words, st = [], []
    for w, s in zip(words0, st0):   # «20 %», «95 $» van juntos
        if words and w.strip(".,:;") in ("%", "$", "€", "%.", "$."):
            words[-1] += " " + w
        else:
            words.append(w); st.append(s)
    if not words:
        return
    i = max([k for k in range(len(words)) if st[k] <= t] or [0])
    groups = [list(range(k, min(k + 3, len(words)))) for k in range(0, len(words), 3)]
    if len(groups) > 1 and len(groups[-1]) == 1:   # sin palabra suelta al final
        last = groups.pop()
        groups[-1] = groups[-1] + last
    g = next(gr for gr in groups if i in gr)
    g0 = g[0]
    chunk = words[g0:g[-1] + 1]
    d = ImageDraw.Draw(img)
    fs = 72
    while fs > 44 and tw(d, " ".join(chunk), F(fs, "Black")) > W - 100:
        fs -= 4
    f = F(fs, "Black")
    x = (W - tw(d, " ".join(chunk), f)) / 2
    for j, w in enumerate(chunk):
        if g0 + j <= i:
            col = RED if w.strip(".,:;¿?¡!«»") in keys or w in keys else (255, 255, 255)
            d.text((x + 3, y + 5), w, font=f, fill=(0, 0, 0))
            d.text((x, y), w, font=f, fill=col)
        x += tw(d, w + " ", f)


# ---------------- iconos de medio ----------------
def media_icon(d, kind, x, y, s=40, col=(20, 20, 20)):
    if kind == "agency":   # globo con meridianos
        d.ellipse((x, y, x + s, y + s), outline=col, width=4)
        d.ellipse((x + s * 0.3, y, x + s * 0.7, y + s), outline=col, width=3)
        d.line((x, y + s / 2, x + s, y + s / 2), fill=col, width=3)
        d.line((x + s * 0.12, y + s * 0.27, x + s * 0.88, y + s * 0.27), fill=col, width=2)
        d.line((x + s * 0.12, y + s * 0.73, x + s * 0.88, y + s * 0.73), fill=col, width=2)
    elif kind == "paper":  # periódico
        d.rounded_rectangle((x, y + 2, x + s, y + s - 2), 5, outline=col, width=4)
        d.rectangle((x + 7, y + 9, x + s * 0.45, y + s * 0.45), fill=col)
        for k in range(3):
            d.line((x + s * 0.55, y + 11 + k * 7, x + s - 7, y + 11 + k * 7), fill=col, width=3)
        d.line((x + 7, y + s * 0.66, x + s - 7, y + s * 0.66), fill=col, width=3)
        d.line((x + 7, y + s * 0.8, x + s - 7, y + s * 0.8), fill=col, width=3)
    elif kind == "tv":     # pantalla
        d.rounded_rectangle((x, y + 4, x + s, y + s * 0.78), 6, outline=col, width=4)
        d.line((x + s * 0.3, y + s * 0.95, x + s * 0.7, y + s * 0.95), fill=col, width=4)
        d.polygon([(x + s * 0.42, y + s * 0.28), (x + s * 0.42, y + s * 0.56), (x + s * 0.64, y + s * 0.42)], fill=col)
    elif kind == "social": # bocadillo
        d.rounded_rectangle((x, y + 3, x + s, y + s * 0.75), 10, outline=col, width=4)
        d.polygon([(x + s * 0.25, y + s * 0.72), (x + s * 0.2, y + s), (x + s * 0.48, y + s * 0.74)], fill=col)
    elif kind == "data":   # gráfico de barras
        for k, hgt in enumerate([0.4, 0.7, 0.55, 0.95]):
            d.rectangle((x + k * s / 4 + 2, y + s * (1 - hgt), x + (k + 1) * s / 4 - 3, y + s), fill=col)


def wrap(d, s, f, maxw):
    lines, cur = [], []
    for w in s.split():
        if tw(d, " ".join(cur + [w]), f) <= maxw:
            cur.append(w)
        else:
            lines.append(cur); cur = [w]
    lines.append(cur)
    return lines


def news_card(img, c, t, read_t, read_dur, y0=1150):
    """Tarjeta de titular. read_t: segundos desde que la voz empezó a leerlo (para el subrayado)."""
    if t <= 0:
        return
    k = ease(t / 0.35)
    fh = F(50, "Bold")
    dd = ImageDraw.Draw(Image.new("RGB", (1, 1)))
    x0, x1 = 64, W - 64
    lines = wrap(dd, c["headline"], fh, x1 - x0 - 80)
    media = c.get("image")
    mh = 330 if media else 0
    h = 112 + len(lines) * 64 + 52 + mh
    y = y0 + (1 - k) * 300
    if y0 + h > H - 60:
        y -= (y0 + h) - (H - 60)
    card = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(card)
    d.rounded_rectangle((x0 + 6, y + 10, x1 + 6, y + h + 10), 26, fill=(0, 0, 0, 120))
    d.rounded_rectangle((x0, y, x1, y + h), 26, fill=(250, 250, 248, 255))
    media_icon(d, c.get("kind", "agency"), x0 + 34, y + 30, 42, tuple(c.get("color", (20, 20, 20))))
    d.text((x0 + 92, y + 36), c["outlet"].upper(), font=F(32, "Black"), fill=tuple(c.get("color", (20, 20, 20))))
    d.text((x1 - 40 - tw(d, c["date"], F(28, "SemiBold")), y + 40), c["date"], font=F(28, "SemiBold"), fill=(110, 110, 110))
    # subrayado progresivo palabra a palabra mientras la voz lee el titular
    allw = c["headline"].split()
    _, st = word_starts(c["headline"], read_dur) if read_dur else (allw, [1e9] * len(allw))
    n_read = sum(1 for s in st if read_t >= s) if read_dur else 0
    keys = set(k.strip(".,:;«»'\"") for k in c.get("keys", []))
    ty, wi = y + 106, 0
    for ln in lines:
        x = x0 + 40
        for w in ln:
            ww = tw(d, w, fh)
            if wi < n_read:
                d.rectangle((x - 4, ty + 6, x + ww + 6, ty + 60), fill=(255, 236, 160))
            col = (18, 18, 18)
            d.text((x, ty), w, font=fh, fill=col)
            x += ww + tw(d, " ", fh)
            wi += 1
        ty += 64
    d.text((x0 + 40, ty + 8), c.get("note", "Titular · fuente citada"), font=F(24, "Medium"), fill=(130, 130, 130))
    img.paste(card, (0, 0), card)
    if media:
        m = Image.open(os.path.join(BASE, media)).convert("RGB")
        bw, bh = x1 - x0 - 60, mh - 30
        s = max(bw / m.size[0], bh / m.size[1])
        m = m.resize((int(m.size[0] * s), int(m.size[1] * s)), Image.LANCZOS)
        zoom = 1 + 0.06 * min(t / 8, 1)       # zoom lento tipo Ken Burns
        m = m.resize((int(m.size[0] * zoom), int(m.size[1] * zoom)), Image.LANCZOS)
        cx, cy = (m.size[0] - bw) // 2, (m.size[1] - bh) // 2
        m = m.crop((cx, cy, cx + bw, cy + bh))
        my = int(ty + 52)
        img.paste(m, (x0 + 30, my))
        dd = ImageDraw.Draw(img)
        dd.rectangle((x0 + 30, my + bh - 38, x0 + 30 + tw(dd, c.get("credit", ""), F(22, "SemiBold")) + 24, my + bh), fill=(0, 0, 0))
        dd.text((x0 + 42, my + bh - 34), c.get("credit", ""), font=F(22, "SemiBold"), fill=(255, 255, 255))


def photo_card(img, c, t, y0=1080):
    """Foto grande de la noticia (type 'photo'): image, credit, opcional label. Entra deslizando y hace zoom lento."""
    if t <= 0:
        return
    k = ease(t / 0.35)
    x0, x1 = 54, W - 54
    bw, bh = x1 - x0, int(c.get("h", 640))
    y = int(y0 + (1 - k) * 260)
    if y + bh > H - 70:
        y = H - 70 - bh
    m = _PHOTO_CACHE.get(c["image"])
    if m is None:
        m = _PHOTO_CACHE[c["image"]] = Image.open(os.path.join(BASE, c["image"])).convert("RGB")
    z = 1.0 + 0.10 * min(t / 6, 1)                      # zoom lento tipo Ken Burns
    s = max(bw / m.size[0], bh / m.size[1]) * z
    mm = m.resize((int(m.size[0] * s) + 1, int(m.size[1] * s) + 1), Image.BILINEAR)
    pan = c.get("pan", 0.5)
    cx = int((mm.size[0] - bw) * (pan if c.get("dir", 1) > 0 else 1 - pan) * (0.6 + 0.4 * min(t / 6, 1)))
    cy = int((mm.size[1] - bh) * c.get("focus_y", 0.4))
    mm = mm.crop((cx, cy, cx + bw, cy + bh))
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle((x0 + 8, y + 12, x1 + 8, y + bh + 12), 28, fill=(0, 0, 0, 130))
    img.paste(sh, (0, 0), sh)
    mask = Image.new("L", (bw, bh), 0)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, bw - 1, bh - 1), 28, fill=int(255 * min(1, t / 0.2)))
    img.paste(mm, (x0, y), mask)
    d = ImageDraw.Draw(img)
    if c.get("label"):
        lab = c["label"].upper()
        maxw = bw - 100
        for fs in (40, 36, 32):
            fl = F(fs, "Black")
            lines = [" ".join(l) for l in wrap(d, lab, fl, maxw)]
            if len(lines) <= 2:
                break
        lh = fs + 14
        boxw = max(tw(d, l, fl) for l in lines) + 44
        bx0 = (x0 + x1) / 2 - boxw / 2
        d.rounded_rectangle((bx0, y + 24, bx0 + boxw, y + 24 + lh * len(lines) + 22), 14, fill=LABEL_BG)
        for i, l in enumerate(lines):
            d.text(((x0 + x1) / 2 - tw(d, l, fl) / 2, y + 34 + i * lh), l, font=fl, fill=LABEL_FG)
    cr = c.get("credit", "")
    if cr:
        fc = F(24, "SemiBold")
        d.rectangle((x0 + 20, y + bh - 50, x0 + 20 + tw(d, cr, fc) + 28, y + bh - 14), fill=(0, 0, 0))
        d.text((x0 + 34, y + bh - 46), cr, font=fc, fill=(255, 255, 255))


def stat_card(img, c, t, y0=1150):
    if t <= 0:
        return
    k = ease(t / 0.35)
    y = y0 + (1 - k) * 300
    card = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(card)
    x0, x1 = 64, W - 64
    rows = c["rows"]
    h = 120 + 96 * len(rows) + 40
    d.rounded_rectangle((x0 + 6, y + 10, x1 + 6, y + h + 10), 26, fill=(0, 0, 0, 120))
    d.rounded_rectangle((x0, y, x1, y + h), 26, fill=(250, 250, 248, 255))
    media_icon(d, "data", x0 + 34, y + 30, 40)
    d.text((x0 + 92, y + 36), c["title"].upper(), font=F(32, "Black"), fill=(20, 20, 20))
    ry = y + 110
    for i, (big, label) in enumerate(rows):
        kk = ease((t - 0.25 - i * 0.35) / 0.4)
        if kk > 0:
            d.text((x0 + 40, ry), big, font=F(72, "Black"), fill=(25, 80, 180) + (int(255 * kk),))
            d.text((x0 + 60 + tw(d, big, F(72, "Black")), ry + 24), label, font=F(34, "SemiBold"), fill=(40, 40, 40, int(255 * kk)))
        ry += 96
    d.text((x0 + 40, ry + 4), c.get("note", ""), font=F(24, "Medium"), fill=(130, 130, 130))
    img.paste(card, (0, 0), card)


def seats_card(img, t, y0=1150):
    if t <= 0:
        return
    k = ease(t / 0.35)
    y = y0 + (1 - k) * 300
    card = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(card)
    x0, x1 = 64, W - 64
    d.rounded_rectangle((x0 + 6, y + 10, x1 + 6, y + 430), 26, fill=(0, 0, 0, 120))
    d.rounded_rectangle((x0, y, x1, y + 420), 26, fill=(250, 250, 248, 255))
    media_icon(d, "data", x0 + 34, y + 30, 40)
    d.text((x0 + 92, y + 36), "ELECCIONES 29N · 99,99 %", font=F(32, "Black"), fill=(20, 20, 20))
    bx0, bx1, by = x0 + 40, x1 - 40, y + 140
    grow = ease((t - 0.2) / 1.0)
    x = bx0
    for n, col in [(132, (30, 110, 200)), (52, (90, 170, 60)), (50, (170, 170, 170)), (116, (215, 40, 40))]:
        w = (bx1 - bx0) * n / 350 * grow
        d.rectangle((x, by, x + w, by + 70), fill=col)
        x += w
    mx = bx0 + (bx1 - bx0) * 176 / 350
    d.line((mx, by - 14, mx, by + 84), fill=(20, 20, 20), width=4)
    d.text((mx - 80, by - 54), "Mayoría: 176", font=F(26, "Bold"), fill=(20, 20, 20))
    ly = by + 105
    for name, n, col in [("PP", 132, (30, 110, 200)), ("PSOE", 116, (215, 40, 40)), ("Vox", 52, (90, 170, 60))]:
        d.rectangle((bx0, ly + 10, bx0 + 26, ly + 36), fill=col)
        d.text((bx0 + 40, ly), name, font=F(40, "Bold"), fill=(20, 20, 20))
        d.text((bx0 + 200, ly), f"{n} escaños", font=F(40, "Medium"), fill=(60, 60, 60))
        ly += 54
    d.text((bx0 + 540, by + 112), "PP + Vox", font=F(34, "Bold"), fill=(20, 20, 20))
    d.text((bx0 + 540, by + 152), "184", font=F(88, "Black"), fill=RED)
    img.paste(card, (0, 0), card)


def quote_bar(img, text, who, t, y=1020):
    if t <= 0:
        return
    k = ease(t / 0.3)
    d = ImageDraw.Draw(img)
    f = F(34, "Black")
    lines = wrap(d, "«" + text.upper() + "»", f, W - 200)
    h = 30 + 44 * len(lines) + 40
    w = W - 120
    x0 = 60 + (1 - k) * -W
    d.rectangle((x0, y, x0 + w, y + h), fill=(200, 24, 32))
    ty = y + 18
    for ln in lines:
        s = " ".join(ln)
        d.text((x0 + (w - tw(d, s, f)) / 2, ty), s, font=f, fill=(255, 255, 255))
        ty += 44
    fs = F(24, "SemiBold")
    d.text((x0 + (w - tw(d, "— " + who, fs)) / 2, ty + 2), "— " + who, font=fs, fill=(255, 220, 220))


def person_photo(name, photo=None):
    """Foto del líder: campo 'photo' del spec o media/people/<nombre_sin_tildes>.jpg/.png."""
    import unicodedata
    if photo:
        p = os.path.join(BASE, photo)
        return p if os.path.exists(p) else None
    slug = unicodedata.normalize("NFKD", name.lower()).encode("ascii", "ignore").decode().replace(" ", "_").replace("-", "_")
    for ext in (".jpg", ".jpeg", ".png", ".webp"):
        p = os.path.join(BASE, "media", "people", slug + ext)
        if os.path.exists(p):
            return p
    return None


_PHOTO_CACHE = {}


def person_tag(img, xy, name, role, t, photo=None):
    if t <= 0:
        return
    k = ease(t / 0.3)
    d = ImageDraw.Draw(img)
    x, y = xy
    r = int(62 * k)
    d.ellipse((x - r - 6, y - r - 6, x + r + 6, y + r + 6), fill=(255, 255, 255))
    pp = person_photo(name, photo)
    if pp and r > 2:
        if pp not in _PHOTO_CACHE:
            _PHOTO_CACHE[pp] = Image.open(pp).convert("RGB")
        m = _PHOTO_CACHE[pp]
        sq = min(m.size)
        m = m.crop(((m.size[0] - sq) // 2, 0 if m.size[1] > m.size[0] else (m.size[1] - sq) // 2,
                    (m.size[0] - sq) // 2 + sq, (0 if m.size[1] > m.size[0] else (m.size[1] - sq) // 2) + sq))
        m = m.resize((2 * r, 2 * r), Image.LANCZOS)
        mask = Image.new("L", (2 * r, 2 * r), 0)
        ImageDraw.Draw(mask).ellipse((0, 0, 2 * r - 1, 2 * r - 1), fill=255)
        img.paste(m, (x - r, y - r), mask)
        d = ImageDraw.Draw(img)
    else:
        d.ellipse((x - r, y - r, x + r, y + r), fill=(40, 45, 60))
        ini = (name.split()[0][0] + name.split()[-1][0]).upper()
        fi = F(int(46 * k) + 1, "Black")
        d.text((x - tw(d, ini, fi) / 2, y - 28 * k), ini, font=fi, fill=(255, 255, 255))
    if k > 0.6:
        fn, fr = F(30, "Black"), F(24, "SemiBold")
        w1, w2 = tw(d, name.upper(), fn), tw(d, role.upper(), fr)
        bw = max(w1, w2) + 40
        bx = min(max(x, 30 + bw / 2), W - 30 - bw / 2)
        d.rounded_rectangle((bx - bw / 2, y + 76, bx + bw / 2, y + 156), 12, fill=(15, 15, 15))
        d.text((bx - w1 / 2, y + 84), name.upper(), font=fn, fill=(255, 255, 255))
        d.text((bx - w2 / 2, y + 122), role.upper(), font=fr, fill=(220, 220, 220))


def pin(img, xy, label, sub=None, t=1.0, izq=False):
    if t <= 0:
        return
    d = ImageDraw.Draw(img)
    x, y = xy
    pr = 13 + 26 * (t % 1.2) / 1.2      # pulso
    a = int(255 * (1 - (t % 1.2) / 1.2))
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(ov).ellipse((x - pr, y - pr, x + pr, y + pr), outline=(255, 60, 60, a), width=4)
    img.paste(ov, (0, 0), ov)
    d.ellipse((x - 13, y - 13, x + 13, y + 13), fill=(255, 255, 255))
    d.ellipse((x - 7, y - 7, x + 7, y + 7), fill=RED)
    f = F(30, "Black")
    w = tw(d, label, f)
    lx = x + 24 if not izq and x + 24 + w + 28 < W - 20 else x - 24 - w - 28
    lx = min(max(lx, 20), W - 20 - w - 28)
    d.rounded_rectangle((lx, y - 26, lx + w + 28, y + 22), 10, fill=(15, 15, 15))
    d.text((lx + 14, y - 22), label, font=f, fill=(255, 255, 255))
    if sub:
        fs = F(24, "SemiBold")
        sw = tw(d, sub, fs)
        sx = lx if lx > x else lx + w + 28 - sw - 24
        sx = min(max(sx, 20), W - 20 - sw - 24)
        d.rounded_rectangle((sx, y + 28, sx + sw + 24, y + 62), 8, fill=(255, 255, 255))
        d.text((sx + 12, y + 31), sub, font=fs, fill=(20, 20, 20))


def arc_path(a, b, cam, n=60, lift=0.25):
    pa, pb = project(*a, cam), project(*b, cam)
    mx, my = (pa[0] + pb[0]) / 2, (pa[1] + pb[1]) / 2
    dx, dy = pb[0] - pa[0], pb[1] - pa[1]
    L = math.hypot(dx, dy) or 1
    cx, cy = mx, my - L * lift
    pts = []
    for i in range(n + 1):
        u = i / n
        pts.append(((1 - u) ** 2 * pa[0] + 2 * (1 - u) * u * cx + u * u * pb[0], (1 - u) ** 2 * pa[1] + 2 * (1 - u) * u * cy + u * u * pb[1]))
    return pts


def missile(img, a, b, cam, t, dur=1.4, color=(255, 70, 50)):
    if t <= 0:
        return
    pts = arc_path(a, b, cam)
    u = min(t / dur, 1)
    k = int(u * (len(pts) - 1))
    d = ImageDraw.Draw(img)
    d.line(pts[:k + 1], fill=color, width=6, joint="curve")
    hx, hy = pts[k]
    d.ellipse((hx - 9, hy - 9, hx + 9, hy + 9), fill=(255, 240, 200))
    if u >= 1:  # impacto
        e = (t - dur) % 1.0
        r = 14 + 50 * e
        ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        ImageDraw.Draw(ov).ellipse((hx - r, hy - r, hx + r, hy + r), outline=(255, 120, 40, int(255 * (1 - e))), width=7)
        img.paste(ov, (0, 0), ov)


def polyline_draw(img, pts_ll, cam, t, dur=1.5, color=(255, 40, 40), width=7, dash=False):
    if t <= 0:
        return
    pts = [project(lo, la, cam) for lo, la in pts_ll]
    seg = [0]
    for p, q in zip(pts, pts[1:]):
        seg.append(seg[-1] + math.hypot(q[0] - p[0], q[1] - p[1]))
    total = seg[-1] * min(t / dur, 1)
    out = [pts[0]]
    for i in range(1, len(pts)):
        if seg[i] <= total:
            out.append(pts[i])
        else:
            r = (total - seg[i - 1]) / max(seg[i] - seg[i - 1], 1e-6)
            out.append((pts[i - 1][0] + (pts[i][0] - pts[i - 1][0]) * r, pts[i - 1][1] + (pts[i][1] - pts[i - 1][1]) * r))
            break
    d = ImageDraw.Draw(img)
    d.line(out, fill=(0, 0, 0), width=width + 4, joint="curve")
    d.line(out, fill=color, width=width, joint="curve")


def tankers(img, cam, t, hits=3):
    """Petroleros cruzando Ormuz; algunos reciben impactos."""
    d = ImageDraw.Draw(img)
    route = [(52.0, 26.3), (54.5, 26.2), (56.2, 26.55), (57.0, 25.9), (58.5, 25.1)]
    for i in range(5):
        u = ((t * 0.07 + i * 0.2) % 1.0)
        idx = u * (len(route) - 1)
        j = int(idx); r = idx - j
        lo = route[j][0] + (route[j + 1][0] - route[j][0]) * r
        la = route[j][1] + (route[j + 1][1] - route[j][1]) * r + (0.12 if i % 2 else -0.12)
        x, y = project(lo, la, cam)
        d.polygon([(x - 22, y - 7), (x + 16, y - 7), (x + 26, y), (x + 16, y + 7), (x - 22, y + 7)], fill=(30, 30, 30), outline=(255, 255, 255))
        if i < hits and (t + i * 0.7) % 2.4 < 0.9:
            e = ((t + i * 0.7) % 2.4) / 0.9
            rr = 10 + 40 * e
            ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            od = ImageDraw.Draw(ov)
            od.ellipse((x - rr, y - rr, x + rr, y + rr), fill=(255, 110, 20, int(180 * (1 - e))))
            img.paste(ov, (0, 0), ov)


def drones(img, a, b, cam, t, n=6, dur=3.0):
    if t <= 0:
        return
    d = ImageDraw.Draw(img)
    pa, pb = project(*a, cam), project(*b, cam)
    for i in range(n):
        u = ((t / dur) + i / n) % 1.0
        off = (i - n / 2) * 14
        x = pa[0] + (pb[0] - pa[0]) * u + off
        y = pa[1] + (pb[1] - pa[1]) * u - off * 0.5
        d.polygon([(x, y - 9), (x + 9, y), (x, y + 9), (x - 9, y)], fill=(255, 230, 0), outline=(0, 0, 0))


def pill(img, text, color=RED, y=480):
    d = ImageDraw.Draw(img)
    fs = 40
    while fs > 26 and tw(d, text, F(fs, "Black")) > W - 160:
        fs -= 2
    f = F(fs, "Black")
    w = tw(d, text, f)
    x = (W - w) / 2 - 30
    d.rounded_rectangle((x, y, x + w + 60, y + 70), 35, fill=color)
    d.text((x + 30, y + 10), text, font=f, fill=(255, 255, 255))


def flag_badge(img, code, xy, w=140):
    f = flag(code).resize((w, int(w * 0.75)), Image.LANCZOS)
    x, y = int(xy[0]), int(xy[1])
    ImageDraw.Draw(img).rectangle((x - 5, y - 5, x + w + 5, y + int(w * 0.75) + 5), fill=(255, 255, 255))
    img.paste(f, (x, y))


BRAND = os.environ.get("REEL_BRAND", "G24")   # nombre del canal (el spec puede cambiarlo con "brand")


def brand(img, sub, name=None):
    global _LOGO
    d = ImageDraw.Draw(img)
    if name is None and os.path.exists(A("logo_g24.png")):   # logo A de G24: la G es el globo
        if "_LOGO" not in globals():
            lg = Image.open(A("logo_g24.png")).convert("RGBA")
            _LOGO = lg.resize((int(lg.width * 84 / lg.height), 84), Image.LANCZOS)
        img.paste(_LOGO, (48, 70), _LOGO)
        d.text((56, 166), sub, font=F(24, "Medium"), fill=(205, 205, 205))
        return
    d.text((60, 90), (name or BRAND).upper(), font=F(30, "Black"), fill=(255, 255, 255))
    d.text((60, 128), sub, font=F(24, "Medium"), fill=(205, 205, 205))


# ---------------- guion, voz y tiempos ----------------
class Video:
    def __init__(self, spec_path):
        self.spec = json.load(open(spec_path))
        self.name = self.spec["name"]
        self.dir = os.path.join(BASE, "v3", self.name)
        os.makedirs(self.dir, exist_ok=True)
        self.lines = {}
        for s in self.spec["stories"]:
            for l in s["lines"]:
                self.lines[l["id"]] = l
        tp = os.path.join(self.dir, "timing.json")
        if os.path.exists(tp):
            self.dur = json.load(open(tp))
            self.layout()

    def tts(self):
        import soundfile as sf
        vdir = os.path.join(self.dir, "voz")   # mp3 de ElevenLabs por línea: voz/<id>.mp3
        k = None
        dur = {}
        for lid, l in self.lines.items():
            mp3 = os.path.join(vdir, f"{lid}.mp3")
            if os.path.exists(mp3):
                sr = 24000
                raw = subprocess.run(["ffmpeg", "-v", "error", "-i", mp3, "-af", f"atempo={self.spec.get('tempo', 1.0)}",
                                      "-ac", "1", "-ar", str(sr), "-f", "f32le", "-"], capture_output=True, check=True).stdout
                a = np.frombuffer(raw, np.float32)
            else:
                if k is None:
                    from kokoro_onnx import Kokoro
                    k = Kokoro(A("kokoro.onnx"), A("voices.bin"))
                a, sr = k.create(l.get("say", l["text"]), voice="em_alex", speed=self.spec.get("speed", 1.2), lang="es")
            a = trim_silence(np.asarray(a, np.float32), sr)
            sf.write(os.path.join(self.dir, f"{lid}.wav"), a, sr)
            dur[lid] = round(len(a) / sr, 3)
        json.dump(dur, open(os.path.join(self.dir, "timing.json"), "w"))
        self.dur = dur
        self.layout()

    def layout(self):
        t = 0.0
        for s in self.spec["stories"]:
            s["t0"] = t
            t += s.get("lead", 0.25)
            s["timed"] = []
            for l in s["lines"]:
                s["timed"].append((l["id"], t, self.dur[l["id"]]))
                l["_t"], l["_d"] = t, self.dur[l["id"]]
                t += self.dur[l["id"]] + GAP
            t += s.get("tail", 0.1)
            s["t1"] = t
        self.total = t

    def drift_end(self, i):
        s = self.spec["stories"][i]
        lon, lat, R = s["cam"]
        de = s.get("drift", [2.6, 0.35, 1.16])
        return (lon + de[0], lat + de[1], R * de[2])

    def cam(self, t):
        st = self.spec["stories"]
        for i, s in enumerate(st):
            if t < s["t1"] or i == len(st) - 1:
                break
        s = st[i]
        tl = t - s["t0"]
        start, end = tuple(s["cam"]), self.drift_end(i)
        if i == 0:
            k = 1 - (1 - min(tl / (s["t1"] - s["t0"]), 1)) ** 2
            return tuple(a + (b - a) * k for a, b in zip(start, end))
        prev = self.drift_end(i - 1)
        if tl < FLY:
            k = ease(tl / FLY)
            dlon = ((start[0] - prev[0] + 180) % 360) - 180
            lon = prev[0] + dlon * k
            lat = prev[1] + (start[1] - prev[1]) * k
            dist = math.hypot(dlon, start[1] - prev[1])
            dip = min(0.6, dist / 40)
            R = math.exp(math.log(prev[2]) + (math.log(start[2]) - math.log(prev[2])) * k) * (1 - dip * math.sin(math.pi * k))
            return (lon, lat, R)
        k = (tl - FLY) / max(s["t1"] - s["t0"] - FLY, 0.01)
        return tuple(a + (b - a) * k for a, b in zip(start, end))

    def at(self, s, ref):
        """Tiempo absoluto de un evento: {'line': id, 'off': x} o número (desde el inicio de la historia)."""
        if isinstance(ref, dict):
            return self.lines[ref["line"]]["_t"] + ref.get("off", 0)
        return s["t0"] + float(ref)

    def frame(self, t):
        c = self.cam(t)
        img = globe(*c)
        st = self.spec["stories"]
        s = next((x for x in st if x["t0"] <= t < x["t1"]), st[-1])
        tl = t - s["t0"]
        el = s.get("elements", {})
        for cc in el.get("countries", []):
            a0 = self.at(s, cc.get("at", 1.0))
            draw_country(img, cc["code"], c, cc.get("flag"), cc.get("tint"), min(1, max(0, (t - a0) / 0.4)), cc.get("outline", True))
        for fl in el.get("frontlines", []):
            polyline_draw(img, fl["pts"], c, t - self.at(s, fl["at"]), fl.get("dur", 1.5), tuple(fl.get("color", (255, 40, 40))), fl.get("width", 7))
        if el.get("tankers"):
            tankers(img, c, t - s["t0"])
        for dr in el.get("drones", []):
            drones(img, dr["from"], dr["to"], c, t - self.at(s, dr["at"]))
        for m in el.get("missiles", []):
            missile(img, m["from"], m["to"], c, t - self.at(s, m["at"]), m.get("dur", 1.4))
        for p in el.get("pins", []):
            ta = t - self.at(s, p.get("at", 1.2))
            if ta > 0:
                pin(img, project(p["lon"], p["lat"], c), p["label"], p.get("sub"), ta)
        if el.get("pill") and tl > 0.4:
            pill(img, el["pill"])
        for fb in el.get("flags", []):
            if t > self.at(s, fb.get("at", 1.5)):
                flag_badge(img, fb["code"], fb["xy"])
        for pt in el.get("people", []):
            person_tag(img, tuple(pt.get("xy", (W - 230, 720))), pt["name"], pt["role"], t - self.at(s, pt["at"]), pt.get("photo"))
        for q in el.get("quotes", []):
            qa = self.at(s, q["at"])
            if t < self.at(s, q.get("until", 999)) if "until" in q else True:
                quote_bar(img, q["text"], q["who"], t - qa, q.get("y", 1010))
        cards = el.get("cards", [])
        active = None
        for cd in cards:
            if t >= self.at(s, cd["at"]):
                active = cd
        if active:
            ct = t - self.at(s, active["at"])
            if active["type"] == "news":
                rl = active.get("reads")
                rt = t - self.lines[rl]["_t"] if rl else 0
                rd = self.lines[rl]["_d"] if rl else 0
                news_card(img, active, ct, rt, rd)
            elif active["type"] == "photo":
                photo_card(img, active, ct)
            elif active["type"] == "stat":
                stat_card(img, active, ct)
            elif active["type"] == "seats":
                seats_card(img, ct)
        # portada / cierre
        title_on = s.get("title") and tl < s.get("title_until", 1e9)
        if title_on:
            d = ImageDraw.Draw(img)
            k = ease((tl - 0.05) / 0.4) * (1 - ease((tl - s.get("title_until", 1e9) + 0.35) / 0.35))
            y = 640
            for txt, size, col in s["title"]:
                f = F(size, "Black")
                w = tw(d, txt, f)
                d.text(((W - w) / 2 + 4, y + 6 + (1 - k) * 30), txt, font=f, fill=(0, 0, 0))
                d.text(((W - w) / 2, y + (1 - k) * 30), txt, font=f, fill=tuple(col))
                y += size * 1.12
            d.line((W / 2 - 330 * k, y + 20, W / 2 + 330 * k, y + 20), fill=RED, width=6)
        for lid, ts, dur in s["timed"]:
            lt = t - ts
            l = self.lines[lid]
            if 0 <= lt <= dur + GAP and not l.get("nocap") and not title_on:
                caption(img, l.get("caption", l["text"]), set(l.get("keys", [])), lt, dur)
        brand(img, self.spec.get("brand_sub", "Geopolítica"), self.spec.get("brand"))
        return img

    def audio(self):
        import soundfile as sf
        SR = 48000
        n = int(self.total * SR) + SR
        voice = np.zeros(n, np.float32)
        for s in self.spec["stories"]:
            for lid, ts, d in s["timed"]:
                a, sr = sf.read(os.path.join(self.dir, f"{lid}.wav"))
                a = np.interp(np.arange(0, len(a) * SR / sr) * sr / SR, np.arange(len(a)), a).astype(np.float32)
                i = int(ts * SR)
                voice[i:i + len(a)] += a[:n - i]
        voice = voice[:int(self.total * SR)]
        n = len(voice)
        voice /= np.abs(voice).max()
        t = np.arange(n) / SR
        rng = np.random.default_rng(3)
        pad = sum(np.sin(2 * np.pi * f * t + 0.5 * np.sin(2 * np.pi * 0.13 * t * (j + 1))) for j, f in enumerate([110, 130.8, 164.8])) / 3
        music = 0.6 * pad * (0.55 + 0.45 * np.sin(2 * np.pi * t * (110 / 60) / 2) ** 2)
        kick = np.zeros(n)
        for kb in np.arange(0, self.total, 60 / 110):
            i = int(kb * SR); L = int(0.18 * SR); e = np.exp(-np.arange(L) / SR * 22)
            fr = np.linspace(90, 45, L)
            kick[i:i + L] += (np.sin(2 * np.pi * np.cumsum(fr) / SR) * e)[:n - i]
        whoosh = np.zeros(n)
        for s in self.spec["stories"][1:]:
            i = int(s["t0"] * SR); L = int(1.4 * SR)
            x = rng.normal(0, 1, L)
            X = np.fft.rfft(x); X *= np.exp(-(np.fft.rfftfreq(L, 1 / SR) / 1500) ** 2); x = np.fft.irfft(X, L)
            whoosh[i:i + L] += (x / np.abs(x).max() * np.sin(np.pi * np.arange(L) / L) ** 2)[:n - i]
        music = 0.10 * music + 0.16 * kick + 0.22 * whoosh
        music *= np.clip(np.minimum(t / 0.6, (self.total - t) / 1.2), 0, 1)
        k = int(0.25 * SR)                                # media móvil con suma acumulada (la convolución tardaba más de un minuto)
        c = np.concatenate([[0.0], np.cumsum(np.abs(voice), dtype=np.float64)])
        i = np.arange(len(voice)) + (k - 1) // 2 + 1
        env = (c[np.clip(i, 0, len(voice))] - c[np.clip(i - k, 0, len(voice))]) / k
        mix = voice * 0.9 + music * (1 - 0.45 * np.clip(env / 0.05, 0, 1))
        mix /= np.abs(mix).max() / 0.9
        p = os.path.join(self.dir, "mix.wav")
        sf.write(p, np.stack([mix, mix], 1), SR)
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", p, "-af", "loudnorm=I=-14:TP=-1.5:LRA=9", "-ar", "48000", os.path.join(self.dir, "mix_norm.wav")], check=True)

    def render_part(self, part, parts):
        N = round(self.total * FPS)
        a, b = N * part // parts, N * (part + 1) // parts
        out = os.path.join(self.dir, f"part{part}.mp4")
        tmp = out.replace(".mp4", ".tmp.mp4")
        p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                              "-c:v", "libx264", "-preset", "veryfast", "-crf", os.environ.get("G24_CRF", "22"), "-pix_fmt", "yuv420p", tmp], stdin=subprocess.PIPE)
        for f in range(a, b):
            p.stdin.write(self.frame(f / FPS).tobytes())
        p.stdin.close()
        if p.wait() == 0:
            os.replace(tmp, out)

    def final(self, parts):
        lst = os.path.join(self.dir, "list.txt")
        open(lst, "w").write("".join(f"file 'part{i}.mp4'\n" for i in range(parts)))
        mudo = os.path.join(self.dir, "mudo.mp4")
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", mudo], check=True)
        out = os.path.join(BASE, "v3", f"{self.name}.mp4")
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", mudo, "-i", os.path.join(self.dir, "mix_norm.wav"), "-map", "0:v", "-map", "1:a",
                        "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", out], check=True)
        return out


def trim_silence(a, sr, thr=0.012, keep=0.07):
    """Recorta silencios al principio y al final, y acorta pausas internas largas."""
    env = np.convolve(np.abs(a), np.ones(int(0.01 * sr)) / int(0.01 * sr), mode="same")
    loud = env > thr
    if not loud.any():
        return a
    i0 = max(0, np.argmax(loud) - int(0.02 * sr)); i1 = min(len(a), len(a) - np.argmax(loud[::-1]) + int(0.04 * sr))
    a, loud = a[i0:i1], loud[i0:i1]
    out, i, maxgap = [], 0, int(keep * sr)
    while i < len(a):
        if not loud[i]:
            j = i
            while j < len(a) and not loud[j]:
                j += 1
            seg = a[i:j]
            if len(seg) > maxgap * 2:
                seg = np.concatenate([seg[:maxgap], seg[-maxgap:]])
            out.append(seg); i = j
        else:
            j = i
            while j < len(a) and loud[j]:
                j += 1
            out.append(a[i:j]); i = j
    return np.concatenate(out)


if __name__ == "__main__":
    v = Video(sys.argv[1])
    cmd = sys.argv[2]
    if cmd == "lines":   # textos a locutar, uno por línea: id + texto
        for lid, l in v.lines.items():
            print(json.dumps({"id": lid, "text": l.get("say", l["text"])}, ensure_ascii=False))
    elif cmd == "audio":
        v.tts(); v.audio(); print(v.name, "total", round(v.total, 2))
        for s in v.spec["stories"]:
            print(" ", s.get("id", ""), round(s["t0"], 2), round(s["t1"], 2))
    elif cmd == "still":
        ims = [v.frame(float(x)).resize((360, 640)) for x in sys.argv[3:]]
        c = Image.new("RGB", (360 * len(ims), 640))
        for i, im in enumerate(ims):
            c.paste(im, (i * 360, 0))
        c.save(os.path.join(v.dir, "contact.jpg"), quality=88)
    elif cmd == "part":
        v.render_part(int(sys.argv[3]), int(sys.argv[4]))
    elif cmd == "final":
        print(v.final(int(sys.argv[3])))
