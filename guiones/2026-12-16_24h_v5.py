# Reel 16-12-2026 en estilo v5 (Motion Media): mismo guion y voz que guiones/2026-12-16_24h.py + ventana de clips y caras.
import copy, runpy, os
_g = runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "2026-12-16_24h.py"))["GUION"]
GUION = copy.deepcopy(_g)
GUION["name"] = "2026-12-16_24h_v5"
P = lambda n, r, f, **k: dict(name=n, role=r, flag=f, **k)
PUTIN = P("Vladimir Putin", "Presidente de Rusia", "ru")
ZEL = P("Volodímir Zelenski", "Presidente de Ucrania", "ua")
GUION["hook"]["media"] = [
    {"image": "media/2026-12-16_24h/nl.jpg", "label": "La Haya, Países Bajos", "src": "WIKIMEDIA COMMONS"},
    {"faces": [PUTIN, ZEL]},
]
M = {
 "nl": [{"image": "media/2026-12-16_24h/nl.jpg", "label": "La Haya", "src": "WIKIMEDIA COMMONS"},
        {"clip": "media/clips/kremlin.mp4", "ss": 1, "label": "Kremlin, Moscú", "src": "KREMLIN.RU"},
        {"faces": [P("Mark Rutte", "Secretario general de la OTAN", "nl"), PUTIN]}],
 "fi": [{"image": "media/2026-12-16_24h/fi.jpg", "label": "Frontera Finlandia-Rusia", "src": "WIKIMEDIA COMMONS"},
        {"clip": "media/clips/drone.mp4", "ss": 3, "label": "Drones", "src": "ARCHIVO"}],
 "kie": [{"clip": "media/clips/kyiv.mp4", "ss": 0, "label": "Kiev", "src": "ARCHIVO"},
         {"clip": "media/clips/patriot.mp4", "ss": 1, "label": "Defensa antiaérea", "src": "EJÉRCITO DE EE. UU."},
         {"faces": [P("Volodímir Zelenski", "Presidente de Ucrania", "ua", quote="Si el precio soy yo, estoy listo"), PUTIN]},
         {"clip": "media/clips/zel.mp4", "ss": 2, "label": "Volodímir Zelenski", "src": "PRESIDENCIA DE UCRANIA · ARCHIVO"}],
 "gut": [{"faces": [ZEL, PUTIN, P("Donald Trump", "Media en el canje", "us")]},
         {"clip": "media/clips/putin2.mp4", "ss": 2, "label": "Vladimir Putin", "src": "KREMLIN.RU"}],
 "es": [{"image": "media/2026-12-16_24h/es.jpg", "label": "Fragata Santa María", "src": "ARCHIVO"},
        {"faces": [P("Pedro Sánchez", "Presidente del Gobierno", "es")]},
        {"clip": "media/clips/drone.mp4", "ss": 8, "label": "Drones", "src": "ARCHIVO"}],
 "q": [{"faces": [PUTIN, ZEL, P("Mark Rutte", "Secretario general de la OTAN", "nl")]}],
}
for st in GUION["stories"]:
    st["media"] = M.get(st["id"], [])
