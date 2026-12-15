"""Motor v5 — G24 al estilo Motion Media.

Sobre engine4 (voz, tiempos, render) cambia el aspecto para copiar el formato de @motionmedialabs:
  - globo de satélite claro, centrado más arriba (el mapa ocupa la mitad de arriba)
  - bandos: Rusia y aliados en rojo, OTAN/UE en azul ("bloc": true en la noticia)
  - subtítulo de una línea, palabra a palabra: dicha en blanco, la que viene en gris, clave en rojo
  - titular fijo toda la noticia (letra con serifa, subrayado rosa que avanza al leerlo)
  - debajo, ventana de vídeo/foto/caras que cambia cada 2-4 s ("media" en la noticia):
      {"clip": "media/clips/x.mp4", "ss": 2, "label": "KREMLIN, MOSCÚ", "src": "KREMLIN.RU"}
      {"image": "media/x.jpg", "label": "...", "src": "..."}
      {"faces": [{"name": "Vladimir Putin", "role": "Presidente de Rusia", "flag": "ru", "photo"?: "...", "quote"?: "..."}]}
  - tarjeta final de 1,3 s con el logo y «Seguir»
Uso: igual que engine4 (lines, audio, check, sheet, still, part, final, post).
"""
import json, math, os, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

import engine3 as e3
import engine4 as e4
from engine3 import W, H, FPS, F, RED, tw, ease, wrap

CY = 640                     # centro del globo en pantalla (más arriba que en v4)
END = 1.3                    # tarjeta final
HANDLE = "@geo24.news"
BLUE = (40, 95, 215)
REDT = (200, 20, 20)
PINK = (255, 168, 186)
GREY = (175, 175, 175)
SERIF = os.path.join(e3.BASE, "assets", "PlayfairDisplay.ttf")
MONO = "/usr/share/fonts/truetype/jetbrains-mono/JetBrainsMono-Medium.ttf"
_fc = {}


def FS(size, weight="Bold"):
    k = (size, weight)
    if k not in _fc:
        f = ImageFont.truetype(SERIF, size)
        f.set_variation_by_name(weight)
        _fc[k] = f
    return _fc[k]


def FM(size):
    k = ("mono", size)
    if k not in _fc:
        try:
            _fc[k] = ImageFont.truetype(MONO, size)
        except OSError:
            _fc[k] = F(size, "Medium")
    return _fc[k]


# OTAN + UE (Europa) y Rusia + aliados
NATO = ["AL", "AT", "BE", "BG", "CZ", "DE", "DK", "EE", "ES", "FI", "FR", "GB", "GR", "HR", "HU", "IE", "IS", "IT", "LT",
        "LU", "LV", "ME", "MK", "NL", "NO", "PL", "PT", "RO", "SE", "SI", "SK", "CY", "MT", "UA", "MD"]
RUSSIA = ["RU", "BY"]

# ---------------- globo claro y más arriba ----------------
S = e4.S
w2, h2 = e4.w2, e4.h2
yy2, xx2 = e4.yy2, e4.xx2
_r = np.hypot((xx2 - W / 2) / (W / 2), (yy2 - H / 2) / (H / 2))
VIGN = (1 - 0.35 * np.clip((_r - 0.6) / 0.8, 0, 1) ** 1.6)[..., None].astype(np.float32)


def globe5(lon0, lat0, R):
    X = (xx2 - W / 2) / R
    Y = (CY - yy2) / R
    rho2 = X * X + Y * Y
    m = rho2 <= 1
    out = e4.BG2.copy()
    Xm, Ym = X[m], Y[m]
    Z = np.sqrt(1 - rho2[m])
    p0, l0 = math.radians(lat0), math.radians(lon0)
    lat = np.degrees(np.arcsin(np.clip(Z * math.sin(p0) + Ym * math.cos(p0), -1, 1)))
    lon = (np.degrees(l0 + np.arctan2(Xm, Z * math.cos(p0) - Ym * math.sin(p0))) + 180) % 360 - 180
    col = np.empty((len(lon), 3), np.float32)
    done = np.zeros(len(lon), bool)
    for tex, lo0, lo1, la0, la1 in e3.REGIONS:
        s = (~done) & (lon > lo0 + 0.05) & (lon < lo1 - 0.05) & (lat > la0 + 0.05) & (lat < la1 - 0.05)
        if s.any():
            th, tw_ = tex.shape[:2]
            col[s] = e3.bilinear(tex, (lon[s] - lo0) / (lo1 - lo0) * tw_ - 0.5, (la1 - lat[s]) / (la1 - la0) * th - 0.5)
            done |= s
    g = ~done
    gh, gw = e3.GLOBAL.shape[:2]
    col[g] = e3.bilinear(e3.GLOBAL, (lon[g] + 180) / 360 * gw - 0.5, (90 - lat[g]) / 180 * gh - 0.5)
    lum = col.mean(1, keepdims=True)
    col = lum + (col - lum) * 1.18                       # algo más de color, como su satélite
    col *= (0.80 + 0.20 * Z)[:, None] * 1.02
    out[m] = col
    d = np.sqrt(rho2)
    out += (np.clip(1 - (d - 1) * R / 26, 0, 1) * (d > 1))[..., None] * np.array([70, 120, 210], np.float32) * 0.5
    out *= VIGN
    return Image.fromarray(np.clip(out, 0, 255).astype(np.uint8)).resize((W, H), Image.BILINEAR)


def project5(lon, lat, cam, clamp=True):
    x, y = _proj(lon, lat, cam, clamp)
    return (x, y - H / 2 + CY)


_proj = e3.project
e3.project = project5
e4.project = project5
e3.globe = globe5


def unproject5(x, y, cam):
    return _unproj(x, y - CY + H / 2, cam)


_unproj = e4.unproject
e4.unproject = unproject5


def bloc_layer(img, cam, codes, color, alpha):
    """Tiñe de golpe un grupo de países (una sola máscara: rápido)."""
    if alpha <= 0:
        return
    mask = Image.new("L", (W, H), 0)
    md = ImageDraw.Draw(mask)
    lines = []
    for code in codes:
        if code not in e3.COUNTRIES:
            continue
        for r in e3.rings(code):
            pts = []
            vis = False
            for lo, la in r:
                p = project5(lo, la, cam)
                pts.append(p)
                if -200 < p[0] < W + 200 and -200 < p[1] < H + 200:
                    vis = True
            if vis and len(pts) > 2 and e3.area(pts) > 30:
                md.polygon(pts, fill=255)
                lines.append(pts)
    img.paste(Image.new("RGB", (W, H), color), (0, 0), mask.point(lambda v: int(v * alpha)))
    d = ImageDraw.Draw(img)
    for p in lines:
        d.line(p + [p[0]], fill=tuple(min(255, c + 90) for c in color), width=2)


# ---------------- subtítulo palabra a palabra ----------------
def caption5(img, text, keys, t, dur, y=250):
    words, st = e3.word_starts(text, dur)
    if not words:
        return
    i = max([k for k in range(len(words)) if st[k] <= t] or [0])
    n = 4
    groups = [list(range(k, min(k + n, len(words)))) for k in range(0, len(words), n)]
    if len(groups) > 1 and len(groups[-1]) == 1:
        last = groups.pop()
        groups[-1] = groups[-1] + last
    g = next(gr for gr in groups if i in gr)
    chunk = [(words[k], k) for k in g]
    d = ImageDraw.Draw(img)
    fs = 64
    while fs > 40 and tw(d, " ".join(w for w, _ in chunk), F(fs, "Black")) > W - 140:
        fs -= 3
    f = F(fs, "Black")
    full = tw(d, " ".join(w for w, _ in chunk), f)
    x = (W - full) / 2
    sh = Image.new("L", (W, fs * 3), 0)
    ImageDraw.Draw(sh).text((x, fs * 0.9), " ".join(w for w, _ in chunk), font=f, fill=200)
    sh = sh.filter(ImageFilter.GaussianBlur(9))
    img.paste((0, 0, 0), (0, int(y - fs * 0.9)), sh)
    d = ImageDraw.Draw(img)
    for w, k in chunk:
        key = w.strip(".,:;¿?¡!«»") in keys or w in keys
        if key:
            col = RED
        elif k <= i:
            col = (255, 255, 255)
        else:
            col = GREY
        d.text((x, y), w, font=f, fill=col, stroke_width=4, stroke_fill=(0, 0, 0))
        x += tw(d, w + " ", f)


e3.caption = caption5

# ---------------- titular (tarjeta fija de la noticia) ----------------
X0, X1 = 150, W - 150
HEAD_Y = 860


def outlet_badge(d, x, y, name, s=40):
    d.ellipse((x, y, x + s, y + s), fill=(20, 20, 20))
    ini = name.strip()[0].upper()
    f = F(int(s * 0.55), "Black")
    d.text((x + s / 2 - tw(d, ini, f) / 2, y + s * 0.18), ini, font=f, fill=(255, 255, 255))


def headline_card(img, c, t, read_t, read_dur, y0=HEAD_Y, out_t=None):
    if t <= 0:
        return 0
    k = ease(t / 0.3)
    if out_t is not None and out_t > 0:
        k *= 1 - ease(out_t / 0.25)
        if k <= 0:
            return 0
    dd = ImageDraw.Draw(Image.new("RGB", (1, 1)))
    fh = FS(46, "Bold")
    lines = wrap(dd, c["headline"], fh, X1 - X0 - 64)
    while len(lines) > 4:
        fh = FS(fh.size - 4, "Bold")
        lines = wrap(dd, c["headline"], fh, X1 - X0 - 64)
    lh = int(fh.size * 1.22)
    h = 84 + len(lines) * lh + 58
    y = y0 + (1 - k) * 60
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    a = int(255 * k)
    d.rounded_rectangle((X0 + 4, y + 10, X1 + 4, y + h + 10), 20, fill=(0, 0, 0, int(90 * k)))
    d.rounded_rectangle((X0, y, X1, y + h), 20, fill=(252, 252, 250, a))
    outlet_badge(d, X0 + 28, y + 22, c["outlet"], 42)
    d.text((X0 + 84, y + 26), c["outlet"].upper(), font=F(30, "Black"), fill=(15, 15, 15, a))
    dt = c.get("date", "")
    d.text((X1 - 30 - tw(d, dt, FM(24)), y + 32), dt, font=FM(24), fill=(90, 90, 90, a))
    d.line((X0 + 28, y + 80, X1 - 28, y + 80), fill=(225, 225, 225, a), width=2)
    allw = c["headline"].split()
    if read_dur:
        _, st = e3.word_starts(c["headline"], read_dur)
        n_read = sum(1 for s in st if read_t >= s)
    else:
        n_read = int(len(allw) * min(1, max(0, (t - 0.3) / 2.6)))
    ty, wi = y + 96, 0
    for ln in lines:
        x = X0 + 32
        for w in ln:
            ww = tw(d, w, fh)
            if wi < n_read:
                d.rectangle((x - 3, ty + lh * 0.18, x + ww + tw(d, " ", fh) * (0.0 if w == ln[-1] else 1), ty + lh * 0.95), fill=PINK + (a,))
            d.text((x, ty), w, font=fh, fill=(15, 15, 15, a))
            x += ww + tw(d, " ", fh)
            wi += 1
        ty += lh
    d.text((X0 + 32, ty + 14), c.get("note5", "Titular publicado · tarjeta G24"), font=FM(20), fill=(130, 130, 130, a))
    img.paste(lay, (0, 0), lay)
    return y0 + h


# ---------------- ventana de vídeo / foto / caras ----------------
MW = 780                      # ancho de la ventana
MX0 = (W - MW) // 2
BAR = 54
_clip = {}


def clip_frames(path, ss, w, h):
    key = (path, ss, w, h)
    if key in _clip:
        return _clip[key]
    if len(_clip) > 2:
        _clip.pop(next(iter(_clip)))
    p = os.path.join(e3.BASE, path)
    raw = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-ss", str(ss), "-i", p, "-t", "8", "-an",
                          "-vf", f"fps={FPS},scale={w}:{h}:force_original_aspect_ratio=increase,crop={w}:{h}",
                          "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
    n = len(raw) // (w * h * 3)
    arr = np.frombuffer(raw[:n * w * h * 3], np.uint8).reshape(n, h, w, 3) if n else np.zeros((1, h, w, 3), np.uint8)
    _clip[key] = arr
    return arr


_img = {}


def load_img(path):
    if path not in _img:
        _img[path] = Image.open(os.path.join(e3.BASE, path)).convert("RGB")
    return _img[path]


def window_frame(img, y, inner, label, src, k, vertical=False):
    """Marco oscuro con barra «● LABEL ··· SRC» y el contenido debajo."""
    iw, ih = inner.size
    ww = iw
    x0 = (W - ww) // 2
    y = int(y + (1 - k) * 70)
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    d.rounded_rectangle((x0 + 5, y + 10, x0 + ww + 5, y + BAR + ih + 10), 18, fill=(0, 0, 0, int(110 * k)))
    d.rounded_rectangle((x0, y, x0 + ww, y + BAR + ih), 18, fill=(14, 14, 16, int(255 * k)))
    img.paste(lay, (0, 0), lay)
    mask = Image.new("L", (iw, ih), 0)
    ImageDraw.Draw(mask).rounded_rectangle((0, -30, iw - 1, ih - 1), 18, fill=int(255 * k))
    img.paste(inner, (x0, y + BAR), mask)
    d = ImageDraw.Draw(img)
    if k > 0.5:
        d.ellipse((x0 + 22, y + 20, x0 + 36, y + 34), fill=RED)
        fl = F(26, "Black")
        lab = (label or "").upper()
        while tw(d, lab, fl) > ww * 0.62 and len(lab) > 4:
            lab = lab[:-2]
        d.text((x0 + 48, y + 13), lab, font=fl, fill=(255, 255, 255))
        s = (src or "").upper()
        d.text((x0 + ww - 22 - tw(d, s, FM(20)), y + 18), s, font=FM(20), fill=(185, 185, 185))
    return y + BAR + ih


def media_item(img, it, t, y0):
    k = ease(t / 0.28)
    if "clip" in it:
        vert = it.get("vertical", False)
        w, h = (380, 560) if vert else (MW, int(MW * 9 / 16))
        fr = clip_frames(it["clip"], it.get("ss", 0), w, h)
        n = min(len(fr) - 1, max(0, int(t * FPS)))
        inner = Image.fromarray(fr[n])
        return window_frame(img, y0, inner, it.get("label"), it.get("src"), k)
    if "image" in it:
        w, h = MW, int(MW * 9 / 16)
        m = load_img(it["image"])
        z = 1.0 + 0.08 * min(t / 4, 1)
        s = max(w / m.size[0], h / m.size[1]) * z
        mm = m.resize((int(m.size[0] * s) + 1, int(m.size[1] * s) + 1), Image.BILINEAR)
        cx = int((mm.size[0] - w) * (0.3 + 0.4 * min(t / 4, 1)))
        cy = int((mm.size[1] - h) * it.get("focus_y", 0.35))
        return window_frame(img, y0, mm.crop((cx, cy, cx + w, cy + h)), it.get("label"), it.get("src"), k)
    if "faces" in it:
        return faces_card(img, it["faces"], t, y0)
    if "stat" in it:
        e3.stat_card(img, it["stat"], t, y0=y0)
        return y0 + 400
    if "quote" in it:
        e3.quote_bar(img, it["quote"]["text"], it["quote"]["who"], t, y0 + 40)
        return y0 + 300
    return y0


def face_photo(fc):
    p = e3.person_photo(fc["name"], fc.get("photo"))
    return load_img(os.path.relpath(p, e3.BASE)) if p else None


def faces_card(img, faces, t, y0):
    """Rejilla de retratos al estilo Motion: foto, bandera en la esquina, nombre y cargo (o frase)."""
    n = len(faces)
    if n <= 3:
        cols, rows = n, 1
    else:
        cols, rows = 2, 2
    gap = 22
    cw = min(330, (MW + 120 - gap * (cols - 1)) // cols)
    ph = int(cw * (1.05 if rows == 1 else 0.62))
    ch = ph + 104
    tot_w = cols * cw + (cols - 1) * gap
    x00 = (W - tot_w) // 2
    for i, fc in enumerate(faces):
        ti = t - 0.12 * i
        if ti <= 0:
            continue
        k = ease(ti / 0.3)
        cx = x00 + (i % cols) * (cw + gap)
        cy = int(y0 + (i // cols) * (ch + gap) + (1 - k) * 60)
        lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        d = ImageDraw.Draw(lay)
        d.rounded_rectangle((cx + 4, cy + 8, cx + cw + 4, cy + ch + 8), 18, fill=(0, 0, 0, int(110 * k)))
        d.rounded_rectangle((cx, cy, cx + cw, cy + ch), 18, fill=(16, 16, 18, int(245 * k)))
        img.paste(lay, (0, 0), lay)
        m = face_photo(fc)
        if m is not None:
            s = max(cw / m.size[0], ph / m.size[1]) * (1 + 0.04 * min(ti / 3, 1))
            mm = m.resize((int(m.size[0] * s) + 1, int(m.size[1] * s) + 1), Image.BILINEAR)
            ox = (mm.size[0] - cw) // 2
            oy = int((mm.size[1] - ph) * fc.get("focus_y", 0.12))
            mm = mm.crop((ox, oy, ox + cw, oy + ph))
            mask = Image.new("L", (cw, ph), 0)
            ImageDraw.Draw(mask).rounded_rectangle((0, 0, cw - 1, ph + 30), 18, fill=int(255 * k))
            img.paste(mm, (cx, cy), mask)
        d = ImageDraw.Draw(img)
        if fc.get("flag") and k > 0.4:
            try:
                f0 = e3.flag(fc["flag"]).resize((64, 44), Image.LANCZOS)
                d.rounded_rectangle((cx + cw - 82, cy + ph - 58, cx + cw - 14, cy + ph - 10), 6, fill=(255, 255, 255))
                img.paste(f0, (cx + cw - 80, cy + ph - 56))
            except FileNotFoundError:
                pass
        if k > 0.5:
            fn = F(30 if cols < 3 else 26, "Black")
            name = fc["name"]
            nl = [" ".join(l) for l in wrap(d, name, fn, cw - 30)][:2]
            yy = cy + ph + 14
            for l in nl:
                d.text((cx + 16, yy), l, font=fn, fill=(255, 255, 255))
                yy += fn.size + 4
            sub = (f"«{fc['quote']}»" if fc.get("quote") else fc.get("role", "")).upper()
            fr = F(19, "Bold")
            while tw(d, sub, fr) > cw - 30 and len(sub) > 4:
                sub = sub[:-2]
            d.text((cx + 16, yy + 4), sub, font=fr, fill=(190, 190, 190))
    return y0 + rows * (ch + gap)


# ---------------- tarjeta final ----------------
_LOGO_BIG = None


def end_card(img, t):
    global _LOGO_BIG
    k = ease(t / 0.3)
    ov = Image.new("RGBA", (W, H), (0, 0, 0, int(150 * k)))
    img.paste(ov, (0, 0), ov)
    d = ImageDraw.Draw(img)
    lp = e3.A("logo_g24.png")
    y = 600
    if os.path.exists(lp):
        if _LOGO_BIG is None:
            lg = Image.open(lp).convert("RGBA")
            _LOGO_BIG = lg.resize((int(lg.width * 170 / lg.height), 170), Image.LANCZOS)
        lg = _LOGO_BIG
        a = lg.split()[3].point(lambda v: int(v * k))
        img.paste(lg, ((W - lg.width) // 2, int(y + (1 - k) * 40)), a)
        y += 220
    f1 = F(92, "Black")
    s1 = "G24 NEWS"
    d.text(((W - tw(d, s1, f1)) / 2, y), s1, font=f1, fill=(255, 255, 255))
    y += 116
    s2 = "G E O P O L Í T I C A   C A D A   D Í A"
    d.text(((W - tw(d, s2, FM(26))) / 2, y), s2, font=FM(26), fill=(220, 220, 220))
    y += 90
    bw, bh = 700, 130
    bx = (W - bw) // 2
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(lay).rounded_rectangle((bx, y, bx + bw, y + bh), 28, fill=(30, 30, 34, int(235 * k)))
    img.paste(lay, (0, 0), lay)
    d = ImageDraw.Draw(img)
    ip = e3.A("logo_icono.png")
    if os.path.exists(ip):
        ic = Image.open(ip).convert("RGBA").resize((90, 90), Image.LANCZOS)
        mask = Image.new("L", (90, 90), 0)
        ImageDraw.Draw(mask).ellipse((0, 0, 89, 89), fill=255)
        img.paste(ic, (bx + 22, y + 20), mask)
    d.text((bx + 132, y + 28), HANDLE, font=F(36, "Black"), fill=(255, 255, 255))
    d.text((bx + 132, y + 76), "Geopolítica diaria", font=F(26, "Medium"), fill=(190, 190, 190))
    pressed = t > 0.7
    d.rounded_rectangle((bx + bw - 200, y + 34, bx + bw - 24, y + 96), 14, fill=(70, 70, 76) if pressed else RED)
    lab = "Siguiendo" if pressed else "Seguir"
    d.text((bx + bw - 112 - tw(d, lab, F(30, "Black")) / 2, y + 47), lab, font=F(30, "Black"), fill=(255, 255, 255))


# ---------------- vídeo v5 ----------------
class Video5(e4.Video4):

    def layout(self):
        super().layout()
        self.voice_end = self.total
        self.total += END

    def schedule(self, s):
        """Calendario de la ventana inferior: elementos de 'media' repartidos por la noticia,
        más las tarjetas de dato (stat) y citas en su momento."""
        if "_sched" in s:
            return s["_sched"]
        el = s.get("elements", {})
        t0, t1 = max(s["t0"] + 0.45, self.cover_until if self.spec.get("cover", True) else 0), s["t1"]
        fixed = []
        for cd in el.get("cards", []):
            if cd["type"] == "stat":
                fixed.append((self.at(s, cd["at"]), {"stat": cd}, 4.2))
        for q in el.get("quotes", []):
            fixed.append((self.at(s, q["at"]), {"quote": q}, 3.6))
        items = list(s.get("media", []))
        if not items:
            for cd in el.get("cards", []):
                if cd.get("image"):
                    items.append({"image": cd["image"], "label": cd.get("label", s.get("place", "")), "src": cd.get("credit", "")[:40]})
        out = []
        free = []
        cur = t0
        for a, it, d in sorted(fixed, key=lambda x: x[0]):
            a = max(a, cur)
            if a - cur > 0.8:
                free.append((cur, a))
            out.append((a, min(a + d, t1), it))
            cur = min(a + d, t1)
        if t1 - cur > 0.8:
            free.append((cur, t1))
        if items:
            slots = []
            for a, b in free:
                n = max(1, round((b - a) / 3.2))
                for j in range(n):
                    slots.append((a + (b - a) * j / n, a + (b - a) * (j + 1) / n))
            for j, (a, b) in enumerate(slots):
                it = dict(items[j % len(items)])
                if "clip" in it and j >= len(items):
                    it["ss"] = it.get("ss", 0) + 3.3 * (j // len(items))   # otro trozo del mismo clip
                out.append((a, b, it))
        out.sort(key=lambda x: x[0])
        s["_sched"] = out
        return out

    def frame(self, t):
        if t >= self.voice_end:
            img = e3.globe(*self.cam(self.voice_end - 0.02))
            end_card(img, t - self.voice_end)
            e3.brand(img, "")
            return img
        c = self.cam(t)
        img = e3.globe(*c)
        st = self.spec["stories"]
        s = next((x for x in st if x["t0"] <= t < x["t1"]), st[-1])
        tl = t - s["t0"]
        el = s.get("elements", {})
        if s.get("bloc", True) and any(cc.get("code") == "RU" for cc in el.get("countries", [])):
            kb = min(1, tl / 0.5) if s is not st[0] else 1
            bloc_layer(img, c, [x for x in NATO if x not in [cc["code"] for cc in el.get("countries", []) if cc.get("flag")]], BLUE, 0.42 * kb)
            bloc_layer(img, c, RUSSIA, REDT, 0.48 * kb)
        for cc in el.get("countries", []):
            if cc.get("tint"):
                continue                                  # Rusia ya va en el bloque rojo
            a0 = self.at(s, cc.get("at", 0.6))
            e3.draw_country(img, cc["code"], c, cc.get("flag"), None, min(1, max(0, (t - a0) / 0.35)), True)
        for ar in el.get("arcs", []):
            e4.arc4(img, ar["from"], ar["to"], c, t - self.at(s, ar.get("at", 0.3)), ar.get("dur", 1.2), ar.get("lift", 0.22))
        for m in el.get("missiles", []):
            e3.missile(img, m["from"], m["to"], c, t - self.at(s, m["at"]), m.get("dur", 1.4))
        for dr in el.get("drones", []):
            e3.drones(img, dr["from"], dr["to"], c, t - self.at(s, dr["at"]))
        for p in el.get("pins", []):
            ta = t - self.at(s, p.get("at", 0.9))
            if ta > 0:
                e3.pin(img, project5(p["lon"], p["lat"], c), p["label"], p.get("sub"), ta)
        for cc in el.get("countries", []):                # etiqueta con bandera sobre el país
            if cc.get("flag") and t - self.at(s, cc.get("at", 0.6)) > 0.3 and s.get("labels", True):
                lon, lat = e4.centre_of(cc["code"])
                x, y = project5(lon, lat, c)
                if 60 < x < W - 60 and 330 < y < HEAD_Y - 40:
                    tag_flag(img, cc["flag"], (x, y), NAMES.get(cc["code"], cc["code"]))
        # titular fijo de la noticia
        news = [cd for cd in el.get("cards", []) if cd["type"] == "news"]
        y_media = HEAD_Y
        cur = None
        for cd in news:
            if t >= self.at(s, cd["at"]) - 0.2:
                cur = cd
        if cur is None and news and tl > 0.35:
            cur = news[0]
        if cur is not None:
            rl = cur.get("reads")
            a = min(self.at(s, cur["at"]), s["t0"] + 0.35)
            out_t = t - (s["t1"] - 0.25)
            y_media = headline_card(img, cur, t - a, t - self.lines[rl]["_t"] if rl else 0,
                                    self.lines[rl]["_d"] if rl else 0, out_t=out_t) + 26
        y_media = max(y_media, HEAD_Y + 260) if cur is not None else HEAD_Y + 40
        for a, b, it in self.schedule(s):
            if a <= t < b:
                media_item(img, it, t - a, y_media)
        cover_on = t < self.cover_until and self.spec.get("cover", True)
        if cover_on:
            e4.cover(img, t, self.cover_until, self.spec.get("cover_text"))
        for lid, ts, du in s["timed"]:
            lt = t - ts
            l = self.lines[lid]
            if 0 <= lt <= du + e3.GAP and not l.get("nocap") and not cover_on:
                caption5(img, l.get("caption", l["text"]), set(l.get("keys", [])), lt, du)
        e3.brand(img, "")
        ImageDraw.Draw(img).text((54, 162), HANDLE, font=F(32, "Bold"), fill=(240, 240, 240), stroke_width=2, stroke_fill=(0, 0, 0))
        return img

    def check(self):
        return [p for p in super().check() if "tarjeta" not in p and "cita" not in p]


NAMES = {"UA": "UCRANIA", "RU": "RUSIA", "US": "EE. UU.", "BE": "BÉLGICA", "ES": "ESPAÑA", "PL": "POLONIA", "DE": "ALEMANIA",
         "FR": "FRANCIA", "GB": "REINO UNIDO", "CN": "CHINA", "IR": "IRÁN", "IL": "ISRAEL", "BY": "BIELORRUSIA", "EE": "ESTONIA",
         "LV": "LETONIA", "LT": "LITUANIA", "FI": "FINLANDIA", "TW": "TAIWÁN", "KP": "COREA DEL NORTE", "TR": "TURQUÍA"}


def tag_flag(img, fl, xy, name):
    """Banderita en mástil con etiqueta negra (como sus chinchetas de país)."""
    x, y = int(xy[0]), int(xy[1])
    d = ImageDraw.Draw(img)
    try:
        f0 = e3.flag(fl.lower()).resize((62, 42), Image.LANCZOS)
    except FileNotFoundError:
        return
    d.line((x, y, x, y - 70), fill=(255, 255, 255), width=3)
    d.rectangle((x - 2, y - 72, x + 64, y - 28), fill=(255, 255, 255))
    img.paste(f0, (x + 1, y - 70))
    fn = F(20, "Black")
    w = tw(d, name, fn)
    d.rectangle((x - w / 2 - 10, y + 6, x + w / 2 + 10, y + 36), fill=(12, 12, 12))
    d.text((x - w / 2, y + 9), name, font=fn, fill=(255, 255, 255))


if __name__ == "__main__":
    v = Video5(sys.argv[1])
    cmd = sys.argv[2]
    if cmd == "lines":
        for lid, l in v.lines.items():
            print(json.dumps({"id": lid, "text": l.get("say", l["text"])}, ensure_ascii=False))
    elif cmd == "audio":
        v.tts(); v.audio(); print(v.name, "total", round(v.total, 2))
        for s in v.spec["stories"]:
            print(" ", s.get("id", ""), round(s["t0"], 2), round(s["t1"], 2))
    elif cmd == "still":
        ims = [v.frame(float(x)).resize((540, 960)) for x in sys.argv[3:]]
        c = Image.new("RGB", (540 * len(ims), 960))
        for i, im in enumerate(ims):
            c.paste(im, (i * 540, 0))
        c.save(os.path.join(v.dir, "contact.jpg"), quality=88)
        print(os.path.join(v.dir, "contact.jpg"))
    elif cmd == "sheet":
        print(*v.sheet(int(sys.argv[3]) if len(sys.argv) > 3 else 12))
    elif cmd == "check":
        pr = v.check()
        print("\n".join(pr) if pr else "OK: sin problemas")
    elif cmd == "post":
        print(v.post())
    elif cmd == "part":
        v.render_part(int(sys.argv[3]), int(sys.argv[4]))
    elif cmd == "final":
        print(v.final(int(sys.argv[3])))
