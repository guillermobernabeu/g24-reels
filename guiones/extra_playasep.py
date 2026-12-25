# «Cuando los hombres y las mujeres no podían bañarse juntos»
# Fuentes (25-12-2026, por el buscador): eldiario.es (bando de Baleares, junio de 1938), El Salto (congreso de Valencia, 1951), Time (archivo)
#  bando: traje que tape espalda, pecho y costados, albornoz fuera del agua, hombres y mujeres separados en la playa y en el mar; Congreso Nacional de Moralidad en Playas, Piscinas y Márgenes de Ríos, Valencia, 1951
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

PAL, VLC = [2.65, 39.57], [-0.38, 39.47]
C, G, V = "censor", "guardia_civil", "pensionista"
GUION = {
    "name": "extra_playasep",
    "cover_text": ["LA PLAYA CON FRANCO", "ELLOS A UN LADO", "ELLAS AL OTRO"],
    "cover_cast": [{"who": C, "x": 540, "gest": "senala"}],
    "hook": {"cam": [0.5, 38.6, 2500], "drift": [0, 0, 1.12], "countries": ["es"], "pins": [pin(PAL, "MALLORCA", 0.3)],
             "media": [sc("playasep", "Verano de 1938")],
             "lines": [L("Hubo playas en España donde los hombres y las mujeres no se podían bañar juntos.", ["playas", "hombres", "mujeres", "juntos."])]},
    "stories": [
        story("ban", "Baleares", [0.5, 38.6, 3100], ["es"], [pin(PAL, "MALLORCA")],
              [sc("pergamino", "El bando de la playa", titulo="MORAL EN LA PLAYA", sub="Baleares, junio de 1938", flags=[], sellos=[{"text": "SEPARADOS", "t": 2}]), sc("playasep", "También dentro del agua", at("ban2"))],
              [L("En mil novecientos treinta y ocho, en plena guerra, un bando de Baleares lo dejó por escrito.", ["1938,", "guerra,", "bando", "escrito."], "En 1938, en plena guerra, un bando de Baleares lo dejó por escrito.", card=title("La moralidad en la playa", "Fuente: eldiario.es", "JUNIO 1938")),
               L("Ellos a un lado, y ellas al otro. En la arena y en el agua.", ["Ellos", "ellas", "arena", "agua."])]),
        story("tra", "Baleares", [0.5, 38.6, 3300], ["es"], [pin(PAL, "MALLORCA")],
              [sc("lista", "Las normas del bando", who=C, titulo="PROHIBIDO", filas=[["Enseñar la espalda", .5], ["Enseñar el pecho", 1.2], ["Salir sin albornoz", 2.8]])],
              [L("El bañador tenía que tapar el pecho y la espalda. Y al salir del agua, albornoz.", ["bañador", "pecho", "espalda.", "albornoz."], card=title("Y con albornoz", "Fuente: eldiario.es", "LAS NORMAS"))]),
        story("con", "Valencia", [-0.6, 38.6, 3100], ["es"], [pin(VLC, "VALENCIA")],
              [sc("atril", "Valencia, 1951", who="obispo_urgell")],
              [L("Y en mil novecientos cincuenta y uno hicieron un congreso, solo para hablar de la moral en playas y piscinas.", ["1951", "congreso,", "moral", "piscinas."], "Y en 1951 hicieron un congreso, solo para hablar de la moral en playas y piscinas.", card=title("Un congreso de playas", "Fuente: El Salto", "VALENCIA, 1951"))]),
        story("fin", "España", [0.5, 38.6, 2900], ["es"], [pin([-0.13, 38.54], "BENIDORM")],
              [sc("benidorm", "Llegan los turistas", torres=True)],
              [L("Luego llegaron los turistas, con sus bikinis y su dinero. Y las normas se fueron olvidando.", ["turistas,", "bikinis", "dinero.", "olvidando."], card=title("Y llegó el turismo", "G24", "AÑOS 60"))]),
        story("q", "España", [0.5, 38.6, 2500], ["es"], [pin(PAL, "MALLORCA")],
              [sc("playasep", "¿Te lo han contado?")],
              [L("¿Te lo han contado en casa? Te leo en comentarios.", ["contado", "casa?", "comentarios."], card=title("¿Te lo han contado?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🏖️ Hubo playas en España donde los hombres y las mujeres no se podían bañar juntos.\n\n• En junio de 1938, un bando en Baleares ordenó separarlos, en la arena y en el agua\n• El bañador debía tapar pecho, espalda y costados, y había que llevar albornoz fuera del agua\n• En 1951 se celebró en Valencia un congreso de moralidad en playas, piscinas y márgenes de ríos\n• Con el turismo, aquellas normas se fueron olvidando\n\n¿Te lo han contado en casa? 👇\n\nFuentes: eldiario.es, El Salto. Caricaturas y animaciones: G24.\n#playa #franco #historia #españa #g24",
}
