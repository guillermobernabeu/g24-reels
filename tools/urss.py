"""Añade a assets/countries.json la Unión Soviética: SU (1945-1991, 15 repúblicas) y SQ (1936, sin bálticos ni Moldavia; fronteras actuales, aproximado)."""
import json
from shapely.geometry import MultiPolygon, mapping, shape
from shapely.ops import unary_union
R = "RU UA BY GE AM AZ KZ UZ TM KG TJ".split()
d = json.load(open("assets/countries.json"))
for c, L in (("SQ", R), ("SU", R + ["EE", "LV", "LT", "MD"])):
    u = unary_union([shape(d[x]).buffer(.03) for x in L]).buffer(-.03).simplify(.01)
    P = [p for p in (u.geoms if isinstance(u, MultiPolygon) else [u])]
    d[c] = json.loads(json.dumps({"type": "MultiPolygon", "coordinates": [mapping(p)["coordinates"][:1] for p in P]}))
    print(c, len(P))
json.dump(d, open("assets/countries.json", "w"))
