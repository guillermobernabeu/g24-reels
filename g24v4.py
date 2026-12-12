"""Plantilla G24 v4: guion corto -> spec completo para engine4.py.

Un guion es un dict con:
  name   : "AAAA-MM-DD_24h"
  hook   : el gancho (segundos 0-3) -> {"cam", "drift"?, "arcs"?, "countries"?, "enemy"?, "lines": [...]}
  stories: 5-6 noticias del mismo hilo -> cada una:
           {"id", "place", "cam": [lon, lat, R], "drift"?, "countries": ["pl"], "enemy": ["ru"],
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
import json, os, runpy, sys

ENEMY_TINT = [165, 18, 18]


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
    st = {"id": sid, "cam": s["cam"], "lines": lines, "elements": el,
          "lead": s.get("lead", 0.05 if intro else 0.15), "tail": s.get("tail", 0.05)}
    if "drift" in s:
        st["drift"] = s["drift"]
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
