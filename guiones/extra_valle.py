# «Quién construyó el Valle de los Caídos»
# Fuentes (25-12-2026, por el buscador): Universidad Complutense (Ruiz Casero, 2023), Muy Interesante, elDiario.es, Ara
#  obras de 1940 a 1958, inauguración el 1-04-1959; cruz de 150 m; presos políticos en destacamentos penales (1943-1950) y trabajadores contratados; 33.847 enterrados, 12.419 sin identificar, traslados sin permiso; hoy, Valle de Cuelgamuros
#  Tema serio: las cifras de víctimas no se animan y no hay bromas.
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

CUE, MAD = [-4.16, 40.64], [-3.7, 40.42]
F = "franco_1940"
GUION = {
    "name": "extra_valle",
    "cover_text": ["VALLE DE LOS CAÍDOS", "QUIÉN LO HIZO", "Y QUIÉN ESTÁ DENTRO"],
    "cover_cast": [{"who": F, "x": 540, "gest": "explica"}],
    "hook": {"cam": [-3.6, 39.8, 2700], "drift": [0, 0, 1.12], "countries": ["es"], "pins": [pin(CUE, "CUELGAMUROS", 0.3)],
             "media": [sc("cruz", "Valle de Cuelgamuros", text="150 metros")],
             "lines": [L("La cruz más alta del mundo está en España. Y la levantaron, en parte, presos de la guerra.", ["cruz", "España.", "presos", "guerra."])]},
    "stories": [
        story("obr", "Madrid", [-3.8, 39.8, 3400], ["es"], [pin(CUE, "CUELGAMUROS"), pin(MAD, "MADRID", 0.4)],
              [sc("pergamino", "La orden", titulo="VALLE DE LOS CAÍDOS", sub="Obras desde 1940", flags=["es"], sellos=[{"text": "1940", "t": 1.8}]), sc("cruz", "Casi veinte años de obras", at("obr2"))],
              [L("Franco lo mandó construir en mil novecientos cuarenta, para recordar su victoria.", ["Franco", "1940,", "victoria."], "Franco lo mandó construir en 1940, para recordar su victoria.", card=title("El monumento de Franco", "Fuente: Muy Interesante", "1940")),
               L("Tardó casi veinte años. Trabajaron obreros contratados, y también presos políticos.", ["20", "obreros", "presos", "políticos."], "Tardó casi 20 años. Trabajaron obreros contratados, y también presos políticos.", card=title("Obreros y presos políticos", "Fuente: Universidad Complutense", "1940 – 1958"))]),
        story("den", "Cuelgamuros", [-3.8, 39.8, 3200], ["es"], [pin(CUE, "CUELGAMUROS")],
              [sc("cruz", "Lo que hay debajo")],
              [L("Dentro hay enterradas más de treinta y tres mil personas, de los dos bandos.", ["33.000", "personas,", "2", "bandos."], "Dentro hay enterradas más de 33.000 personas, de los 2 bandos.", card=title("Más de 33.000 personas", "Fuente: elDiario.es", "CUELGAMUROS"))]),
        story("sin", "Cuelgamuros", [-3.8, 39.8, 3000], ["es"], [pin(CUE, "CUELGAMUROS")],
              [sc("periodico", "Sin avisar", titulo="NADIE LES AVISÓ", sello="SIN PERMISO", sello_t=2.4, tachar=False), sc("cruz", "Buscar a un familiar", at("sin2"))],
              [L("A muchos republicanos los llevaron allí sin decírselo a sus familias.", ["republicanos", "sin", "familias."], card=title("Trasladados sin avisar", "Fuentes: elDiario.es · Público", "1959")),
               L("Y todavía hoy, hay nietos buscando a sus abuelos.", ["nietos", "abuelos."], card=title("Nietos que siguen buscando", "Fuente: Ara", "HOY"))]),
        story("hoy", "Cuelgamuros", [-3.8, 39.8, 2800], ["es"], [pin(CUE, "CUELGAMUROS")],
              [sc("cruz", "Valle de Cuelgamuros")],
              [L("Franco estuvo enterrado allí hasta dos mil diecinueve. Hoy se llama Valle de Cuelgamuros.", ["Franco", "2019.", "Cuelgamuros."], "Franco estuvo enterrado allí hasta 2019. Hoy se llama Valle de Cuelgamuros.", card=title("Ya no se llama así", "Fuente: Ley de Memoria Democrática", "HOY"))]),
        story("q", "España", [-3.6, 39.8, 2700], ["es"], [pin(CUE, "CUELGAMUROS")],
              [sc("cruz", "¿Qué harías con él?")],
              [L("¿Qué harías tú con este lugar? Te leo en comentarios.", ["lugar?", "comentarios."], card=title("¿Qué harías con él?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "La cruz más alta del mundo está en España. Y la levantaron, en parte, presos de la guerra.\n\n• Franco mandó construir el Valle de los Caídos en 1940. Trabajaron obreros contratados y presos políticos\n• Dentro hay más de 33.000 personas enterradas, de los dos bandos\n• A muchos republicanos los llevaron allí sin avisar a sus familias, que aún los buscan\n• Franco estuvo allí hasta 2019. Hoy se llama Valle de Cuelgamuros\n\n¿Qué harías tú con este lugar? 👇\n\nFuentes: Universidad Complutense, elDiario.es, Muy Interesante, Ara. Animaciones: G24.\n#cuelgamuros #valledeloscaidos #historiadeespaña #memoria #g24",
}
