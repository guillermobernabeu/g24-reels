# «Por qué el metro de Madrid va por la izquierda»
# Fuentes (25-12-2026, por el buscador): Autofácil, The Objective, Vozpópuli, Wikipedia (Metro de Madrid)
#  metro inaugurado el 17-10-1919; coches en Madrid por la izquierda hasta 1924 (Autofácil: 10 de abril; otras fuentes, octubre: se dice solo el año); no se cambió por el coste
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

MAD, BCN = [-3.7, 40.42], [2.17, 41.38]
C = "chulapo"
GUION = {
    "name": "extra_metro",
    "cover_text": ["METRO DE MADRID", "AL REVÉS", "POR QUÉ VA POR LA IZQUIERDA"],
    "cover_cast": [{"who": C, "x": 540, "gest": "brazos"}],
    "hook": {"cam": [-3.7, 39.6, 2700], "drift": [0, 0, 1.12], "countries": ["es"], "pins": [pin(MAD, "MADRID", 0.3)],
             "media": [sc("metro", "Metro de Madrid", lado="izq")],
             "lines": [L("El metro de Madrid circula al revés que los coches: por la izquierda.", ["metro", "Madrid", "revés", "izquierda."])]},
    "stories": [
        story("ori", "Madrid", [-3.7, 39.4, 3300], ["es"], [pin(MAD, "MADRID")],
              [sc("metro", "17 de octubre de 1919", lado="izq", text="Se inaugura el metro"), sc("calle20", "Madrid, 1919", at("ori2"), text="Todos por la izquierda")],
              [L("Cuando se inauguró, en mil novecientos diecinueve, aquello era lo normal.", ["inauguró,", "1919,", "normal."], "Cuando se inauguró, en 1919, aquello era lo normal.", card=title("El metro nació así", "Fuentes: The Objective · Vozpópuli", "1919")),
               L("En Madrid, los coches y los carros también iban por la izquierda.", ["coches", "carros", "izquierda."])],
              [who(C, at("ori2"), "Un madrileño", "Año 1919", "der", "explica")]),
        story("cam", "Madrid", [-3.7, 39.4, 3500], ["es"], [pin(MAD, "MADRID")],
              [sc("calle20", "Madrid, 1924", cambia=2.6), sc("metro", "Bajo tierra, igual", at("cam2"), lado="izq", text="El metro no cambia")],
              [L("En mil novecientos veinticuatro, la ciudad mandó a todos los vehículos a la derecha.", ["1924,", "vehículos", "derecha."], "En 1924, la ciudad mandó a todos los vehículos a la derecha.", card=title("La ciudad cambia de lado", "Fuentes: Autofácil · The Objective", "1924")),
               L("Pero el metro ya estaba construido, y cambiar las vías y las señales era muy caro. Así que se quedó como estaba.", ["metro", "vías", "señales", "caro.", "quedó"])]),
        story("hoy", "Madrid", [-3.2, 39.4, 3000], ["es"], [pin(MAD, "MADRID"), pin(BCN, "BARCELONA", 0.5)],
              [sc("metro", "Hoy", lado="izq", text="Más de 100 años después")],
              [L("Más de cien años después, los trenes siguen por la izquierda, y arriba los coches van por la derecha.", ["100", "años", "izquierda,", "derecha."], "Más de 100 años después, los trenes siguen por la izquierda, y arriba los coches van por la derecha.", card=title("Un siglo por la izquierda", "Fuente: Wikipedia, Metro de Madrid", "HOY"))]),
        story("q", "Madrid", [-3.7, 39.6, 2700], ["es"], [pin(MAD, "MADRID")],
              [sc("metro", "¿Te habías fijado?", lado="izq")],
              [L("¿Te habías dado cuenta? Te leo en comentarios.", ["cuenta?", "comentarios."], card=title("¿Te habías dado cuenta?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🚇 El metro de Madrid circula por la izquierda, al revés que los coches. ¿Por qué?\n\n• Se inauguró en 1919, cuando en Madrid todos iban por la izquierda\n• En 1924 los vehículos pasaron a la derecha\n• Cambiar las vías y las señales del metro era muy caro, así que se quedó como estaba\n\n¿Te habías dado cuenta? 👇\n\nFuentes: The Objective, Vozpópuli, Autofácil, Wikipedia. Caricaturas y animaciones: G24.\n#metromadrid #madrid #curiosidades #historia #g24",
}
