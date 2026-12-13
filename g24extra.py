"""G24 — piezas extra de cada locución (0 caracteres de voz más) y cola para Claude Code.

De un reel diario ya locutado (specs/X.json + v3/X/voz/*.mp3) saca:
  clips     : vídeos de 15-25 s de una sola noticia, con portada «ÚLTIMA HORA · LUGAR» y la pregunta final
  carousel  : imágenes 1080x1350 para un carrusel de Instagram (portada + una por noticia + pregunta)
  queue     : manifiesto cola/AAAA-MM-DD.json que lee Claude Code para programar en Metricool

Uso:
  python3 g24extra.py specs/X.json clips kal zap est     # -> specs/X_clip_<id>.json + v3/X_clip_<id>/voz/*.mp3 (copiados)
  python3 g24extra.py specs/X_clip_kal.json render       # audio + render en 2 partes + final -> v3/X_clip_kal.mp4
  python3 g24extra.py specs/X.json carousel              # -> v3/X/carrusel/01.jpg … (hace falta haber corrido «audio»)
  python3 g24extra.py specs/X.json publish kal zap est   # copia mp4 y carrusel a videos/ y carruseles/ y escribe cola/<fecha>.json
"""
import copy, datetime, glob, json, os, re, shutil, subprocess, sys

from PIL import Image, ImageDraw

import engine4 as e4
from engine4 import e3, W, H, F, tw

BASE = e3.BASE
REPO_RAW = "https://raw.githubusercontent.com/guillermobernabeu/g24-reels/plantilla-v4/"
TZ = "Europe/Madrid"
# Horario por defecto (Madrid). D = día del reel. Se puede cambiar a mano en el manifiesto antes de hacer push.
HORARIO = {"reel": (0, "20:30"), "clips": [(1, "09:00"), (1, "14:00"), (2, "09:00"), (2, "14:00"), (3, "09:00")],
           "carousel": (1, "18:00")}


def load(p):
    return json.load(open(p))


def date_of(name):
    return datetime.date.fromisoformat(name[:10])


def question_story(spec):
    return next((s for s in spec["stories"] if s["id"] == "q"), spec["stories"][-1])


def hashtags(spec):
    tags = re.findall(r"#\w+", spec.get("post", ""))
    return " ".join(tags) if tags else "#geopolitica #noticias"


# ---------------- clips de una noticia ----------------
def make_clip(spec_path, sid):
    spec = load(spec_path)
    st = {s["id"]: s for s in spec["stories"]}
    if sid not in st:
        sys.exit(f"no existe la noticia {sid}; hay: {', '.join(st)}")
    s, q = copy.deepcopy(st[sid]), copy.deepcopy(question_story(spec))
    s["lead"] = 0.05
    place = s.get("elements", {}).get("pill", sid.upper())
    name = f"{spec['name']}_clip_{sid}"
    cards = [c for c in s.get("elements", {}).get("cards", []) if c["type"] == "news"]
    head = cards[0]["headline"] if cards else s["lines"][0]["text"]
    outlet = ", ".join(dict.fromkeys(c["outlet"] for c in cards)) or "ver post del día"
    qtext = q["lines"][0].get("caption", q["lines"][0]["text"])
    post = f"{head} 🌍\n{qtext.split('?')[0]}? 👇\nFuente: {outlet}.\n{hashtags(spec)}"
    clip = {"name": name, "tempo": spec.get("tempo", 1.1), "brand_sub": spec.get("brand_sub", "@geo24.news"),
            "template": "g24-v4-clip", "parent": spec["name"], "cover_until": 1.8,
            "cover_text": ["ÚLTIMA HORA", place.split("·")[0].strip(), ""], "stories": [s, q], "post": post}
    out = os.path.join(BASE, "specs", name + ".json")
    json.dump(clip, open(out, "w"), ensure_ascii=False, indent=1)
    # la voz es la misma del reel: se copian los mp3 (0 caracteres nuevos)
    src = os.path.join(BASE, "v3", spec["name"], "voz")
    dst = os.path.join(BASE, "v3", name, "voz")
    os.makedirs(dst, exist_ok=True)
    falta = []
    for l in s["lines"] + q["lines"]:
        f = os.path.join(src, l["id"] + ".mp3")
        if os.path.exists(f):
            shutil.copy(f, dst)
        else:
            falta.append(l["id"])
    if falta:
        print(f"AVISO {name}: faltan los mp3 de {', '.join(falta)} en {src}")
    return out


def render(spec_path, parts=2):
    py = [sys.executable, os.path.join(BASE, "engine4.py"), spec_path]
    subprocess.run(py + ["audio"], check=True)
    ps = [subprocess.Popen(py + ["part", str(i), str(parts)]) for i in range(parts)]
    if any(p.wait() for p in ps):
        sys.exit("falló el render")
    env = dict(os.environ, G24_CRF=os.environ.get("G24_CRF", "24"))
    subprocess.run(py + ["final", str(parts)], check=True, env=env)
    return os.path.join(BASE, "v3", load(spec_path)["name"] + ".mp4")


# ---------------- carrusel ----------------
Y0, CH = 285, 1350   # recorte 4:5 del fotograma 9:16


def _crop(img):
    c = img.crop((0, Y0, W, Y0 + CH))
    e3.brand(c, "")
    ImageDraw.Draw(c).text((54, 162), e4.HANDLE, font=F(32, "Bold"), fill=(235, 235, 235))
    return c


def card_height(c):
    if c.get("type") == "stat":
        return 160 + 96 * len(c["rows"])
    if c.get("type") == "news":
        dd = ImageDraw.Draw(Image.new("RGB", (1, 1)))
        n = len(e3.wrap(dd, c["headline"], F(50, "Bold"), W - 128 - 80))
        return 112 + n * 64 + 52 + (330 if c.get("image") else 0)
    return 0


def carousel(spec_path):
    v = e4.Video4(spec_path)
    if not hasattr(v, "total"):
        sys.exit("primero: python3 engine4.py <spec> audio")
    out = os.path.join(v.dir, "carrusel")
    os.makedirs(out, exist_ok=True)
    for f in glob.glob(os.path.join(out, "*.jpg")):
        os.remove(f)
    v.no_caps = True
    st = v.spec["stories"]
    slides = []
    # 1) portada: fotograma de la portada fija + fecha
    im = v.frame(min(1.0, v.cover_until - 0.4))
    d = ImageDraw.Draw(im)
    fecha = date_of(v.name)
    meses = ["ENE", "FEB", "MAR", "ABR", "MAY", "JUN", "JUL", "AGO", "SEP", "OCT", "NOV", "DIC"]
    txt = f"{fecha.day} {meses[fecha.month - 1]} {fecha.year}"
    d.text(((W - tw(d, txt, F(48, "Bold"))) / 2, 1250), txt, font=F(48, "Bold"), fill=(230, 230, 230))
    e4.text_box(im, "Desliza →", set(), 1420, fs=44)
    slides.append(im)
    # 2) una por noticia (sin el gancho): momento en que su primera tarjeta o cita está entera
    for s in st[1:]:
        el = s.get("elements", {})
        evs = [v.at(s, c["at"]) for c in el.get("cards", [])] + [v.at(s, q["at"]) for q in el.get("quotes", [])]
        extra = 1.2
        for c in el.get("cards", []):
            # que la tarjeta quepa entera en el recorte 4:5 (y que las filas de las estadísticas ya hayan entrado)
            h = card_height(c)
            if h and c.get("y", 1150) + h > Y0 + CH - 40:
                c["y"] = max(700, Y0 + CH - 40 - h)
            if c.get("type") == "stat":
                extra = max(extra, 0.25 + 0.35 * (len(c["rows"]) - 1) + 0.5)
        t = min(evs) + extra if evs else s["t0"] + (s["t1"] - s["t0"]) * 0.7
        t = max(t, s["t0"] + e3.FLY + 0.3)   # la cámara ya ha llegado al sitio del que se habla (nunca a mitad de vuelo)
        t = min(t, s["t1"] - 0.05)
        im = v.frame(t)
        l = s["lines"][0]
        e4.text_box(im, l.get("caption", l["text"]), set(l.get("keys", [])), 560 if el.get("cards") else 700,
                    fs=50 if el.get("cards") else 56)
        slides.append(im)
    paths = []
    for i, im in enumerate(slides):
        p = os.path.join(out, f"{i + 1:02d}.jpg")
        _crop(im).save(p, quality=90)
        paths.append(p)
    # hoja de revisión
    th = [Image.open(p).resize((270, 338)) for p in paths]
    sheet = Image.new("RGB", (270 * len(th), 338))
    for i, t_ in enumerate(th):
        sheet.paste(t_, (i * 270, 0))
    sheet.save(os.path.join(out, "_sheet.jpg"), quality=85)
    return paths


# ---------------- cola para Claude Code ----------------
def when(day0, rule):
    off, hhmm = rule
    return f"{(day0 + datetime.timedelta(days=off)).isoformat()}T{hhmm}:00"


def publish(spec_path, clip_ids):
    spec = load(spec_path)
    name = spec["name"]
    d0 = date_of(name)
    os.makedirs(os.path.join(BASE, "videos"), exist_ok=True)
    os.makedirs(os.path.join(BASE, "cola"), exist_ok=True)
    piezas = []

    def video(nm, tipo, post, hora, titulo=None):
        src = os.path.join(BASE, "v3", nm + ".mp4")
        if not os.path.exists(src):
            print(f"AVISO: falta {src}, no entra en la cola")
            return
        dst = os.path.join("videos", nm + ".mp4")
        shutil.copy(src, os.path.join(BASE, dst))
        mb = os.path.getsize(src) / 1e6
        if mb > 40:
            print(f"AVISO: {nm}.mp4 pesa {mb:.0f} MB (>40)")
        piezas.append({"id": nm, "tipo": tipo, "archivo": dst, "media": [REPO_RAW + dst],
                       "redes": ["tiktok", "instagram"], "fecha": hora, "texto": post,
                       "titulo_tiktok": titulo or post.split("\n")[0][:90], "estado": "pendiente"})

    hora_reel = (0, spec["hora"]) if spec.get("hora") else HORARIO["reel"]  # piezas extra: hora propia
    video(name, "reel", spec.get("post", ""), when(d0, hora_reel))
    for i, cid in enumerate(clip_ids):
        cs = os.path.join(BASE, "specs", f"{name}_clip_{cid}.json")
        if os.path.exists(cs):
            video(f"{name}_clip_{cid}", "clip", load(cs)["post"], when(d0, HORARIO["clips"][i % len(HORARIO["clips"])]))
    car = sorted(glob.glob(os.path.join(BASE, "v3", name, "carrusel", "[0-9]*.jpg")))
    if car:
        dst = os.path.join("carruseles", name)
        os.makedirs(os.path.join(BASE, dst), exist_ok=True)
        media = []
        for p in car:
            shutil.copy(p, os.path.join(BASE, dst))
            media.append(REPO_RAW + dst + "/" + os.path.basename(p))
        piezas.append({"id": name + "_carrusel", "tipo": "carrusel", "archivo": dst, "media": media,
                       "redes": ["instagram"], "fecha": when(d0, HORARIO["carousel"]),
                       "texto": spec.get("post", ""), "estado": "pendiente"})
    # voz del día: se guarda para poder sacar más clips otro día sin volver a locutar
    vsrc = os.path.join(BASE, "v3", name, "voz")
    if os.path.isdir(vsrc):
        shutil.copytree(vsrc, os.path.join(BASE, "voz", name), dirs_exist_ok=True)
    man = {"fecha_reel": d0.isoformat(), "zona": TZ, "marca": "geo24news", "blogId": 8661202, "piezas": piezas}
    p = os.path.join(BASE, "cola", f"{name}.json")
    json.dump(man, open(p, "w"), ensure_ascii=False, indent=1)
    return p


if __name__ == "__main__":
    sp, cmd, args = sys.argv[1], sys.argv[2], sys.argv[3:]
    if cmd == "clips":
        for a in args:
            print(make_clip(sp, a))
    elif cmd == "render":
        print(render(sp))
    elif cmd == "carousel":
        print("\n".join(carousel(sp)))
    elif cmd == "publish":
        print(publish(sp, args))
    else:
        sys.exit(__doc__)
