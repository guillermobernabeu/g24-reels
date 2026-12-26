# «El país que es un río: Gambia»
# Fuentes (26-12-2026, por el buscador): Atlas Obscura, Wikipedia
#  frontera de 1889 entre Reino Unido y Francia: 10 km a cada lado del río; menos de 48 km de ancho; la leyenda del cañonero no tiene pruebas; rodeado por Senegal
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

BAN = [-16.58, 13.45]
B, F = "marino_uk", "marino_fr"
GUION = {
    "name": "extra_gambia",
    "cover_text": ["GAMBIA, ÁFRICA", "EL PAÍS QUE ES", "SOLO UN RÍO"],
    "cover_cast": [{"who": B, "x": 540, "gest": "senala"}],
    "hook": {"cam": [-12, 14, 1500], "drift": [0, 0, 1.15], "countries": ["gm"], "pins": [pin(BAN, "GAMBIA", 0.3)],
             "media": [sc("canonero", "El río Gambia", balas=1)],
             "lines": [L("Dicen que las fronteras de este país se hicieron a cañonazos.", ["fronteras", "país", "cañonazos."])]},
    "stories": [
        story("rio", "Gambia", [-12, 14, 1700], ["gm", "sn"], [pin(BAN, "GAMBIA")],
              [sc("canonero", "Un país con forma de río", text="Rodeado por Senegal")],
              [L("Es Gambia. Un río con una franja de tierra a cada lado, metido dentro de Senegal.", ["Gambia.", "río", "franja", "Senegal."], card=title("Un río con bandera", "Fuente: Wikipedia", "ÁFRICA"))]),
        story("ley", "Gambia", [-12, 14, 1700], ["gm", "sn"], [pin(BAN, "GAMBIA")],
              [sc("canonero", "La leyenda", balas=1)],
              [L("La leyenda dice que un barco inglés subió por el río disparando. Hasta donde llegaba la bala, era suyo.", ["leyenda", "barco", "inglés", "disparando.", "bala,", "suyo."], card=title("La leyenda del barco", "Fuente: Atlas Obscura", "¿VERDAD O MENTIRA?"))]),
        story("ver", "Gambia", [-12, 14, 1700], ["gm", "sn"], [pin(BAN, "GAMBIA")],
              [sc("duo", "París, 1889", a=B, b=F, na="Londres", nb="París"), sc("canonero", "Diez kilómetros por lado", at("ver2"), regla="10 km")],
              [L("Es mentira, aunque la verdad se parece. Lo hicieron Londres y París, en mil ochocientos ochenta y nueve.", ["mentira,", "Londres", "París,", "1889."], "Es mentira, aunque la verdad se parece. Lo hicieron Londres y París, en 1889.", card=title("Un trato en París", "Fuente: Atlas Obscura", "1889")),
               L("Midieron diez kilómetros a cada lado del río. Y así sigue hoy.", ["diez", "kilómetros", "lado", "río.", "hoy."])]),
        story("q", "Gambia", [-12, 14, 1500], ["gm", "sn"], [pin(BAN, "GAMBIA")],
              [sc("canonero", "¿Lo conocías?")],
              [L("¿Qué frontera te parece más rara? Te leo en comentarios.", ["frontera", "rara?", "comentarios."], card=title("¿Cuál es la más rara?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🗺️ Dicen que las fronteras de este país se hicieron a cañonazos.\n\n• Gambia es una franja de tierra a los dos lados de un río, rodeada por Senegal. No llega a 50 kilómetros de ancho\n• La leyenda cuenta que un barco británico disparaba y marcaba la frontera donde caían las balas. No hay pruebas\n• La realidad: en 1889 Reino Unido y Francia acordaron unos 10 kilómetros a cada lado del río\n\n¿Qué frontera te parece más rara? 👇\n\nFuentes: Atlas Obscura, Wikipedia. Caricaturas y animaciones: G24.\n#gambia #senegal #fronteras #geografia #g24",
}
