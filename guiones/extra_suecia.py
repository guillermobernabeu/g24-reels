# «El día que un país entero cambió de carril»: Suecia, 3 de septiembre de 1967 (Dagen H)
# Fuentes (25-12-2026, por el buscador): Xataka, El Orden Mundial, Billiken, Motorpasión, Motor16
#  a las 4:50 todos parados, a las 5:00 por la derecha; vecinos por la derecha; señales cambiadas de madrugada
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

STO, OSL = [18.07, 59.33], [10.75, 59.91]
GUION = {
    "name": "extra_suecia",
    "cover_text": ["UN PAÍS ENTERO", "CAMBIÓ DE CARRIL", "EN UNA NOCHE"],
    "cover_cast": [{"who": "directivo_tv", "x": 540, "gest": "duda"}],
    "hook": {"cam": [15, 60, 1900], "drift": [0, 0, 1.12], "countries": ["se"], "pins": [pin(STO, "ESTOCOLMO", 0.4)],
             "media": [sc("trafico", "Suecia, 1967", cambia=2.0)],
             "lines": [L("Un domingo, a las cinco de la mañana, un país entero cambió de carril a la vez.", ["domingo,", "5", "país", "carril"], "Un domingo, a las 5 de la mañana, un país entero cambió de carril a la vez.")]},
    "stories": [
        story("por", "Suecia", [15, 60.5, 2300], ["se", "no", "fi", "dk"], [pin(STO, "ESTOCOLMO"), pin(OSL, "OSLO", 0.5)],
              [sc("trafico", "Por la izquierda", text="Suecia, antes de 1967")],
              [L("En Suecia se conducía por la izquierda. Pero sus vecinos iban por la derecha, y en la frontera era un lío.", ["Suecia", "izquierda.", "vecinos", "derecha,", "lío."], card=title("Al revés que sus vecinos", "Fuentes: Billiken · El Orden Mundial", "ANTES DE 1967"))]),
        story("dia", "Estocolmo", [16, 60.5, 2900], ["se"], [pin(STO, "ESTOCOLMO")],
              [sc("trafico", "Todavía por la izquierda", cambia=99), sc("lista", "La noche del cambio", at("dia1", "La"), who="directivo_tv", titulo="3 SEP 1967", filas=[["De 1 a 5: las señales", 0.6], ["4:50: todos quietos", 3.2], ["5:00: por la derecha", 5.4]]), sc("trafico", "Todos a la vez", at("dia2"), cambia=1.6, text="5:00 de la mañana")],
              [L("Lo prepararon durante años. La noche del tres de septiembre de mil novecientos sesenta y siete cambiaron todas las señales.", ["años.", "3", "1967", "señales."], "Lo prepararon durante años. La noche del 3 de septiembre de 1967 cambiaron todas las señales.", title("El día H", "Fuentes: Xataka · Motorpasión", "3 SEP 1967")),
               L("A las cinco menos diez, todos quietos. Se pasaron al otro lado, y a las cinco, a circular.", ["quietos.", "otro", "lado,", "5,"], "A las 5 menos 10, todos quietos. Se pasaron al otro lado, y a las 5, a circular.")]),
        story("hoy", "Europa", [5, 55, 1700], ["se", "gb", "ie"], [pin(STO, "ESTOCOLMO")],
              [sc("trafico", "Por la derecha", lado="der", text="Suecia, desde entonces")],
              [L("Desde entonces van por la derecha. En Europa, por la izquierda solo quedan islas, como Reino Unido e Irlanda.", ["derecha.", "izquierda", "islas,", "Unido", "Irlanda."], card=title("Por la izquierda, solo las islas", "Fuente: El Orden Mundial", "HOY"))]),
        story("q", "Suecia", [15, 60, 1900], ["se"], [pin(STO, "ESTOCOLMO")],
              [sc("trafico", "¿Y en España?", cambia=1.4)],
              [L("¿Te imaginas hacerlo en España? Te leo en comentarios.", ["imaginas", "España?", "comentarios."], card=title("¿Y si se hiciera en España?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🚗 Un domingo, a las 5 de la mañana, un país entero cambió de carril a la vez.\n\n• En Suecia se conducía por la izquierda, al revés que en los países vecinos\n• Lo prepararon durante años y cambiaron las señales en una noche\n• El 3 de septiembre de 1967, a las 4:50, todos quietos. A las 5:00, por la derecha\n\n¿Te imaginas hacerlo en España? 👇\n\nFuentes: Xataka, El Orden Mundial, Billiken, Motorpasión. Animaciones: G24.\n#suecia #coches #historia #curiosidades #g24",
}
