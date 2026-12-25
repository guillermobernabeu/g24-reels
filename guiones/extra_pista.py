# «El aeropuerto donde la gente cruza la pista andando»: Gibraltar
# Fuentes (25-12-2026, por el buscador): Gobierno de Gibraltar (nota 177/2023), British Aviation Group, Euro Weekly News, Atlas Obscura
#  la carretera cruza la pista; semáforos y barreras; túnel Kingsway abierto el 31-3-2023 para coches y motos; peatones, bicis y patinetes siguen cruzando; la obra tardó más de catorce años
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

GIB = [-5.35, 36.15]
GUION = {
    "name": "extra_pista",
    "cover_text": ["GIBRALTAR", "SE CRUZA A PIE", "LA PISTA DEL AEROPUERTO"],
    "cover_cast": [{"who": "conductora", "x": 540, "gest": "duda"}],
    "hook": {"cam": [-5, 37.5, 2500], "drift": [0, 0, 1.12], "countries": ["es", "gb"], "pins": [pin(GIB, "GIBRALTAR", 0.3)],
             "media": [sc("pista", "El aeropuerto de Gibraltar")],
             "lines": [L("En este aeropuerto la gente cruza la pista andando. Y tiene semáforo.", ["aeropuerto", "pista", "andando.", "semáforo."])]},
    "stories": [
        story("sit", "Gibraltar", [-5, 38, 3000], ["es", "gb"], [pin(GIB, "GIBRALTAR")],
              [sc("penon", "Gibraltar", flag="gb", text="No cabía en otro sitio"), sc("pista", "Barrera bajada", at("sit2"), text="Que viene el avión")],
              [L("Es Gibraltar. Es tan pequeño que la pista ocupa todo el paso hacia España.", ["Gibraltar.", "pequeño", "pista", "España."], card=title("La pista corta el paso", "Fuente: Atlas Obscura", "GIBRALTAR")),
               L("Cuando viene un avión, bajan las barreras, como en un paso de tren.", ["avión,", "barreras,", "tren."])]),
        story("tun", "Gibraltar", [-5, 37.8, 3300], ["es", "gb"], [pin(GIB, "GIBRALTAR")],
              [sc("pergamino", "El túnel", titulo="TÚNEL KINGSWAY", sub="Abierto el 31 de marzo de 2023", flags=["gb"], sellos=[{"text": "14 AÑOS DE OBRA", "t": 1.8}])],
              [L("Durante años cruzaron también los coches. Hasta que en dos mil veintitrés abrieron un túnel.", ["años", "coches.", "2023", "túnel."], "Durante años cruzaron también los coches. Hasta que en 2023 abrieron un túnel.", card=title("Los coches, por debajo", "Fuente: Gobierno de Gibraltar", "MARZO 2023"))]),
        story("pie", "Gibraltar", [-5, 38, 2900], ["es", "gb"], [pin(GIB, "GIBRALTAR")],
              [sc("pista", "Semáforo en verde", avion=False, text="A pie o en bici")],
              [L("Pero a pie o en bici se puede seguir cruzando por arriba, cuando no hay aviones.", ["pie", "bici", "cruzando", "aviones."], card=title("A pie, por la pista", "Fuente: British Aviation Group", "DESDE 2023"))]),
        story("q", "Gibraltar", [-5, 37.5, 2500], ["es", "gb"], [pin(GIB, "GIBRALTAR")],
              [sc("pista", "¿Tú cruzarías?")],
              [L("¿Has cruzado alguna vez? Te leo en comentarios.", ["cruzado", "vez?", "comentarios."], card=title("¿Lo has cruzado?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "✈️ En este aeropuerto la gente cruza la pista andando. Y tiene semáforo.\n\n• En Gibraltar, la pista ocupa todo el paso hacia España\n• Cuando viene un avión, se bajan las barreras, como en un paso a nivel\n• Desde marzo de 2023 los coches van por un túnel, tras más de catorce años de obra\n• A pie, en bici o en patinete se puede seguir cruzando por la pista\n\n¿Lo has cruzado? 👇\n\nFuentes: Gobierno de Gibraltar, British Aviation Group, Atlas Obscura. Caricaturas y animaciones: G24.\n#gibraltar #aeropuerto #avion #curiosidades #g24",
}
