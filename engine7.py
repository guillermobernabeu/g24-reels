"""Motor v7 — v5 con muñecos: caricaturas animadas que salen al nombrar a alguien, escenas dibujadas y todo encadenado.

Qué cambia sobre engine5 (que no se toca: lo usa la diaria):
  - «cast»: muñecos que asoman por detrás del titular justo cuando se dice su nombre, con cartel, gestos y bocadillo
  - «scene» en la ventana de abajo: escenas dibujadas con muñecos (escenas.py)
  - la ventana nunca se queda vacía: cada cambio es una cortinilla corta, también entre noticias
  - portada con muñecos grandes; efectos de sonido suaves (entrada de muñeco, cortinilla)
Spec: lo genera g24v7.py. Uso: igual que engine5 (check, audio, sheet, still, part, final, post).
"""
import functools
import json, math, os, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw

import engine3 as e3
import engine4 as e4
import engine5 as e5
import escenas
import escenas2  # noqa: F401  (registra más escenas)
import escenas3  # noqa: F401
import escenas4  # noqa: F401
import escenas5  # noqa: F401
import escenas6  # noqa: F401
import escenas7  # noqa: F401
import escenas8  # noqa: F401
import escenas9  # noqa: F401
import escenas10  # noqa: F401
import escenas11, escenas12, escenas13, escenas14, escenas15, escenas16, escenas17, escenas18, escenas19, escenas20, escenas21, escenas22, escenas23, escenas24, escenas25, escenas26, escenas27, escenas28, escenas29, escenas30, escenas31, escenas32, escenas33, escenas34, escenas35, escenas36, escenas37, escenas38, escenas39, escenas40, escenas41, escenas42, escenas43, escenas44, escenas45, escenas46, escenas47, escenas48, escenas49, escenas50, escenas51, escenas52, escenas53, escenas54, escenas55, escenas56, escenas57, escenas58, escenas59, escenas60, escenas61, escenas62, escenas63, escenas64, escenas65, escenas66, escenas67, escenas68, escenas69, escenas70, escenas71, escenas72, escenas73, escenas74, escenas75, escenas76, escenas77, escenas78, escenas79, escenas80, escenas81, escenas82, escenas83, escenas84, escenas85, escenas86, escenas87, escenas88, escenas89, escenas90, escenas91, escenas92, escenas93, escenas94, escenas95, escenas96, escenas97, escenas98, escenas99, escenas100, escenas101, escenas102, escenas103, escenas104, escenas105, escenas106, escenas107, escenas108  # noqa: F401
import munecos as mu
import voz_corte
from engine3 import W, H, FPS, F, RED, tw, ease, wrap

e3.trim_silence = voz_corte.recorta     # el recorte antiguo se comía el final de las palabras de Lucía
e3.GAP = 0.10
SCENE_H = 506
e5.MW, e5.MX0 = 840, (W - 840) // 2      # ventana algo más grande que en v5
WIPE = 0.34
CAST_H = 500                 # alto del muñeco que asoma tras el titular
OTAN = [c for c in e5.NATO if c not in ("AT", "IE", "CY", "MT", "UA", "MD")] + ["TR"]
SIDES = {"izq": 262, "der": W - 262, "centro": W // 2}


def media7(img, it, t, y0):
    if "scene" in it:
        return e5.window_frame(img, y0, escenas.scene(it, t, e5.MW, SCENE_H), it.get("label"), it.get("src"), 1)
    if "clip" in it or "image" in it:
        return e5.media_item(img, it, max(t, 0) + (0.3 if "image" in it else 0), y0)
    return e5.media_item(img, it, t, y0)


def media_full(img, it, t, y0):
    """Clip a su tiempo pero con la ventana ya colocada (la entrada la hace la cortinilla)."""
    if "clip" in it:
        w, h = e5.MW, int(e5.MW * 9 / 16)
        fr = e5.clip_frames(it["clip"], it.get("ss", 0), w, h)
        n = min(len(fr) - 1, max(0, int(t * FPS)))
        return e5.window_frame(img, y0, Image.fromarray(fr[n]), it.get("label"), it.get("src"), 1)
    return media7(img, it, t, y0)


def plate(img, x, y, name, role, k):
    """Cartel con nombre y cargo, pegado al borde del titular."""
    if k <= 0 or not name:
        return
    d = ImageDraw.Draw(img)
    f1, f2 = F(32, "Black"), F(21, "Bold")
    w = max(tw(d, name.upper(), f1), tw(d, (role or "").upper(), f2)) + 40
    x = min(max(x, w / 2 + 40), W - w / 2 - 40)
    h = 80 if role else 52
    y = y - h - 8 + (1 - k) * 60
    lay = Image.new("RGBA", (W, H))
    ld = ImageDraw.Draw(lay)
    ld.rounded_rectangle((x - w / 2, y, x + w / 2, y + h), 10, fill=(14, 14, 16, int(240 * k)))
    ld.rectangle((x - w / 2, y + 10, x - w / 2 + 7, y + h - 10), fill=RED + (int(255 * k),))
    ld.text((x - tw(d, name.upper(), f1) / 2 + 3, y + 6), name.upper(), font=f1, fill=(255, 255, 255, int(255 * k)))
    if role:
        ld.text((x - tw(d, role.upper(), f2) / 2 + 3, y + 47), role.upper(), font=f2, fill=(200, 200, 205, int(255 * k)))
    img.paste(lay, (0, 0), lay)


def bubble(img, text, x, y, side, k):
    """Bocadillo con una frase real (entre comillas). (x, y) = boca del muñeco."""
    if k <= 0.02:
        return
    d0 = ImageDraw.Draw(img)
    f = F(38, "Black")
    ls = [" ".join(l) for l in wrap(d0, f"«{text}»", f, 360)]
    w = max(tw(d0, l, f) for l in ls) + 52
    h = len(ls) * 46 + 36
    x1 = x - 150 if side != "izq" else x + 150 + w
    x0, y0 = x1 - w, y - h / 2 - 50
    x0 = min(max(x0, 40), W - 40 - w)
    lay = Image.new("RGBA", (W, H))
    d = ImageDraw.Draw(lay)
    tip = [(x0 + w - 8, y0 + h * .5), (x0 + w - 8, y0 + h * .85), (x0 + w + 46, y0 + h * .95)] if side != "izq" else [(x0 + 8, y0 + h * .5), (x0 + 8, y0 + h * .85), (x0 - 46, y0 + h * .95)]
    d.rounded_rectangle((x0, y0, x0 + w, y0 + h), 26, fill=(255, 255, 255, 255), outline=(28, 21, 34, 255), width=6)
    d.polygon(tip, fill=(255, 255, 255, 255))
    d.line([tip[0], tip[2], tip[1]], fill=(28, 21, 34, 255), width=6, joint="curve")
    for i, l in enumerate(ls):
        d.text((x0 + 26, y0 + 14 + i * 46), l, font=f, fill=(20, 16, 24, 255))
    if k < 0.995 or k > 1.005:
        cx, cy = x0 + w, y0 + h
        s = max(k, 0.05)
        box = lay.crop((int(x0 - 60), int(y0 - 10), int(x0 + w + 60), int(y0 + h + 20)))
        b = box.resize((max(1, int(box.width * s)), max(1, int(box.height * s))), Image.BILINEAR)
        img.paste(b, (int(x0 - 60 + (box.width - b.width) * (1 if side != "izq" else 0)), int(y0 - 10 + (box.height - b.height))), b)
    else:
        img.paste(lay, (0, 0), lay)


@functools.lru_cache(None)
def _banda(a):
    m = Image.new("L", (e3.W, 190), 0)
    for y in range(190):
        k = math.sin(math.pi * y / 189) ** .7
        m.paste(int(a * k), (0, y, e3.W, y + 1))
    return m


@functools.lru_cache(16)
def _velo(k):
    """Velo oscuro difuminado detrás del título de portada: se lee aunque el mapa tenga banderas blancas."""
    col = Image.new("L", (1, 640))
    col.putdata([int(k / 10 * 175 * min(1, y / 130, (639 - y) / 130)) for y in range(640)])
    return col.resize((1080, 640))


def velo(img, k):
    k = round(k * 10)
    if k > 0:
        img.paste((8, 10, 20), (0, 520), _velo(k))


def banda(img):
    """Oscurece el fondo tras el subtítulo, solo si es claro o muy rojo (banderas, nieve)."""
    lum = 0
    for x in range(90, 900, 180):
        r, g, b = img.crop((x, 230, x + 180, 330)).convert("RGB").resize((1, 1), Image.BOX).getpixel((0, 0))
        lum = max(lum, .3 * r + .59 * g + .11 * b + max(0, r - max(g, b) - 50))      # una bandera roja también se come las palabras rojas
    a = int(max(0, min(1, (lum - 90) / 90)) * 150)
    if a > 4:
        img.paste((6, 10, 22), (0, 185), _banda(a // 5 * 5))


class Video7(e5.Video5):
    # ---- tiempos ----
    def at(self, s, ref):
        if isinstance(ref, dict) and ref.get("word"):
            l = self.lines[ref["line"]]
            ws, st = e3.word_starts(l["text"], l["_d"])
            w = ref["word"].lower().strip(".,:;¿?¡!")
            i = next((k for k, x in enumerate(ws) if x.lower().strip(".,:;¿?¡!") == w), 0)
            return l["_t"] + st[i] - 0.12 + ref.get("off", 0)
        return super().at(s, ref)

    def schedule(self, s):
        """Como en v5, pero los elementos con «at» entran en su frase y los demás se reparten antes."""
        if "_sched" in s:
            return s["_sched"]
        el = s.get("elements", {})
        t0, t1 = max(s["t0"], self.cover_until - 0.35 if s is self.spec["stories"][0] else 0), s["t1"]
        fixed = [(self.at(s, cd["at"]), {"stat": cd}) for cd in el.get("cards", []) if cd["type"] == "stat"]
        fixed += [(self.at(s, m["at"]), m) for m in s.get("media", []) if "at" in m]
        fixed.sort(key=lambda x: x[0])
        free = [m for m in s.get("media", []) if "at" not in m]
        out, cur = [], t0
        ends = [a for a, _ in fixed] + [t1]
        if ends[0] - cur > 0.5 and free:
            b = ends[0]
            weights = [1.0] * len(free)
            tot, a = sum(weights), cur
            for m, w in zip(free, weights):
                e = a + (b - cur) * w / tot
                out.append((a, e, m))
                a = e
        for (a, m), e in zip(fixed, ends[1:]):
            out.append((max(a, t0), e, m))
        if out:                                               # sin huecos
            out[0] = (t0, out[0][1], out[0][2])
        s["_sched"] = out
        return out

    def timeline(self):
        if not hasattr(self, "_tl"):
            self._tl = [(a, b, m, i) for i, s in enumerate(self.spec["stories"]) for a, b, m in self.schedule(s)]
        return self._tl

    def cast(self, s):
        if "_cast" not in s:
            r = []
            for c in s.get("cast", []):
                a = self.at(s, c["at"])
                b = self.at(s, c["until"]) if "until" in c else s["t1"] - 0.02
                r.append((a, b, c))
            s["_cast"] = r
        return s["_cast"]

    # ---- capas ----
    def draw_cast(self, img, s, t, base):
        for i, (a, b, c) in enumerate(self.cast(s)):
            if not a < t < b:
                continue
            x = c.get("x", SIDES[c.get("side", "der")])
            talk = False
            if c.get("talk"):
                l = self.lines[c["talk"]["line"]]
                talk = l["_t"] < t < l["_t"] + l["_d"]
            hands = mu.draw(img, c["who"], x, base, CAST_H, t - a, out=b - t, clip=base, gest=c.get("gest", "explica"), talk=talk, mouth=c.get("mouth", "s"), seed=i + 1)
            if hands and c.get("hold"):
                hx, hy = hands[1]
                escenas.put(img, c["hold"], hx, hy - 40, 110, 8 * math.sin(t * 5))
            plate(img, x, base, c.get("name"), c.get("role"), min(ease((t - a - 0.35) / 0.25), max(0, min(1, (b - t) / 0.25))))
            bb = c.get("bubble")
            if bb:
                tb = t - self.at(s, bb["at"])
                dur = bb.get("dur", 3.0)
                if 0 < tb < dur:
                    bubble(img, bb["text"], x, base - CAST_H * 0.66, c.get("side", "der"), mu.spring(tb, 0.4) * min(1, (dur - tb) / 0.2))

    def windows(self, img, t, ys):
        """Ventana de abajo con cortinilla entre elementos, también de una noticia a otra."""
        tl = self.timeline()
        k = next((j for j, (a, b, _, _) in enumerate(tl) if a <= t < b), None)
        if k is None:
            return
        a, b, it, si = tl[k]
        new = img.copy() if t - a < WIPE else img
        media_full(new, it, t - a, ys(si))
        if new is img:
            return
        if k > 0 and tl[k - 1][1] > a - 0.1:
            pa, _, pit, psi = tl[k - 1]
            media_full(img, pit, t - pa, ys(psi))
        x = int(W * (1 - ease((t - a) / WIPE)))
        y0 = min(ys(si), ys(tl[k - 1][3]) if k else H)
        img.paste(new.crop((x, y0, W, H)), (x, y0))
        if (W - e5.MW) // 2 < x < (W + e5.MW) // 2:
            yb = ys(si) + e5.BAR + int(e5.MW * 9 / 16)
            ImageDraw.Draw(img).rectangle((x - 4, ys(si) + 6, x + 4, yb), fill=RED)

    def y_media(self, i):
        """Alto fijo de la ventana de cada noticia, según lo que ocupa su titular."""
        s = self.spec["stories"][i]
        if "_ym" not in s:
            news = [cd for cd in s.get("elements", {}).get("cards", []) if cd["type"] == "news"]
            y = e5.HEAD_Y + 40
            if news:
                y = e5.headline_card(Image.new("RGB", (W, H)), news[0], 5, 5, 0) + 26
            s["_ym"] = int(y)
        return s["_ym"]

    def frame(self, t):
        if t >= self.voice_end:
            return super().frame(t)
        c = self.cam(t)
        img = e3.globe(*c)
        st = self.spec["stories"]
        s = next((x for x in st if x["t0"] <= t < x["t1"]), st[-1])
        tl = t - s["t0"]
        el = s.get("elements", {})
        if s.get("bloc_all"):
            e5.bloc_layer(img, c, OTAN, e5.BLUE, 0.42 * min(1, tl / 0.5))
        i = st.index(s)
        before = {x["code"] for x in st[i - 1].get("elements", {}).get("countries", [])} if i else set()
        for cc in el.get("countries", []):                    # si ya estaba pintado en la noticia anterior, sigue pintado
            if not cc.get("tint"):
                k = 1 if cc["code"] in before else min(1, max(0, (t - self.at(s, cc.get("at", 0.6))) / 0.35))
                e3.draw_country(img, cc["code"], c, cc.get("flag"), None, k, True)
        for ar in el.get("arcs", []):
            e4.arc4(img, ar["from"], ar["to"], c, t - self.at(s, ar.get("at", 0.3)), ar.get("dur", 1.2), ar.get("lift", 0.22))
        pins = el.get("pins", [])
        if len(pins) > 1 and "_izq" not in el:                # dos sitios juntos: la etiqueta del que está más al oeste va a la izquierda
            q = [e5.project5(p["lon"], p["lat"], c) for p in pins]
            el["_izq"] = [any(j != i and abs(b[1] - a[1]) < 56 and 0 <= b[0] - a[0] < 250 for j, b in enumerate(q)) for i, a in enumerate(q)]
        for n_p, p in enumerate(pins):
            ta = t - max(self.at(s, p.get("at", 0.9)), self.cover_until - 0.1 if s is st[0] and self.spec.get("cover", True) else 0)   # nunca detrás del texto de portada
            if ta > 0:
                e3.pin(img, e5.project5(p["lon"], p["lat"], c), p["label"], p.get("sub"), ta, len(pins) > 1 and el["_izq"][n_p])
        cover_on = t < self.cover_until and self.spec.get("cover", True)
        news = [cd for cd in el.get("cards", []) if cd["type"] == "news"]
        ym = self.y_media(i)
        if not cover_on or s is not st[0]:
            self.draw_cast(img, s, t, e5.HEAD_Y + 8 if news else ym)
        if news:
            cd = news[0]
            rl = cd.get("reads")
            e5.headline_card(img, cd, tl - 0.1, t - self.lines[rl]["_t"] if rl else 0, self.lines[rl]["_d"] if rl else 0, out_t=t - (s["t1"] - 0.2))
        self.windows(img, t, self.y_media)
        if cover_on:
            left = self.cover_until - t
            velo(img, min(1, left / .3))
            for i, cc in enumerate(self.spec.get("cover_cast", [])):
                h = cc.get("h", 760)
                mu.draw(img, cc["who"], cc["x"], 1920, h, t + 0.9, out=left + 0.02, gest=cc.get("gest", "explica"), talk=cc.get("talk", False), mouth=cc.get("mouth", "s"), seed=i + 1)
            e4.cover(img, t, self.cover_until, self.spec.get("cover_text"))
        for lid, ts, du in s["timed"]:
            l = self.lines[lid]
            if 0 <= t - ts <= du + e3.GAP and not l.get("nocap") and not cover_on:
                banda(img)
                e5.caption5(img, l.get("caption", l["text"]), set(l.get("keys", [])), t - ts, du)
        e3.brand(img, "")
        ImageDraw.Draw(img).text((54, 162), e5.HANDLE, font=F(32, "Bold"), fill=(240, 240, 240), stroke_width=2, stroke_fill=(0, 0, 0))
        return img

    def check(self):
        pr = super().check()
        for s in self.spec["stories"]:
            for m in s.get("media", []):
                p = m.get("clip") or m.get("image")
                if p and not os.path.exists(os.path.join(e3.BASE, p)):
                    pr.append(f"{s['id']}: falta {p}")
            for a, b, m in self.schedule(s):
                if b - a < 1.2 or b - a > 7.5:
                    pr.append(f"{s['id']}: {m.get('label') or 'dato'} dura {b - a:.1f} s en la ventana")
        return pr

    # ---- sonido ----
    def audio(self):
        import soundfile as sf
        super().audio()
        p = os.path.join(self.dir, "mix.wav")
        mix, SR = sf.read(p, dtype="float32")
        fx = np.zeros(len(mix), np.float32)
        rng = np.random.default_rng(5)

        def put(t0, x):
            i = int(max(t0, 0) * SR)
            x = x[:max(0, len(fx) - i)]
            fx[i:i + len(x)] += x

        def pop():
            tt = np.arange(int(0.16 * SR)) / SR
            return 0.20 * np.sin(2 * np.pi * np.cumsum(260 + 620 * np.clip(tt / 0.07, 0, 1)) / SR) * np.exp(-tt * 26)

        def swish():
            n = int(WIPE * SR)
            X = np.fft.rfft(rng.normal(0, 1, n))
            f = np.fft.rfftfreq(n, 1 / SR)
            x = np.fft.irfft(X * np.exp(-((f - 2200) / 1500) ** 2), n)
            return 0.07 * x / np.abs(x).max() * np.sin(np.pi * np.arange(n) / n) ** 2

        for a, _, _, _ in self.timeline()[1:]:
            put(a, swish())
        for s in self.spec["stories"]:
            for a, _, c in self.cast(s):
                put(a, pop())
                if c.get("bubble"):
                    put(self.at(s, c["bubble"]["at"]), pop())
        mix = mix + fx[:, None]
        mix *= 0.9 / np.abs(mix).max()
        sf.write(p, mix, SR)
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", p, "-af", "loudnorm=I=-14:TP=-1.5:LRA=9", "-ar", "48000", os.path.join(self.dir, "mix_norm.wav")], check=True)


if __name__ == "__main__":
    v, cmd = Video7(sys.argv[1]), sys.argv[2]
    if cmd == "audio":
        v.tts(); v.audio(); print(v.name, "total", round(v.total, 2))
        for s in v.spec["stories"]:
            print(" ", s["id"], round(s["t0"], 2), round(s["t1"], 2))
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
