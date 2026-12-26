# «Cuando Madrid conducía por la izquierda y Barcelona por la derecha»
# Fuentes (26-12-2026, por el buscador): Autofácil, The Objective, Vozpópuli, Gaceta de Madrid
#  Madrid por la izquierda hasta el 10-4-1924; Barcelona ya por la derecha; tranvías, 45 días más; Metro (17-10-1919) sigue por la izquierda por no cambiar las señales
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

MAD, BCN = [-3.7, 40.42], [2.17, 41.39]
P = "chofer"
GUION = {
    "name": "extra_izquierda",
    "cover_text": ["MADRID, 1924", "POR LA IZQUIERDA", "ASÍ SE CONDUCÍA"],
    "cover_cast": [{"who": P, "x": 540, "gest": "duda"}],
    "hook": {"cam": [-1.5, 40, 2400], "drift": [0, 0, 1.12], "countries": ["es"], "pins": [pin(MAD, "MADRID", 0.3), pin(BCN, "BARCELONA", 0.6)],
             "media": [sc("calle", "Madrid, antes de 1924", lado="izq")],
             "lines": [L("Hace cien años, en Madrid se conducía por la izquierda. Y en Barcelona, por la derecha.", ["cien", "años,", "Madrid", "izquierda.", "Barcelona,", "derecha."], "Hace 100 años, en Madrid se conducía por la izquierda. Y en Barcelona, por la derecha.")]},
    "stories": [
        story("lio", "España", [-1.5, 40, 3000], ["es"], [pin(MAD, "IZQUIERDA"), pin(BCN, "DERECHA", 0.4)],
              [sc("calle", "Cada ciudad, a su aire", lado="lio")],
              [L("Cada ciudad iba a su manera. Imagínate salir de una y llegar a la otra.", ["ciudad", "manera.", "salir", "llegar"], card=title("Cada ciudad, a su aire", "Fuente: Autofácil", "AÑOS 20"))]),
        story("cam", "España", [-3.7, 40, 3000], ["es"], [pin(MAD, "MADRID")],
              [sc("calle", "10 de abril de 1924", lado="der", text="Todos a la derecha")],
              [L("En abril de mil novecientos veinticuatro, Madrid se cambió a la derecha de un día para otro.", ["abril", "1924,", "Madrid", "derecha", "día"], "En abril de 1924, Madrid se cambió a la derecha de un día para otro.", card=title("De un día para otro", "Fuente: The Objective", "10 DE ABRIL DE 1924")),
               L("A los tranvías les dieron mes y medio más.", ["tranvías", "mes", "medio"])]),
        story("met", "España", [-3.7, 40, 3000], ["es"], [pin(MAD, "METRO DE MADRID")],
              [sc("metro", "El metro, a lo suyo", text="Y sigue igual"), sc("atril", "¿Por qué?", at("met2"), who=P, fondo="liso")],
              [L("Pero hubo uno que no se cambió nunca: el metro. Hoy sigue yendo por la izquierda.", ["nunca:", "metro.", "Hoy", "izquierda."], card=title("El metro no cambió", "Fuente: Vozpópuli", "DESDE 1919")),
               L("Había que mover todas las señales, y salía carísimo.", ["mover", "señales,", "carísimo."])]),
        story("q", "España", [-3.7, 39.4, 2400], ["es"], [pin(MAD, "MADRID")],
              [sc("metro", "¿Te habías fijado?")],
              [L("¿Te habías fijado en el metro? Te leo en comentarios.", ["fijado", "metro?", "comentarios."], card=title("¿Te habías fijado?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🚗 Hace 100 años, en Madrid se conducía por la izquierda. Y en Barcelona, por la derecha.\n\n• No había una norma igual para todo el país\n• El 10 de abril de 1924, Madrid pasó a circular por la derecha. A los tranvías les dieron 45 días más\n• El metro, inaugurado en 1919, no cambió por el coste de mover las señales. Todavía hoy circula por la izquierda\n\n¿Te habías fijado? 👇\n\nFuentes: Autofácil, The Objective, Vozpópuli. Caricaturas y animaciones: G24.\n#madrid #metrodemadrid #barcelona #historiadeespaña #g24",
}
