# «¿Cuál era el equipo de Franco?»
# Fuentes (26-12-2026, por el buscador): Goal, Público, Ara, Fox Sports (Valdano)
#  1939-1953: Madrid 2 títulos (Copas 1946 y 1947), Barça 9 (5 Ligas y 4 Copas); 1954-1975: Madrid 14 Ligas; Barça impuso medallas a Franco; el Madrid ganó 6 Copas de Europa y el régimen lo usó como escaparate. Contar los dos lados
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

MAD, BCN = [-3.69, 40.45], [2.12, 41.38]
F = "franco_1940"
GUION = {
    "name": "extra_equipo",
    "cover_text": ["¿MADRID O BARÇA?", "EL EQUIPO", "DE FRANCO"],
    "cover_cast": [{"who": F, "x": 540, "gest": "duda"}],
    "hook": {"cam": [-1, 40, 2000], "drift": [0, 0, 1.12], "countries": ["es"], "pins": [pin(MAD, "MADRID", 0.3), pin(BCN, "BARCELONA", 0.6)],
             "media": [sc("marca74", "De 1939 a 1953", a=2, b=9, na="MADRID", nb="BARÇA", titulo="LIGAS Y COPAS")],
             "lines": [L("¿El Madrid era el equipo de Franco? En sus primeros catorce años, ganó mucho más el Barça.", ["Madrid", "Franco?", "catorce", "Barça."], "¿El Madrid era el equipo de Franco? En sus primeros 14 años, ganó mucho más el Barça.")]},
    "stories": [
        story("uno", "España", [-1, 40, 2900], ["es"], [pin(MAD, "MADRID"), pin(BCN, "BARCELONA")],
              [sc("marca74", "De 1939 a 1953", a=2, b=9, na="MADRID", nb="BARÇA", titulo="LIGAS Y COPAS")],
              [L("Entre Ligas y Copas, nueve títulos del Barça, y dos del Madrid.", ["nueve", "Barça,", "dos", "Madrid."], card=title("Nueve a dos", "Fuente: Jorge Valdano", "1939 – 1953"))]),
        story("dos", "España", [-1, 40, 2900], ["es"], [pin(MAD, "MADRID"), pin(BCN, "BARCELONA")],
              [sc("marca74", "De 1954 a 1975", a=14, b=3, na="MADRID", nb="BARÇA", titulo="SOLO LIGAS"), sc("atril", "El escaparate", at("dos2"), who=F, fondo="es")],
              [L("Luego llegó Di Stéfano, y cambió todo. Catorce Ligas y seis Copas de Europa para el Madrid.", ["Di", "Stéfano,", "14", "seis", "Europa", "Madrid."], "Luego llegó Di Stéfano, y cambió todo. 14 Ligas y seis Copas de Europa para el Madrid.", card=title("La era Di Stéfano", "Fuente: Goal", "1954 – 1975")),
               L("El régimen presumía de aquel Madrid por todo el mundo.", ["régimen", "presumía", "Madrid", "mundo."])]),
        story("med", "España", [-1, 40, 2900], ["es"], [pin(MAD, "MADRID"), pin(BCN, "BARCELONA")],
              [sc("lista", "Los dos quedaron bien con él", who=F, titulo="CON FRANCO", filas=[["Madrid: escaparate", .3], ["Barça: medallas", 1.6]])],
              [L("Pero el Barça también le dio medallas a Franco. Los dos se llevaban bien con el poder.", ["Barça", "medallas", "Franco.", "dos", "poder."], card=title("Medallas para Franco", "Fuente: Público", "LOS DOS"))]),
        story("q", "España", [-1, 40, 2200], ["es"], [pin(MAD, "MADRID"), pin(BCN, "BARCELONA")],
              [sc("duo", "La eterna pelea", a="jugador_es", b=F, na="Tu equipo", nb="Franco")],
              [L("¿Tú qué dices? Te leo en comentarios.", ["dices?", "comentarios."], card=title("¿Tú qué dices?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "⚽ ¿El Madrid era el equipo de Franco? La historia tiene dos partes.\n\n• De 1939 a 1953, entre Ligas y Copas: 9 títulos del Barça y 2 del Madrid\n• De 1954 a 1975: 14 Ligas del Madrid, 3 del Barça, y seis Copas de Europa blancas que el régimen usó como escaparate\n• El Barça también le concedió medallas a Franco\n• Los dos clubes se lo siguen echando en cara: la última gran pelea fue en 2023\n\n¿Tú qué dices? 👇\n\nFuentes: Goal, Público, Ara. Caricaturas y animaciones: G24.\n#realmadrid #barcelona #franco #futbol #g24",
}
