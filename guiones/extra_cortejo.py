# «467 kilómetros a pie con un ataúd»
# Fuentes (26-12-2026, por el buscador): El Español, El Independiente, Ara, Prensa Histórica
#  traslado de José Antonio Primo de Rivera, 20-30 de noviembre de 1939, de Alicante a El Escorial, 467 km a hombros de falangistas, día y noche; después, al Valle (1959) y exhumado en 2023
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

ALI, ESC = [-0.48, 38.35], [-4.15, 40.59]
F = "franco_1940"
GUION = {
    "name": "extra_cortejo",
    "cover_text": ["ESPAÑA, 1939", "467 KILÓMETROS", "A PIE CON UN ATAÚD"],
    "cover_cast": [{"who": F, "x": 540, "gest": "quieto"}],
    "hook": {"cam": [-1, 40, 2000], "drift": [0, 0, 1.12], "countries": ["es"], "pins": [pin(ALI, "ALICANTE", 0.3), pin(ESC, "EL ESCORIAL", 0.8)],
             "media": [sc("cortejo89", "Noviembre de 1939")],
             "lines": [L("Llevaron un ataúd a hombros durante cuatrocientos sesenta y siete kilómetros. Andando, de día y de noche.", ["ataúd", "hombros", "467", "kilómetros.", "noche."], "Llevaron un ataúd a hombros durante 467 kilómetros. Andando, de día y de noche.")]},
    "stories": [
        story("que", "España", [-2, 40, 2900], ["es"], [pin(ALI, "ALICANTE"), pin(ESC, "EL ESCORIAL")],
              [sc("pergamino", "La orden", titulo="ESPAÑA, 1939", sub="De Alicante a El Escorial", sello="ORDENADO", sello_t=2.0)],
              [L("Era José Antonio Primo de Rivera, el fundador de la Falange. Lo habían fusilado en Alicante en la guerra.", ["José", "Antonio", "Falange.", "fusilado", "Alicante"], card=title("El fundador de la Falange", "Fuente: El Español", "NOVIEMBRE DE 1939"))]),
        story("via", "España", [-2, 40, 2900], ["es"], [pin(ALI, "ALICANTE"), pin(ESC, "EL ESCORIAL")],
              [sc("cortejo89", "Once días de camino", text="Por turnos, sin parar"), sc("atril", "Franco", at("via2"), who=F, fondo="liso")],
              [L("Tardaron once días en llegar a El Escorial. Iban con antorchas, pueblo a pueblo.", ["once", "días", "Escorial.", "pueblo."], card=title("Once días andando", "Fuente: El Independiente", "DE ALICANTE A EL ESCORIAL")),
               L("Para Franco fue propaganda pura, nada más ganar la guerra.", ["Franco", "propaganda", "guerra."])]),
        story("des", "España", [-2, 40, 2900], ["es"], [pin(ESC, "EL ESCORIAL")],
              [sc("linea78", "Una tumba que no para", hitos=[[1939, "El|Escorial", .2], [1959, "Valle de|los Caídos", 1.2], [2023, "Madrid", 2.2]], marca=2)],
              [L("Y no fue la última mudanza. Luego lo llevaron al Valle de los Caídos. Y en dos mil veintitrés, a un cementerio de Madrid.", ["última", "mudanza.", "Valle", "Caídos.", "2023,", "cementerio", "Madrid."], "Y no fue la última mudanza. Luego lo llevaron al Valle de los Caídos. Y en 2023, a un cementerio de Madrid.", card=title("Y se volvió a mudar", "Fuente: Noticias Caracol", "1959 Y 2023"))]),
        story("q", "España", [-1, 40, 2200], ["es"], [pin(ESC, "EL ESCORIAL")],
              [sc("cortejo89", "¿Conocías esta historia?")],
              [L("¿Pasaron por tu pueblo? Te leo en comentarios.", ["pueblo?", "comentarios."], card=title("¿Pasaron por el tuyo?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🕯️ Llevaron un ataúd a hombros durante 467 kilómetros. Andando, de día y de noche.\n\n• Era el de José Antonio Primo de Rivera, fundador de Falange, fusilado en Alicante en noviembre de 1936\n• Franco ordenó llevarlo de Alicante a El Escorial, del 20 al 30 de noviembre de 1939\n• Fue un gran acto de propaganda en la España de la posguerra\n• En 1959 pasó al Valle de los Caídos, y en 2023 a un cementerio de Madrid\n\n¿Pasaron por tu pueblo? 👇\n\nFuentes: El Español, El Independiente, Ara. Caricaturas y animaciones: G24.\n#historiadeespaña #posguerra #franquismo #elescorial #g24",
}
