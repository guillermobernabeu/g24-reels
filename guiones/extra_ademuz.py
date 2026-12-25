# «El trozo de Valencia que no toca Valencia»: el Rincón de Ademuz
# Fuentes (25-12-2026, por el buscador): El Debate, Universitat de València, Wikipedia, EcuRed
#  1210, Pedro II conquista Ademuz; Jaime I lo adscribe al reino de Valencia; entre Teruel y Cuenca; siete municipios, solo Ademuz supera los 1.000 habitantes
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

ADE = [-1.28, 40.06]
J = "jaime_i"
GUION = {
    "name": "extra_ademuz",
    "cover_text": ["RINCÓN DE ADEMUZ", "ES VALENCIA", "Y NO TOCA VALENCIA"],
    "cover_cast": [{"who": J, "x": 540, "gest": "explica"}],
    "hook": {"cam": [-2.6, 38.9, 2700], "drift": [0, 0, 1.12], "countries": ["es"], "pins": [pin(ADE, "ADEMUZ", 0.3)],
             "media": [sc("ademuz", "Una isla en tierra")],
             "lines": [L("Este trozo es de la provincia de Valencia. Pero no toca el resto de Valencia.", ["trozo", "provincia", "Valencia.", "no"])]},
    "stories": [
        story("don", "Ademuz", [-2.6, 38.9, 3500], ["es"], [pin(ADE, "ADEMUZ")],
              [sc("ademuz", "Entre Teruel y Cuenca", text="Rodeado por otras dos provincias")],
              [L("Es el Rincón de Ademuz. Está encerrado entre Teruel y Cuenca, como una isla.", ["Rincón", "Ademuz.", "Teruel", "Cuenca,"], card=title("Una isla sin mar", "Fuente: Wikipedia", "7 PUEBLOS"))]),
        story("rey", "Reino de Aragón", [-2.6, 38.9, 3200], ["es"], [pin(ADE, "ADEMUZ")],
              [sc("pergamino", "Pedro II de Aragón", titulo="AÑO 1210", sub="El rey conquista Ademuz", flags=[], sellos=[{"text": "ARAGÓN", "t": 1.6}]), sc("ademuz", "Jaime I decide", at("rey2"), union=True)],
              [L("Un rey de Aragón, Pedro segundo, conquistó esta tierra en mil doscientos diez.", ["Aragón,", "Pedro", "conquistó", "1210."], "Un rey de Aragón, Pedro II, conquistó esta tierra en 1210.", card=title("La conquista", "Fuente: El Debate", "1210")),
               L("Después, su hijo, Jaime primero, conquistó Valencia. Y decidió que Ademuz fuera valenciano.", ["hijo,", "Jaime", "Valencia.", "Ademuz"], "Después, su hijo, Jaime I, conquistó Valencia. Y decidió que Ademuz fuera valenciano.")]),
        story("hoy", "Ademuz", [-2.6, 38.9, 3400], ["es"], [pin(ADE, "ADEMUZ")],
              [sc("duo", "Ocho siglos después", a=J, b="pensionista", na="Jaime I", nb="Un vecino")],
              [L("Han pasado ocho siglos, y nadie lo ha cambiado. Allí siguen siendo valencianos.", ["8", "siglos,", "cambiado.", "valencianos."], "Han pasado 8 siglos, y nadie lo ha cambiado. Allí siguen siendo valencianos.", card=title("Ocho siglos igual", "Fuente: Universitat de València", "HOY"))]),
        story("q", "Ademuz", [-2.6, 38.9, 2700], ["es"], [pin(ADE, "ADEMUZ")],
              [sc("ademuz", "¿Conoces otro?")],
              [L("¿Conoces otro trozo de España así? Te leo en comentarios.", ["otro", "España", "comentarios."], card=title("¿Conoces otro?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🏝️ Este trozo es de la provincia de Valencia. Pero no toca el resto de Valencia.\n\n• El Rincón de Ademuz está encerrado entre Teruel y Cuenca\n• Pedro II de Aragón lo conquistó en 1210\n• Su hijo, Jaime I, conquistó Valencia y decidió que Ademuz fuera valenciano\n• Son siete municipios\n\n¿Conoces otro trozo de España así? 👇\n\nFuentes: El Debate, Universitat de València, Wikipedia. Caricaturas y animaciones: G24.\n#ademuz #valencia #teruel #cuenca #g24",
}
