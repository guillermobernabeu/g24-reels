# «Cuba estuvo tres días de luto por Franco»
# Fuentes (25-12-2026, por el buscador): EFE, 1975 (archivo Fundación Juan March, Linz), Cubanet (entrevista de Castro en El País, 1985)
#  luto oficial de tres días; España, primer socio comercial de Cuba en Europa y tercero del mundo tras la URSS y Japón; Castro: Franco «no se portó mal», no rompió relaciones pese a las presiones
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

HAB, MAD = [-82.37, 23.11], [-3.7, 40.42]
C, F = "fidel_castro", "franco_mayor"
GUION = {
    "name": "extra_luto",
    "cover_text": ["1975: MURIÓ FRANCO", "Y LA CUBA DE CASTRO", "SE PUSO DE LUTO"],
    "cover_cast": [{"who": C, "x": 300, "gest": "duda"}, {"who": F, "x": 780, "gest": "saluda"}],
    "hook": {"cam": [-80, 28, 2200], "drift": [0, 0, 1.12], "countries": ["cu"], "pins": [pin(HAB, "LA HABANA", 0.3)],
             "media": [sc("mediasta", "La Habana, noviembre de 1975", text="Tres días de luto")],
             "lines": [L("Cuando murió Franco, la Cuba comunista de Fidel Castro se puso tres días de luto.", ["Franco,", "Cuba", "Castro", "luto."])]},
    "stories": [
        story("rar", "La Habana", [-80, 28, 2600], ["cu"], [pin(HAB, "LA HABANA")],
              [sc("duo", "Dos enemigos sobre el papel", a=C, b=F, na="Fidel Castro", nb="Franco")],
              [L("Parece una broma. Franco odiaba a los comunistas, y Castro era uno de ellos.", ["broma.", "Franco", "comunistas,", "Castro"], card=title("La pareja más rara", "Fuente: Cubanet", "NOVIEMBRE 1975"))]),
        story("com", "España", [-3.7, 39.4, 3000], ["es"], [pin(MAD, "MADRID")],
              [sc("lista", "Quién compraba y vendía", who=F, titulo="SOCIOS DE CUBA", filas=[["1. Unión Soviética", .3], ["2. Japón", .9], ["3. España", 1.6]]), sc("atril", "Lo que dijo Castro", at("com2"), who=C, fondo="liso")],
              [L("Pero España nunca dejó de hacer negocios con Cuba. Era su primer socio en Europa.", ["España", "negocios", "Cuba.", "Europa."], card=title("Negocios son negocios", "Fuente: EFE, 1975", "ESPAÑA Y CUBA")),
               L("Y Castro lo recordaba. Años después dijo que Franco no se había portado mal.", ["Castro", "Años", "Franco", "mal."])]),
        story("pre", "Cuba", [-80, 28, 2400], ["cu", "us"], [pin(HAB, "LA HABANA"), pin([-77.04, 38.9], "WASHINGTON")],
              [sc("mediasta", "Las relaciones no se rompieron", who=C)],
              [L("Porque Estados Unidos le pidió romper con Cuba, y Franco no lo hizo.", ["Estados", "romper", "Cuba,", "no"], card=title("No rompió con Cuba", "Fuente: Cubanet", "PESE A LA PRESIÓN"))]),
        story("q", "Cuba", [-80, 28, 2200], ["cu"], [pin(HAB, "LA HABANA")],
              [sc("mediasta", "¿Lo sabías?")],
              [L("¿Te lo esperabas? Te leo en comentarios.", ["esperabas?", "comentarios."], card=title("¿Te lo esperabas?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🇨🇺 Cuando murió Franco, la Cuba comunista de Fidel Castro se puso tres días de luto.\n\n• El Gobierno cubano decretó luto oficial pocas horas después de la noticia, según EFE\n• España era el primer socio comercial de Cuba en Europa, y el tercero del mundo\n• En 1985, Castro dijo que Franco «no se portó mal», porque no rompió relaciones pese a las presiones\n\n¿Te lo esperabas? 👇\n\nFuentes: EFE (1975), Cubanet. Caricaturas y animaciones: G24.\n#cuba #franco #fidelcastro #historia #g24",
}
