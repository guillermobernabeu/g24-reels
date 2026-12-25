# «Trece años comiendo con cupones»: la cartilla de racionamiento
# Fuentes (25-12-2026, por el buscador): Público, Dialnet (racionamiento en León y en Cádiz), Universidad de León, Prensa Histórica
#  desde el 14-05-1939 hasta abril de 1952; ración tipo de hombre adulto: 400 g de pan al día; mujeres, 80 %; menores de 14, 50-60 %; azúcar: 1,90 ptas oficial, 20 de estraperlo; tabaco racionado hasta el 1-01-1953
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

MAD = [-3.7, 40.42]
F, C = "franco_1940", "conductora"
GUION = {
    "name": "extra_cartilla",
    "cover_text": ["ESPAÑA, 1939 – 1952", "13 AÑOS", "COMIENDO CON CUPONES"],
    "cover_cast": [{"who": C, "x": 540, "gest": "duda"}],
    "hook": {"cam": [-3.5, 39.8, 2400], "drift": [0, 0, 1.12], "countries": ["es"], "pins": [pin(MAD, "MADRID", 0.3)],
             "media": [sc("cartilla", "La cartilla", quita=True)],
             "lines": [L("Durante trece años, en España hacía falta un cupón para comprar pan.", ["13", "España", "cupón", "pan."], "Durante 13 años, en España hacía falta un cupón para comprar pan.")]},
    "stories": [
        story("car", "España", [-3.2, 39.8, 2800], ["es"], [pin(MAD, "MADRID")],
              [sc("atril", "Franco, 1939", who=F, fondo="es"), sc("lista", "Cuánto pan al día", at("car2"), who=C, titulo="PAN AL DÍA", filas=[["Hombre: 400 g", .6], ["Mujer: 320 g", 1.6], ["Niño: la mitad", 2.6]])],
              [L("Franco puso la cartilla de racionamiento en mayo de mil novecientos treinta y nueve, nada más acabar la guerra.", ["Franco", "cartilla", "1939,", "guerra."], "Franco puso la cartilla de racionamiento en mayo de 1939, nada más acabar la guerra.", card=title("Llega la cartilla", "Fuente: Dialnet", "MAYO 1939")),
               L("La ración cambiaba según quién eras. A una mujer le tocaba menos que a un hombre.", ["ración", "mujer", "menos", "hombre."], card=title("No tocaba lo mismo a todos", "Fuente: Dialnet", "LA RACIÓN"))]),
        story("neg", "España", [-3.7, 39.6, 2900], ["es"], [pin(MAD, "MADRID")],
              [sc("cartilla", "Los cupones no llegaban"), sc("azucar", "El mercado negro", at("neg2"), text="El mismo kilo")],
              [L("Pero con los cupones no llegaba. Así que mucha gente compraba a escondidas, de estraperlo.", ["cupones", "escondidas,", "estraperlo."], card=title("Con los cupones no llegaba", "Fuente: Público", "AÑOS 40")),
               L("Un kilo de azúcar costaba dos pesetas en la tienda, y veinte en el mercado negro.", ["azúcar", "2", "20", "negro."], "Un kilo de azúcar costaba 2 pesetas en la tienda, y 20 en el mercado negro.", card=title("Diez veces más caro", "Fuente: Público", "1,90 → 20 PTS"))]),
        story("fin", "España", [-3.7, 39.6, 2700], ["es"], [pin(MAD, "MADRID")],
              [sc("periodico", "Primavera de 1952", titulo="PAN SIN CUPÓN", sello="ABRIL 1952", sello_t=1.4, tachar=False)],
              [L("La cartilla de comida se acabó en abril de mil novecientos cincuenta y dos.", ["cartilla", "abril", "1952."], "La cartilla de comida se acabó en abril de 1952.", card=title("Se acaban los cupones", "Fuente: Prensa Histórica", "ABRIL 1952")),
               L("Si tus abuelos no tiran nunca el pan, ya sabes por qué.", ["abuelos", "pan,"])]),
        story("q", "España", [-3.4, 39.8, 2400], ["es"], [pin(MAD, "MADRID")],
              [sc("cartilla", "¿Queda alguna en casa?", quita=True)],
              [L("¿Queda alguna cartilla en tu casa? Te leo en comentarios.", ["cartilla", "casa?", "comentarios."], card=title("¿Queda alguna en casa?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🍞 Durante 13 años, en España hacía falta un cupón para comprar pan.\n\n• Franco puso la cartilla de racionamiento en mayo de 1939, nada más acabar la guerra\n• La ración tipo de un hombre era de 400 g de pan al día. Para una mujer, el 80 %\n• Un kilo de azúcar costaba 1,90 pesetas con cartilla y unas 20 de estraperlo\n• La de comida se acabó en abril de 1952\n\n¿Queda alguna en tu casa? 👇\n\nFuentes: Público, Dialnet, Prensa Histórica. Caricaturas y animaciones: G24.\n#posguerra #racionamiento #historiadeespaña #abuelos #g24",
}
