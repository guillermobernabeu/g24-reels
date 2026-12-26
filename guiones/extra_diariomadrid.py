# «El periódico que cerró Franco y acabó volado con explosivos»
# Fuentes (26-12-2026, por el buscador): Ara, Ministerio de la Presidencia (50 años del cierre), Fundación Diario Madrid
#  diario Madrid; artículo de Calvo Serer sobre De Gaulle (1968): dos meses cerrado; cierre definitivo el 25-11-1971; voladura controlada de la sede, abril de 1973; indemnización del Supremo en 1985
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

MAD = [-3.68, 40.43]
S, F = "calvo_serer", "franco_mayor"
GUION = {
    "name": "extra_diariomadrid",
    "cover_text": ["MADRID, 1971", "FRANCO CERRÓ", "UN PERIÓDICO ENTERO"],
    "cover_cast": [{"who": S, "x": 540, "gest": "explica"}],
    "hook": {"cam": [-1, 40, 2000], "drift": [0, 0, 1.12], "countries": ["es"], "pins": [pin(MAD, "MADRID", 0.3)],
             "media": [sc("diario88", "Abril de 1973", cae=2.0)],
             "lines": [L("Franco cerró este periódico. Y su edificio acabó volado con dinamita.", ["Franco", "cerró", "periódico.", "volado", "dinamita."])]},
    "stories": [
        story("que", "España", [-1, 40, 2900], ["es"], [pin(MAD, "MADRID")],
              [sc("periodico", "Mayo de 1968", titulo="NO A DE GAULLE", sello="2 MESES SIN SALIR", sello_t=2.4, tachar=0), sc("atril", "Rafael Calvo Serer", at("que2"), who=S, fondo="liso")],
              [L("Era el diario Madrid. En el sesenta y ocho publicó que el presidente francés, De Gaulle, debía retirarse.", ["Madrid.", "francés,", "De", "Gaulle,", "retirarse."], "Era el diario Madrid. En el 68 publicó que el presidente francés, De Gaulle, debía retirarse.", card=title("Hablaba de otro general", "Fuente: Fundación Diario Madrid", "AÑO 1968")),
               L("Todo el mundo entendió que hablaba de Franco.", ["entendió", "Franco."])]),
        story("cie", "España", [-1, 40, 2900], ["es"], [pin(MAD, "MADRID")],
              [sc("diario88", "25 de noviembre de 1971", cierra=1.4, text="Cerrado por orden del Gobierno")],
              [L("Lo castigaron dos meses sin salir. Y en mil novecientos setenta y uno el Gobierno lo cerró para siempre.", ["dos", "meses", "1971", "cerró", "siempre."], "Lo castigaron dos meses sin salir. Y en 1971 el Gobierno lo cerró para siempre.", card=title("Cerrado para siempre", "Fuente: Min. de la Presidencia", "NOVIEMBRE DE 1971"))]),
        story("vol", "España", [-1, 40, 2900], ["es"], [pin(MAD, "MADRID")],
              [sc("linea78", "La última noticia", hitos=[[1971, "Lo|cierran", .3], [1973, "Vuelan|la sede", 1.2], [1985, "Le dan|la razón", 2.6]], marca=2)],
              [L("Dos años después derribaron la sede. Y ya en democracia, el Tribunal Supremo le dio una indemnización.", ["derribaron", "democracia,", "Supremo", "indemnización."], card=title("La razón llegó tarde", "Fuentes: Ara · Min. Presidencia", "1973 Y 1985"))]),
        story("q", "España", [-1, 40, 2200], ["es"], [pin(MAD, "MADRID")],
              [sc("diario88", "¿Lo conocías?")],
              [L("¿Conocías este periódico? Te leo en comentarios.", ["periódico?", "comentarios."], card=title("¿Lo conocías?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "📰 Franco cerró este periódico. Y su edificio acabó volado con dinamita.\n\n• En 1968 el diario Madrid publicó un artículo de Rafael Calvo Serer que pedía la retirada de De Gaulle, y se leyó como un mensaje a Franco\n• Le costó meses de suspensión\n• El Gobierno lo cerró definitivamente en noviembre de 1971\n• La sede se derribó con una voladura controlada en abril de 1973\n• En 1985 el Supremo fijó una indemnización de 580 millones de pesetas\n\n¿Conocías este periódico? 👇\n\nFuentes: Fundación Diario Madrid, Ministerio de la Presidencia, Ara. Caricaturas y animaciones: G24.\n#periodismo #franquismo #censura #historiadeespaña #g24",
}
