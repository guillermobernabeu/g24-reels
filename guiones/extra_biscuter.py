# «El coche español sin marcha atrás»: el Biscúter
# Fuentes (25-12-2026, por el buscador): Wikipedia, El Debate, Diariomotor, RM Sotheby's
#  diseño de Gabriel Voisin; Autonacional, Barcelona, 1953-1960; ~10.000 unidades (otra fuente, 12.000); los primeros sin puertas ni marcha atrás; «Zapatilla»; 25.000 ptas; el SEAT 600 sale en 1957
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

MAD, BCN, PAR = [-3.7, 40.42], [2.17, 41.38], [2.35, 48.86]
V = "embajador_duke"
GUION = {
    "name": "extra_biscuter",
    "cover_text": ["ESPAÑA, 1953", "EL COCHE SIN", "MARCHA ATRÁS NI PUERTAS"],
    "cover_cast": [{"who": "conductora", "x": 540, "gest": "brazos"}],
    "hook": {"cam": [-2, 39.8, 2400], "drift": [0, 0, 1.12], "countries": ["es"], "pins": [pin(BCN, "BARCELONA", 0.3)],
             "media": [sc("biscuter", "El Biscúter", empuja=True, text="Sin marcha atrás")],
             "lines": [L("En España se vendió un coche sin puertas y sin marcha atrás. Y lo compraron miles de personas.", ["España", "sin", "puertas", "marcha", "miles"])]},
    "stories": [
        story("ori", "Barcelona", [1.5, 43, 2300], ["es", "fr"], [pin(PAR, "PARÍS"), pin(BCN, "BARCELONA", 0.5)],
              [sc("pergamino", "El diseño", titulo="COCHE MINÚSCULO", sub="Gabriel Voisin, Francia", flags=["fr"], sellos=[{"text": "NO INTERESA", "t": 2.0}]), sc("biscuter", "Barcelona, 1953", at("ori2"), text="Fabricado en Barcelona")],
              [L("Lo diseñó un francés, Gabriel Voisin, pero en su país no lo quiso nadie.", ["francés,", "Voisin,", "nadie."], card=title("De Francia a Barcelona", "Fuentes: Wikipedia · Diariomotor", "1953")),
               L("Una empresa de Barcelona se quedó con la idea y empezó a fabricarlo en mil novecientos cincuenta y tres.", ["Barcelona", "fabricarlo", "1953."], "Una empresa de Barcelona se quedó con la idea y empezó a fabricarlo en 1953.")]),
        story("zap", "España", [-3.2, 39.4, 3000], ["es"], [pin(MAD, "MADRID")],
              [sc("lista", "La Zapatilla", who="conductora", titulo="IBA SIN…", filas=[["Puertas", 1.6], ["Ventanillas", 2.3], ["Marcha atrás", 3.0]]), sc("biscuter", "Cómo salir de un aprieto", at("zap2"), empuja=True, text="¡A empujar!")],
              [L("Se llamaba Biscúter, pero todos le decían la Zapatilla.", ["Biscúter,", "Zapatilla."], card=title("Le llamaban la Zapatilla", "Fuentes: El Debate · RM Sotheby's", "AÑOS 50")),
               L("Si te quedabas encajado delante de una pared, tocaba bajarse y empujar.", ["encajado", "pared,", "empujar."])]),
        story("pre", "España", [-3.2, 39.4, 2800], ["es"], [pin(MAD, "MADRID")],
              [sc("nomina", "El precio", who="conductora", titulo="BISCÚTER", de=0, a=25000, unit="ptas", nota="Unos 10.000 fabricados", bueno=False), sc("seiscientos", "Llega el 600", at("pre2"))],
              [L("Costaba unas veinticinco mil pesetas y se hicieron unos diez mil.", ["25.000", "pesetas", "10.000."], "Costaba unas 25.000 pesetas y se hicieron unos 10.000.", card=title("El coche de los que no tenían coche", "Fuentes: El Debate · Wikipedia", "1953 – 1960")),
               L("Hasta que en mil novecientos cincuenta y siete llegó el Seiscientos, con puertas y con marcha atrás.", ["1957", "600,", "puertas", "atrás."], "Hasta que en 1957 llegó el 600, con puertas y con marcha atrás.")]),
        story("q", "España", [-2, 39.8, 2400], ["es"], [pin(BCN, "BARCELONA")],
              [sc("biscuter", "El Biscúter", text="La Zapatilla")],
              [L("¿Te habrías subido? Te leo en comentarios.", ["subido?", "comentarios."], card=title("¿Te habrías subido?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🚗 En España se vendió un coche sin puertas y sin marcha atrás. Y lo compraron miles de personas.\n\n• Lo diseñó el francés Gabriel Voisin y lo fabricó una empresa de Barcelona desde 1953\n• Se llamaba Biscúter, pero todos le decían la Zapatilla\n• Costaba unas 25.000 pesetas y se hicieron unos 10.000\n• En 1957 llegó el Seat 600 y se acabó la magia\n\n¿Te habrías subido? 👇\n\nFuentes: Wikipedia, El Debate, Diariomotor, RM Sotheby's. Caricaturas y animaciones: G24.\n#biscuter #cochesclasicos #historiadeespaña #curiosidades #g24",
}
