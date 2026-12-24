"""Muñecos (caricaturas) de G24: se dibujan en SVG y se guardan por piezas para poder animarlos.

  python3 tools/munecos.py [nombre ...]   -> media/munecos/<nombre>/{torso,detras,cabeza,cejas,ojos,ojos_c,boca_s,boca_a,boca_o,delante,brazo,ante}.png
                                              y luego «python3 munecos.py» hace media/munecos/hoja.jpg (todos juntos, para revisarlos)
Son dibujos: rasgos exagerados pero nunca humillantes. El movimiento lo pone munecos.py (en la raíz).
Un personaje nuevo = una entrada en CAST. Lienzo de 900x1100; cuello en (450, 610).
"""
import json, os, subprocess, sys, tempfile

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(BASE, "media", "munecos")
from munecos_cast import CAST
from munecos_draw import arms, brows, eyes, head, mouth


def svg(inner, w=900, h=1100):
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">{inner}</svg>'


def parts(c):
    up, fo = arms(c)
    return {"torso": svg(c["torso"](c)), "detras": svg(c.get("pelo_detras", "")), "cabeza": svg(head(c)), "cejas": svg(brows(c)), "ojos": svg(eyes(c)), "ojos_c": svg(eyes(c, True)),
            "boca_s": svg(mouth(c, "s")), "boca_a": svg(mouth(c, "a")), "boca_o": svg(mouth(c, "o")), "delante": svg(c.get("delante", "")),
            "brazo": svg(up, 200, 330), "ante": svg(fo, 200, 330)}


def main(names):
    tmp = tempfile.mkdtemp()
    jobs = []
    for n in names:
        os.makedirs(os.path.join(OUT, n), exist_ok=True)
        for k, s in parts(CAST[n]).items():
            jobs.append({"svg": s, "out": os.path.join(OUT, n, k + ".png")})
    json.dump(jobs, open(os.path.join(tmp, "jobs.json"), "w"))
    js = """const {chromium}=require('playwright');const fs=require('fs');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:900,height:1100}});
for(const j of JSON.parse(fs.readFileSync(process.argv[2]))){await p.setContent('<body style="margin:0;background:transparent">'+j.svg.replace('<svg ','<svg style="display:block" ')+'</body>');
await (await p.$('svg')).screenshot({path:j.out,omitBackground:true});}await b.close();})();"""
    open(os.path.join(tmp, "r.js"), "w").write(js)
    subprocess.run(["node", os.path.join(tmp, "r.js"), os.path.join(tmp, "jobs.json")], check=True)


if __name__ == "__main__":
    main(sys.argv[1:] or list(CAST))
