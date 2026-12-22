"""Prueba del motor v6: dos noticias del reel del 16-12-2026 (mismas frases y voz) con cámara 3D."""
import copy, json, os
B = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
src = json.load(open(os.path.join(B, "specs", "2026-12-16_24h_v5.json")))
st = {s["id"]: copy.deepcopy(s) for s in src["stories"]}
fi, kie = st["fi"], st["kie"]

fi["lead"] = 0.5
fi["cam"] = [28.0, 63.2, 1900, 40, 14]
fi["shots"] = [{"at": {"line": "fi2", "off": -0.5}, "cam": [29.4, 64.0, 2900, 50, 32], "dur": 1.8}]
fi["elements"].pop("pill", None)
fi["media_at"] = 2.1
fi["elements"]["cards"][0]["at"] = 1.8
fi["elements"]["countries"][0]["label_at"] = [25.5, 62.6]
fi["elements"]["borders"] = [{"a": "FI", "b": "RU", "at": {"line": "fi2", "off": -0.1}, "dur": 2.2}]

kie["cam"] = [31.6, 48.9, 2100, 42, -14]
kie["tail"] = 0.6
kie["shots"] = [{"at": {"line": "kie2", "off": -0.2}, "cam": [31.2, 49.2, 3000, 34, 6], "dur": 1.8}]
kie["elements"].pop("pill", None)
kie["elements"]["countries"][0]["label_at"] = [31.5, 47.9]
kie["elements"]["pins"][0]["at"] = 0.9
kie["elements"]["missiles"] = [
    {"from": [41.5, 52.5], "to": [30.52, 50.45], "at": {"line": "kie1", "off": 0.55}, "dur": 1.15},
    {"from": [38.5, 47.0], "to": [30.9, 50.2], "at": {"line": "kie1", "off": 0.95}, "dur": 1.15},
    {"from": [36.0, 53.8], "to": [30.2, 50.7], "at": {"line": "kie1", "off": 1.4}, "dur": 1.0},
]
spec = {"name": "prueba_v6", "template": "g24-v6", "tempo": src.get("tempo", 1.0), "brand_sub": "@geo24.news", "cover": False,
        "start_cam": [5, 30, 640, 0, -30], "start_dur": 1.9, "stories": [fi, kie], "post": ""}
json.dump(spec, open(os.path.join(B, "specs", "prueba_v6.json"), "w"), ensure_ascii=False, indent=1)
