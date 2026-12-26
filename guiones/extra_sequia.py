# «La pertinaz sequía»: la excusa del hambre
# Fuentes (26-12-2026, por el buscador): Universidad de Granada (Digibug), Centro de Estudios Históricos de Granada, Miguel Ángel del Arco («Los años del hambre»)
#  La sequía de 1945 fue real; el hambre venía de 1939-1942 y repuntó en 1946; causa principal según los historiadores: la autarquía. Sin cifras de víctimas.
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

MA = [-3.7, 40.42]
F = "franco_1940"
GUION = {
    "name": "extra_sequia",
    "cover_text": ["ESPAÑA, AÑOS 40", "LA PERTINAZ SEQUÍA", "¿O FUE OTRA COSA?"],
    "cover_cast": [{"who": F, "x": 540, "gest": "quieto"}],
    "hook": {"cam": [-3.7, 40, 2100], "drift": [0, 0, 1.12], "countries": ["es"], "pins": [pin(MA, "MADRID", 0.3)],
             "media": [sc("campo93", "La explicación oficial", sello="PERTINAZ SEQUÍA", sello_t=1.4)],
             "lines": [L("España pasaba hambre, y el régimen de Franco le echó la culpa a la lluvia.", ["hambre,", "Franco", "culpa", "lluvia."])]},
    "stories": [
        story("que", "España", [-3.7, 40, 2300], ["es"], [pin(MA, "MADRID")],
              [sc("lista", "Las excusas", who=F, titulo="LA CULPA ES DE", filas=[["La guerra", 1.2], ["El aislamiento", 2.0], ["La sequía", 3.0]])],
              [L("Según ellos, la culpa era de la guerra, del extranjero y, sobre todo, de la pertinaz sequía.", ["guerra,", "extranjero", "pertinaz", "sequía."], card=title("La versión oficial", "Fuente: Universidad de Granada", "AÑOS CUARENTA"))]),
        story("rea", "España", [-3.7, 40, 2300], ["es"], [pin(MA, "MADRID")],
              [sc("linea78", "No cuadran las fechas", hitos=[["1939", "Empieza|el hambre", .6], ["1945", "La gran|sequía", 1.4], ["1946", "Vuelve|el hambre", 3.2]], marca=1)],
              [L("La sequía existió, y fue muy dura en mil novecientos cuarenta y cinco. Pero el hambre venía de años antes.", ["sequía", "1945.", "hambre", "antes."], "La sequía existió, y fue muy dura en 1945. Pero el hambre venía de años antes.", card=title("Las fechas no cuadran", "Fuente: C. Estudios Históricos de Granada", "1939 – 1946"))]),
        story("aut", "España", [-3.7, 40, 2300], ["es"], [pin(MA, "MADRID")],
              [sc("periodico", "El motivo principal", titulo="ESPAÑA SE BASTA SOLA", tachar=0, sello="AUTARQUÍA", sello_t=2.6)],
              [L("Los historiadores apuntan a otra causa. El régimen quiso que España viviera sin comprar fuera. Y no había para todos.", ["historiadores", "causa.", "España", "sin", "comprar", "todos."], card=title("Vivir sin comprar fuera", "Fuente: Universidad de Granada", "LA AUTARQUÍA"))]),
        story("q", "España", [-3.7, 40, 2100], ["es"], [pin(MA, "MADRID")],
              [sc("campo93", "La memoria de casa")],
              [L("¿Qué te contaron en casa de aquellos años? Te leo en comentarios.", ["casa", "años?", "comentarios."], card=title("¿Qué te contaron?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🌵 España pasaba hambre, y el régimen de Franco le echó la culpa a la lluvia.\n\n• La versión oficial culpaba a la guerra, al aislamiento y a la «pertinaz sequía»\n• La sequía de 1945 fue real, pero el hambre venía de 1939 y volvió en 1946\n• Los historiadores señalan como causa principal la autarquía: el empeño en no depender del comercio exterior\n\n¿Qué te contaron en casa de aquellos años? 👇\n\nFuentes: Universidad de Granada, Centro de Estudios Históricos de Granada, Miguel Ángel del Arco. Caricaturas y animaciones: G24.\n#franco #posguerra #historiadeespaña #memoria #g24",
}
