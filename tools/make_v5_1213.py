import json
s = json.load(open("specs/2026-12-13_24h.json"))
s["name"] = "2026-12-13_24h_v5"
s["template"] = "g24-v5"
P = lambda n, r, f, **k: dict(name=n, role=r, flag=f, **k)
M = {
 "intro": [{"faces": [P("Vladimir Putin", "Presidente de Rusia", "ru"), P("Volodímir Zelenski", "Presidente de Ucrania", "ua"), P("Donald Trump", "Presidente de EE. UU.", "us")]}],
 "tre": [{"clip": "media/clips/putin2.mp4", "ss": 2, "label": "Vladimir Putin", "src": "KREMLIN.RU"},
         {"faces": [P("Yuri Ushakov", "Asesor de Putin", "ru", quote="Confirmamos las dos pausas"), P("Steve Witkoff", "Enviado de Trump", "us", quote="El mayor canje de la guerra")]},
         {"clip": "media/clips/kremlin.mp4", "ss": 1, "label": "Kremlin, Moscú", "src": "KREMLIN.RU"}],
 "tru": [{"clip": "media/clips/oval.mp4", "ss": 3, "label": "Trump y Zelenski", "src": "CASA BLANCA · ARCHIVO"},
         {"faces": [P("Donald Trump", "«Ve a Moscú a negociar»", "us"), P("Volodímir Zelenski", "Pide misiles Patriot", "ua")]},
         {"clip": "media/clips/trump_g20.mp4", "ss": 4, "label": "Donald Trump", "src": "CASA BLANCA", "vertical": True}],
 "pat": [{"clip": "media/clips/patriot.mp4", "ss": 1, "label": "Sistema Patriot", "src": "EJÉRCITO DE EE. UU."},
         {"clip": "media/clips/zel.mp4", "ss": 2, "label": "Volodímir Zelenski", "src": "PRESIDENCIA DE UCRANIA · ARCHIVO"}],
 "kyi": [{"clip": "media/clips/kyiv.mp4", "ss": 0, "label": "Kiev", "src": "ARCHIVO · 1 DIC 2026"},
         {"clip": "media/clips/drone.mp4", "ss": 3, "label": "Ataque en Ucrania", "src": "ARCHIVO"}],
 "mos": [{"faces": [P("Serguéi Sobianin", "Alcalde de Moscú", "ru", quote="Más de 600 drones")]},
         {"clip": "media/clips/kremlin.mp4", "ss": 8, "label": "Moscú", "src": "KREMLIN.RU"}],
 "eu": [{"clip": "media/clips/brussels.mp4", "ss": 2, "label": "Bruselas", "src": "COMISIÓN EUROPEA"},
        {"faces": [P("Volodímir Zelenski", "Invitado a Bruselas el jueves 17", "ua")]}, {"clip": "media/clips/zel.mp4", "ss": 9, "label": "Volodímir Zelenski", "src": "PRESIDENCIA DE UCRANIA · ARCHIVO"}],
 "bel": [{"clip": "media/clips/brussels.mp4", "ss": 9, "label": "Bruselas, Bélgica", "src": "COMISIÓN EUROPEA"}],
 "es": [{"faces": [P("Carlos Cuerpo", "Ministro de Economía", "es"), P("Pedro Sánchez", "Presidente del Gobierno", "es")]},
        {"clip": "media/clips/trump_g20.mp4", "ss": 0, "label": "G20, Miami", "src": "CASA BLANCA", "vertical": True}],
 "q": [{"faces": [P("Vladimir Putin", "Presidente de Rusia", "ru"), P("Volodímir Zelenski", "Presidente de Ucrania", "ua"), P("Donald Trump", "Presidente de EE. UU.", "us")]}],
}
for st in s["stories"]:
    st["media"] = M.get(st["id"], [])
json.dump(s, open("specs/2026-12-13_24h_v5.json", "w"), ensure_ascii=False, indent=1)
