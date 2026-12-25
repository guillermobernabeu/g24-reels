# «El checo que se inventó un país en el Danubio»: Liberland
# Fuentes (25-12-2026, por el buscador): Wikipedia (Liberland), Vice, Yahoo Finance
#  proclamada el 13-4-2015 por Vít Jedlička en Gornja Siga, unos 7 km² deshabitados en la orilla croata; Croacia y Serbia discuten la frontera; no la reconoce ningún país; Croacia bloquea el acceso y ha habido detenciones
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

LIB = [18.87, 45.77]
V = "vit_jedlicka"
GUION = {
    "name": "extra_liberland",
    "cover_text": ["CROACIA Y SERBIA", "SE INVENTÓ UN PAÍS", "EN UN TROZO SIN DUEÑO"],
    "cover_cast": [{"who": V, "x": 540, "gest": "saluda"}],
    "hook": {"cam": [17, 45, 2300], "drift": [0, 0, 1.12], "countries": ["hr", "rs"], "pins": [pin(LIB, "LIBERLAND", 0.3)],
             "media": [sc("liberland", "Liberland, junto al Danubio")],
             "lines": [L("Este hombre encontró un trozo de Europa sin dueño. Clavó una bandera y se hizo presidente.", ["Europa", "dueño.", "bandera", "presidente."])]},
    "stories": [
        story("don", "Danubio", [18, 45.4, 3000], ["hr", "rs"], [pin(LIB, "LIBERLAND")],
              [sc("liberland", "La orilla del Danubio", bandera=False, text="Croacia | Serbia"), sc("liberland", "Nadie lo reclamaba", at("don2"), bandera=False, text="7 km² de bosque")],
              [L("Croacia y Serbia no se ponen de acuerdo con la frontera del Danubio.", ["Croacia", "Serbia", "frontera", "Danubio."], card=title("Una frontera sin acuerdo", "Fuente: Wikipedia", "RÍO DANUBIO")),
               L("Y quedó un bosque de siete kilómetros cuadrados que no reclamaba ninguno.", ["bosque", "7", "no", "ninguno."], "Y quedó un bosque de 7 kilómetros cuadrados que no reclamaba ninguno.")]),
        story("pre", "Liberland", [17, 46, 3000], ["hr", "rs", "cz"], [pin(LIB, "LIBERLAND"), pin([14.42, 50.09], "PRAGA")],
              [sc("lista", "Su país", who=V, titulo="LIBERLAND", filas=[["Bandera", .4], ["Presidente", 1.4], ["Impuestos: si quieres", 2.8]])],
              [L("En dos mil quince, un político checo fundó allí Liberland. Un país donde pagar impuestos es voluntario.", ["2015,", "checo", "Liberland.", "voluntario."], "En 2015, un político checo fundó allí Liberland. Un país donde pagar impuestos es voluntario.", card=title("Nace Liberland", "Fuente: Vice", "13 ABRIL 2015"))]),
        story("pol", "Croacia", [18, 45.4, 3200], ["hr", "rs"], [pin(LIB, "LIBERLAND")],
              [sc("liberland", "Llega la policía", lancha=1, text="Prohibido pasar")],
              [L("El problema es entrar. La policía croata lo vigila, y hasta detuvo al presidente.", ["entrar.", "policía", "detuvo", "presidente."], card=title("El presidente, detenido", "Fuente: Wikipedia", "DESDE 2015"))]),
        story("q", "Liberland", [17, 45, 2300], ["hr", "rs"], [pin(LIB, "LIBERLAND")],
              [sc("liberland", "¿Un país de verdad?", text="Reconocido por: nadie")],
              [L("Ningún país lo reconoce. ¿Tú te harías ciudadano? Te leo en comentarios.", ["Ningún", "ciudadano?", "comentarios."], card=title("¿Te harías ciudadano?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🏴 Encontró un trozo de Europa sin dueño. Clavó una bandera y se hizo presidente.\n\n• Croacia y Serbia discuten su frontera en el Danubio, y un bosque de unos 7 km² quedó sin que nadie lo reclamara\n• En abril de 2015, el político checo Vít Jedlička fundó allí Liberland\n• Croacia vigila la zona y ha detenido a varias personas, también a él\n• No lo reconoce ningún país\n\n¿Te harías ciudadano? 👇\n\nFuentes: Wikipedia, Vice. Caricaturas y animaciones: G24.\n#liberland #fronteras #danubio #geografia #g24",
}
