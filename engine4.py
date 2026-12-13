"""Motor v4 — plantilla G24 «Las últimas 24 horas en geopolítica».

Reutiliza las piezas de engine3 (globo, países, tarjetas, voz, audio) y cambia el estilo
para parecerse al formato que funciona (globo oscuro, banderas, subtítulos en caja,
portada fija, tarjetas cortas, sin cierre de «Sígueme», @geo24.news fijo).

Uso (igual que engine3, más comandos nuevos):
  python3 engine4.py specs/X.json lines        # textos a locutar
  python3 engine4.py specs/X.json audio        # voz + música, duración
  python3 engine4.py specs/X.json sheet 12     # hoja de 12 fotogramas -> v3/X/sheet.jpg
  python3 engine4.py specs/X.json check        # comprobaciones automáticas
  python3 engine4.py specs/X.json post         # texto del post para TikTok/Instagram
  python3 engine4.py specs/X.json part i n     # render en n partes (en paralelo)
  python3 engine4.py specs/X.json final n      # une las partes -> v3/X.mp4
Los specs v4 se escriben con g24v4.py (guion corto -> spec completo).
"""
import json, math, os, sys
import numpy as np
from PIL import Image, ImageDraw

import engine3 as e3
from engine3 import W, H, FPS, F, RED, tw, ease, project, arc_path, wrap

HANDLE = "@geo24.news"
CARD_MAX = 4.2          # segundos máximos de una tarjeta en pantalla (ritmo Motion: 3-4 s)
COVER_UNTIL = 2.4       # portada fija

# rótulos de foto: blanco con texto negro (distinto de los subtítulos, que van en caja negra)
e3.LABEL_BG, e3.LABEL_FG = (255, 255, 255), (15, 15, 15)

# ---------------- globo oscuro, renderizado a 2/3 y escalado ----------------
S = 2 / 3
w2, h2 = int(W * S), int(H * S)
yy2, xx2 = [a / S for a in np.mgrid[0:h2, 0:w2].astype(np.float32)]
BG2 = np.asarray(Image.fromarray(np.clip(e3.BG, 0, 255).astype(np.uint8)).resize((w2, h2), Image.BILINEAR)).astype(np.float32) * 0.6
_r = np.hypot((xx2 - W / 2) / (W / 2), (yy2 - H / 2) / (H / 2))
VIGN = (1 - 0.62 * np.clip((_r - 0.45) / 0.85, 0, 1) ** 1.4)[..., None].astype(np.float32)
DARK = 0.70


def globe4(lon0, lat0, R):
    X = (xx2 - W / 2) / R
    Y = (H / 2 - yy2) / R
    rho2 = X * X + Y * Y
    m = rho2 <= 1
    out = BG2.copy()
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
    col *= (DARK * (0.55 + 0.45 * Z))[:, None]
    out[m] = col
    d = np.sqrt(rho2)
    out += (np.clip(1 - (d - 1) * R / 26, 0, 1) * (d > 1))[..., None] * np.array([60, 95, 170], np.float32) * 0.45
    out *= VIGN
    return Image.fromarray(np.clip(out, 0, 255).astype(np.uint8)).resize((W, H), Image.BILINEAR)


e3.globe = globe4


# ---------------- subtítulos en caja ----------------
def caption4(img, text, keys, t, dur, y=318):
    words0, st0 = e3.word_starts(text, dur)
    words, st = [], []
    for w, s in zip(words0, st0):
        if words and w.strip(".,:;") in ("%", "$", "€", "%.", "$."):
            words[-1] += " " + w
        else:
            words.append(w); st.append(s)
    if not words:
        return
    i = max([k for k in range(len(words)) if st[k] <= t] or [0])
    groups = [list(range(k, min(k + 3, len(words)))) for k in range(0, len(words), 3)]
    if len(groups) > 1 and len(groups[-1]) == 1:
        last = groups.pop()
        groups[-1] = groups[-1] + last
    g = next(gr for gr in groups if i in gr)
    chunk = words[g[0]:g[-1] + 1]
    d = ImageDraw.Draw(img)
    fs = 66
    while fs > 40 and tw(d, " ".join(chunk), F(fs, "Black")) > W - 180:
        fs -= 3
    f = F(fs, "Black")
    full = tw(d, " ".join(chunk), f)
    x = (W - full) / 2
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(ov).rounded_rectangle((x - 30, y - 16, x + full + 30, y + fs + 30), 18, fill=(0, 0, 0, 175))
    img.paste(ov, (0, 0), ov)
    d = ImageDraw.Draw(img)
    for w in chunk:   # frase entera a la vez (como Motion); la clave en rojo
        col = RED if w.strip(".,:;¿?¡!«»") in keys or w in keys else (255, 255, 255)
        d.text((x, y), w, font=f, fill=col)
        x += tw(d, w + " ", f)


e3.caption = caption4


# ---------------- arcos rojos (tensión entre dos puntos) ----------------
def arc4(img, a, b, cam, t, dur=1.2, lift=0.22):
    if t <= 0:
        return
    pts = arc_path(a, b, cam, lift=lift)
    k = max(2, int(min(t / dur, 1) * (len(pts) - 1)) + 1)
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    od = ImageDraw.Draw(ov)
    od.line(pts[:k], fill=(255, 40, 40, 70), width=16, joint="curve")
    od.line(pts[:k], fill=(255, 55, 55, 255), width=5, joint="curve")
    img.paste(ov, (0, 0), ov)
    hx, hy = pts[k - 1]
    ImageDraw.Draw(img).ellipse((hx - 8, hy - 8, hx + 8, hy + 8), fill=(255, 235, 225))


# ---------------- portada fija ----------------
def cover(img, t, until=COVER_UNTIL, text=None):
    """Portada fija. text=None -> «LAS ÚLTIMAS 24 HORAS EN GEOPOLÍTICA»; text=[arriba, grande, abajo] -> portada de clip."""
    if t >= until:
        return
    if text:
        return cover_clip(img, t, until, text)
    k_in = ease(t / 0.25) if t > 0 else 1.0
    k = k_in * (1 - ease((t - until + 0.3) / 0.3))
    if k <= 0:
        return
    d = ImageDraw.Draw(img)
    y = 560 + (1 - k) * 30
    f1, f2, f3 = F(58, "Black"), F(170, "Black"), F(64, "Black")
    a = int(255 * k)
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    od = ImageDraw.Draw(ov)
    s1 = "LAS ÚLTIMAS"
    od.text(((W - tw(d, s1, f1)) / 2 + 4, y + 5), s1, font=f1, fill=(0, 0, 0, a))
    od.text(((W - tw(d, s1, f1)) / 2, y), s1, font=f1, fill=(255, 255, 255, a))
    y += 70
    n, h_ = "24", " HORAS"
    wn, wh = tw(d, n, f2), tw(d, h_, f2)
    x = (W - wn - wh) / 2
    od.text((x + 5, y + 7), n + h_, font=f2, fill=(0, 0, 0, a))
    od.text((x, y), n, font=f2, fill=RED + (a,))
    od.text((x + wn, y), h_, font=f2, fill=(255, 255, 255, a))
    y += 190
    s3 = "EN GEOPOLÍTICA"
    od.text(((W - tw(d, s3, f3)) / 2 + 4, y + 5), s3, font=f3, fill=(0, 0, 0, a))
    od.text(((W - tw(d, s3, f3)) / 2, y), s3, font=f3, fill=(255, 255, 255, a))
    y += 96
    od.line((W / 2 - 300 * k, y, W / 2 + 300 * k, y), fill=RED + (a,), width=7)
    img.paste(ov, (0, 0), ov)


def cover_clip(img, t, until, text):
    """Portada de clip: «ÚLTIMA HORA» / LUGAR en rojo, grande / subtítulo."""
    k_in = ease(t / 0.25) if t > 0 else 1.0
    k = k_in * (1 - ease((t - until + 0.3) / 0.3))
    if k <= 0:
        return
    top, big, bottom = (list(text) + ["", "", ""])[:3]
    d = ImageDraw.Draw(img)
    a = int(255 * k)
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    od = ImageDraw.Draw(ov)
    y = 600 + (1 - k) * 30
    f1 = F(64, "Black")
    fs = 170
    while fs > 70 and tw(d, big.upper(), F(fs, "Black")) > W - 120:
        fs -= 6
    f2 = F(fs, "Black")
    for txt, f, col, dy in ((top.upper(), f1, (255, 255, 255), 84), (big.upper(), f2, RED, fs + 20), (bottom.upper(), F(56, "Black"), (255, 255, 255), 90)):
        if txt:
            x = (W - tw(d, txt, f)) / 2
            od.text((x + 4, y + 6), txt, font=f, fill=(0, 0, 0, a))
            od.text((x, y), txt, font=f, fill=col + (a,))
        y += dy
    od.line((W / 2 - 300 * k, y, W / 2 + 300 * k, y), fill=RED + (a,), width=7)
    img.paste(ov, (0, 0), ov)


def text_box(img, text, keys, y, fs=54, maxw=W - 200):
    """Texto fijo en caja negra (para el carrusel): varias líneas, claves en rojo."""
    d = ImageDraw.Draw(img)
    f = F(fs, "Black")
    rows = [" ".join(r) for r in wrap(d, text, f, maxw) if r]
    bw = max(tw(d, r, f) for r in rows)
    x0 = (W - bw) / 2
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(ov).rounded_rectangle((x0 - 34, y - 22, x0 + bw + 34, y + len(rows) * (fs + 18) + 14), 22, fill=(0, 0, 0, 190))
    img.paste(ov, (0, 0), ov)
    d = ImageDraw.Draw(img)
    for r in rows:
        x = (W - tw(d, r, f)) / 2
        for w in r.split():
            col = RED if w.strip(".,:;¿?¡!«»") in keys or w in keys else (255, 255, 255)
            d.text((x, y), w, font=f, fill=col)
            x += tw(d, w + " ", f)
        y += fs + 18
    return y


# ---------------- vídeo v4 ----------------
def _in_ring(lon, lat, ring):
    inside = False
    for (x0, y0), (x1, y1) in zip(ring, ring[1:] + ring[:1]):
        if (y0 > lat) != (y1 > lat) and lon < x0 + (lat - y0) * (x1 - x0) / (y1 - y0):
            inside = not inside
    return inside


def land_at(lon, lat):
    """¿Hay tierra (algún país) en ese punto? Admite 0,4º de margen para costas."""
    for dl, dt in ((0, 0), (0.4, 0), (-0.4, 0), (0, 0.4), (0, -0.4)):
        for code in e3.COUNTRIES:
            if any(_in_ring(lon + dl, lat + dt, r) for r in e3.rings(code)):
                return True
    return False


def unproject(x, y, cam):
    lon0, lat0, R = cam
    X, Y = (x - W / 2) / R, (H / 2 - y) / R
    r2 = X * X + Y * Y
    if r2 > 1:
        return None
    Z = math.sqrt(1 - r2)
    p0 = math.radians(lat0)
    lat = math.degrees(math.asin(max(-1, min(1, Z * math.sin(p0) + Y * math.cos(p0)))))
    lon = (lon0 + math.degrees(math.atan2(X, Z * math.cos(p0) - Y * math.sin(p0))) + 180) % 360 - 180
    return lon, lat


def land_share(cam, x0=60, x1=W - 60, y0=220, y1=1100, n=9, m=8):
    """Parte de tierra en la zona del globo que se ve por encima de las tarjetas (el espacio fuera del globo cuenta como mar)."""
    hit = tot = 0
    for i in range(n):
        for j in range(m):
            tot += 1
            ll = unproject(x0 + (x1 - x0) * i / (n - 1), y0 + (y1 - y0) * j / (m - 1), cam)
            if ll and any(_in_ring(ll[0], ll[1], r) for code in e3.COUNTRIES for r in e3.rings(code)):
                hit += 1
    return hit / tot


def centre_of(code):
    ring = max(e3.rings(code.upper()), key=len)
    lons, lats = [a for a, b in ring], [b for a, b in ring]
    return ((min(lons) + max(lons)) / 2, (min(lats) + max(lats)) / 2)


class Video4(e3.Video):
    no_caps = False   # True -> sin subtítulos (fotogramas del carrusel)

    @property
    def cover_until(self):
        return self.spec.get("cover_until", COVER_UNTIL)

    def overlays(self, s):
        """Calendario de la zona inferior de una noticia: tarjetas y citas (cajón rojo).
        REGLA FIJA: nunca se ven a la vez. Cada pieza dura hasta que empieza la siguiente:
        una cita retira la tarjeta anterior (que termina de salir antes de que entre la cita)
        y una tarjeta nueva retira la cita anterior."""
        el = s.get("elements", {})
        ev = [("card", cd, self.at(s, cd["at"])) for cd in el.get("cards", [])]
        ev += [("quote", q, self.at(s, q["at"])) for q in el.get("quotes", [])]
        ev.sort(key=lambda e: e[2])
        out = []
        for i, (kind, obj, a) in enumerate(ev):
            nxt = ev[i + 1][2] if i + 1 < len(ev) else s["t1"]
            if kind == "card":
                dur = obj.get("dur", CARD_MAX)
                if obj.get("reads"):
                    dur = max(dur, self.lines[obj["reads"]]["_d"] + 0.5)
                dur = min(dur, nxt - a - 0.3)          # sale del todo antes de la siguiente pieza
                out.append((kind, obj, a, dur, a + dur + 0.3))
            else:
                end = min(nxt, self.at(s, obj["until"])) if "until" in obj else nxt
                out.append((kind, obj, a, end - a, end))
        return out

    def card_window(self, s, cards, t):
        """Tarjeta activa y su tiempo; cada una dura como mucho CARD_MAX (o lo que tarda en leerse)."""
        active = None
        for cd in cards:
            if t >= self.at(s, cd["at"]):
                active = cd
        if not active:
            return None, 0, 0
        ct = t - self.at(s, active["at"])
        dur = active.get("dur", CARD_MAX)
        if active.get("reads"):
            dur = max(dur, self.lines[active["reads"]]["_d"] + 0.5)
        return active, ct, dur

    def frame(self, t):
        c = self.cam(t)
        img = e3.globe(*c)
        st = self.spec["stories"]
        s = next((x for x in st if x["t0"] <= t < x["t1"]), st[-1])
        tl = t - s["t0"]
        el = s.get("elements", {})
        for cc in el.get("countries", []):
            a0 = self.at(s, cc.get("at", 0.6))
            e3.draw_country(img, cc["code"], c, cc.get("flag"), cc.get("tint"), min(1, max(0, (t - a0) / 0.35)), cc.get("outline", True))
        for ar in el.get("arcs", []):
            arc4(img, ar["from"], ar["to"], c, t - self.at(s, ar.get("at", 0.3)), ar.get("dur", 1.2), ar.get("lift", 0.22))
        for fl in el.get("frontlines", []):
            e3.polyline_draw(img, fl["pts"], c, t - self.at(s, fl["at"]), fl.get("dur", 1.5), tuple(fl.get("color", (255, 40, 40))), fl.get("width", 7))
        if el.get("tankers"):
            e3.tankers(img, c, tl)
        for dr in el.get("drones", []):
            e3.drones(img, dr["from"], dr["to"], c, t - self.at(s, dr["at"]))
        for m in el.get("missiles", []):
            e3.missile(img, m["from"], m["to"], c, t - self.at(s, m["at"]), m.get("dur", 1.4))
        for p in el.get("pins", []):
            ta = t - self.at(s, p.get("at", 0.9))
            if ta > 0:
                e3.pin(img, project(p["lon"], p["lat"], c), p["label"], p.get("sub"), ta)
        if el.get("pill") and tl > 0.3 and t >= self.cover_until:
            e3.pill(img, el["pill"], y=470)
        for fb in el.get("flags", []):
            if t > self.at(s, fb.get("at", 1.0)):
                e3.flag_badge(img, fb["code"], fb["xy"], fb.get("w", 140))
        for pt in el.get("people", []):
            e3.person_tag(img, tuple(pt.get("xy", (W - 230, 720))), pt["name"], pt["role"], t - self.at(s, pt["at"]), pt.get("photo"))
        active, ct, dur = None, 0, 0
        for kind, obj, a, d_, end in self.overlays(s):
            if a <= t < end:
                if kind == "quote":
                    e3.quote_bar(img, obj["text"], obj["who"], t - a, obj.get("y", 1010))
                else:
                    active, ct, dur = obj, t - a, d_
        if active and ct < dur + 0.3:
            drop = ease((ct - dur) / 0.3) * 900 if ct > dur else 0
            if active["type"] == "news":
                rl = active.get("reads")
                rt = t - self.lines[rl]["_t"] if rl else 0
                rd = self.lines[rl]["_d"] if rl else 0
                e3.news_card(img, active, ct, rt, rd, y0=active.get("y", 1120) + drop)
            elif active["type"] == "photo":
                e3.photo_card(img, active, ct, y0=active.get("y", 1080) + drop)
            elif active["type"] == "stat":
                e3.stat_card(img, active, ct, y0=active.get("y", 1150) + drop)
        cover_on = t < self.cover_until and self.spec.get("cover", True)
        if cover_on:
            cover(img, t, self.cover_until, self.spec.get("cover_text"))
        for lid, ts, du in s["timed"]:
            lt = t - ts
            l = self.lines[lid]
            if 0 <= lt <= du + e3.GAP and not l.get("nocap") and not cover_on and not self.no_caps:
                e3.caption(img, l.get("caption", l["text"]), set(l.get("keys", [])), lt, du)
        e3.brand(img, "")
        ImageDraw.Draw(img).text((54, 162), HANDLE, font=F(32, "Bold"), fill=(235, 235, 235))
        return img

    # ---- comprobaciones automáticas ----
    def check(self):
        probs = []
        d = ImageDraw.Draw(Image.new("RGB", (1, 1)))
        for s in self.spec["stories"]:
            for l in s["lines"]:
                cap = l.get("caption", l["text"])
                for w in cap.split():
                    if tw(d, w, F(40, "Black")) > W - 180:
                        probs.append(f"palabra demasiado larga en subtítulo: {w}")
            cards = s.get("elements", {}).get("cards", [])
            for cd in cards:
                if cd["type"] == "news" and len(wrap(d, cd["headline"], F(50, "Bold"), W - 128 - 80)) > 4:
                    probs.append(f"titular demasiado largo ({s.get('id')}): {cd['headline'][:50]}…")
            # tarjeta y cajón rojo nunca a la vez: avisar si una cita deja una tarjeta casi sin tiempo
            ov = self.overlays(s)
            for kind, obj, a, d_, end in ov:
                if kind == "card" and d_ < 2.0:
                    probs.append(f"{s.get('id')}: una cita o tarjeta corta la tarjeta anterior a {max(d_, 0):.1f} s (mínimo 2 s): mueve la cita")
                if kind == "quote" and d_ < 2.0:
                    probs.append(f"{s.get('id')}: la cita solo se ve {max(d_, 0):.1f} s (mínimo 2 s): muévela")
            for (k1, o1, a1, d1, e1), (k2, o2, a2, d2, e2) in zip(ov, ov[1:]):
                if e1 > a2 + 1e-6:
                    probs.append(f"{s.get('id')}: tarjeta y cita se solapan")
            # huecos sin tarjeta ni movimiento de más de 6 s
            el = s.get("elements", {})
            times = sorted([self.at(s, cd["at"]) for cd in cards] + [self.at(s, q["at"]) for q in el.get("quotes", [])])
            edges = [s["t0"]] + times + [s["t1"]]
            for a, b in zip(edges, edges[1:]):
                if b - a > 6.5 and s.get("id") != "intro":
                    probs.append(f"{s.get('id')}: {b - a:.1f} s seguidos sin tarjeta nueva")
        # REGLA FIJA: el globo enseña el sitio del que se habla, nunca el mar
        for i, s in enumerate(self.spec["stories"]):
            for c in (tuple(s["cam"]), self.drift_end(i)):
                fr = land_share(c)
                if fr < 0.35:
                    probs.append(f"{s.get('id')}: el globo enseña sobre todo mar ({fr:.0%} de tierra en la zona visible); enfoca el sitio del que se habla (usa \"focus\")")
                    break
            foc = s.get("focus")
            if foc is None:
                own = [cc["code"] for cc in s.get("elements", {}).get("countries", []) if not cc.get("tint")]
                foc = own[0] if own else None
            if foc is not None:
                pts = [tuple(foc)] if not isinstance(foc, str) else [centre_of(foc)]
                for c in (tuple(s["cam"]), self.drift_end(i)):
                    x, y = project(pts[0][0], pts[0][1], c, clamp=False)
                    if not (40 <= x <= W - 40 and 200 <= y <= 1100):
                        probs.append(f"{s.get('id')}: no se ve {foc if isinstance(foc, str) else 'el sitio'} en el globo; enfoca ese lugar")
                        break
        imgs = [cd.get("image") for s in self.spec["stories"] for cd in s.get("elements", {}).get("cards", []) if cd.get("image")]
        for im in set(imgs):
            if not os.path.exists(os.path.join(e3.BASE, im)):
                probs.append(f"falta la imagen {im}")
            if imgs.count(im) > 1:
                probs.append(f"imagen repetida: {im}")
        if self.total > 80:
            probs.append(f"dura {self.total:.0f} s (objetivo 60-75)")
        return probs

    def sheet(self, n=12):
        ts = [min(self.total - 0.05, 0.3 + i * (self.total - 0.6) / (n - 1)) for i in range(n)]
        ims = [self.frame(x).resize((270, 480)) for x in ts]
        cols = 6
        rows = (n + cols - 1) // cols
        c = Image.new("RGB", (270 * cols, 480 * rows))
        for i, im in enumerate(ims):
            c.paste(im, ((i % cols) * 270, (i // cols) * 480))
        p = os.path.join(self.dir, "sheet.jpg")
        c.save(p, quality=86)
        return p, ts

    def post(self):
        return self.spec.get("post", "")


if __name__ == "__main__":
    v = Video4(sys.argv[1])
    cmd = sys.argv[2]
    if cmd == "lines":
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
