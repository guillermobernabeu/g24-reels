# «Franco, Hitler y Churchill tenían el mismo pasatiempo»
# Fuentes (26-12-2026, por el buscador): El Debate (4-6-2026), The Spectator, History Today
#  Hitler: rechazado dos veces en la Academia de Viena, vendía postales; Churchill: aficionado; un cuadro suyo de una mezquita de Marruecos (1943) se vendió en 2021 por 7 millones de libras; Franco: empezó en los años 40, pintaba tras la comida; escenas de caza, paisajes y un búho
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

VIE, LON, MAD = [16.37, 48.2], [-0.13, 51.5], [-3.7, 40.4]
H, W, F = "adolf_hitler", "winston_churchill", "franco_1940"
GUION = {
    "name": "extra_pintores",
    "cover_text": ["FRANCO, HITLER Y CHURCHILL", "LOS TRES PINTABAN", "¿QUIÉN LO HACÍA MEJOR?"],
    "cover_cast": [{"who": W, "x": 300, "gest": "explica"}, {"who": F, "x": 780, "gest": "duda"}],
    "hook": {"cam": [4, 46, 1300], "drift": [0, 0, 1.12], "countries": ["es", "gb", "at"], "pins": [],
             "media": [sc("estudio", "Un pasatiempo raro", who=F, cuadro="buho")],
             "lines": [L("Franco, Hitler y Churchill tenían el mismo pasatiempo: pintar cuadros.", ["Franco,", "Hitler", "Churchill", "pintar", "cuadros."])]},
    "stories": [
        story("hit", "Austria", [10, 47, 1700], ["at"], [pin(VIE, "VIENA")],
              [sc("estudio", "Viena, antes de 1914", who=H, cuadro="postal", sello="NO APTO")],
              [L("Hitler quiso vivir de ello. La Academia de Viena le dijo que no. Dos veces. Y acabó vendiendo postales.", ["Hitler", "Viena", "no.", "Dos", "postales."], card=title("Rechazado dos veces", "Fuente: The Spectator", "VIENA"))]),
        story("chu", "Reino Unido", [0, 50, 1700], ["gb"], [pin(LON, "LONDRES")],
              [sc("estudio", "Un cuadro de Marruecos", who=W, cuadro="mezquita"), sc("lista", "Subasta de 2021", at("chu2"), who=W, titulo="VENDIDO", filas=[["Una mezquita", .3], ["Pintada en 1943", 1.0], ["7 millones de libras", 1.7]])],
              [L("Churchill pintaba por gusto. Incluso en plena guerra.", ["Churchill", "gusto.", "guerra."], card=title("Pintar en plena guerra", "Fuente: The Spectator", "MARRUECOS, 1943")),
               L("En dos mil veintiuno, un cuadro suyo se vendió por siete millones de libras.", ["2021,", "siete", "millones", "libras."], "En 2021, un cuadro suyo se vendió por siete millones de libras.")]),
        story("fra", "España", [-3.7, 40, 3000], ["es"], [pin(MAD, "EL PARDO")],
              [sc("estudio", "Franco, después de comer", who=F, cuadro="caza"), sc("estudio", "Su cuadro más raro", at("fra2"), who=F, cuadro="buho")],
              [L("Franco empezó en los años cuarenta. Después de comer, se encerraba a pintar.", ["Franco", "cuarenta.", "comer,", "pintar."], card=title("La sobremesa de Franco", "Fuente: El Debate", "EL PARDO")),
               L("Le salían cacerías, paisajes, y hasta un búho.", ["cacerías,", "paisajes,", "búho."])]),
        story("q", "España", [-3.7, 40, 2200], ["es"], [pin(MAD, "EL PARDO")],
              [sc("duo", "¿Lo sabías?", a=F, b=W, na="Franco", nb="Churchill")],
              [L("¿Sabías que pintaban? Te leo en comentarios.", ["pintaban?", "comentarios."], card=title("¿Lo sabías?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🎨 Franco, Hitler y Churchill tenían el mismo pasatiempo: pintar cuadros.\n\n• La Academia de Bellas Artes de Viena rechazó a Hitler dos veces. Se ganaba la vida con postales\n• Churchill pintaba por afición. En 2021, un cuadro suyo de una mezquita de Marruecos se vendió por 7 millones de libras\n• Franco empezó en los años cuarenta y pintaba en la sobremesa: escenas de caza, paisajes y hasta un búho\n\n¿Lo sabías? 👇\n\nFuentes: El Debate, The Spectator, History Today. Los cuadros del vídeo son dibujos nuestros. Caricaturas y animaciones: G24.\n#franco #churchill #arte #historia #g24",
}
