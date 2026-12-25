# «La reunión que Franco castigó con islas»: el Contubernio de Múnich, 1962
# Fuentes (25-12-2026, por el buscador): Universidad Carlos III (REVHISTO), Historia Contemporánea (EHU), Casa África, Vozpópuli, Rebelión, prensa de junio de 1962 (Papers Past)
#  unas 118 personas, 5-6 de junio de 1962; decreto del 8 de junio; elegir confinamiento o exilio; 9 deportados: Fuerteventura (4), El Hierro (2), La Gomera (1), Lanzarote (2)
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

MUN, MAD, FUE = [11.58, 48.14], [-3.7, 40.42], [-13.86, 28.5]
M, G, F = "salvador_madariaga", "gil_robles", "franco_mayor"
GUION = {
    "name": "extra_munich",
    "cover_text": ["1962: FRANCO CONTRA", "UNA REUNIÓN", "EN MÚNICH"],
    "cover_cast": [{"who": G, "x": 300, "gest": "explica"}, {"who": F, "x": 780, "gest": "brazos"}],
    "hook": {"cam": [2, 42, 1500], "drift": [0, 0, 1.12], "countries": ["es", "de"], "pins": [pin(MUN, "MÚNICH", 0.3)],
             "media": [sc("destino", "A la vuelta", who=G, a="A UNA ISLA", b="AL EXILIO")],
             "lines": [L("Fueron a una reunión en Alemania, y Franco desterró a nueve en Canarias.", ["reunión", "Alemania,", "Franco", "9", "Canarias."], "Fueron a una reunión en Alemania, y Franco desterró a 9 en Canarias.")]},
    "stories": [
        story("reu", "Múnich", [6, 44, 1900], ["es", "de"], [pin(MUN, "MÚNICH"), pin(MAD, "MADRID", 0.5)],
              [sc("congreso", "Múnich, junio de 1962", who=G), sc("duo", "Los que hablaban", at("reu2"), a=G, b=M, na="Gil-Robles", nb="Madariaga")],
              [L("En junio de mil novecientos sesenta y dos se juntaron en Múnich unos ciento dieciocho españoles.", ["Múnich", "118", "españoles."], "En junio de 1962 se juntaron en Múnich unos 118 españoles.", card=title("118 españoles en Múnich", "Fuentes: Casa África · UC3M", "JUNIO 1962")),
               L("Unos vivían en España y otros en el exilio. Habían sido enemigos en la guerra.", ["España", "exilio.", "enemigos"])]),
        story("ped", "Múnich", [6, 44, 2000], ["es", "de"], [pin(MUN, "MÚNICH")],
              [sc("congreso", "Lo que pedían", who=M, aplaude=True, text="Europa sí, pero con democracia"), sc("atril", "Salvador de Madariaga", at("ped2"), who=M, fondo="liso")],
              [L("Pidieron una cosa: que España no entrara en Europa sin democracia.", ["España", "Europa", "democracia."], card=title("Sin democracia, no", "Fuente: UC3M", "LA PETICIÓN")),
               L("Uno de ellos, Madariaga, dijo que la guerra civil había terminado allí, en Múnich.", ["Madariaga,", "guerra", "Múnich."])]),
        story("fra", "España", [-3.7, 39.4, 2700], ["es"], [pin(MAD, "MADRID")],
              [sc("periodico", "La prensa del régimen", titulo="EL CONTUBERNIO", sello="TRAICIÓN", sello_t=1.6, tachar=False), sc("destino", "A elegir", at("fra2"), who=G, a="A UNA ISLA", b="AL EXILIO")],
              [L("La prensa de Franco lo llamó el contubernio, que es como decir una alianza sucia.", ["Franco", "contubernio,", "sucia."], card=title("Lo llamaron contubernio", "Fuente: UC3M", "MADRID")),
               L("Y al volver, a varios les dieron a elegir: una isla, o irse del país.", ["volver,", "isla,", "país."])],
              [who(F, at("fra1"), "Francisco Franco", "1962", "der", "brazos", until=at("fra2"))]),
        story("isl", "Canarias", [-12, 31, 2600], ["es"], [pin(FUE, "FUERTEVENTURA")],
              [sc("lista", "Los nueve deportados", who="conductora", titulo="A CANARIAS", filas=[["Fuerteventura: 4", .4], ["El Hierro: 2", 1.2], ["Lanzarote: 2", 2], ["La Gomera: 1", 2.8]])],
              [L("Nueve acabaron en Canarias, repartidos en cuatro islas. En Fuerteventura estuvieron casi un año.", ["9", "Canarias,", "4", "Fuerteventura"], "9 acabaron en Canarias, repartidos en 4 islas. En Fuerteventura estuvieron casi un año.", card=title("Nueve, a cuatro islas", "Fuentes: Rebelión · Wikipedia", "CANARIAS"))]),
        story("q", "España", [0, 41, 1700], ["es", "de"], [pin(MUN, "MÚNICH"), pin(MAD, "MADRID", .3)],
              [sc("congreso", "Múnich, 1962", who=M, aplaude=True)],
              [L("¿Conocías esta historia? Te leo en comentarios.", ["historia?", "comentarios."], card=title("¿La conocías?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🏝️ Fueron a una reunión en Alemania, y Franco desterró a nueve en Canarias.\n\n• En junio de 1962, unos 118 españoles de dentro y del exilio se juntaron en Múnich\n• Pidieron que España no entrara en Europa sin democracia\n• La prensa del régimen lo llamó «el contubernio de Múnich»\n• A nueve los deportaron a Fuerteventura, El Hierro, Lanzarote y La Gomera\n\n¿Conocías esta historia? 👇\n\nFuentes: Universidad Carlos III, Historia Contemporánea (EHU), Casa África, Rebelión. Caricaturas y animaciones: G24.\n#franco #munich #historiadeespaña #canarias #g24",
}
