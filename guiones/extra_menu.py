# «Lo que comía Franco el día sin carne»: 29 de mayo de 1939
# Fuentes (25-12-2026, por el buscador): Público, The Telegraph (vía History News Network), Ara (hambruna, M. Á. del Arco), elDiario.es
#  menús guardados por la familia de Carlos Palacios, guardia civil y taquígrafo; el 29-5-1939 ponía «día sin carne» y hubo fabada, merluza, quesos y fruta; racionamiento desde dos semanas antes; estimación de 200.000 muertos por hambre 1939-1942
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

MAD = [-3.7, 40.42]
F, G, V = "franco_1940", "guardia_civil", "pensionista"
GUION = {
    "name": "extra_menu",
    "cover_text": ["ESPAÑA, 1939", "EL MENÚ DE FRANCO", "EL DÍA SIN CARNE"],
    "cover_cast": [{"who": F, "x": 540, "gest": "explica"}],
    "hook": {"cam": [-3.7, 39.6, 2400], "drift": [0, 0, 1.12], "countries": ["es"], "pins": [pin(MAD, "MADRID", 0.3)],
             "media": [sc("mesa", "La mesa de Franco", who=F, titulo="DÍA SIN CARNE")],
             "lines": [L("Era el día sin carne, y a Franco le pusieron fabada.", ["día", "sin", "carne,", "Franco", "fabada."])]},
    "stories": [
        story("men", "España", [-3.7, 39.4, 2900], ["es"], [pin(MAD, "MADRID")],
              [sc("mesa", "29 de mayo de 1939", who=F, titulo="DÍA SIN CARNE", text="29 de mayo de 1939"), sc("lista", "La comida de ese día", at("men2"), who=F, titulo="EL MENÚ", filas=[["Fabada", .5], ["Merluza", 1.5], ["Quesos y fruta", 2.7]])],
              [L("Mayo de mil novecientos treinta y nueve. La guerra ha acabado hace menos de dos meses.", ["1939.", "guerra", "2", "meses."], "Mayo de 1939. La guerra ha acabado hace menos de 2 meses.", card=title("El menú del 29 de mayo", "Fuente: Público", "MAYO 1939")),
               L("De primero, fabada. De segundo, merluza. Y luego, quesos y fruta.", ["fabada.", "merluza.", "quesos", "fruta."])]),
        story("cal", "España", [-3.7, 39.4, 3100], ["es"], [pin(MAD, "MADRID")],
              [sc("cartilla", "Mientras tanto, en la calle"), sc("periodico", "Los años del hambre", at("cal2"), titulo="SIN PAN", sello="HAMBRE", sello_t=1.6, tachar=False)],
              [L("Dos semanas antes, su gobierno había puesto la cartilla de racionamiento.", ["2", "semanas", "cartilla", "racionamiento."], "2 semanas antes, su gobierno había puesto la cartilla de racionamiento.", card=title("Cupones para comer", "Fuente: Público", "MAYO 1939")),
               L("La gente comía con cupones, y muchos ni eso. Aquellos años, miles de personas murieron de hambre.", ["cupones,", "miles", "hambre."], card=title("Los años del hambre", "Fuentes: Ara · M. Á. del Arco", "1939 – 1942"))]),
        story("pap", "España", [-3.7, 39.4, 2800], ["es"], [pin(MAD, "MADRID")],
              [sc("duo", "Quién guardó los menús", a=F, b=G, na="Franco", nb="Su taquígrafo"), sc("pergamino", "Los menús, al Ministerio", at("pap2"), titulo="LOS MENÚS", sub="Ministerio de Cultura", flags=["es"], sellos=[{"text": "ENTREGADO", "t": 1.6}])],
              [L("Lo sabemos porque un guardia civil que trabajaba con él, guardó los menús.", ["guardia", "civil", "guardó", "menús."], card=title("Un guardia guardó los papeles", "Fuente: Público", "EL TAQUÍGRAFO")),
               L("Su familia los entregó al Ministerio de Cultura, setenta años después.", ["familia", "Cultura,", "70"], "Su familia los entregó al Ministerio de Cultura, 70 años después.")]),
        story("q", "España", [-3.7, 39.6, 2400], ["es"], [pin(MAD, "MADRID")],
              [sc("lista", "¿Y en tu casa?", who=V, titulo="LA POSGUERRA", filas=[["¿Qué se comía?", .4], ["¿Quién te lo contó?", 1.3]])],
              [L("¿Qué comían tus abuelos en la posguerra? Te leo en comentarios.", ["abuelos", "posguerra?", "comentarios."], card=title("¿Qué comían los tuyos?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🍲 Era el día sin carne, y a Franco le pusieron fabada.\n\n• 29 de mayo de 1939: el menú decía «día sin carne» y hubo fabada, merluza, quesos y fruta\n• Dos semanas antes, su gobierno había puesto la cartilla de racionamiento\n• En los años del hambre murieron miles de personas\n• Los menús los guardó un guardia civil que era su taquígrafo\n\n¿Qué comían tus abuelos en la posguerra? 👇\n\nFuentes: Público, The Telegraph, Ara. Caricaturas y animaciones: G24.\n#franco #posguerra #historiadeespaña #racionamiento #g24",
}
