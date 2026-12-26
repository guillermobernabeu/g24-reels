# «El barco de Neruda»
# Fuentes (26-12-2026, por el buscador): Memoria Chilena, La Tercera, Público, Wikipedia
#  sale de Trompeloup-Pauillac el 4-8-1939; llega a Valparaíso el 3-9-1939 (la víspera por la noche según otros); más de 2.000 refugiados (2.078 a 2.500 según la fuente); Neruda, cónsul especial para la inmigración española
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

PAU, VAL = [-0.75, 45.2], [-71.6, -33.05]
N = "pablo_neruda"
GUION = {
    "name": "extra_winnipeg",
    "cover_text": ["DE FRANCIA A CHILE, 1939", "EL BARCO", "QUE LLENÓ UN POETA"],
    "cover_cast": [{"who": N, "x": 540, "gest": "saluda"}],
    "hook": {"cam": [-64, -22, 6000], "drift": [0, 0, 1.08], "countries": ["cl"], "pins": [pin(VAL, "CHILE", 0.3)],
             "media": [sc("winnipeg72", "El Winnipeg")],
             "lines": [L("Un poeta metió a más de dos mil españoles en un barco, y se los llevó a Chile.", ["poeta", "dos", "mil", "españoles", "barco,", "Chile."], "Un poeta metió a más de 2.000 españoles en un barco, y se los llevó a Chile.")]},
    "stories": [
        story("que", "España y Francia", [-1, 43.5, 2900], ["es", "fr"], [pin(PAU, "PAUILLAC")],
              [sc("maletas", "1939", destino="FRANCIA"), sc("atril", "Pablo Neruda", at("que2"), who=N, fondo="cl")],
              [L("Habían perdido la guerra contra Franco, y malvivían en campos en Francia.", ["perdido", "Franco,", "campos", "Francia."], card=title("Huir de Franco", "Fuente: Memoria Chilena", "1939")),
               L("Pablo Neruda convenció a su Gobierno, el de Chile, para acogerlos.", ["Pablo", "Neruda", "Chile,", "acogerlos."])]),
        story("via", "Rumbo a Chile", [-64, -22, 6000], ["cl"], [pin(VAL, "VALPARAÍSO")],
              [sc("winnipeg72", "Agosto de 1939", text="Un viejo carguero"), sc("winnipeg72", "Septiembre de 1939", at("via2"), llega=1, text="Valparaíso")],
              [L("El barco era un viejo carguero, el Winnipeg. Tardó un mes.", ["carguero,", "Winnipeg.", "mes."], card=title("Un mes en el mar", "Fuente: Memoria Chilena", "EL WINNIPEG")),
               L("Llegaron a Valparaíso justo cuando en Europa empezaba la guerra mundial.", ["Valparaíso", "Europa", "guerra", "mundial."])]),
        story("poe", "Chile", [-66, -28, 5200], ["cl"], [pin(VAL, "VALPARAÍSO")],
              [sc("pergamino", "Lo dijo él", titulo="EL WINNIPEG", sub="Un poema que nadie borra", flags=["es", "cl"], sello="NERUDA", sello_t=1.4)],
              [L("Neruda decía que podían borrar toda su poesía. Pero que ese poema, el del barco, no lo borraba nadie.", ["Neruda", "borrar", "poesía.", "barco,", "nadie."], card=title("Un poema imborrable", "Fuente: Público", "PABLO NERUDA"))]),
        story("q", "Chile", [-66, -28, 5200], ["cl"], [pin(VAL, "VALPARAÍSO")],
              [sc("winnipeg72", "¿Y tu familia?", llega=1)],
              [L("¿Alguien de tu familia tuvo que irse? Te leo en comentarios.", ["familia", "irse?", "comentarios."], card=title("¿Y en tu familia?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🚢 Un poeta metió a más de 2.000 españoles en un barco y se los llevó a Chile.\n\n• Eran refugiados de la Guerra Civil que estaban en Francia\n• Pablo Neruda, enviado por el Gobierno chileno, organizó el viaje\n• El Winnipeg salió el 4 de agosto de 1939 y llegó a Valparaíso a primeros de septiembre\n• Las fuentes no se ponen de acuerdo en la cifra: entre 2.078 y 2.500 pasajeros\n\n¿Alguien de tu familia tuvo que irse? 👇\n\nFuentes: Memoria Chilena, La Tercera, Público. Caricaturas y animaciones: G24.\n#winnipeg #neruda #exilio #chile #g24",
}
