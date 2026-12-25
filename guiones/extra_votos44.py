# «Los 44 que votaron por España»: Gibraltar, 1967
# Fuentes (25-12-2026, por el buscador): Gobierno de Gibraltar (notas 520 y 623/2017), Wikipedia (1967 Gibraltar sovereignty referendum), Channel 4, The Diplomat in Spain
#  10-9-1967: 12.138 votos por seguir con el Reino Unido y 44 por España; en 1969 España cierra la verja
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

GIB, MAD = [-5.35, 36.14], [-3.7, 40.42]
F = "franco_mayor"
R = dict(a=["Con el Reino Unido", 12138], b=["Con España", 44])
GUION = {
    "name": "extra_votos44",
    "cover_text": ["GIBRALTAR, 1967", "44 VOTOS", "PARA ESPAÑA"],
    "cover_cast": [{"who": F, "x": 540, "gest": "brazos"}],
    "hook": {"cam": [-4.8, 38.4, 2500], "drift": [0, 0, 1.12], "countries": ["es"], "pins": [pin(GIB, "GIBRALTAR", 0.3)],
             "media": [sc("recuento", "Gibraltar, 1967", **R)],
             "lines": [L("Doce mil votaron que no querían ser españoles. Y cuarenta y cuatro, que sí.", ["12.000", "no", "españoles.", "44,"], "12.000 votaron que no querían ser españoles. Y 44, que sí.")]},
    "stories": [
        story("por", "Gibraltar", [-4.8, 38.2, 3200], ["es"], [pin(GIB, "GIBRALTAR")],
              [sc("atril", "Francisco Franco", who=F), sc("penon", "La respuesta de Londres", at("por2"), flag="gb")],
              [L("Franco quería recuperar Gibraltar, y llevaba años presionando.", ["Franco", "recuperar", "Gibraltar,", "presionando."], card=title("Franco quiere el Peñón", "Fuente: Gobierno de Gibraltar", "AÑOS 60")),
               L("Los británicos respondieron con una pregunta a los vecinos: ¿con ellos o con España?", ["británicos", "pregunta", "vecinos:", "España?"])]),
        story("vot", "Gibraltar", [-4.8, 38.2, 2900], ["es"], [pin(GIB, "GIBRALTAR")],
              [sc("recuento", "10 de septiembre de 1967", **R)],
              [L("Votó casi todo el mundo. Doce mil ciento treinta y ocho papeletas a un lado, y cuarenta y cuatro al otro.", ["todo", "12.138", "44"], "Votó casi todo el mundo. 12.138 papeletas a un lado, y 44 al otro.", card=title("12.138 contra 44", "Fuente: Gobierno de Gibraltar", "10 SEP 1967"))]),
        story("ver", "Gibraltar", [-4.8, 38.2, 3300], ["es"], [pin(GIB, "GIBRALTAR")],
              [sc("verja", "La verja, cerrada")],
              [L("Dos años después, Franco cerró la verja. Y muchas familias se quedaron partidas.", ["Franco", "cerró", "verja.", "familias"], card=title("Y cerró la verja", "Fuente: The Diplomat in Spain", "1969"))]),
        story("dia", "Gibraltar", [-4.8, 38.2, 2900], ["es"], [pin(GIB, "GIBRALTAR")],
              [sc("penon", "10 de septiembre", flag="gb", text="Fiesta nacional: 10 de septiembre")],
              [L("Hoy, el día de aquella votación es la fiesta nacional de Gibraltar.", ["día", "votación", "fiesta", "Gibraltar."], card=title("Y ahora es su fiesta", "Fuente: Gobierno de Gibraltar", "CADA AÑO"))]),
        story("q", "Gibraltar", [-4.8, 38.4, 2500], ["es"], [pin(GIB, "GIBRALTAR")],
              [sc("recuento", "¿Y hoy?", **R)],
              [L("¿Qué crees que votarían hoy? Te leo en comentarios.", ["votarían", "hoy?", "comentarios."], card=title("¿Qué votarían hoy?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🗳️ 12.000 votaron que no querían ser españoles. Y 44, que sí.\n\n• El 10 de septiembre de 1967, Gibraltar votó si seguía con el Reino Unido o pasaba a España\n• Resultado: 12.138 contra 44\n• En 1969, la España de Franco cerró la verja\n• Hoy el 10 de septiembre es la fiesta nacional de Gibraltar\n\n¿Qué crees que votarían hoy? 👇\n\nFuentes: Gobierno de Gibraltar, Wikipedia, The Diplomat in Spain. Caricaturas y animaciones: G24.\n#gibraltar #franco #historia #españa #g24",
}
