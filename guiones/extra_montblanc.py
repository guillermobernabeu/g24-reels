# «¿De quién es la cima del Mont Blanc?»
# Fuentes (26-12-2026, por el buscador): The Connexion, The Local, Wikipedia
#  Tratado de Turín, 24-3-1860; mapa sardo por la cresta; mapa francés cinco años después con la cima entera; unas 65 ha en disputa; 2015 mojón movido 150 m; 2020 zona protegida de Macron
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

MB = [6.865, 45.833]
I, F = "granjero_it", "gendarme_ma"
GUION = {
    "name": "extra_montblanc",
    "cover_text": ["FRANCIA CONTRA ITALIA", "¿DE QUIÉN ES", "LA CIMA DEL MONT BLANC?"],
    "cover_cast": [{"who": "garibaldi", "x": 540, "gest": "duda"}],
    "hook": {"cam": [6.8, 45.5, 1900], "drift": [0, 0, 1.12], "countries": ["fr", "it"], "pins": [pin(MB, "MONT BLANC", 0.3)],
             "media": [sc("cima68", "Mont Blanc", quien=1)],
             "lines": [L("Francia e Italia no se ponen de acuerdo en quién tiene la cima del Mont Blanc.", ["Francia", "Italia", "cima", "Mont", "Blanc."])]},
    "stories": [
        story("que", "Los Alpes", [6.8, 45.5, 2300], ["fr", "it"], [pin(MB, "MONT BLANC")],
              [sc("cima68", "Más de 4.800 metros", raya="dos", text="Dos mapas, dos fronteras")],
              [L("Es la montaña más alta de los Alpes. Y cada país tiene su propio mapa.", ["alta", "Alpes.", "mapa."], card=title("Dos mapas distintos", "Fuente: The Connexion", "LOS ALPES"))]),
        story("map", "Los Alpes", [6.8, 45.5, 2300], ["fr", "it"], [pin(MB, "MONT BLANC")],
              [sc("cima68", "Según Italia", raya="cima", text="Mitad y mitad"), sc("cima68", "Según Francia", at("map2"), raya="abajo", text="Toda francesa")],
              [L("Para Italia, la frontera pasa justo por la cima: mitad para cada uno.", ["Italia,", "justo", "cima:", "mitad"], card=title("Uno dice mitad…", "Fuente: The Connexion", "TRATADO DE 1860")),
               L("Para Francia, la raya se desvía, y la cima es toda suya.", ["Francia,", "desvía,", "toda", "suya."])]),
        story("moj", "Los Alpes", [6.8, 45.5, 2300], ["fr", "it"], [pin(MB, "MONT BLANC")],
              [sc("periodico", "2015", titulo="EL MOJÓN SE HA MOVIDO", tachar=0, sello="150 METROS", sello_t=1.6)],
              [L("Llevan así desde el siglo diecinueve. En dos mil quince, Italia se enfadó por un mojón movido ciento cincuenta metros.", ["XIX.", "2015,", "Italia", "mojón", "150", "metros."], "Llevan así desde el siglo XIX. En 2015, Italia se enfadó por un mojón movido 150 metros.", card=title("El mojón que se movió", "Fuente: The Local", "VERANO DE 2015"))]),
        story("q", "Los Alpes", [6.8, 45.5, 1900], ["fr", "it"], [pin(MB, "MONT BLANC")],
              [sc("cima68", "¿Para quién?", quien=1)],
              [L("¿Tú cómo la repartirías? Te leo en comentarios.", ["repartirías?", "comentarios."], card=title("¿Cómo la repartirías?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🏔️ Francia e Italia no se ponen de acuerdo en quién tiene la cima del Mont Blanc.\n\n• El Tratado de Turín (1860) entregó Saboya a Francia, con un mapa que cada país interpreta a su manera\n• Para Italia, la frontera pasa por la misma cima\n• Para Francia, la cima es entera francesa\n• En 2015 Italia protestó porque se movió un mojón unos 150 metros\n\n¿Tú cómo la repartirías? 👇\n\nFuentes: The Connexion, The Local, Wikipedia. Caricaturas y animaciones: G24.\n#montblanc #francia #italia #fronteras #g24",
}
