# «El hombre que no apretó el botón»: Stanislav Petrov, 1983
# Fuentes (25-12-2026, por el buscador): APS News, National Park Service (EE. UU.), Wikipedia, EFE (La Prensa)
#  26-9-1983; un misil y luego cuatro más; pensó que un ataque real serían cientos; esperó; falsa alarma del satélite; no le premiaron; murió el 19-5-2017
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, clip, im, pin, sc, story, title, who

MOS, WAS = [37.62, 55.75], [-104.8, 41.1]
GUION = {
    "name": "extra_petrov",
    "cover_text": ["26 DE SEPTIEMBRE DE 1983", "EL HOMBRE QUE", "SALVÓ EL MUNDO"],
    "cover_cast": [{"who": "stanislav_petrov", "x": 540, "gest": "duda"}],
    "hook": {"cam": [37, 56, 1500], "drift": [0, 0, 1.25], "countries": ["ru"], "pins": [pin(MOS, "MOSCÚ", 0.4)],
             "media": [sc("bunker", "Un búnker cerca de Moscú", n=5)],
             "lines": [L("Una noche, el mundo estuvo muy cerca de una guerra nuclear. Y este hombre no hizo caso a la máquina.", ["guerra", "nuclear.", "hombre", "máquina."])]},
    "stories": [
        story("pet", "Cerca de Moscú", [37.4, 55.6, 3000], ["ru"], [pin(MOS, "MOSCÚ")],
              [sc("atril", "Stanislav Petrov", who="stanislav_petrov", fondo="ru"), sc("bunker", "Stanislav Petrov, de guardia", at("pet1", "vigilaba", -0.8), n=0, who="stanislav_petrov")],
              [L("Se llamaba Stanislav Petrov. En septiembre de mil novecientos ochenta y tres vigilaba el cielo para la Unión Soviética.", ["Stanislav", "Petrov.", "1983", "Soviética."],
                 "Se llamaba Stanislav Petrov. En septiembre de 1983 vigilaba el cielo para la Unión Soviética.", title("El oficial de guardia aquella noche", "Fuentes: NPS · APS", "SEP 1983"))],
              [who("stanislav_petrov", at("pet1", "Stanislav"), "Stanislav Petrov", "Oficial soviético", "der", "saluda")]),
        story("ala", "La alarma", [-30, 62, 900], ["ru", "us"], [pin(MOS, "MOSCÚ")],
              [sc("bunker", "La pantalla avisa", n=5, who="stanislav_petrov", paso=.7)],
              [L("De repente, la pantalla avisó: Estados Unidos acaba de lanzar un misil. Y luego, cuatro más.", ["pantalla", "Estados", "Unidos", "misil.", "4"],
                 "De repente, la pantalla avisó: Estados Unidos acaba de lanzar un misil. Y luego, 4 más.", title("La pantalla dice que hay un ataque", "Fuentes: APS · Wikipedia", "26 SEP 1983"))],
              arcs=[{"from": WAS, "to": MOS, "at": 2.0, "dur": 3.0}]),
        story("dud", "La duda", [37.4, 55.6, 3400], ["ru"], [pin(MOS, "MOSCÚ")],
              [sc("pizarra", "Lo que pensó Petrov", who="stanislav_petrov", comparar=[["ESTO", 5], ["UN ATAQUE", 90]]), sc("bunker", "Decidió no dar la alarma", at("dud2"), n=5, who="stanislav_petrov", falsa=True, falsa_t=1.6)],
              [L("Su orden era avisar. Pero pensó: si fuera un ataque de verdad, serían cientos de misiles, no cinco.", ["avisar.", "cientos", "5."], "Su orden era avisar. Pero pensó: si fuera un ataque de verdad, serían cientos de misiles, no 5.",
                 title("Algo no le cuadraba", "Fuentes: APS · NPS", "1983")),
               L("Así que dijo que era un fallo. Y acertó: el satélite se había equivocado.", ["fallo.", "acertó:", "satélite"])]),
        story("des", "Rusia", [38, 56, 2200], ["ru"], [pin(MOS, "MOSCÚ")],
              [sc("pergamino", "Lo que recibió", titulo="STANISLAV PETROV", sub="Expediente", flags=["ru"], sellos=[{"text": "SIN PREMIO", "t": 1.4}]), sc("atril", "Stanislav Petrov", at("des1", "jubiló", -0.4), who="stanislav_petrov", fondo="ru")],
              [L("Su país no le dio ninguna medalla. Se jubiló antes de tiempo y casi nadie supo su historia hasta años después.", ["medalla.", "jubiló", "años"], card=title("Un héroe sin medalla", "Fuentes: NPS · EFE", "1983 – 2017"))],
              [who("stanislav_petrov", at("des1", "medalla"), "Stanislav Petrov", "Murió en 2017", "der", "duda")]),
        story("q", "Moscú", [37, 56, 1700], ["ru"], [pin(MOS, "MOSCÚ")],
              [sc("bunker", "26 de septiembre de 1983", n=5, who="stanislav_petrov")],
              [L("¿Qué habrías hecho tú en su lugar? Te leo en comentarios.", ["tú", "lugar?", "comentarios."], card=title("¿Habrías dado la alarma?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "☢️ Una noche de 1983, el mundo estuvo muy cerca de una guerra nuclear. Y un hombre no hizo caso a la máquina.\n\n• Stanislav Petrov estaba de guardia cerca de Moscú\n• La pantalla avisó de cinco misiles de Estados Unidos\n• Pensó que un ataque real serían cientos y dijo que era un fallo\n• Tenía razón: el satélite se había equivocado\n\n¿Qué habrías hecho tú? 👇\n\nFuentes: American Physical Society, National Park Service, EFE. Caricaturas y animaciones: G24.\n#petrov #guerrafria #historia #rusia #nuclear #g24",
}
