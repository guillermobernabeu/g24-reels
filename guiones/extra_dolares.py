# «Cuando España casi se queda sin dólares»: el Plan de Estabilización de 1959
# Fuentes (25-12-2026, por el buscador): Banco de España, UCM, BBVA, Universidad de Zaragoza, Wikipedia
#  divisas en caída alarmante; Franco reticente a dejar la autarquía; decreto-ley de 21-7-1959; dólar a 60 pesetas; primero paro y emigración, luego crecimiento
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

MAD = [-3.7, 40.42]
F = "franco_mayor"
GUION = {
    "name": "extra_dolares",
    "cover_text": ["ESPAÑA, 1959", "SIN DÓLARES", "Y CASI EN QUIEBRA"],
    "cover_cast": [{"who": F, "x": 540, "gest": "duda"}],
    "hook": {"cam": [-3.7, 39.6, 2400], "drift": [0, 0, 1.12], "countries": ["es"], "pins": [pin(MAD, "ESPAÑA", 0.3)],
             "media": [sc("caja", "La caja del Estado")],
             "lines": [L("En mil novecientos cincuenta y nueve, España estuvo a punto de quebrar.", ["1959,", "España", "punto", "quebrar."], "En 1959, España estuvo a punto de quebrar.")]},
    "stories": [
        story("aut", "España", [-3.7, 39.4, 3000], ["es"], [pin(MAD, "MADRID")],
              [sc("atril", "Francisco Franco", who=F), sc("caja", "Se acaban los dólares", at("aut2"), who=F)],
              [L("Franco quería que España lo fabricara todo ella sola, sin depender de nadie.", ["Franco", "todo", "sola,", "nadie."], card=title("Todo hecho en casa", "Fuente: Universidad de Zaragoza", "LA AUTARQUÍA")),
               L("Pero casi todo lo importante se compraba fuera, en dólares. Y los dólares se acababan.", ["fuera,", "dólares.", "acababan."])]),
        story("pla", "España", [-3.7, 39.4, 3300], ["es"], [pin(MAD, "MADRID")],
              [sc("duo", "Franco no lo veía claro", a=F, b="directivo_tv", na="Franco", nb="Su ministro"), sc("pergamino", "21 de julio de 1959", at("pla2"), titulo="NUEVO PLAN", sub="El dólar, a 60 pesetas", flags=["es"], sellos=[{"text": "APROBADO", "t": 1.6}])],
              [L("Sus ministros le dijeron que había que abrirse al mundo. A él no le gustaba nada.", ["ministros", "abrirse", "mundo.", "nada."], card=title("Franco no lo veía", "Fuentes: UCM · Zaragoza", "1959")),
               L("Pero al final firmó. Se podía invertir, comprar y vender fuera.", ["firmó.", "invertir,", "vender", "fuera."])]),
        story("efe", "España", [-3.7, 39.4, 2900], ["es"], [pin(MAD, "MADRID")],
              [sc("maletas", "Primero, la maleta"), sc("caja", "Después, el dinero", at("efe2"), llena=True, text="Vuelven los dólares")],
              [L("Al principio fue duro. Hubo paro, y muchísima gente se marchó a trabajar a otros países.", ["duro.", "paro,", "marchó", "países."], card=title("Primero, la maleta", "Fuente: Wikipedia", "LA EMIGRACIÓN")),
               L("Después, España creció como nunca.", ["España", "creció", "nunca."])]),
        story("q", "España", [-3.7, 39.6, 2400], ["es"], [pin(MAD, "ESPAÑA")],
              [sc("maletas", "¿Alguien de tu familia?", destino="FUERA")],
              [L("¿Alguien de tu familia se fue a trabajar fuera? Te leo en comentarios.", ["familia", "fuera?", "comentarios."], card=title("¿Alguien de tu familia?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "💵 En 1959, España estuvo a punto de quebrar.\n\n• La dictadura quería que España lo fabricara todo sola, pero los dólares para comprar fuera se acababan\n• Franco era reticente a cambiar, y sus ministros insistieron\n• El 21 de julio de 1959 se aprobó el Plan de Estabilización, con el dólar a 60 pesetas\n• Primero hubo paro y emigración. Después, un crecimiento enorme\n\n¿Alguien de tu familia se fue a trabajar fuera? 👇\n\nFuentes: Banco de España, UCM, BBVA. Caricaturas y animaciones: G24.\n#historia #españa #economia #franco #g24",
}
