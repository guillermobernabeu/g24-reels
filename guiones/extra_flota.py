# «Catorce barcos atrapados ocho años»: la Flota Amarilla del canal de Suez
# Fuentes (26-12-2026, por el buscador): Al Jazeera, IMarEST, Mental Floss, Wikipedia (Yellow Fleet)
#  Junio de 1967, guerra de los Seis Días; 14 en el Gran Lago Amargo (15 con el SS Observer en el lago Timsah); juegos de octubre de 1968; sellos; canal abierto en junio de 1975; solo 2 salieron por sus medios
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

LA = [32.38, 30.33]
C = "marinero_is"
GUION = {
    "name": "extra_flota",
    "cover_text": ["CANAL DE SUEZ", "ATRAPADOS", "OCHO AÑOS"],
    "cover_cast": [{"who": C, "x": 540, "gest": "duda"}],
    "hook": {"cam": [32, 31, 1800], "drift": [0, 0, 1.12], "countries": ["eg"], "pins": [pin(LA, "SUEZ", 0.3)],
             "media": [sc("lago96", "El Gran Lago Amargo")],
             "lines": [L("Catorce barcos entraron en el canal de Suez. Tardaron ocho años en salir.", ["14", "Suez.", "ocho", "años"], "14 barcos entraron en el canal de Suez. Tardaron ocho años en salir.")]},
    "stories": [
        story("que", "Egipto", [32, 31, 2200], ["eg"], [pin(LA, "GRAN LAGO AMARGO")],
              [sc("lago96", "Bloqueados", text="Junio de 1967"), at("que2", sc("lago96", "La Flota Amarilla", arena=True))],
              [L("En mil novecientos sesenta y siete les pilló una guerra a mitad de camino, y el canal quedó cortado.", ["1967", "guerra", "cortado."], "En 1967 les pilló una guerra a mitad de camino, y el canal quedó cortado.", card=title("La Flota Amarilla", "Fuente: Al Jazeera", "GUERRA DE LOS SEIS DÍAS")),
               L("La arena del desierto los volvió amarillos.", ["arena", "desierto", "amarillos."])]),
        story("jue", "Egipto", [32, 31, 2200], ["eg"], [pin(LA, "GRAN LAGO AMARGO")],
              [sc("juegos96", "Sus propias olimpiadas", text="Octubre de 1968"), at("jue2", sc("sello96", "Y sus propios sellos"))],
              [L("Las tripulaciones se hicieron amigas. Montaron un club, y hasta unos juegos olímpicos.", ["amigas.", "club,", "juegos", "olímpicos."], card=title("Un país flotante", "Fuentes: Al Jazeera · Mental Floss", "OCTUBRE DE 1968")),
               L("Y dibujaron sus propios sellos de correos.", ["dibujaron", "sellos", "correos."])]),
        story("fin", "Egipto", [32, 31, 2200], ["eg"], [pin(LA, "GRAN LAGO AMARGO")],
              [sc("lista", "Año 1975", who=C, titulo="LA SALIDA", filas=[["Barcos: 14", .8], ["Con motor: 2", 2.4]])],
              [L("Cuando abrieron el canal, en mil novecientos setenta y cinco, solo dos salieron con su propio motor.", ["1975,", "dos", "propio", "motor."], "Cuando abrieron el canal, en 1975, solo dos salieron con su propio motor.", card=title("Solo dos arrancaron", "Fuente: Wikipedia", "AÑO 1975"))]),
        story("q", "Egipto", [32, 31, 1900], ["eg"], [pin(LA, "SUEZ")],
              [sc("lago96", "¿Cuánto aguantarías?", arena=True)],
              [L("¿Cuánto aguantarías tú? Te leo en comentarios.", ["aguantarías", "comentarios."], card=title("¿Cuánto aguantarías?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🚢 14 barcos entraron en el canal de Suez. Tardaron ocho años en salir.\n\n• En junio de 1967 estalló la guerra de los Seis Días y el canal quedó bloqueado\n• Quedaron parados en el Gran Lago Amargo. La arena les dio el nombre: la Flota Amarilla\n• Las tripulaciones se iban relevando. Crearon un club, unos juegos olímpicos en 1968 y sus propios sellos\n• El canal reabrió en 1975. Solo dos pudieron marcharse por sus propios medios\n\n¿Cuánto aguantarías tú? 👇\n\nFuentes: Al Jazeera, IMarEST, Mental Floss, Wikipedia. Caricaturas y animaciones: G24.\n#suez #egipto #barcos #curiosidades #g24",
}
