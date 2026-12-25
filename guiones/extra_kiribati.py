# «El país que movió el calendario para ser el primero»: Kiribati (para publicar el 30 o 31 de diciembre)
# Fuentes (25-12-2026, por el buscador): Deccan Herald, El Comercio, Derecha Diario
#  1995: la línea de cambio de fecha partía el país; se movió y las islas de la Línea pasaron a UTC+14; Kiritimati, primer lugar habitado en recibir el año; los vecinos sospecharon del milenio
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

KIR, TAR, MAD = [-157.4, 1.87], [173.0, 1.45], [-3.7, 40.42]
N = "nauruano"
GUION = {
    "name": "extra_kiribati",
    "cover_text": ["KIRIBATI, PACÍFICO", "EL PRIMERO", "EN CELEBRAR AÑO NUEVO"],
    "cover_cast": [{"who": N, "x": 540, "gest": "brazos"}],
    "hook": {"cam": [-165, -5, 1250], "drift": [0, 0, 1.12], "countries": ["ki"], "pins": [pin(KIR, "KIRITIMATI", 0.3)],
             "media": [sc("fiesta", "Año Nuevo en Kiribati")],
             "lines": [L("Este país movió el calendario, y ahora es el primero del mundo en celebrar el Año Nuevo.", ["calendario,", "primero", "Año", "Nuevo."])]},
    "stories": [
        story("lin", "Kiribati", [-173, -5, 1350], ["ki"], [pin(KIR, "KIRITIMATI"), pin(TAR, "TARAWA", 0.5)],
              [sc("linea", "Partido por la mitad"), sc("lista", "El mismo día", at("lin2"), who="conductora", titulo="¿QUÉ DÍA ES?", filas=[["Al oeste: lunes", .3], ["Al este: domingo", 1.4]])],
              [L("Es Kiribati, un montón de islas en mitad del Pacífico. Y la línea que cambia el día lo partía en dos.", ["Kiribati,", "Pacífico.", "línea", "2."], "Es Kiribati, un montón de islas en mitad del Pacífico. Y la línea que cambia el día lo partía en 2.", card=title("Un país, dos días distintos", "Fuente: Deccan Herald", "ANTES DE 1995")),
               L("En unas islas era lunes, y en otras todavía domingo.", ["lunes,", "domingo."])]),
        story("mov", "Kiribati", [-173, -5, 1350], ["ki"], [pin(KIR, "KIRITIMATI")],
              [sc("linea", "La solución, 1995", mueve=True), sc("periodico", "Los vecinos sospechan", at("mov2"), titulo="¿POR EL AÑO 2000?", sello="SOSPECHOSO", sello_t=2, tachar=False)],
              [L("En mil novecientos noventa y cinco movieron la línea, y todo el país pasó a tener el mismo día.", ["1995", "línea,", "mismo", "día."], "En 1995 movieron la línea, y todo el país pasó a tener el mismo día.", card=title("Movieron la línea", "Fuente: Derecha Diario", "1995")),
               L("Los vecinos pensaron otra cosa: que querían ser los primeros en entrar en el año dos mil.", ["vecinos", "primeros", "2000."], "Los vecinos pensaron otra cosa: que querían ser los primeros en entrar en el año 2000.", card=title("¿Querían ser los primeros?", "Fuente: Deccan Herald", "EL MILENIO"))]),
        story("hoy", "Kiribati", [-173, -5, 1350], ["ki"], [pin(KIR, "KIRITIMATI")],
              [sc("lista", "31 de diciembre", who=N, titulo="MISMO MOMENTO", filas=[["Kiribati: 00:00", .6], ["España: 11:00", 1.8]]), sc("fiesta", "Isla de Kiritimati", at("hoy2"), text="Los primeros del mundo")],
              [L("Cuando allí brindan, en España son las once de la mañana del día treinta y uno.", ["España", "11", "mañana", "31."], "Cuando allí brindan, en España son las 11 de la mañana del día 31.", card=title("Trece horas antes que España", "Hora oficial: UTC+14", "31 DIC, 11:00")),
               L("O sea, que ellos ya están de resaca, y tú aún no has comprado las uvas.", ["resaca,", "uvas."])]),
        story("q", "Kiribati", [-172, -6, 1500], ["ki"], [pin(KIR, "KIRITIMATI")],
              [sc("fiesta", "Año Nuevo en Kiribati")],
              [L("¿Dónde lo celebras tú? Te leo en comentarios.", ["celebras", "comentarios."], card=title("¿Dónde lo celebras?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🎆 Este país movió el calendario, y ahora es el primero del mundo en celebrar el Año Nuevo.\n\n• La línea que cambia el día partía Kiribati en dos: en unas islas era lunes y en otras, domingo\n• En 1995 la movieron para que todo el país tuviera el mismo día\n• Sus vecinos sospecharon que era para ser los primeros en entrar en el año 2000\n• Cuando brindan en la isla de Kiritimati, en España son las 11 de la mañana del 31\n\n¿Dónde lo celebras tú? 👇\n\nFuentes: Deccan Herald, El Comercio, Derecha Diario. Caricaturas y animaciones: G24.\n#añonuevo #nochevieja #kiribati #geografia #g24",
}
