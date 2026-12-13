"""Plantilla G24 v4: guion corto -> spec completo para engine4.py.

Un guion es un dict con:
  name   : "AAAA-MM-DD_24h"
  hook   : el gancho (segundos 0-3) -> {"cam", "drift"?, "arcs"?, "countries"?, "enemy"?, "lines": [...]}
  stories: 5-6 noticias del mismo hilo -> cada una:
           {"id", "place", "focus": "us" | [lon, lat] (o "cam": [lon, lat, R]), "zoom"?, "drift"?,
            "countries": ["pl"], "enemy": ["ru"],
           REGLA FIJA: la cámara enseña el sitio del que se habla en esa noticia, nunca el mar.
           Si una noticia habla de dos sitios lejanos (Washington y Kiev), sepárala en dos noticias.
            "pins"?, "arcs"?, "missiles"?, "drones"?, "people"?, "quotes"?, "flags"?,
            "lines": [{"text", "keys"?, "caption"?, "say"?, "card"?}]}
           card (aparece al empezar esa frase):
             {"type": "news", "outlet", "kind": agency|paper|tv|social|data, "date", "headline",
              "keys"?, "image"?, "credit"?, "reads"?: true}
             {"type": "photo", "image", "credit", "label"}
             {"type": "stat", "title", "rows": [["3", "misiles"]], "note"?}
  post   : texto del post (banderas, una línea por noticia, pregunta, fuentes, hashtags)

Lo fijo (portada, estilo, @geo24.news, música, sin cierre) lo pone el motor, no el guion.
Uso: python3 g24v4.py guiones/X.py  -> specs/X.json
"""
import json, math, os, runpy, sys

ENEMY_TINT = [165, 18, 18]
_GEO = None
UP = 240  # px: el sitio enfocado queda por encima del centro, en la zona libre sobre las tarjetas


def focus_cam(focus, R=None):
    """Cámara centrada en el sitio del que se habla (REGLA FIJA: el globo enseña ese lugar, nunca el mar).
    focus: código ISO ("us") -> centro y zoom del país (su trozo más grande); o [lon, lat] de una ciudad."""
    global _GEO
    if isinstance(focus, str):
        if _GEO is None:
            _GEO = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets", "countries.json")))
        g = _GEO[focus.upper()]
        polys = g["coordinates"] if g["type"] == "MultiPolygon" else [g["coordinates"]]
        ring = max((p[0] for p in polys), key=len)
        lons, lats = [a for a, b in ring], [b for a, b in ring]
        lo0, lo1, la0, la1 = min(lons), max(lons), min(lats), max(lats)
        lon, lat = (lo0 + lo1) / 2, (la0 + la1) / 2
        if R is None:
            w = max(math.radians(lo1 - lo0) * math.cos(math.radians(lat)), 0.02)
            h = max(math.radians(la1 - la0), 0.02)
            R = max(900, min(4200, min(560 / w, 420 / h)))
        return [round(lon, 2), round(lat - math.degrees(UP / R), 2), round(R)]
    R = R or 2200
    return [focus[0], round(focus[1] - math.degrees(UP / R), 2), R]


def countries_el(s):
    out = []
    for i, c in enumerate(s.get("countries", [])):
        out.append({"code": c.upper(), "flag": c.lower(), "at": 0.5 + 0.25 * i})
    for c in s.get("enemy", []):
        out.append({"code": c.upper(), "tint": ENEMY_TINT, "at": 0.4})
    return out


def build_story(s, intro=False):
    sid = s["id"]
    el = {}
    if s.get("place"):
        el["pill"] = s["place"].upper()
    cs = countries_el(s)
    if cs:
        el["countries"] = cs
    for k in ("pins", "arcs", "missiles", "drones", "people", "quotes", "flags", "frontlines", "tankers"):
        if k in s:
            el[k] = s[k]
    lines, cards = [], []
    for i, l in enumerate(s["lines"]):
        lid = f"{sid}{i + 1}"
        line = {"id": lid, "text": l["text"], "keys": l.get("keys", [])}
        for k in ("caption", "say", "nocap"):
            if k in l:
                line[k] = l[k]
        lines.append(line)
        card = l.get("card")
        if card and card.get("image") and not os.path.exists(card["image"]):
            # imagen aún no disponible: la tarjeta va sin foto (o se omite si solo era foto)
            print(f"AVISO: falta {card['image']}, tarjeta sin foto")
            card = None if card["type"] == "photo" else {k: v for k, v in card.items() if k not in ("image", "credit")}
        if card:
            cd = dict(card)
            cd["at"] = {"line": lid, "off": cd.pop("off", -0.1)}
            if cd.pop("reads", False):
                cd["reads"] = lid
            if cd["type"] == "news":
                cd.setdefault("note", f"Titular · fuente: {cd['outlet']}" + (" (traducido)" if cd.pop("translated", False) else ""))
                cd.setdefault("color", [20, 20, 20])
                cd.setdefault("kind", "paper")
            cards.append(cd)
    if cards:
        el["cards"] = cards
    cam = s.get("cam") or focus_cam(s["focus"], s.get("zoom"))
    st = {"id": sid, "cam": cam, "lines": lines, "elements": el,
          "lead": s.get("lead", 0.05 if intro else 0.15), "tail": s.get("tail", 0.05)}
    if "drift" in s:
        st["drift"] = s["drift"]
    if "focus" in s:
        st["focus"] = s["focus"]
    return st


def build(g):
    hook = dict(g["hook"]); hook.setdefault("id", "intro")
    stories = [build_story(hook, intro=True)] + [build_story(s) for s in g["stories"]]
    return {"name": g["name"], "tempo": g.get("tempo", 1.12), "brand_sub": "@geo24.news",
            "template": "g24-v4", "stories": stories, "post": g.get("post", ""),
            **{k: g[k] for k in ("cover_text", "hora") if k in g}}


if __name__ == "__main__":
    g = runpy.run_path(sys.argv[1])["GUION"]
    spec = build(g)
    os.makedirs("specs", exist_ok=True)
    out = os.path.join("specs", spec["name"] + ".json")
    json.dump(spec, open(out, "w"), ensure_ascii=False, indent=1)
    print(out)
