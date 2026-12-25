# «Cuando Perón era el vecino de Ava Gardner»
# Fuentes (25-12-2026, por el buscador): Diario de Cuyo, Última Hora, esMadrid (El Madrid de Ava Gardner), Time Out Madrid
#  calle Doctor Arce, 11; ella arriba, él debajo; fiestas con flamenco; Perón se quejó y llamó a la policía
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

MAD, BUE = [-3.7, 40.42], [-58.4, -34.6]
A, P = "ava_gardner", "peron_paisano"
GUION = {
    "name": "extra_vecinos",
    "cover_text": ["MADRID, AÑOS 60", "PERÓN NO DORMÍA", "POR AVA GARDNER"],
    "cover_cast": [{"who": A, "x": 300, "gest": "saluda"}, {"who": P, "x": 780, "gest": "duda"}],
    "hook": {"cam": [-3.7, 39.6, 2400], "drift": [0, 0, 1.12], "countries": ["es"], "pins": [pin(MAD, "MADRID", 0.3)],
             "media": [sc("balcones", "Calle Doctor Arce, 11", arriba=A, abajo=P)],
             "lines": [L("En el Madrid de Franco, Perón no podía dormir por culpa de su vecina de arriba. Era Ava Gardner.", ["Perón", "dormir", "vecina", "Gardner."])]},
    "stories": [
        story("quien", "Madrid", [-3.7, 39.4, 3000], ["es"], [pin(MAD, "MADRID")],
              [sc("duo", "Dos vecinos famosos", a=A, b=P, na="Ava Gardner", nb="Perón"), sc("balcones", "La misma escalera", at("quien2"), arriba=A, abajo=P, text="Doctor Arce, 11")],
              [L("Ella era una de las actrices más famosas de Hollywood. Él, el expresidente de Argentina, en el exilio.", ["actrices", "Hollywood.", "expresidente", "exilio."], card=title("Vecinos de escalera", "Fuente: esMadrid", "MADRID, AÑOS 60")),
               L("Y vivían en el mismo edificio, ella justo encima.", ["mismo", "edificio,", "encima."])]),
        story("fie", "Madrid", [-3.7, 39.4, 3300], ["es"], [pin(MAD, "MADRID")],
              [sc("balcones", "Otra noche de fiesta", arriba=A, abajo=P, text="Guitarras y taconeo")],
              [L("Casi cada noche había fiesta, con guitarras y flamencos taconeando sobre su techo.", ["noche", "fiesta,", "flamencos", "techo."], card=title("Flamenco hasta el amanecer", "Fuente: esMadrid", "EN EL PISO DE ARRIBA"))]),
        story("pol", "Madrid", [-3.7, 39.4, 2900], ["es"], [pin(MAD, "MADRID")],
              [sc("atril", "Perón, harto", who=P, fondo="liso")],
              [L("Perón, harto, llamó a la policía. Y se cuenta que ella le gritaba desde el balcón.", ["harto,", "policía.", "gritaba", "balcón."], card=title("Llamó a la policía", "Fuente: Diario de Cuyo", "EL VECINO DE ABAJO"))]),
        story("q", "Madrid", [-3.7, 39.6, 2400], ["es"], [pin(MAD, "MADRID")],
              [sc("balcones", "¿Arriba o abajo?", arriba=A, abajo=P)],
              [L("¿Tú de quién serías, de Ava o de Perón? Te leo en comentarios.", ["Ava", "Perón?", "comentarios."], card=title("¿De quién serías?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "💃 En el Madrid de Franco, Perón no podía dormir por culpa de su vecina de arriba. Era Ava Gardner.\n\n• Vivían en el mismo edificio, en la calle Doctor Arce, 11\n• Ella montaba fiestas con guitarras y flamencos casi cada noche\n• Perón, exiliado, acabó llamando a la policía. Se cuenta que ella le gritaba desde el balcón\n\n¿De quién serías? 👇\n\nFuentes: esMadrid, Diario de Cuyo, Última Hora. Caricaturas y animaciones: G24.\n#avagardner #peron #madrid #historia #g24",
}
