# «El pueblo falso de Corea del Norte»
# Fuentes (26-12-2026, por el buscador): Wikipedia, WorldAtlas, Atlas Obscura, Boing Boing
#  Kijong-dong; ventanas pintadas, luces con temporizador; mástil del Sur ~100 m, del Norte 160 m con bandera de 270 kg; el Norte dice que viven 200 familias
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

KIJ = [126.65, 37.94]
GUION = {
    "name": "extra_kijong",
    "cover_text": ["COREA DEL NORTE", "UN PUEBLO FALSO", "CON VENTANAS PINTADAS"],
    "cover_cast": [{"who": "periodista_75", "x": 540, "gest": "duda"}],
    "hook": {"cam": [127.5, 37.5, 2300], "drift": [0, 0, 1.12], "countries": ["kp", "kr"], "pins": [pin(KIJ, "KIJONG-DONG", 0.3)],
             "media": [sc("decorado75", "Junto a la frontera")],
             "lines": [L("Este pueblo de Corea del Norte es bonito, moderno, y seguramente falso.", ["pueblo", "Corea", "Norte", "falso."])]},
    "stories": [
        story("que", "Las dos Coreas", [127.5, 37.5, 2600], ["kp", "kr"], [pin(KIJ, "KIJONG-DONG")],
              [sc("decorado75", "El pueblo de la paz", text="Se ve desde el Sur")],
              [L("Está pegado a la frontera, para que lo vean desde el Sur. El Norte dice que allí viven doscientas familias.", ["frontera,", "Sur.", "Norte", "200", "familias."], "Está pegado a la frontera, para que lo vean desde el Sur. El Norte dice que allí viven 200 familias.", card=title("Un pueblo de escaparate", "Fuente: WorldAtlas", "LA FRONTERA DE COREA"))]),
        story("tru", "Las dos Coreas", [127.5, 37.5, 2600], ["kp", "kr"], [pin(KIJ, "KIJONG-DONG")],
              [sc("decorado75", "Con prismáticos", truco=1, text="¿Ventanas pintadas?")],
              [L("Con prismáticos se ve otra cosa. Ventanas pintadas, y luces que se encienden siempre a la misma hora.", ["prismáticos", "Ventanas", "pintadas,", "luces", "hora."], card=title("Nadie en casa", "Fuente: Atlas Obscura", "CON PRISMÁTICOS"))]),
        story("mas", "Las dos Coreas", [127.5, 37.5, 2600], ["kp", "kr"], [pin(KIJ, "KIJONG-DONG")],
              [sc("mastil75", "La guerra de los mástiles")],
              [L("En los ochenta, el Sur puso una bandera a cien metros de altura. Y el Norte contestó con otra a ciento sesenta.", ["Sur", "100", "metros", "Norte", "160."], "En los 80, el Sur puso una bandera a 100 metros de altura. Y el Norte contestó con otra a 160.", card=title("A ver quién más alto", "Fuente: Wikipedia", "AÑOS OCHENTA"))]),
        story("q", "Las dos Coreas", [127.5, 37.5, 2300], ["kp", "kr"], [pin(KIJ, "KIJONG-DONG")],
              [sc("decorado75", "¿Qué crees tú?", truco=1)],
              [L("¿Tú crees que vive alguien? Te leo en comentarios.", ["vive", "alguien?", "comentarios."], card=title("¿Vive alguien?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🏢 Este pueblo de Corea del Norte es bonito, moderno y seguramente falso.\n\n• Se llama Kijong-dong y está junto a la frontera con Corea del Sur\n• El Norte dice que viven 200 familias\n• Quienes lo observan desde el Sur hablan de ventanas pintadas y luces con temporizador\n• En los 80 el Sur levantó allí un mástil de unos 100 metros, y el Norte respondió con uno de 160\n\n¿Tú crees que vive alguien? 👇\n\nFuentes: Atlas Obscura, WorldAtlas, Wikipedia. Caricaturas y animaciones: G24.\n#coreadelnorte #corea #fronteras #curiosidades #g24",
}
