# «Se fugaron de las obras del Valle de los Caídos»
# Fuentes (26-12-2026, por el buscador): UAB (discurso honoris causa), Ara, Público, ALBA, Norman Mailer Society (resumen del New York Times)
#  agosto de 1948; Nicolás Sánchez-Albornoz y Manuel Lamana; Paco Benet lo organiza; Barbara Probst Solomon y Barbara Mailer; en coche hasta el norte de Cataluña
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

CUE, FRA = [-4.15, 40.64], [2.85, 42.46]
P, C = "preso_48", "conductora"
GUION = {
    "name": "extra_fuga48",
    "cover_text": ["CUELGAMUROS, 1948", "SE FUGARON", "DEL VALLE DE LOS CAÍDOS"],
    "cover_cast": [{"who": P, "x": 300, "gest": "saluda"}, {"who": C, "x": 780, "gest": "explica"}],
    "hook": {"cam": [-3, 40.5, 2000], "drift": [0, 0, 1.12], "countries": ["es"], "pins": [pin(CUE, "CUELGAMUROS", 0.3)],
             "media": [sc("fuga72", "Agosto de 1948")],
             "lines": [L("Dos presos de Franco se fugaron del Valle de los Caídos. Con dos turistas americanas.", ["presos", "Franco", "fugaron", "Caídos.", "americanas."])]},
    "stories": [
        story("que", "España", [-3, 40.5, 2900], ["es"], [pin(CUE, "CUELGAMUROS")],
              [sc("lista", "Dos estudiantes", who=P, titulo="LOS PRESOS", filas=[["Nicolás", .3], ["Manuel", .9], ["Estudiantes", 1.7]])],
              [L("Nicolás y Manuel eran estudiantes. Los condenaron por montar un sindicato prohibido.", ["Nicolás", "Manuel", "estudiantes.", "sindicato", "prohibido."], card=title("Dos estudiantes presos", "Fuente: UAB", "AÑOS CUARENTA"))]),
        story("plan", "España", [-3, 40.5, 2900], ["es"], [pin(CUE, "CUELGAMUROS")],
              [sc("duo", "Las dos Bárbaras", a=C, b="joven_50", na="Barbara", nb="Barbara")],
              [L("Un amigo preparó el plan en París. Y dos jóvenes americanas, las dos llamadas Bárbara, vinieron en coche.", ["plan", "París.", "americanas,", "Bárbara,", "coche."], card=title("Dos Bárbaras y un coche", "Fuente: ALBA", "EL PLAN"))]),
        story("fug", "España", [-3, 40.8, 2900], ["es"], [pin(CUE, "CUELGAMUROS"), pin(FRA, "FRANCIA")],
              [sc("fuga72", "Hacia la frontera", text="Como turistas de viaje"), sc("maletas", "Exilio", at("fug2"), destino="PARÍS")],
              [L("Salieron de las obras, subieron al coche y cruzaron media España.", ["obras,", "coche", "media", "España."], card=title("Rumbo a Francia", "Fuente: UAB", "LA FUGA")),
               L("Pasaron a Francia por los Pirineos. Nicolás acabó siendo un gran historiador.", ["Francia", "Pirineos.", "historiador."])]),
        story("q", "España", [-3, 40.5, 2200], ["es"], [pin(CUE, "CUELGAMUROS")],
              [sc("fuga72", "¿Lo sabías?")],
              [L("¿Conocías esta fuga? Te leo en comentarios.", ["fuga?", "comentarios."], card=title("¿La conocías?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🚗 Dos presos de Franco se fugaron de las obras del Valle de los Caídos, con ayuda de dos turistas americanas.\n\n• Agosto de 1948: Nicolás Sánchez-Albornoz y Manuel Lamana, estudiantes condenados por reorganizar un sindicato prohibido, la FUE\n• El plan lo montó Paco Benet desde París\n• Ayudaron Barbara Probst Solomon y Barbara Mailer, hermana del escritor Norman Mailer\n• Cruzaron España en coche y pasaron a Francia\n• Fernando Colomo lo llevó al cine en «Los años bárbaros» (1998)\n\n¿Conocías esta fuga? 👇\n\nFuentes: UAB, ALBA, Público. Caricaturas y animaciones: G24.\n#cuelgamuros #franco #historiadeespaña #g24",
}
