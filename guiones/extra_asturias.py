# «El himno de Asturias se escribió en Cuba»
# Fuentes (26-12-2026, por el buscador): Wikipedia, Arte por Excelencias, BOE (ley del himno, 1984)
#  letra de Ignacio Piñeiro, músico cubano, hijo de un asturiano que volvió para morir (1926); la melodía se cree traída por mineros de Silesia; versiones republicanas en la guerra; himno oficial desde 1984
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

OVI, HAB, SIL = [-5.85, 43.36], [-82.38, 23.13], [17.93, 50.67]
P = "ignacio_pineiro"
GUION = {
    "name": "extra_asturias",
    "cover_text": ["«ASTURIAS, PATRIA QUERIDA»", "EL HIMNO QUE NACIÓ", "EN CUBA"],
    "cover_cast": [{"who": P, "x": 540, "gest": "explica"}],
    "hook": {"cam": [-3, 42, 2000], "drift": [0, 0, 1.12], "countries": ["es"], "pins": [pin(OVI, "ASTURIAS", 0.3)],
             "media": [sc("notas87", "De Cuba a Asturias", a="cu", b="es", na="CUBA", nb="ASTURIAS")],
             "lines": [L("El himno de Asturias no lo escribió un asturiano. Lo escribió un cubano.", ["himno", "Asturias", "asturiano.", "cubano."])]},
    "stories": [
        story("que", "Cuba", [-78, 24, 1700], ["cu"], [pin(HAB, "LA HABANA")],
              [sc("atril", "Ignacio Piñeiro", who=P, fondo="liso")],
              [L("Era Ignacio Piñeiro, un músico de La Habana. Su padre era asturiano, y volvió a su tierra a morir. Le dedicó la canción.", ["Piñeiro,", "músico", "Habana.", "padre", "asturiano,", "canción."], card=title("Una canción para su padre", "Fuente: Arte por Excelencias", "LA HABANA, AÑOS 20"))]),
        story("mus", "Polonia", [8, 47, 1900], ["pl", "es"], [pin(SIL, "SILESIA"), pin(OVI, "ASTURIAS")],
              [sc("notas87", "Mineros con canciones", a="pl", b="es", na="POLONIA", nb="ASTURIAS")],
              [L("¿Y la música? Se cree que la trajeron unos mineros de lo que hoy es Polonia.", ["música?", "mineros", "Polonia."], card=title("Una melodía viajera", "Fuente: Wikipedia", "LA MÚSICA"))]),
        story("gue", "España", [-3, 41, 2900], ["es"], [pin(OVI, "ASTURIAS")],
              [sc("linea78", "De la mina al himno", hitos=[[1936, "La cantan|en la guerra", .4], [1984, "Himno|oficial", 2.4]], marca=1)],
              [L("En la guerra civil la cantaban los republicanos, con otra letra. Y desde mil novecientos ochenta y cuatro es el himno oficial.", ["guerra", "civil", "republicanos,", "1984", "oficial."], "En la guerra civil la cantaban los republicanos, con otra letra. Y desde 1984 es el himno oficial.", card=title("De la mina al Parlamento", "Fuentes: Wikipedia · BOE", "HIMNO DESDE 1984"))]),
        story("q", "España", [-3, 42, 2200], ["es"], [pin(OVI, "ASTURIAS")],
              [sc("notas87", "¿Te la sabes?", a="cu", b="es", na="CUBA", nb="ASTURIAS")],
              [L("¿Te la sabes entera? Te leo en comentarios.", ["sabes", "entera?", "comentarios."], card=title("¿Te la sabes?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🎶 El himno de Asturias no lo escribió un asturiano. Lo escribió un cubano.\n\n• La primera letra de «Asturias, patria querida» es de Ignacio Piñeiro, músico de La Habana e hijo de asturiano\n• La dedicó a su padre, que había vuelto a su tierra para morir\n• Se cree que la melodía la trajeron mineros de Silesia, en la actual Polonia, aunque hay otras versiones\n• En la guerra civil hubo versiones republicanas\n• Es himno oficial del Principado desde 1984\n\n¿Te la sabes entera? 👇\n\nFuentes: Arte por Excelencias, Wikipedia, BOE. Caricaturas y animaciones: G24.\n#asturias #himno #cuba #historiadeespaña #g24",
}
