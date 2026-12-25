# «Cuando la ensaladilla rusa dejó de ser rusa»
# Fuentes (25-12-2026, por el buscador): Kiddle (Ensalada rusa), Diario de León, esdiario (Arguiñano), El Corte Inglés, Gastronosfera
#  tras la guerra se intentó llamar «ensaladilla nacional» o «imperial»; en un rancho, «ensaladilla nacional» y «filete empanado»; el cambio no cuajó; receta atribuida a Lucien Olivier, Moscú, hacia 1860
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

MAD, MOS = [-3.7, 40.42], [37.62, 55.75]
F, C = "franco_1940", "camarera"
R, N, I = "ENSALADILLA\nRUSA", "ENSALADILLA\nNACIONAL", "ENSALADILLA\nIMPERIAL"
GUION = {
    "name": "extra_ensaladilla",
    "cover_text": ["ESPAÑA, POSGUERRA", "LA ENSALADILLA RUSA", "CAMBIÓ DE NOMBRE"],
    "cover_cast": [{"who": C, "x": 540, "gest": "duda"}],
    "hook": {"cam": [-3.7, 39.6, 2400], "drift": [0, 0, 1.12], "countries": ["es"], "pins": [pin(MAD, "MADRID", 0.3)],
             "media": [sc("ensaladilla", "En la carta del bar", nombres=[R, N], paso=1.8)],
             "lines": [L("Con Franco, la ensaladilla rusa dejó de ser rusa.", ["Franco,", "ensaladilla", "dejó", "rusa."])]},
    "stories": [
        story("mot", "España", [-3.7, 39.4, 3000], ["es"], [pin(MAD, "MADRID")],
              [sc("atril", "Francisco Franco", who=F), sc("ensaladilla", "Nada de «rusa»", at("mot2"), who=C, nombres=[R, N, I], paso=1.5)],
              [L("Acababa la guerra civil, y lo ruso sonaba a comunismo.", ["guerra", "ruso", "comunismo."], card=title("Lo ruso sonaba a comunismo", "Fuente: esdiario", "POSGUERRA")),
               L("Así que le pusieron ensaladilla nacional. Y en otros sitios, ensaladilla imperial.", ["ensaladilla", "nacional.", "ensaladilla", "imperial."])]),
        story("fil", "España", [-3.7, 39.4, 3300], ["es"], [pin(MAD, "MADRID")],
              [sc("lista", "También el filete", who="censor", titulo="NUEVA CARTA", filas=[["Ensaladilla nacional", .4], ["Filete empanado", 1.8]])],
              [L("Y no fue la única. En un cuartel, el filete ruso pasó a ser filete empanado.", ["única.", "cuartel,", "filete", "empanado."], card=title("Y el filete ruso, también", "Fuente: Diario de León", "EN EL CUARTEL"))]),
        story("olv", "Moscú", [30, 52, 1500], ["ru", "es"], [pin(MOS, "MOSCÚ")],
              [sc("ensaladilla", "Nacida en Moscú", nombres=["ENSALADA\nOLIVIER"], text="Moscú, hacia 1860"), sc("ensaladilla", "Y volvió su nombre", at("olv2"), nombres=[N, R], paso=1.4)],
              [L("La inventó un cocinero en Moscú, hace más de siglo y medio.", ["cocinero", "Moscú,", "siglo", "medio."], card=title("Nacida en Moscú", "Fuente: Gastronosfera", "HACIA 1860")),
               L("Y el nombre nuevo no cuajó. La gente la siguió llamando rusa.", ["no", "cuajó.", "gente", "rusa."])]),
        story("q", "España", [-3.7, 39.6, 2400], ["es"], [pin(MAD, "ESPAÑA")],
              [sc("ensaladilla", "¿Con qué la haces tú?", nombres=[R])],
              [L("¿Tú qué le echas a la ensaladilla? Te leo en comentarios.", ["qué", "ensaladilla?", "comentarios."], card=title("¿Tú qué le echas?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🥗 Con Franco, la ensaladilla rusa dejó de ser rusa.\n\n• Tras la guerra civil, lo ruso sonaba a comunismo\n• Se intentó llamarla «ensaladilla nacional» o «ensaladilla imperial»\n• En un cuartel, hasta el filete ruso pasó a ser «filete empanado»\n• El cambio no cuajó, y volvió a ser rusa. La receta se atribuye a un cocinero de Moscú, hacia 1860\n\n¿Tú qué le echas? 👇\n\nFuentes: esdiario, Diario de León, Gastronosfera, El Corte Inglés. Caricaturas y animaciones: G24.\n#ensaladilla #cocina #franco #historia #g24",
}
