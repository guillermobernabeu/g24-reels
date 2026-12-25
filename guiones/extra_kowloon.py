# «La ciudad sin ley de Hong Kong»: Kowloon
# Fuentes (25-12-2026, por el buscador): Wikipedia, History Hit
#  enclave chino en el Hong Kong británico desde 1898; unas 33.000 personas en 2,6 hectáreas en 1987; triadas entre los 50 y los 70; demolición de marzo de 1993 a abril de 1994; parque desde diciembre de 1995
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

HK, PEK = [114.19, 22.33], [116.4, 39.9]
C = "conductora"
GUION = {
    "name": "extra_kowloon",
    "cover_text": ["HONG KONG", "LA CIUDAD", "SIN LEY"],
    "cover_cast": [{"who": C, "x": 540, "gest": "brazos"}],
    "hook": {"cam": [114, 20.4, 1900], "drift": [0, 0, 1.12], "countries": ["cn"], "pins": [pin(HK, "HONG KONG", 0.3)],
             "media": [sc("kowloon", "Kowloon")],
             "lines": [L("Treinta y tres mil personas vivían en cuatro campos de fútbol, y nadie mandaba allí.", ["33.000", "4", "fútbol,", "nadie"], "33.000 personas vivían en 4 campos de fútbol, y nadie mandaba allí.")]},
    "stories": [
        story("fro", "Hong Kong", [114, 19.8, 2500], ["cn"], [pin(HK, "KOWLOON")],
              [sc("pergamino", "El hueco en el mapa", titulo="HONG KONG, BRITÁNICO", sub="Menos un fuerte chino", flags=["gb"], sellos=[{"text": "1898", "t": 1.8}]), sc("garita", "Ni uno ni otro", at("fro2"), a="gb", b="cn", who="soldado_uk14", who2="soldado_azul", na="Reino Unido", nb="China")],
              [L("Hong Kong era de los británicos, pero dentro quedó un trocito que seguía siendo de China.", ["Hong", "Kong", "británicos,", "trocito", "China."], card=title("Un trozo de China dentro", "Fuente: Wikipedia", "1898")),
               L("China no podía mandar allí, y los británicos preferían no meterse.", ["China", "británicos", "meterse."])]),
        story("ciu", "Kowloon", [114, 20, 2900], ["cn"], [pin(HK, "KOWLOON")],
              [sc("kowloon", "Pisos y más pisos", text="33.000 vecinos"), sc("lista", "Sin control", at("ciu2"), who=C, titulo="QUIÉN MANDA", filas=[["Policía: poco", .5], ["Mafias: mucho", 1.6]])],
              [L("Así que la gente construyó sin permiso: piso sobre piso, pegados, casi sin luz.", ["sin", "permiso:", "luz."], card=title("Piso sobre piso, sin permiso", "Fuente: History Hit", "KOWLOON")),
               L("Durante años mandaron las mafias, con juego y drogas.", ["mafias,", "juego", "drogas."], card=title("El barrio de las mafias", "Fuente: Wikipedia", "AÑOS 50 A 70"))]),
        story("fin", "Kowloon", [114, 20, 2600], ["cn"], [pin(HK, "KOWLOON")],
              [sc("pergamino", "El acuerdo", titulo="ORDEN DE DERRIBO", sub="China y Reino Unido, de acuerdo", flags=["gb", "cn"], sellos=[{"text": "SE TIRA", "t": 1.6}]), sc("kowloon", "Hoy es un parque", at("fin2"), parque=True, text="Parque desde 1995")],
              [L("En mil novecientos ochenta y siete, los dos países se pusieron de acuerdo para tirarla.", ["1987,", "2", "tirarla."], "En 1987, los 2 países se pusieron de acuerdo para tirarla.", card=title("Se acabó: la derriban", "Fuente: Wikipedia", "1987")),
               L("Hoy, donde estaba todo aquello, hay un parque.", ["Hoy,", "parque."], card=title("Ahora es un parque", "Fuente: Wikipedia", "HOY"))]),
        story("q", "Hong Kong", [114, 20.4, 1900], ["cn"], [pin(HK, "HONG KONG")],
              [sc("kowloon", "Kowloon")],
              [L("¿Tú habrías vivido allí? Te leo en comentarios.", ["vivido", "comentarios."], card=title("¿Habrías vivido allí?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🏙️ 33.000 personas vivían en unos 4 campos de fútbol, y nadie mandaba allí.\n\n• Hong Kong era británico, pero dentro quedó un trocito de China: Kowloon\n• Ni unos ni otros mandaban, así que se construyó sin permiso y durante años mandaron las mafias\n• En 1987 acordaron tirarla. Hoy es un parque\n\n¿Tú habrías vivido allí? 👇\n\nFuentes: Wikipedia, History Hit. Animaciones: G24.\n#hongkong #kowloon #china #historia #g24",
}
