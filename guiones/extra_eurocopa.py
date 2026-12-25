# «El partido que Franco prohibió jugar»: Eurocopas de 1960 y 1964
# Fuentes (25-12-2026, por el buscador): The Irish Times, UEFA, Wikipedia
#  cuartos de 1960: España no viaja a Moscú y queda descalificada; la URSS gana el torneo; final del 21-06-1964 en el Bernabéu, 79.115 espectadores, España 2-1 URSS, gol de Marcelino, Franco en el estadio
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

MAD, MOS = [-3.7, 40.42], [37.62, 55.75]
F = "franco_mayor"
PAR = dict(a="jugador_es", b="jugador_su", fa="es", fb="su", na="España", nb="URSS")
GUION = {
    "name": "extra_eurocopa",
    "cover_text": ["ESPAÑA - UNIÓN SOVIÉTICA", "EL PARTIDO", "QUE FRANCO PROHIBIÓ"],
    "cover_cast": [{"who": F, "x": 300, "gest": "explica"}, {"who": "jugador_es", "x": 780, "gest": "brazos"}],
    "hook": {"cam": [-3.4, 39.8, 2300], "drift": [0, 0, 1.12], "countries": ["es"], "pins": [pin(MAD, "MADRID", 0.3)],
             "media": [sc("futbol", "España contra la URSS", **PAR)],
             "lines": [L("España se quedó fuera de la primera Eurocopa porque Franco no la dejó jugar.", ["fuera", "Eurocopa", "Franco", "jugar."])]},
    "stories": [
        story("ses", "Europa", [14, 45, 1150], ["es", "ru"], [pin(MAD, "MADRID"), pin(MOS, "MOSCÚ", 0.5)],
              [sc("futbol", "Cuartos de final", text="Eurocopa de 1960", **PAR), sc("atril", "La orden", at("ses2"), who=F, fondo="es")],
              [L("Era mil novecientos sesenta. Tocaba ir a Moscú, a jugar contra la Unión Soviética.", ["1960.", "Moscú,", "Unión", "Soviética."], "Era 1960. Tocaba ir a Moscú, a jugar contra la Unión Soviética.", card=title("Tocaba ir a Moscú", "Fuente: The Irish Times", "1960")),
               L("Pero Franco odiaba a los comunistas. Y no dejó viajar al equipo.", ["Franco", "comunistas.", "no", "viajar"], card=title("Franco dice que no", "Fuente: The Irish Times", "1960"))]),
        story("eli", "España", [-3, 39.8, 2700], ["es"], [pin(MAD, "MADRID")],
              [sc("periodico", "Eliminados", titulo="ESPAÑA, FUERA", sello="SIN JUGAR", sello_t=1.6, tachar=False), sc("futbol", "Los campeones", at("eli2"), **PAR)],
              [L("Resultado: España, eliminada sin tocar el balón.", ["eliminada", "balón."], card=title("Eliminada sin jugar", "Fuente: Wikipedia", "1960")),
               L("Y aquella Eurocopa la ganaron... los soviéticos.", ["Eurocopa", "soviéticos."])]),
        story("fin", "Madrid", [-3.4, 39.6, 3000], ["es"], [pin(MAD, "MADRID")],
              [sc("futbol", "Santiago Bernabéu, 1964", text="Final de la Eurocopa", **PAR), sc("futbol", "Gol de Marcelino", at("fin2"), marcador=[[0.0, 1, 1], [1.6, 2, 1]], **PAR)],
              [L("Cuatro años después, final en Madrid. Otra vez contra ellos, y con Franco en el estadio.", ["4", "final", "Madrid.", "Franco"], "4 años después, final en Madrid. Otra vez contra ellos, y con Franco en el estadio.", card=title("La revancha, en casa", "Fuente: UEFA", "21 JUN 1964")),
               L("Esta vez sí se jugó. Y España ganó dos a uno, con un gol de Marcelino.", ["España", "2", "1,", "Marcelino."], "Esta vez sí se jugó. Y España ganó 2 a 1, con un gol de Marcelino.", card=title("España, campeona de Europa", "Fuente: UEFA", "2 - 1"))]),
        story("q", "España", [-3.4, 39.8, 2300], ["es"], [pin(MAD, "MADRID")],
              [sc("futbol", "¿Política o fútbol?", **PAR)],
              [L("¿La política debería meterse en el fútbol? Te leo en comentarios.", ["política", "fútbol?", "comentarios."], card=title("¿Política en el fútbol?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "⚽ España se quedó fuera de la primera Eurocopa porque Franco no la dejó jugar.\n\n• En 1960 tocaba ir a Moscú, contra la Unión Soviética, y Franco no dejó viajar al equipo\n• España quedó eliminada y la Eurocopa la ganaron los soviéticos\n• En 1964, final en Madrid contra ellos, con Franco en el estadio: 2-1, gol de Marcelino\n\n¿La política debería meterse en el fútbol? 👇\n\nFuentes: The Irish Times, UEFA, Wikipedia. Caricaturas y animaciones: G24.\n#eurocopa #franco #futbol #historiadeespaña #g24",
}
