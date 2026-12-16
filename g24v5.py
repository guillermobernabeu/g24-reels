"""Plantilla G24 v5 (estilo Motion Media): guion corto -> spec para engine5.py.

Igual que g24v4 (ver su docstring) y además, en el gancho y en cada noticia:
  "media": lista de lo que sale en la ventana bajo el titular, en orden (cambia cada ~3 s):
     {"clip": "media/clips/x.mp4", "ss": 2, "label": "Kremlin, Moscú", "src": "KREMLIN.RU", "vertical"?: true}
     {"image": "media/AAAA-MM-DD_24h/x.jpg", "label": "...", "src": "..."}
     {"faces": [{"name": "Vladimir Putin", "role": "Presidente de Rusia", "flag": "ru", "quote"?: "frase corta"}]}
  Las caras salen de media/people/<nombre_sin_tildes>.jpg (o "photo": ruta). Clips y caras con tools/media5.py.
Uso: python3 g24v5.py guiones/X.py  -> specs/X.json
"""
import json, os, runpy, sys
import g24v4

g24v4.UP = 90          # en v5 el globo está más arriba (engine5.CY): el sitio queda sobre el titular


def build(g):
    spec = g24v4.build(g)
    spec["template"] = "g24-v5"
    srcs = [g["hook"]] + g["stories"]
    for st, src in zip(spec["stories"], srcs):
        missing = []
        med = []
        for it in src.get("media", []):
            p = it.get("clip") or it.get("image")
            if p and not os.path.exists(p):
                missing.append(p)
                continue
            med.append(it)
        st["media"] = med
        for p in missing:
            print(f"AVISO: falta {p} ({st['id']}), se omite")
        for it in med:
            for fc in it.get("faces", []):
                import engine3
                if not engine3.person_photo(fc["name"], fc.get("photo")):
                    print(f"AVISO: falta la foto de {fc['name']} (media/people/)")
    return spec


if __name__ == "__main__":
    g = runpy.run_path(sys.argv[1])["GUION"]
    spec = build(g)
    os.makedirs("specs", exist_ok=True)
    out = os.path.join("specs", spec["name"] + ".json")
    json.dump(spec, open(out, "w"), ensure_ascii=False, indent=1)
    print(out)
