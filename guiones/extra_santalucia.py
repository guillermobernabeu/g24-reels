# «El país que lleva el nombre de una mujer»: Santa Lucía, en el Caribe
# Fuentes (26-12-2026, por el buscador): CountryReports, inkl, Seasia, Kiddle/Wikipedia
#  Cambió de manos 14 veces entre Francia y Gran Bretaña; británica desde 1814 (Tratado de París); independiente en 1979; Lucía de Siracusa
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

SL = [-60.98, 13.9]
GUION = {
    "name": "extra_santalucia",
    "cover_text": ["SANTA LUCÍA", "EL PAÍS CON NOMBRE", "DE MUJER"],
    "hook": {"cam": [-63, 11.5, 1500], "drift": [0, 0, 1.12], "countries": ["lc"], "pins": [pin(SL, "SANTA LUCÍA", 0.3)],
             "media": [sc("cambio97", "Santa Lucía, Caribe")],
             "lines": [L("Dos imperios se pelearon por esta isla, y cambió de dueño catorce veces.", ["Dos", "imperios", "14", "veces."], "Dos imperios se pelearon por esta isla, y cambió de dueño 14 veces.")]},
    "stories": [
        story("nom", "Santa Lucía", [-62.5, 11.8, 1900], ["lc"], [pin(SL, "SANTA LUCÍA")],
              [sc("cambio97", "Un nombre distinto", a="lc", b="lc", n=1)],
              [L("Es Santa Lucía. Dicen que es el único país del mundo con el nombre de una mujer real.", ["Santa", "Lucía.", "único", "mujer", "real."], card=title("Con nombre de mujer", "Fuente: inkl", "SANTA LUCÍA"))]),
        story("due", "Santa Lucía", [-62.5, 11.8, 1800], ["lc", "fr", "gb"], [pin(SL, "SANTA LUCÍA")],
              [sc("cambio97", "Francia o Gran Bretaña", text="Hasta 1814")],
              [L("Lucía fue una mártir de Sicilia. Francia y Gran Bretaña se quitaban la isla una y otra vez.", ["Lucía", "Sicilia.", "Francia", "Bretaña", "isla"], card=title("Catorce cambios", "Fuente: CountryReports", "FRANCIA CONTRA GRAN BRETAÑA"))]),
        story("fin", "Santa Lucía", [-62.5, 11.8, 1900], ["lc"], [pin(SL, "SANTA LUCÍA")],
              [sc("linea78", "Quién mandó", hitos=[["1814", "Británica", .6], ["1979", "Indepen-|diente", 2.8]], marca=1)],
              [L("Ganaron los británicos en mil ochocientos catorce. Y es independiente desde mil novecientos setenta y nueve.", ["británicos", "1814.", "independiente", "1979."], "Ganaron los británicos en 1814. Y es independiente desde 1979.", card=title("Independiente al fin", "Fuente: CountryReports", "DESDE 1979"))]),
        story("q", "Santa Lucía", [-63, 11.5, 1500], ["lc"], [pin(SL, "SANTA LUCÍA")],
              [sc("cambio97", "Santa Lucía", a="lc", b="lc", n=1)],
              [L("¿Conoces a alguna Lucía? Mándale este vídeo.", ["Lucía?", "Mándale", "vídeo."], card=title("Para una Lucía", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🏝️ Dos imperios se pelearon por esta isla, y cambió de dueño 14 veces.\n\n• Santa Lucía, en el Caribe, suele citarse como el único país independiente con el nombre de una mujer histórica: Lucía de Siracusa\n• Francia y Gran Bretaña se la disputaron durante siglos\n• En 1814 pasó definitivamente a manos británicas\n• Es independiente desde 1979\n\n¿Conoces a alguna Lucía? Mándale este vídeo 👇\n\nFuentes: CountryReports, inkl, Seasia. Animaciones: G24.\n#santalucia #caribe #geografia #curiosidades #g24",
}
