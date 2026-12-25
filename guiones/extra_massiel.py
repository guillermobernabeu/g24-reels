# «¿Compró Franco Eurovisión?»: Massiel, 1968
# Fuentes (25-12-2026, por el buscador): Wikipedia (Spain in the ESC 1968), The Irish Times, New Statesman
#  Serrat quería cantar en catalán y lo cambiaron por Massiel (29-3-1968); ganó a Cliff Richard 29 a 28; en 2008 un documental de TV habló de compra de votos; no hay pruebas (New Statesman) y Massiel lo negó
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, clip, im, pin, sc, story, title, who

MAD, LON = [-3.70, 40.42], [-0.12, 51.5]
GUION = {
    "name": "extra_massiel",
    "cover_text": ["ESPAÑA, 1968", "¿COMPRÓ FRANCO", "EUROVISIÓN?"],
    "cover_cast": [{"who": "massiel", "x": 310, "gest": "explica"}, {"who": "franco_mayor", "x": 770, "gest": "duda"}],
    "hook": {"cam": [-2, 46, 1700], "drift": [0, 0, 1.2], "countries": ["es", "gb"], "pins": [pin(LON, "LONDRES", 0.4)],
             "media": [sc("concurso", "Eurovisión 1968", who="massiel", canta=True)],
             "lines": [L("España ganó Eurovisión en mil novecientos sesenta y ocho. Y hay quien dice que Franco compró los votos.", ["Eurovisión", "1968.", "Franco", "votos."], "España ganó Eurovisión en 1968. Y hay quien dice que Franco compró los votos.")]},
    "stories": [
        story("ser", "España", [-3.5, 40.2, 2600], ["es"], [],
              [sc("concurso", "Joan Manuel Serrat", who="joan_manuel_serrat"), sc("periodico", "El cambio de cantante", at("ser2"), titulo="SERRAT NO IRÁ", sello="FUERA", tachar=False, sello_t=.9)],
              [L("La canción era para Joan Manuel Serrat. Pero él quería cantarla en catalán.", ["Serrat.", "catalán."], card=title("Serrat se queda fuera", "Fuente: Wikipedia", "MAR 1968")),
               L("El régimen dijo que no y buscó a otra cantante a toda prisa.", ["no", "prisa."])],
              [who("joan_manuel_serrat", at("ser1", "Joan"), "Joan Manuel Serrat", "Cantante", "der", "saluda")]),
        story("mas", "Londres", [-1, 50, 2400], ["gb", "es"], [pin(LON, "LONDRES")],
              [sc("concurso", "Massiel, en Londres", who="massiel", canta=True), sc("concurso", "El marcador final", at("mas2"), who="massiel", marcador=[["España", "es", 29], ["R. Unido", "gb", 28]], text="Por un punto")],
              [L("Fue Massiel, con una semana para prepararse.", ["Massiel,", "semana"], card=title("Massiel gana por un punto", "Fuentes: Wikipedia · The Irish Times", "ABR 1968")),
               L("Y ganó al favorito, el inglés Cliff Richard, por un solo punto.", ["ganó", "Cliff", "Richard,", "1"], "Y ganó al favorito, el inglés Cliff Richard, por 1 solo punto.")],
              [who("massiel", at("mas1", "Massiel"), "Massiel", "Cantante", "der", "brazos", at("mas2"))]),
        story("doc", "Madrid", [-3.7, 40.2, 2800], ["es"], [pin(MAD, "MADRID")],
              [sc("periodico", "El documental de 2008", titulo="¿VOTOS COMPRADOS?", sello="SOSPECHA", tachar=False, sello_t=1.0), sc("pase", "Lo que contó el documental", at("doc1", "Franco"), a="franco_mayor", b="embajador_duke", na="España", nb="Las teles", obj="dolares", fondo="congreso")],
              [L("Cuarenta años después, un documental contó que la tele de Franco había repartido dinero y contratos por Europa.", ["40", "documental", "Franco", "dinero"],
                 "40 años después, un documental contó que la tele de Franco había repartido dinero y contratos por Europa.", title("La sospecha llega 40 años después", "Fuentes: The Irish Times · Wikipedia", "2008"))],
              [who("franco_mayor", at("doc1", "Franco"), "Francisco Franco", "Dictador de España", "der", "duda")]),
        story("pru", "¿Verdad o mito?", [-3.7, 40.2, 2600], ["es"], [],
              [sc("pergamino", "Las pruebas", titulo="PRUEBAS", sub="de la compra de votos", flags=["es"], sellos=[{"text": "NO HAY", "t": 1.5}])],
              [L("Pero nadie ha enseñado pruebas. Y Massiel siempre lo ha negado.", ["pruebas.", "Massiel", "negado."], card=title("Sospechas sí, pruebas no", "Fuente: New Statesman"))],
              [who("massiel", at("pru1", "Massiel"), "Massiel", "Ganadora de 1968", "der", "duda")]),
        story("q", "España", [-3.0, 44, 2000], ["es", "gb"], [],
              [sc("concurso", "Eurovisión 1968", who="massiel", canta=True)],
              [L("¿Tú qué crees? ¿Ganó la canción o ganó Franco? Te leo en comentarios.", ["canción", "Franco?", "comentarios."], card=title("¿Ganó la canción?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🎤 España ganó Eurovisión en 1968. Y hay quien dice que Franco compró los votos.\n\n• La canción era para Serrat, que quería cantarla en catalán\n• Massiel la preparó en una semana y ganó por un punto\n• En 2008, un documental habló de dinero y contratos a cambio de votos\n• Nadie ha enseñado pruebas y Massiel lo niega\n\n¿Ganó la canción o ganó Franco? 👇\n\nFuentes: The Irish Times, New Statesman, Wikipedia. Caricaturas y animaciones: G24.\n#eurovision #massiel #franco #historia #españa #g24",
}
