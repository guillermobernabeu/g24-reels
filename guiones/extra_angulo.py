# «El trozo de Estados Unidos que está mal puesto»: el Ángulo del Noroeste
# Fuentes (25-12-2026, por el buscador): Wikipedia, CBS News, Grand Forks Herald
#  tratado de 1783 con el mapa de Mitchell; 149 habitantes en 2020; por carretera solo se llega cruzando Canadá (Manitoba); paso sin personal, se llama por teléfono a la aduana; última escuela de una sola clase de Minnesota
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

ANG, WIN, MIN = [-95.1, 49.32], [-97.14, 49.9], [-93.27, 44.98]
C = "conductora"
GUION = {
    "name": "extra_angulo",
    "cover_text": ["ESTADOS UNIDOS", "EL PUEBLO", "QUE NACIÓ DE UN ERROR"],
    "cover_cast": [{"who": C, "x": 540, "gest": "explica"}],
    "hook": {"cam": [-95.5, 46.6, 2300], "drift": [0, 0, 1.12], "countries": ["us", "ca"], "pins": [pin(ANG, "ÁNGULO DEL NOROESTE", 0.3)],
             "media": [sc("cabina", "En mitad del bosque", flag="us")],
             "lines": [L("Este trozo de Estados Unidos existe por un mapa mal dibujado.", ["Estados", "Unidos", "mapa", "mal"])]},
    "stories": [
        story("map", "Estados Unidos", [-95.5, 46.8, 3000], ["us", "ca"], [pin(ANG, "ÁNGULO DEL NOROESTE")],
              [sc("pergamino", "El tratado", titulo="TRATADO DE 1783", sub="Frontera, según el mapa", flags=["us", "gb"], sellos=[{"text": "MAPA MALO", "t": 2.0}]), sc("periodico", "El resultado", at("map2"), titulo="SOBRA UN PEDAZO", sello="¿Y ESTO?", tachar=False)],
              [L("En mil setecientos ochenta y tres pintaron la frontera con un mapa que tenía mal los ríos y los lagos.", ["1783", "frontera", "mal", "lagos."], "En 1783 pintaron la frontera con un mapa que tenía mal los ríos y los lagos.", card=title("La frontera, con un mal mapa", "Fuente: Wikipedia", "1783")),
               L("Al corregirlo, quedó un pedazo de Estados Unidos suelto, pegado a Canadá.", ["pedazo", "suelto,", "Canadá."], card=title("Un pedazo suelto", "Fuente: CBS News", "SIGLO XIX"))]),
        story("viv", "Minnesota", [-95.3, 47.4, 4600], ["us", "ca"], [pin(ANG, "ANGLE INLET"), pin(WIN, "WINNIPEG", 0.5)],
              [sc("garita", "Ir a casa", a="us", b="ca", who="escolar_us", who2="mayor_meredith", na="EE. UU.", nb="Canadá"), sc("cabina", "La aduana", at("viv2"), who=C, flag="us", text="Nadie en la frontera")],
              [L("Viven unas ciento cincuenta personas. Y para llegar por carretera, hay que cruzar Canadá.", ["150", "carretera,", "Canadá."], "Viven unas 150 personas. Y para llegar por carretera, hay que cruzar Canadá.", card=title("A casa, pasando por Canadá", "Fuente: Wikipedia", "150 VECINOS")),
               L("En la frontera no hay nadie: paras en un teléfono, y llamas tú a la aduana.", ["nadie:", "teléfono,", "aduana."], card=title("La aduana, por teléfono", "Fuente: Wikipedia", "SIN GUARDIAS"))]),
        story("esc", "Angle Inlet", [-95.3, 47.4, 4200], ["us", "ca"], [pin(ANG, "ANGLE INLET")],
              [sc("lista", "El pueblo", who="escolar_us", titulo="ANGLE INLET", filas=[["Una escuela", .5], ["Una sola clase", 1.6]])],
              [L("Tienen una escuela con una sola clase, la última que queda así en Minnesota.", ["escuela", "clase,", "última"], card=title("Una escuela, una clase", "Fuente: Wikipedia", "MINNESOTA"))]),
        story("q", "Estados Unidos", [-95.5, 46.6, 2300], ["us", "ca"], [pin(ANG, "ÁNGULO DEL NOROESTE")],
              [sc("cabina", "¿Se lo damos a Canadá?", flag="ca")],
              [L("¿Se lo darías a Canadá? Te leo en comentarios.", ["Canadá?", "comentarios."], card=title("¿Se lo darías a Canadá?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🗺️ Este trozo de Estados Unidos existe por un mapa mal dibujado.\n\n• En 1783 pintaron la frontera con un mapa que tenía mal los ríos y los lagos\n• Quedó un pedazo suelto, pegado a Canadá, donde viven unas 150 personas\n• Para llegar por carretera hay que cruzar Canadá, y a la aduana se la llama por teléfono\n\n¿Se lo darías a Canadá? 👇\n\nFuentes: Wikipedia, CBS News. Animaciones: G24.\n#estadosunidos #canada #fronteras #mapas #g24",
}
