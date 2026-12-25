# «La corona que España regaló a la reina Fabiola»
# Fuentes (25-12-2026, por el buscador): The Court Jeweller, The Royal Watcher, History of Royal Women, Libertad Digital
#  5-12-1960, Carmen Polo entrega la corona a Fabiola en su casa de la calle Zurbano; boda el 15-12-1960 con Balduino; rumor: el joyero temió no cobrar y puso piedras falsas; Fabiola la usó a menudo
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

MAD, BRU = [-3.7, 40.42], [4.35, 50.85]
B, C, F = "fabiola", "carmen_polo", "franco_mayor"
GUION = {
    "name": "extra_corona",
    "cover_text": ["ESPAÑA, 1960", "LA CORONA PARA UNA REINA", "¿ERA DE PEGA?"],
    "cover_cast": [{"who": B, "x": 300, "gest": "duda"}, {"who": C, "x": 780, "gest": "saluda"}],
    "hook": {"cam": [1, 45.4, 2200], "drift": [0, 0, 1.12], "countries": ["es", "be"], "pins": [pin(BRU, "BRUSELAS", 0.3)],
             "media": [sc("tiara", "El regalo de boda", duda=1)],
             "lines": [L("España le regaló una corona a la reina de los belgas. Y dicen que las piedras eran falsas.", ["corona", "reina", "piedras", "falsas."])]},
    "stories": [
        story("bod", "España", [1, 45.4, 2700], ["es", "be"], [pin(MAD, "MADRID"), pin(BRU, "BRUSELAS")],
              [sc("atril", "Fabiola de Mora y Aragón", who=B, fondo="liso"), sc("duo", "Diciembre de 1960", at("bod2"), a=C, b=B, na="Carmen Polo", nb="Fabiola")],
              [L("Fabiola era madrileña, y en mil novecientos sesenta se casó con el rey Balduino de Bélgica.", ["Fabiola", "1960", "Balduino", "Bélgica."], "Fabiola era madrileña, y en 1960 se casó con el rey Balduino de Bélgica.", card=title("Una reina madrileña", "Fuente: The Court Jeweller", "DICIEMBRE 1960")),
               L("Antes de irse, la mujer de Franco le llevó a casa una corona de diamantes.", ["mujer", "Franco", "corona", "diamantes."])]),
        story("rum", "España", [-3.7, 39.4, 3000], ["es"], [pin(MAD, "MADRID")],
              [sc("tiara", "El rumor", duda=1, text="¿Buenas o falsas?")],
              [L("El rumor dice que el joyero no se fiaba de cobrar. Y que puso piedras de imitación.", ["rumor", "joyero", "cobrar.", "imitación."], card=title("Solo es un rumor", "Fuente: History of Royal Women", "SIN CONFIRMAR"))]),
        story("rei", "Bélgica", [2, 47, 2300], ["be", "es"], [pin(BRU, "BRUSELAS")],
              [sc("tiara", "La llevó muchas veces", text="En Bruselas")],
              [L("Nadie lo ha confirmado. Pero ella la llevó muchas veces siendo reina.", ["Nadie", "confirmado.", "muchas", "reina."], card=title("La llevó muchas veces", "Fuente: The Royal Watcher", "REINA DE LOS BELGAS"))]),
        story("q", "España", [1, 45.4, 2200], ["es", "be"], [pin(MAD, "MADRID")],
              [sc("tiara", "¿Tú qué crees?", duda=1)],
              [L("¿Tú te lo crees? Te leo en comentarios.", ["crees?", "comentarios."], card=title("¿Tú te lo crees?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "👑 España le regaló una corona a la reina de los belgas. Y dicen que las piedras eran falsas.\n\n• Fabiola, madrileña, se casó con el rey Balduino el 15 de diciembre de 1960\n• Días antes, Carmen Polo, la mujer de Franco, le entregó una corona de diamantes con piedras de colores\n• Corre el rumor de que el joyero temía no cobrar y puso imitaciones. No está confirmado\n• Ella la llevó muchas veces\n\n¿Tú te lo crees? 👇\n\nFuentes: The Court Jeweller, The Royal Watcher, History of Royal Women. Caricaturas y animaciones: G24.\n#fabiola #belgica #franco #corona #g24",
}
