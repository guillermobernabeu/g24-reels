# «La carta para excomulgar a Franco»
# Fuentes (26-12-2026, por el buscador): Público («El día que Franco rozó la excomunión»), The Objective, Real Academia de la Historia, About Basque Country
#  homilía del 24-2-1974; arresto domiciliario desde el 27; avión en el aeropuerto de Bilbao; Tarancón tuvo durante horas una carta de excomunión contra Franco, Arias y los ministros; Franco ordenó dejar al obispo
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

BIL, MAD = [-2.93, 43.26], [-3.7, 40.4]
A, T, F, R = "antonio_anoveros", "vicente_tarancon", "franco_mayor", "carlos_arias"
GUION = {
    "name": "extra_anoveros",
    "cover_text": ["ESPAÑA, 1974", "LA CARTA PARA", "EXCOMULGAR A FRANCO"],
    "cover_cast": [{"who": T, "x": 300, "gest": "explica"}, {"who": F, "x": 780, "gest": "duda"}],
    "hook": {"cam": [-3.7, 40, 2000], "drift": [0, 0, 1.12], "countries": ["es"], "pins": [pin(MAD, "MADRID", 0.3)],
             "media": [sc("sobre58", "Marzo de 1974", titulo="EXCOMUNIÓN")],
             "lines": [L("La Iglesia tuvo lista una carta para excomulgar a Franco. Y casi la entrega.", ["Iglesia", "carta", "excomulgar", "Franco.", "entrega."])]},
    "stories": [
        story("obi", "España", [-3.7, 40, 3000], ["es"], [pin(BIL, "BILBAO")],
              [sc("atril", "Antonio Añoveros", who=A, fondo="liso"), sc("pista58", "Aeropuerto de Bilbao", at("obi2"), espera=1, text="Un avión esperándolo")],
              [L("En mil novecientos setenta y cuatro, el obispo de Bilbao pidió respeto para el pueblo vasco.", ["1974,", "obispo", "Bilbao", "respeto", "vasco."], "En 1974, el obispo de Bilbao pidió respeto para el pueblo vasco.", card=title("Un sermón muy caro", "Fuente: Público", "FEBRERO DE 1974")),
               L("El Gobierno lo encerró en su casa. Y mandó un avión para echarlo de España.", ["encerró", "casa.", "avión", "echarlo", "España."])]),
        story("car", "España", [-3.7, 40, 3000], ["es"], [pin(MAD, "MADRID")],
              [sc("atril", "El cardenal Tarancón", who=T, fondo="liso"), sc("lista", "La amenaza", at("car2"), who=T, titulo="EXCOMULGADOS", filas=[["Franco", .4], ["Arias Navarro", 1.1], ["Sus ministros", 1.8]])],
              [L("Entonces, el cardenal Tarancón tuvo la carta en sus manos, durante horas.", ["cardenal", "Tarancón", "carta", "horas."], card=title("Una carta en la mano", "Fuente: Público", "CARDENAL TARANCÓN")),
               L("Si echaban al obispo, Franco y sus ministros quedaban fuera de la Iglesia.", ["obispo,", "Franco", "ministros", "fuera"])]),
        story("fin", "España", [-3.7, 40, 3000], ["es"], [pin(MAD, "EL PARDO")],
              [sc("duo", "La marcha atrás", a=F, b=R, na="Franco", nb="Arias Navarro"), sc("sobre58", "La carta", at("fin2"), titulo="EXCOMUNIÓN", no=1)],
              [L("Franco frenó a su propio Gobierno. El obispo se quedó en Bilbao.", ["Franco", "frenó", "obispo", "Bilbao."], card=title("Franco dio marcha atrás", "Fuente: The Objective", "EL PARDO")),
               L("Y la carta nunca se entregó.", ["carta", "nunca", "entregó."])]),
        story("q", "España", [-3.7, 40, 2200], ["es"], [pin(MAD, "MADRID")],
              [sc("duo", "¿Lo sabías?", a=T, b=F, na="Tarancón", nb="Franco")],
              [L("¿Conocías esta historia? Te leo en comentarios.", ["historia?", "comentarios."], card=title("¿La conocías?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "✉️ La Iglesia tuvo lista una carta para excomulgar a Franco. Y casi la entrega.\n\n• En febrero de 1974, en las iglesias de Vizcaya se leyó un texto del obispo de Bilbao, Antonio Añoveros, que pedía respeto para el pueblo vasco\n• El Gobierno de Arias Navarro lo dejó bajo arresto en su casa y preparó un avión para expulsarlo\n• Según Público, el cardenal Tarancón tuvo durante horas una carta de excomunión contra Franco y sus ministros\n• Franco dio marcha atrás y la carta no se entregó\n\n¿Conocías esta historia? 👇\n\nFuentes: Público, The Objective, Real Academia de la Historia. Caricaturas y animaciones: G24.\n#franco #tarancon #bilbao #historiadeespaña #g24",
}
