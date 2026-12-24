"""Plantilla G24 v7: la v5 con muñecos (caricaturas animadas), escenas dibujadas y cambios encadenados.

Igual que g24v5 y además:
  guion["cover_cast"]: [{"who", "x", "gest", "mouth"?, "talk"?}]            muñecos grandes bajo el texto de la portada
  noticia["cast"]:  [{"who", "at", "until"?, "side": "izq|der", "gest", "name"?, "role"?, "hold"?, "talk"?: {"line": id},
                      "bubble"?: {"text", "at", "dur"?}}]                    muñeco que asoma por detrás del titular
     "at" puede llevar "word": sale justo cuando se dice esa palabra. Los bocadillos solo llevan frases reales.
  noticia["media"]: además de clip/image/faces, {"scene": "surtidor|pase|playa|bombas|barco|reyes|naranjas", ...} (ver escenas.py)
     y "at" para que un elemento entre en una frase concreta.
Uso: python3 g24v7.py guiones/X.py -> specs/X.json ; después engine7.py como engine5.
"""
import json, os, runpy, sys
import g24v5


def build(g):
    spec = g24v5.build(g)
    spec["template"] = "g24-v7"
    spec["cover_cast"] = g.get("cover_cast", [])
    for st, src in zip(spec["stories"], [g["hook"]] + g["stories"]):
        st["cast"] = src.get("cast", [])
        for k in ("bloc", "bloc_all"):
            if k in src:
                st[k] = src[k]
        for c in st["cast"] + spec["cover_cast"]:
            if not os.path.isdir(os.path.join("media", "munecos", c["who"])):
                print(f"AVISO: falta el muñeco {c['who']} (tools/munecos.py)")
    return spec


if __name__ == "__main__":
    spec = build(runpy.run_path(sys.argv[1])["GUION"])
    out = os.path.join("specs", spec["name"] + ".json")
    json.dump(spec, open(out, "w"), ensure_ascii=False, indent=1)
    print(out)
