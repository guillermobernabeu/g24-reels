# «Trotsky estuvo preso en Madrid»: de París a Nueva York pasando por la cárcel Modelo, 1916
# Fuentes (26-12-2026, por el buscador): introducción de «Mis peripecias en España» (marxists.org), La Izquierda Diario, Cambridge (Transatlantic Trotsky)
#  Expulsado de Francia; Irún; 4 días en la Modelo; Cádiz; querían embarcarlo a La Habana; Barcelona 25-12-1916; Nueva York 13/14-1-1917
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

MA, CA, BC = [-3.7, 40.42], [-6.29, 36.53], [2.17, 41.38]
T = "leon_trotsky"
GUION = {
    "name": "extra_trotsky",
    "cover_text": ["MADRID, 1916", "TROTSKY, PRESO", "EN ESPAÑA"],
    "cover_cast": [{"who": T, "x": 540, "gest": "duda"}],
    "hook": {"cam": [-3, 40.5, 2100], "drift": [0, 0, 1.12], "countries": ["es"], "pins": [pin(MA, "MADRID", 0.3)],
             "media": [sc("celda97", "Un preso inesperado", who=T)],
             "lines": [L("Trotsky estuvo preso en Madrid. Un año antes de la Revolución rusa.", ["Trotsky", "preso", "Madrid.", "Revolución", "rusa."])]},
    "stories": [
        story("que", "España", [-3, 40.5, 2300], ["es", "fr"], [pin(MA, "MADRID")],
              [sc("atril", "Lev Trotsky", who=T, fondo="liso")],
              [L("Era mil novecientos dieciséis. Francia lo había echado por escribir contra la guerra.", ["1916.", "Francia", "echado", "guerra."], "Era 1916. Francia lo había echado por escribir contra la guerra.", card=title("Expulsado de Francia", "Fuente: marxists.org", "AÑO 1916"))]),
        story("car", "España", [-4, 39.5, 2300], ["es"], [pin(MA, "MADRID"), pin(CA, "CÁDIZ", 2.4)],
              [sc("celda97", "Cárcel Modelo de Madrid", who=T, text="Cuatro días"), sc("lista", "Su ruta", at("car2"), who=T, titulo="LA RUTA", filas=[["Madrid", .4], ["Cádiz", 1.0], ["Barcelona", 2.6]])],
              [L("En Madrid pasó cuatro días en la cárcel Modelo.", ["cuatro", "cárcel", "Modelo."], card=title("Cuatro días en la Modelo", "Fuente: La Izquierda Diario", "DE CÁRCEL EN CÁRCEL")),
               L("Luego lo mandaron a Cádiz. Querían meterlo en un barco a La Habana, y se negó.", ["Cádiz.", "barco", "Habana,", "negó."])]),
        story("bar", "Barcelona", [-1, 41, 2200], ["es"], [pin(BC, "BARCELONA")],
              [sc("vapor97", "Rumbo a Nueva York", text="25 de diciembre de 1916")],
              [L("Al final salió de Barcelona el día de Navidad, rumbo a Nueva York.", ["Barcelona", "Navidad,", "Nueva", "York."], card=title("Navidad en el barco", "Fuente: marxists.org", "25 DE DICIEMBRE DE 1916"))]),
        story("rev", "Rusia", [50, 57, 1000], ["ru"], [pin([30.3, 59.94], "PETROGRADO")],
              [sc("linea78", "Y un año después", hitos=[["1916", "Preso|en Madrid", .3], ["1917", "Revolución|rusa", 1.4], ["1929", "Su libro|en español", 3.4]], marca=1)],
              [L("Menos de un año después dirigía la Revolución rusa junto a Lenin. Y escribió un libro sobre España.", ["Revolución", "Lenin.", "libro", "España."], card=title("«Mis peripecias en España»", "Fuente: La Izquierda Diario", "OCTUBRE DE 1917"))]),
        story("q", "España", [-3, 40.5, 2100], ["es"], [pin(MA, "MADRID")],
              [sc("celda97", "¿Lo sabías?", who=T)],
              [L("¿Lo sabías? Te leo en comentarios.", ["sabías?", "comentarios."], card=title("¿Lo sabías?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🔒 Trotsky estuvo preso en Madrid. Un año antes de la Revolución rusa.\n\n• En 1916 Francia lo expulsó por sus escritos contra la guerra y acabó en España\n• Pasó cuatro días en la cárcel Modelo de Madrid y después lo llevaron a Cádiz\n• Quisieron embarcarlo hacia La Habana, pero se negó\n• El 25 de diciembre de 1916 zarpó de Barcelona hacia Nueva York\n• Lo contó en un libro: «Mis peripecias en España»\n\n¿Lo sabías? 👇\n\nFuentes: marxists.org, La Izquierda Diario, Cambridge University Press. Caricaturas y animaciones: G24.\n#trotsky #madrid #historiadeespaña #curiosidades #g24",
}
