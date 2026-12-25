"""Deja en assets/countries.json el Sáhara Occidental (EH) separado de Marruecos (MA) por el paralelo 27° 40'.

El mapa de origen pinta como Marruecos todo lo que controla. Se ejecutó una vez (25-12-2026); necesita shapely.
"""
import json
from shapely.geometry import box, mapping, shape
from shapely.ops import unary_union

C = json.load(open("assets/countries.json"))
ma, eh, LAT = shape(C["MA"]).buffer(0), shape(C["EH"]).buffer(0), 27.667
sur = ma.intersection(box(-20, 0, 10, LAT))


def geo(g):
    g = max(g.geoms, key=lambda p: p.area) if g.geom_type == "MultiPolygon" else g
    return {"type": "Polygon", "coordinates": [[list(q) for q in g.exterior.coords]]}


C["MA"] = geo(ma.intersection(box(-20, LAT, 10, 40)))
C["EH"] = geo(unary_union([sur.buffer(.02), eh.buffer(.02)]).buffer(-.02))
json.dump(C, open("assets/countries.json", "w"), separators=(",", ":"))
print({k: [round(v, 2) for v in shape(C[k]).bounds] for k in ("MA", "EH")})
