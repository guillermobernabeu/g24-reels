# «El puente que hace una curva para no pisar dos países»: Kazungula
# Fuentes (25-12-2026, por el buscador): Wikipedia, Bloomberg
#  frontera Botsuana-Zambia de unos 150 m; en 1970 Sudáfrica (ocupaba Namibia) decía que no existía; puente abierto el 10-05-2021, unos 260 M$; curvo para no entrar en Zimbabue ni Namibia; accidente del ferry en 2003 (no se menciona la cifra en la locución)
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

KAZ = [25.27, -17.79]
C = "conductora"
GUION = {
    "name": "extra_puente",
    "cover_text": ["ÁFRICA, RÍO ZAMBEZE", "EL PUENTE", "QUE ESQUIVA DOS PAÍSES"],
    "cover_cast": [{"who": C, "x": 540, "gest": "explica"}],
    "hook": {"cam": [25, -21.5, 1900], "drift": [0, 0, 1.12], "countries": ["bw", "zm"], "pins": [pin(KAZ, "KAZUNGULA", 0.3)],
             "media": [sc("esquiva", "Kazungula", puente=True)],
             "lines": [L("Este puente de África hace una curva enorme, solo para no pisar dos países.", ["puente", "África", "curva", "países."], "Este puente de África hace una curva enorme, solo para no pisar 2 países.")]},
    "stories": [
        story("cua", "Zambeze", [25, -21, 2300], ["bw", "zm", "na", "zw"], [pin(KAZ, "KAZUNGULA")],
              [sc("esquiva", "Cuatro países en un río"), sc("esquiva", "La frontera más corta", at("cua2"), text="Unos 150 metros")],
              [L("Está en África, donde casi se tocan cuatro países: Zambia, Botsuana, Namibia y Zimbabue.", ["África,", "4", "países:"], "Está en África, donde casi se tocan 4 países: Zambia, Botsuana, Namibia y Zimbabue.", card=title("Cuatro países casi juntos", "Fuente: Wikipedia", "RÍO ZAMBEZE")),
               L("Zambia y Botsuana solo comparten ciento cincuenta metros de frontera, y encima en mitad del río.", ["150", "metros", "frontera,", "río."], "Zambia y Botsuana solo comparten 150 metros de frontera, y encima en mitad del río.", card=title("Solo 150 metros", "Fuente: Wikipedia", "150 M"))]),
        story("bal", "Zambeze", [25, -21, 2600], ["bw", "zm", "na", "zw"], [pin(KAZ, "KAZUNGULA")],
              [sc("balsa", "Cruzar en balsa", text="Antes del puente")],
              [L("Durante años solo se cruzaba en balsa. Y los camiones hacían colas larguísimas.", ["balsa.", "camiones", "colas"], card=title("Todo pasaba por una balsa", "Fuente: Bloomberg", "ANTES DE 2021"))]),
        story("pue", "Zambeze", [25, -21, 2400], ["bw", "zm"], [pin(KAZ, "KAZUNGULA")],
              [sc("esquiva", "El puente nuevo", puente=True, text="Mayo de 2021"), sc("lista", "Lo que costó", at("pue2"), who=C, titulo="EL PUENTE", filas=[["Curvo", .3], ["260 millones", .9]])],
              [L("El puente se abrió en dos mil veintiuno. Lo hicieron curvo para no entrar en Namibia ni en Zimbabue.", ["2021.", "curvo", "Namibia", "Zimbabue."], "El puente se abrió en 2021. Lo hicieron curvo para no entrar en Namibia ni en Zimbabue.", card=title("Una curva muy cara", "Fuentes: Wikipedia · Bloomberg", "MAYO 2021")),
               L("Costó unos doscientos sesenta millones de dólares.", ["260", "millones", "dólares."], "Costó unos 260 millones de dólares.")]),
        story("q", "Zambeze", [25, -21.5, 1900], ["bw", "zm"], [pin(KAZ, "KAZUNGULA")],
              [sc("esquiva", "Kazungula", puente=True)],
              [L("¿Conoces otro puente así de raro? Te leo en comentarios.", ["puente", "raro?", "comentarios."], card=title("¿Otro puente así?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🌉 Este puente hace una curva para no pisar dos países.\n\n• Está en Kazungula, en África, donde casi se tocan Zambia, Botsuana, Namibia y Zimbabue\n• Zambia y Botsuana solo comparten unos 150 metros de frontera, en mitad del río Zambeze\n• Antes se cruzaba en balsa\n• El puente se abrió en mayo de 2021 y costó unos 260 millones de dólares\n\n¿Conoces otro así de raro? 👇\n\nFuentes: Wikipedia, Bloomberg. Animaciones: G24.\n#africa #puentes #fronteras #geografia #g24",
}
