# «El escritor de Madrid que era rey de una isla»: Javier Marías y Redonda
# Fuentes (25-12-2026, por el buscador): The Paris Review, The Spectator, Columbia, Wikipedia, Universidad del Rosario, Lecturalia
#  isla deshabitada de Antigua y Barbuda, una milla de largo; reclamada hacia 1880 para M. P. Shiel; título de broma literaria; Wynne-Tyson abdicó en Marías en 1997; Marías murió en septiembre de 2022
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

RED_, MAD = [-62.35, 16.94], [-3.7, 40.42]
M = "javier_marias"
GUION = {
    "name": "extra_redonda",
    "cover_text": ["UN ESCRITOR DE MADRID", "REY DE UNA ISLA", "SIN HABITANTES"],
    "cover_cast": [{"who": M, "x": 540, "gest": "explica"}],
    "hook": {"cam": [-64, 11, 1800], "drift": [0, 0, 1.12], "countries": [], "pins": [pin(RED_, "REDONDA", 0.3)],
             "media": [sc("redonda", "Isla de Redonda", who=M)],
             "lines": [L("Un escritor de Madrid fue rey de esta isla. Y no vivía nadie.", ["Madrid", "rey", "isla.", "nadie."])]},
    "stories": [
        story("isl", "Caribe", [-64, 11, 1900], [], [pin(RED_, "REDONDA")],
              [sc("redonda", "Una roca en el Caribe", text="Más o menos una milla de largo"), sc("libro", "Empieza como un cuento", at("isl2"), titulo="EL REY\nNIÑO", sub="Hacia 1880")],
              [L("Se llama Redonda. Es una roca del Caribe, con pájaros y poco más.", ["Redonda.", "roca", "Caribe,", "pájaros"], card=title("Una roca en el Caribe", "Fuente: The Spectator", "REDONDA")),
               L("Hacia mil ochocientos ochenta, un comerciante la pidió para su hijo. Por su cumpleaños, lo hizo rey.", ["1880,", "hijo.", "cumpleaños,", "rey."], "Hacia 1880, un comerciante la pidió para su hijo. Por su cumpleaños, lo hizo rey.")]),
        story("her", "Caribe", [-64, 11, 2000], [], [pin(RED_, "REDONDA")],
              [sc("lista", "Los reyes de Redonda", who=M, titulo="LOS REYES", filas=[["M. P. Shiel", .4], ["John Gawsworth", 1.1], ["Jon Wynne-Tyson", 1.8], ["Javier Marías", 2.5]])],
              [L("El niño se hizo escritor. Y la corona, medio en broma, fue pasando de un escritor a otro.", ["escritor.", "corona,", "broma,", "otro."], card=title("Una corona de escritores", "Fuentes: The Paris Review · Lecturalia", "CUATRO REYES"))]),
        story("mar", "Madrid", [-3.7, 39.4, 2800], ["es"], [pin(MAD, "MADRID")],
              [sc("libro", "La novela", titulo="TODAS LAS\nALMAS", sub="Javier Marías"), sc("redonda", "Xavier I", at("mar2"), who=M, text="Xavier I de Redonda")],
              [L("Javier Marías habló de uno de esos reyes en una novela. Y al rey de entonces le gustó tanto, que le dejó el trono.", ["Marías", "novela.", "gustó", "trono."], card=title("Una novela, una corona", "Fuente: The Paris Review", "1997")),
               L("Desde mil novecientos noventa y siete fue Xavier primero.", ["1997", "Xavier", "primero."], "Desde 1997 fue Xavier primero.")]),
        story("fin", "Madrid", [-3.7, 39.4, 2600], ["es"], [pin(MAD, "MADRID")],
              [sc("libro", "Un reino de papel", titulo="REINO DE\nREDONDA", sub="Una editorial")],
              [L("Con ese nombre montó hasta una editorial. Él decía que era un reino de papel y tinta.", ["editorial.", "reino", "papel", "tinta."], card=title("Un reino de papel y tinta", "Fuente: Wikipedia", "DESDE 2000"))]),
        story("q", "Caribe", [-64, 11, 1800], [], [pin(RED_, "REDONDA")],
              [sc("redonda", "Se busca rey", text="¿Rey o reina?")],
              [L("¿A quién pondrías tú de rey? Te leo en comentarios.", ["quién", "rey?", "comentarios."], card=title("¿A quién pondrías?", "G24"))], drift=(0, 0, .95)),
    ],
    "post": "👑 Un escritor de Madrid fue rey de esta isla. Y no vivía nadie.\n\n• Redonda es una roca deshabitada del Caribe, de Antigua y Barbuda\n• Hacia 1880 un comerciante la reclamó para su hijo, el futuro escritor M. P. Shiel, y lo coronó por su cumpleaños\n• El título, medio en broma, fue pasando de escritor a escritor\n• En 1997 llegó a Javier Marías, que reinó como Xavier I hasta su muerte en 2022\n\n¿A quién pondrías de rey? 👇\n\nFuentes: The Paris Review, The Spectator, Wikipedia. Caricaturas y animaciones: G24.\n#javiermarias #redonda #islas #literatura #g24",
}
