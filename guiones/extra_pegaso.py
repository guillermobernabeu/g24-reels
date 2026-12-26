# «El coche más rápido del mundo era español»: Pegaso Z-102
# Fuentes (26-12-2026, por el buscador): Xataka, Wikipedia (Pegaso Z-102), Ara, Diariomotor
#  ENASA, fábrica de camiones; Wifredo Ricart; 1951-1957; 25-9-1953, Jabbeke (Bélgica): 243,079 km/h de media en el kilómetro lanzado; unas 80-86 unidades; 500.000 pesetas
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

BC, JA = [2.17, 41.38], [3.09, 51.18]
W = "wifredo_ricart"
GUION = {
    "name": "extra_pegaso",
    "cover_text": ["PEGASO, 1953", "EL COCHE MÁS RÁPIDO", "ERA ESPAÑOL"],
    "cover_cast": [{"who": W, "x": 540, "gest": "senala"}],
    "hook": {"cam": [0, 43, 1900], "drift": [0, 0, 1.12], "countries": ["es"], "pins": [pin(BC, "BARCELONA", 0.3)],
             "media": [sc("bolido100", "Pegaso Z-102")],
             "lines": [L("El coche de serie más rápido del mundo se hizo en España. En una fábrica de camiones.", ["coche", "rápido", "España.", "camiones."])]},
    "stories": [
        story("que", "Barcelona", [0, 41, 2300], ["es"], [pin(BC, "BARCELONA")],
              [sc("fabrica100", "La fábrica de Barcelona", text="Año 1951"), sc("atril", "Wifredo Ricart", at("que2"), who=W, fondo="liso")],
              [L("Era el Pegaso Z ciento dos, de mil novecientos cincuenta y uno. En plena posguerra.", ["Pegaso", "Z-102,", "1951.", "posguerra."], "Era el Pegaso Z-102, de 1951. En plena posguerra.", card=title("El «Ferrari español»", "Fuente: Xataka", "PEGASO Z-102")),
               L("Lo diseñó el ingeniero Wifredo Ricart.", ["ingeniero", "Wifredo", "Ricart."])]),
        story("rec", "Bélgica", [2, 47, 1900], ["es", "be"], [pin(JA, "JABBEKE"), pin(BC, "BARCELONA")],
              [sc("bolido100", "El récord", kmh=243, text="Septiembre de 1953")],
              [L("En mil novecientos cincuenta y tres lo llevaron a Bélgica. Pasó de doscientos cuarenta por hora, y le quitó el récord a Jaguar.", ["1953", "Bélgica.", "240", "récord", "Jaguar."], "En 1953 lo llevaron a Bélgica. Pasó de 240 por hora, y le quitó el récord a Jaguar.", card=title("243 kilómetros por hora", "Fuente: Wikipedia", "25 DE SEPTIEMBRE DE 1953"))]),
        story("fin", "Barcelona", [0, 41, 2300], ["es"], [pin(BC, "BARCELONA")],
              [sc("lista", "Por qué se acabó", who=W, titulo="EL FINAL", filas=[["Carísimo", .7], ["Hecho a mano", 1.8], ["Unos 80 coches", 3.0]])],
              [L("Pero costaba medio millón de pesetas, y lo hacían casi a mano. Salieron unos ochenta, y se acabó.", ["medio", "millón", "mano.", "80,"], "Pero costaba medio millón de pesetas, y lo hacían casi a mano. Salieron unos 80, y se acabó.", card=title("Solo unos ochenta", "Fuentes: Ara · Diariomotor", "HASTA 1957"))]),
        story("q", "España", [0, 43, 1900], ["es"], [pin(BC, "BARCELONA")],
              [sc("bolido100", "¿Lo conocías?")],
              [L("¿Lo conocías? Te leo en comentarios.", ["conocías?", "comentarios."], card=title("¿Lo conocías?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🏎️ El coche de serie más rápido del mundo se hizo en España. En una fábrica de camiones.\n\n• El Pegaso Z-102 se presentó en 1951, diseñado por el equipo de Wifredo Ricart en Barcelona\n• En septiembre de 1953, en Jabbeke (Bélgica), logró 243 km/h de media en el kilómetro lanzado\n• Costaba unas 500.000 pesetas y se hacía casi de forma artesanal\n• Se fabricaron entre 80 y 86 unidades hasta 1957\n\n¿Lo conocías? 👇\n\nFuentes: Xataka, Ara, Diariomotor, Wikipedia. Caricaturas y animaciones: G24.\n#pegaso #coches #barcelona #historiadeespaña #g24",
}
