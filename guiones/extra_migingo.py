# «La roca que se pelean dos países»: Migingo, lago Victoria
# Fuentes (25-12-2026, por el buscador): Wikipedia, The World (2009), ISS Africa, New Vision (AFP, 2018)
#  unos 2.000 m²; unas 500 personas según The World (2009); perca del Nilo; Uganda manda policías en 2004; los mapas y el estudio de 2009 la sitúan en Kenia, a 510 m de la frontera
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

MIG = [33.94, -0.88]
C = "conductora"
GUION = {
    "name": "extra_migingo",
    "cover_text": ["KENIA Y UGANDA", "PELEA POR UNA ROCA", "LLENA DE GENTE"],
    "cover_cast": [{"who": C, "x": 540, "gest": "brazos"}],
    "hook": {"cam": [34, -4, 1900], "drift": [0, 0, 1.12], "countries": ["ke", "ug"], "pins": [pin(MIG, "MIGINGO", 0.3)],
             "media": [sc("migingo", "Isla de Migingo")],
             "lines": [L("Dos países casi se pelean por esta roca. Y es más pequeña que un campo de fútbol.", ["2", "países", "roca.", "fútbol."], "2 países casi se pelean por esta roca. Y es más pequeña que un campo de fútbol.")]},
    "stories": [
        story("don", "Lago Victoria", [34, -3, 2500], ["ke", "ug"], [pin(MIG, "MIGINGO")],
              [sc("migingo", "Todo casetas de chapa", text="2.000 metros cuadrados")],
              [L("Es Migingo, en el lago Victoria. Han llegado a vivir allí unas quinientas personas, casi todas pescadores.", ["Migingo,", "Victoria.", "500", "pescadores."], "Es Migingo, en el lago Victoria. Han llegado a vivir allí unas 500 personas, casi todas pescadores.", card=title("Quinientas personas en una roca", "Fuente: The World", "LAGO VICTORIA"))]),
        story("pez", "Lago Victoria", [34, -3, 2300], ["ke", "ug"], [pin(MIG, "MIGINGO")],
              [sc("migingo", "El tesoro está debajo", pesca=True, text="Perca del Nilo")],
              [L("¿Por qué ahí? Porque alrededor hay muchísimo pescado, y se vende caro.", ["¿Por", "muchísimo", "pescado,", "caro."], card=title("Rodeada de pescado", "Fuente: Wikipedia", "PERCA DEL NILO"))]),
        story("pel", "Kenia y Uganda", [34, -3, 2500], ["ke", "ug"], [pin(MIG, "MIGINGO")],
              [sc("migingo", "Dos banderas", policia=["ug", "ke"]), sc("lista", "¿De quién es?", at("pel2"), who=C, titulo="LOS MAPAS DICEN", filas=[["Desde 1926: Kenia", .4], ["A 510 metros", 1.8], ["de la frontera", 2.2]])],
              [L("Uganda mandó policías en dos mil cuatro, y Kenia protestó.", ["Uganda", "policías", "2004,", "Kenia"], "Uganda mandó policías en 2004, y Kenia protestó.", card=title("Llega la policía", "Fuente: ISS Africa", "2004")),
               L("Los mapas dicen que es de Kenia, por quinientos diez metros.", ["mapas", "Kenia,", "510", "metros."], "Los mapas dicen que es de Kenia, por 510 metros.")]),
        story("q", "Migingo", [34, -4, 1900], ["ke", "ug"], [pin(MIG, "MIGINGO")],
              [sc("migingo", "¿Vivirías aquí?", pesca=True)],
              [L("¿Vivirías en una isla así? Te leo en comentarios.", ["Vivirías", "isla", "comentarios."], card=title("¿Vivirías aquí?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🐟 Dos países casi se pelean por esta roca. Y es más pequeña que un campo de fútbol.\n\n• Migingo está en el lago Victoria y mide unos 2.000 metros cuadrados\n• En 2009 vivían allí unas 500 personas\n• La razón: las aguas de alrededor están llenas de perca del Nilo\n• Uganda mandó policías en 2004. Los mapas la sitúan en Kenia, a 510 metros de la frontera\n\n¿Vivirías en una isla así? 👇\n\nFuentes: Wikipedia, The World, ISS Africa. Caricaturas y animaciones: G24.\n#kenia #uganda #islas #fronteras #g24",
}
