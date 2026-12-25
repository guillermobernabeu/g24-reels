# «El pueblo de Estados Unidos pegado a Canadá»: Point Roberts
# Fuentes (25-12-2026, por el buscador): HistoryLink, High Country News, CTV News, Yahoo News
#  Tratado de Oregón de 1846, paralelo 49; colegio hasta 2.º o 3.º; cuatro cruces de frontera al día; unos 40 km por Canadá
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

PR, VAN, SEA = [-123.06, 48.99], [-123.12, 49.28], [-122.33, 47.6]
ES = "escolar_us"
GUION = {
    "name": "extra_roberts",
    "cover_text": ["POINT ROBERTS", "EL PUEBLO", "QUE SE QUEDÓ FUERA"],
    "cover_cast": [{"who": ES, "x": 540, "gest": "duda"}],
    "hook": {"cam": [-121, 46, 1900], "drift": [0, 0, 1.12], "countries": ["us", "ca"], "pins": [pin(PR, "POINT ROBERTS", 0.3)],
             "media": [sc("autobus", "Rumbo a su propio país")],
             "lines": [L("Este pueblo es de Estados Unidos. Pero para ir en coche al resto de su país, tienes que cruzar Canadá.", ["pueblo", "Estados", "Unidos.", "cruzar", "Canadá."])]},
    "stories": [
        story("ray", "Point Roberts", [-122, 46.5, 3000], ["us", "ca"], [pin(PR, "POINT ROBERTS"), pin(SEA, "SEATTLE", 0.5)],
              [sc("roberts", "Una península de Canadá", raya=99), sc("pergamino", "El reparto", at("ray1", "Unidos"), titulo="TRATADO DE OREGÓN", sub="1846", flags=["us", "gb"]), sc("roberts", "La raya de 1846", at("ray2"), raya=.2)],
              [L("Se llama Point Roberts. En mil ochocientos cuarenta y seis, Estados Unidos y el Reino Unido se repartieron estas tierras.", ["Point", "Roberts.", "1846,", "repartieron"], "Se llama Point Roberts. En 1846, Estados Unidos y el Reino Unido se repartieron estas tierras.", card=title("Una frontera en línea recta", "Fuente: HistoryLink", "1846")),
               L("Trazaron una línea recta, y la línea cortó la punta de una península. Esa punta se quedó sola.", ["recta,", "cortó", "península.", "sola."])]),
        story("bus", "Point Roberts", [-122, 47, 3600], ["us", "ca"], [pin(PR, "POINT ROBERTS"), pin(VAN, "VANCOUVER", 0.5)],
              [sc("lista", "Lo que no tiene", who=ES, titulo="EN EL PUEBLO", filas=[["Colegio: solo pequeños", 1.4], ["Hospital: no", 2.6], ["Médicos: no", 3.2]]), sc("autobus", "El camino al colegio", at("bus2"))],
              [L("El colegio del pueblo solo tiene clase para los más pequeños. Y no hay hospital.", ["colegio", "pequeños.", "hospital."], card=title("Cuatro fronteras para ir a clase", "Fuentes: High Country News · CTV News", "HOY")),
               L("Los demás alumnos van en autobús. Entre ir y volver, cruzan la frontera cuatro veces al día.", ["autobús.", "frontera", "4", "veces"], "Los demás alumnos van en autobús. Entre ir y volver, cruzan la frontera 4 veces al día.")],
              [who(ES, at("bus1", "colegio"), "Los alumnos", "Point Roberts", "der", "duda", until=at("bus2"))]),
        story("no", "Point Roberts", [-122, 46.5, 2600], ["us", "ca"], [pin(PR, "POINT ROBERTS")],
              [sc("roberts", "La punta que nadie cedió", raya=-3)],
              [L("Los británicos pidieron quedarse con ese trocito. Estados Unidos dijo que no.", ["británicos", "trocito.", "no."], card=title("Estados Unidos no lo soltó", "Fuente: HistoryLink", "SIGLO XIX"))]),
        story("q", "Point Roberts", [-121, 46, 1900], ["us", "ca"], [pin(PR, "POINT ROBERTS")],
              [sc("autobus", "Otra vez a la frontera")],
              [L("¿Tú vivirías ahí? Te leo en comentarios.", ["vivirías", "comentarios."], card=title("¿Vivirías ahí?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🚌 Este pueblo es de Estados Unidos, pero para ir en coche al resto de su país hay que cruzar Canadá.\n\n• En 1846 la frontera se trazó en línea recta por el paralelo 49\n• La línea cortó la punta de una península, y esa punta se quedó sola\n• El colegio del pueblo solo tiene clase para los más pequeños\n• Los demás alumnos cruzan la frontera cuatro veces al día\n\n¿Vivirías ahí? 👇\n\nFuentes: HistoryLink, High Country News, CTV News. Caricaturas y animaciones: G24.\n#geografia #fronteras #estadosunidos #canada #g24",
}
