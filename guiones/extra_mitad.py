# «La foto que todos se hacen en el sitio equivocado»
# Fuentes (26-12-2026, por el buscador): Wikipedia, Amusing Planet, UNC Libraries
#  Ciudad Mitad del Mundo: monumento de 30 m (1979-1982), a unos 240 m de la línea real según el GPS; homenaje a la misión geodésica francesa de 1736; el terreno del ecuador real lo cruza una barranca
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

MIT = [-78.456, -0.002]
P = "joven_50"
GUION = {
    "name": "extra_mitad",
    "cover_text": ["MITAD DEL MUNDO, ECUADOR", "LA FOTO", "EN EL SITIO EQUIVOCADO"],
    "cover_cast": [{"who": P, "x": 540, "gest": "brazos"}],
    "hook": {"cam": [-73, 1, 1500], "drift": [0, 0, 1.12], "countries": ["ec"], "pins": [pin(MIT, "MITAD DEL MUNDO", 0.3)],
             "media": [sc("ecu85", "Un pie en cada mitad")],
             "lines": [L("Todos se hacen esta foto, con un pie en cada mitad del mundo. Pero la raya está mal puesta.", ["foto,", "mitad", "mundo.", "raya", "mal"])]},
    "stories": [
        story("que", "Ecuador", [-73, 1, 1700], ["ec"], [pin(MIT, "MITAD DEL MUNDO")],
              [sc("ecu85", "Treinta metros de alto", text="Mitad del Mundo")],
              [L("Es el monumento más famoso de Ecuador. Marca la línea que divide el planeta en norte y sur.", ["monumento", "Ecuador.", "norte", "sur."], card=title("Norte y sur", "Fuente: Wikipedia", "CIUDAD MITAD DEL MUNDO"))]),
        story("gps", "Ecuador", [-73, 1, 1700], ["ec"], [pin(MIT, "MITAD DEL MUNDO")],
              [sc("ecu85", "Lo que dice el GPS", real=.8)],
              [L("Luego llegó el GPS. Y la línea de verdad pasa a doscientos cuarenta metros de ahí.", ["GPS.", "verdad", "240", "metros"], "Luego llegó el GPS. Y la línea de verdad pasa a 240 metros de ahí.", card=title("240 metros de error", "Fuente: Amusing Planet", "SEGÚN EL GPS"))]),
        story("por", "Ecuador", [-73, 1, 1700], ["ec"], [pin(MIT, "MITAD DEL MUNDO")],
              [sc("linea78", "Dos siglos y medio", hitos=[[1736, "Expedición|francesa", .3], [1936, "Primer|monumento", 1.4], [1982, "El de|ahora", 2.6]], marca=2), sc("ecu85", "El barranco", at("por2"), real=.3)],
              [L("Recuerda a unos científicos franceses que fueron a medir la Tierra en mil setecientos treinta y seis.", ["científicos", "franceses", "medir", "Tierra", "1736."], "Recuerda a unos científicos franceses que fueron a medir la Tierra en 1736.", card=title("Fueron a medir la Tierra", "Fuentes: UNC · Wikipedia", "DESDE 1736")),
               L("El parque dice que en el sitio bueno había un barranco.", ["parque", "barranco."])]),
        story("q", "Ecuador", [-73, 1, 1500], ["ec"], [pin(MIT, "MITAD DEL MUNDO")],
              [sc("ecu85", "¿Te la harías igual?", real=.4)],
              [L("¿Te harías la foto igual? Te leo en comentarios.", ["foto", "igual?", "comentarios."], card=title("¿Foto o no?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🌎 Todos se hacen esta foto, con un pie en cada mitad del mundo. Pero la raya está mal puesta.\n\n• Es la Ciudad Mitad del Mundo, cerca de Quito, en Ecuador\n• Según el GPS, el ecuador pasa a unos 240 metros del monumento\n• Recuerda a la misión geodésica francesa de 1736, que fue a medir la forma de la Tierra\n• Los responsables explican que por la línea real pasa una barranca, y allí no se podía construir\n\n¿Te harías la foto igual? 👇\n\nFuentes: Wikipedia, Amusing Planet, UNC Libraries. Caricaturas y animaciones: G24.\n#ecuador #mitaddelmundo #curiosidades #geografia #g24",
}
