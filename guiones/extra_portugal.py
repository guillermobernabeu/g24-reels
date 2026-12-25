# «El plan secreto de Franco para invadir Portugal», 1940
# Fuentes (25-12-2026, por el buscador): The Portugal News, Diário de Notícias, e-konomista, Marcial Pons (La gran tentación, M. Ros Agudo, 2008)
#  «Estudio para el Plan de Campaña n.º 1», diciembre de 1940; entre 99 y 130 páginas según la fuente; ligado a tomar Gibraltar; ultimátum imposible; Pacto Ibérico de 17-3-1939
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

MAD, LIS, GIB = [-3.70, 40.42], [-9.14, 38.72], [-5.35, 36.14]
GUION = {
    "name": "extra_portugal",
    "cover_text": ["EL PLAN SECRETO", "FRANCO CONTRA", "PORTUGAL"],
    "cover_cast": [{"who": "franco_1940", "x": 310, "gest": "senala"}, {"who": "oliveira_salazar", "x": 770, "gest": "duda"}],
    "hook": {"cam": [-6, 40.5, 5200], "drift": [0, 0, 1.12], "countries": ["es", "pt"], "pins": [pin(MAD, "MADRID", 0.3), pin(LIS, "LISBOA", 0.9)],
             "media": [sc("iberia", "El plan de 1940", flechas=True, text="Plan de 1940")],
             "lines": [L("Franco tuvo un plan secreto para invadir Portugal. Y lo escondió hasta su muerte.", ["Franco", "secreto", "Portugal.", "muerte."])]},
    "stories": [
        story("ami", "Lisboa", [-6.5, 39.8, 4800], ["es", "pt"], [pin(LIS, "LISBOA"), pin(MAD, "MADRID")],
              [sc("duo", "El pacto de 1939", a="franco_1940", b="oliveira_salazar", na="Franco", nb="Salazar", fondo="congreso")],
              [L("Y eso que eran amigos. En mil novecientos treinta y nueve, Franco y el dictador portugués, Salazar, firmaron un pacto.", ["amigos.", "1939,", "Franco", "Salazar,", "pacto."], "Y eso que eran amigos. En 1939, Franco y el dictador portugués, Salazar, firmaron un pacto.",
                 title("Dos dictadores y un pacto", "Fuente: Diário de Notícias", "1939"))],
              [who("oliveira_salazar", at("ami1", "Salazar,"), "António de Oliveira Salazar", "Dictador de Portugal", "der", "saluda")]),
        story("gib", "Gibraltar", [-6, 38.6, 5000], ["es", "pt"], [pin(GIB, "GIBRALTAR"), pin(LIS, "LISBOA", at("gib2"))],
              [sc("atril", "Francisco Franco, 1940", who="franco_1940", fondo="es"), sc("barcos", "Los británicos", at("gib2"), flag="gb")],
              [L("Pero en mil novecientos cuarenta, Franco pensaba entrar en la guerra y quitarles Gibraltar a los británicos.", ["1940,", "Franco", "guerra", "Gibraltar"], "Pero en 1940, Franco pensaba entrar en la guerra y quitarles Gibraltar a los británicos.",
                 title("Todo empezaba en Gibraltar", "Fuentes: The Portugal News · Marcial Pons", "DIC 1940")),
               L("Sus militares temían que respondieran desembarcando en Portugal.", ["militares", "desembarcando", "Portugal."])],
              [who("franco_1940", at("gib1", "Franco"), "Francisco Franco", "Dictador de España", "der", "explica", at("gib2"))]),
        story("pla", "Portugal", [-7.5, 39.8, 4300], ["es", "pt"], [pin(MAD, "MADRID"), pin(LIS, "LISBOA")],
              [sc("pergamino", "El ultimátum", titulo="ULTIMÁTUM", sub="Condiciones imposibles", flags=["es", "pt"], sellos=[{"text": "SECRETO", "t": 1.6}]), sc("iberia", "La invasión, sobre el papel", at("pla2"), flechas=True)],
              [L("El plan era darle a Portugal un ultimátum imposible de cumplir.", ["plan", "Portugal", "ultimátum", "imposible"], card=title("Plan de Campaña número 1", "Fuentes: e-konomista · The Portugal News", "DIC 1940")),
               L("Y después, entrar con el ejército.", ["entrar", "ejército."])]),
        story("fin", "Madrid", [-6, 40.2, 4900], ["es", "pt"], [pin(MAD, "MADRID")],
              [sc("lista", "El archivo", who="archivero", titulo="ARCHIVO", filas=[["Plan de Campaña n.º 1", 0.6], ["Diciembre de 1940", 1.4], ["Nunca se usó", 2.6]])],
              [L("España no entró en la guerra, y el plan se quedó en un cajón. Lo contó un historiador en dos mil ocho.", ["guerra,", "cajón.", "historiador", "2008."], "España no entró en la guerra, y el plan se quedó en un cajón. Lo contó un historiador en 2008.", title("El secreto sale del archivo", "Fuente: The Portugal News", "2008"))]),
        story("q", "Península ibérica", [-5.5, 40.5, 5200], ["es", "pt"], [],
              [sc("duo", "Franco y Salazar", a="franco_1940", b="oliveira_salazar", na="Franco", nb="Salazar", fondo="congreso")],
              [L("¿Lo sabías? Te leo en comentarios.", ["sabías?", "comentarios."], card=title("¿Conocías este plan?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🇵🇹 Franco tuvo un plan secreto para invadir Portugal.\n\n• Había firmado un pacto de amistad con Salazar en 1939\n• En 1940 pensaba entrar en la guerra y tomar Gibraltar\n• Sus militares temían un desembarco británico en Portugal, así que planearon invadirlo antes\n• El plan nunca se usó. Lo contó el historiador Manuel Ros Agudo en 2008\n\n¿Lo sabías? 👇\n\nFuentes: The Portugal News, Diário de Notícias, Marcial Pons. Caricaturas y animaciones: G24.\n#franco #portugal #historia #segundaguerramundial #g24",
}
