# «El único viaje de Estado de Franco»
# Fuentes (26-12-2026, por el buscador): Universidad (dehesa.unex.es / core.ac.uk), António Pedro Vicente (Universidade de Coimbra), Papers Past
#  22 al 27-10-1949; crucero Miguel de Cervantes; Lisboa; mariscal Carmona; honoris causa en Derecho por Coimbra; única visita oficial a otro país
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

LIS, COI = [-9.14, 38.72], [-8.42, 40.21]
F, S = "franco_1940", "oliveira_salazar"
GUION = {
    "name": "extra_lisboa",
    "cover_text": ["LISBOA, 1949", "EL ÚNICO VIAJE", "DE ESTADO DE FRANCO"],
    "cover_cast": [{"who": F, "x": 300, "gest": "explica"}, {"who": S, "x": 780, "gest": "saluda"}],
    "hook": {"cam": [-6, 40, 2000], "drift": [0, 0, 1.12], "countries": ["es", "pt"], "pins": [pin(LIS, "LISBOA", 0.3)],
             "media": [sc("crucero70", "Octubre de 1949")],
             "lines": [L("Casi cuarenta años en el poder, y Franco solo hizo un viaje de Estado. A Portugal.", ["cuarenta", "años", "Franco", "un", "viaje", "Portugal."], "Casi 40 años en el poder, y Franco solo hizo un viaje de Estado. A Portugal.")]},
    "stories": [
        story("que", "España y Portugal", [-6, 40, 2600], ["es", "pt"], [pin(LIS, "LISBOA")],
              [sc("crucero70", "El Miguel de Cervantes", text="Un crucero de guerra")],
              [L("En mil novecientos cuarenta y nueve llegó a Lisboa en un barco de guerra.", ["1949", "Lisboa", "barco", "guerra."], "En 1949 llegó a Lisboa en un barco de guerra.", card=title("En barco a Lisboa", "Fuente: Universidad de Extremadura", "OCTUBRE DE 1949"))]),
        story("por", "España y Portugal", [-6, 40, 2600], ["es", "pt"], [pin(LIS, "LISBOA")],
              [sc("duo", "Dos dictaduras vecinas", a=F, b=S, na="Franco", nb="Salazar")],
              [L("Casi nadie quería invitarle. Portugal sí: allí mandaba otro dictador, Salazar.", ["nadie", "invitarle.", "Portugal", "dictador,", "Salazar."], card=title("Un vecino amigo", "Fuente: Universidad de Extremadura", "ESPAÑA, AISLADA"))]),
        story("coi", "España y Portugal", [-6, 40, 2600], ["es", "pt"], [pin(COI, "COIMBRA")],
              [sc("pergamino", "Universidad de Coimbra", titulo="DOCTOR EN DERECHO", sub="Honoris causa", flags=["pt", "es"], sello="FRANCO", sello_t=1.6), sc("atril", "De vuelta a casa", at("coi2"), who=F, fondo="es")],
              [L("Volvió con un premio: la Universidad de Coimbra lo hizo doctor en Derecho.", ["premio:", "Coimbra", "doctor", "Derecho."], card=title("Doctor en Derecho", "Fuente: Universidade de Coimbra", "COIMBRA")),
               L("Y no hizo ninguna otra visita oficial a un país.", ["ninguna", "otra", "oficial"])]),
        story("q", "España y Portugal", [-6, 40, 2000], ["es", "pt"], [pin(LIS, "LISBOA")],
              [sc("crucero70", "¿Lo sabías?")],
              [L("¿Sabías que viajó tan poco? Te leo en comentarios.", ["viajó", "poco?", "comentarios."], card=title("¿Lo sabías?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🚢 Casi 40 años en el poder, y Franco solo hizo un viaje de Estado: a Portugal.\n\n• Fue del 22 al 27 de octubre de 1949\n• Llegó a Lisboa en el crucero «Miguel de Cervantes»\n• El régimen lo usó como propaganda para romper el aislamiento internacional\n• La Universidad de Coimbra lo nombró doctor honoris causa en Derecho\n• Sus citas con Hitler (Hendaya, 1940) y Mussolini (Bordighera, 1941) fueron reuniones, no visitas de Estado\n\n¿Lo sabías? 👇\n\nFuentes: Universidad de Extremadura, Universidade de Coimbra. Caricaturas y animaciones: G24.\n#franco #portugal #lisboa #historiadeespaña #g24",
}
