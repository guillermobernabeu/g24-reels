# «Una tele para todo el pueblo»
# Fuentes (26-12-2026, por el buscador): Universidad de Murcia (Los teleclubs en Cartagena), Universidad de Salamanca (tesis de L. Herrero Martín), Espacio, Tiempo y Forma (J. Martín Antón, 2017)
#  televisor cedido por el Ministerio de Información y Turismo; red desde 1964; «entretenimiento a cambio de propaganda»
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

MAD = [-3.7, 40.4]
M, P = "fraga_traje", "pensionista"
GUION = {
    "name": "extra_teleclub",
    "cover_text": ["ESPAÑA, AÑOS 60", "UNA TELE", "PARA TODO EL PUEBLO"],
    "cover_cast": [{"who": M, "x": 300, "gest": "explica"}, {"who": P, "x": 780, "gest": "saluda"}],
    "hook": {"cam": [-3.7, 40, 2000], "drift": [0, 0, 1.12], "countries": ["es"], "pins": [pin(MAD, "ESPAÑA", 0.3)],
             "media": [sc("teleclub66", "Un teleclub")],
             "lines": [L("Con Franco, muchos pueblos tenían una sola tele. Y la había puesto el Gobierno.", ["pueblos", "sola", "tele.", "Gobierno."])]},
    "stories": [
        story("que", "España", [-3.7, 40, 2900], ["es"], [pin(MAD, "ESPAÑA")],
              [sc("teleclub66", "Desde 1964", titulo="TVE", text="El teleclub")],
              [L("Se llamaban teleclubs. Un local, unas sillas, y todos los vecinos mirando la misma pantalla.", ["teleclubs.", "sillas,", "vecinos", "pantalla."], card=title("El teleclub", "Fuente: Universidad de Salamanca", "DESDE 1964"))]),
        story("quien", "España", [-3.7, 40, 2900], ["es"], [pin(MAD, "ESPAÑA")],
              [sc("atril", "El ministro Fraga", who=M, fondo="es"), sc("lista", "El trato", at("quien2"), who=M, titulo="EL TRATO", filas=[["Tú: tele gratis", .4], ["Yo: propaganda", 1.8]])],
              [L("El aparato lo prestaba el ministerio de Manuel Fraga. Casi nadie podía comprarse uno.", ["ministerio", "Fraga.", "nadie", "comprarse"], card=title("Tele prestada", "Fuente: Universidad de Murcia", "MANUEL FRAGA")),
               L("El trato era claro: diversión a cambio de propaganda.", ["trato", "diversión", "propaganda."])]),
        story("mas", "España", [-3.7, 40, 2900], ["es"], [pin(MAD, "ESPAÑA")],
              [sc("teleclub66", "No solo era ver la tele", titulo="HOY", sub="charla y libros")],
              [L("Pero la gente lo hizo suyo. También había charlas, libros y cursos.", ["gente", "suyo.", "charlas,", "libros", "cursos."], card=title("El punto de encuentro", "Fuente: Universidad de Murcia", "MÁS QUE UNA TELE"))]),
        story("q", "España", [-3.7, 40, 2200], ["es"], [pin(MAD, "ESPAÑA")],
              [sc("teleclub66", "¿Hubo en tu pueblo?")],
              [L("¿Hubo teleclub en tu pueblo? Te leo en comentarios.", ["teleclub", "pueblo?", "comentarios."], card=title("¿Y en tu pueblo?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "📺 Con Franco, muchos pueblos tenían una sola tele. Y la había puesto el Gobierno.\n\n• Los teleclubs se extendieron por la España rural desde 1964\n• El televisor lo cedía el Ministerio de Información y Turismo, que dirigía Manuel Fraga\n• Un estudio de la Universidad de Murcia lo resume así: entretenimiento a cambio de propaganda\n• También dieron a muchos pueblos un sitio para charlas, lectura y cursos\n\n¿Hubo uno en tu pueblo? 👇\n\nFuentes: Universidad de Murcia, Universidad de Salamanca, revista Espacio, Tiempo y Forma. Caricaturas y animaciones: G24.\n#teleclub #television #pueblos #historiadeespaña #g24",
}
