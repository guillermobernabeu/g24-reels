# «El español que engañó a Hitler y se llevó dos medallas, una de cada bando»
# Fuentes (26-12-2026, por el buscador): El Debate, Vozpópuli, Xataka, BBC Mundo
#  Joan Pujol, «Garbo»; informes inventados desde Lisboa; red imaginaria de 27 agentes; engaño de Calais; Cruz de Hierro 29-jul-1944; Orden del Imperio Británico (MBE)
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

LI, CA, NO = [-9.14, 38.72], [1.86, 50.95], [-0.6, 49.35]
P = "joan_pujol"
GUION = {
    "name": "extra_garbo",
    "cover_text": ["AÑO 1944", "EL ESPAÑOL QUE", "ENGAÑÓ A HITLER"],
    "cover_cast": [{"who": P, "x": 540, "gest": "saluda"}],
    "hook": {"cam": [-2, 46, 1800], "drift": [0, 0, 1.12], "countries": ["es"], "pins": [pin(CA, "CALAIS", 0.5)],
             "media": [sc("medallas95", "Condecorado por los dos")],
             "lines": [L("Un español engañó a Hitler. Y los dos bandos le dieron una medalla.", ["español", "Hitler.", "dos", "bandos", "medalla."])]},
    "stories": [
        story("que", "Lisboa", [-6, 42, 2000], ["es", "pt"], [pin(LI, "LISBOA")],
              [sc("lista", "Joan Pujol, «Garbo»", who=P, titulo="SUS FUENTES", filas=[["Horarios de tren", 2.8], ["Guía de viajes", 3.8], ["El cine", 4.8]])],
              [L("Joan Pujol les dijo a los nazis que espiaba en Londres. Estaba en Lisboa, con una guía de viajes, inventándoselo todo.", ["Joan", "Pujol", "Londres.", "Lisboa,", "inventándoselo"], card=title("Espía de sofá", "Fuente: El Debate", "SEGUNDA GUERRA MUNDIAL"))]),
        story("red", "Londres", [-1, 48, 2000], ["gb"], [pin([-0.12, 51.5], "LONDRES")],
              [sc("red95", "Su red de agentes", n=12, falsos=4.4, text="27 agentes")],
              [L("Los británicos lo ficharon con el nombre de Garbo. Y montó una red de veintisiete agentes. Ninguno existía.", ["británicos", "Garbo.", "27", "Ninguno", "existía."], "Los británicos lo ficharon con el nombre de Garbo. Y montó una red de 27 agentes. Ninguno existía.", card=title("Veintisiete fantasmas", "Fuente: Vozpópuli", "EL AGENTE GARBO"))]),
        story("nor", "Normandía", [0.5, 49.5, 2700], ["fr"], [pin(NO, "NORMANDÍA"), pin(CA, "CALAIS", 1.8)],
              [sc("medallas95", "Verano de 1944")],
              [L("En mil novecientos cuarenta y cuatro convenció a los alemanes de que lo de Normandía era un cebo. Esperaron en Calais. Y nadie llegó.", ["1944", "Normandía", "cebo.", "Calais.", "nadie"], "En 1944 convenció a los alemanes de que lo de Normandía era un cebo. Esperaron en Calais. Y nadie llegó.", card=title("Mirando a otro lado", "Fuentes: Vozpópuli · Xataka", "JUNIO DE 1944"))]),
        story("q", "España", [-3.7, 42, 1900], ["es"], [pin([2.17, 41.39], "BARCELONA")],
              [sc("red95", "¿Lo conocías?", n=12)],
              [L("¿Conocías a Garbo? Te leo en comentarios.", ["Garbo?", "comentarios."], card=title("¿Lo conocías?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🕵️ Un español engañó a Hitler. Y los dos bandos le dieron una medalla.\n\n• El barcelonés Joan Pujol dijo a los nazis que espiaba desde Inglaterra. Estaba en Lisboa, con una guía de viajes y horarios de tren\n• Los británicos lo ficharon como «Garbo» y creó una red de 27 agentes imaginarios\n• En 1944 ayudó a convencerlos de que el desembarco de verdad sería en Calais\n• Recibió la Cruz de Hierro alemana y la Orden del Imperio Británico\n\n¿Lo conocías? 👇\n\nFuentes: El Debate, Vozpópuli, Xataka, BBC Mundo. Caricaturas y animaciones: G24.\n#garbo #normandia #segundaguerramundial #historia #g24",
}
