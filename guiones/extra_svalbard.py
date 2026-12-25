# «Las islas donde puedes vivir sin visado»: Svalbard
# Fuentes (25-12-2026, por el buscador): Wikipedia (Tratado de Svalbard), Snopes, Gateway to Russia, Gobernador de Svalbard
#  tratado de 1920; soberanía noruega; zona sin visados; Barentsburg, unas 400 personas; gatos prohibidos; no hay ley que prohíba morir
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

SVA, OSL, BAR = [16, 78.4], [10.75, 59.91], [14.2, 78.06]
C = "conductora"
GUION = {
    "name": "extra_svalbard",
    "cover_text": ["SVALBARD", "LAS ISLAS", "SIN VISADO"],
    "cover_cast": [{"who": C, "x": 540, "gest": "brazos"}],
    "hook": {"cam": [16, 74, 1500], "drift": [0, 0, 1.12], "countries": ["no"], "pins": [pin(SVA, "SVALBARD", 0.3)],
             "media": [sc("artico", "Svalbard, en el Ártico", flag="no")],
             "lines": [L("En estas islas puede vivir cualquiera, sin visado. Pero no te lleves al gato.", ["cualquiera,", "visado.", "gato."])]},
    "stories": [
        story("tra", "Svalbard", [16, 71, 1500], ["no"], [pin(SVA, "SVALBARD"), pin(OSL, "OSLO", 0.5)],
              [sc("artico", "Cerca del Polo Norte", flag="no", text="Svalbard"), sc("pergamino", "El trato", at("tra2"), titulo="TRATADO DE SVALBARD", sub="Firmado en 1920", flags=["no"], sellos=[{"text": "FIRMADO", "t": 1.6}])],
              [L("Se llama Svalbard, está cerca del Polo Norte, y es de Noruega.", ["Svalbard,", "Polo", "Norte,", "Noruega."], card=title("Islas junto al Polo Norte", "Fuente: Wikipedia", "SVALBARD")),
               L("Pero un tratado de mil novecientos veinte deja trabajar allí a gente de muchos países.", ["1920", "trabajar", "países."], "Pero un tratado de 1920 deja trabajar allí a gente de muchos países.", card=title("Noruega manda, pero comparte", "Fuente: Tratado de Svalbard", "1920"))]),
        story("rus", "Barentsburg", [15, 74, 2100], ["no"], [pin(BAR, "BARENTSBURG")],
              [sc("artico", "Barentsburg, el pueblo ruso", flag="ru", text="Unos 400 vecinos")],
              [L("Por eso hay un pueblo ruso dentro. Vivía del carbón, y le quedan unos cuatrocientos vecinos.", ["ruso", "carbón,", "400"], "Por eso hay un pueblo ruso dentro. Vivía del carbón, y le quedan unos 400 vecinos.", card=title("Un pueblo ruso en Noruega", "Fuente: Gateway to Russia", "BARENTSBURG"))]),
        story("nor", "Svalbard", [16, 73, 1900], ["no"], [pin(SVA, "SVALBARD")],
              [sc("artico", "Osos polares", oso=True, who=C, gest="brazos"), sc("lista", "Las normas", at("nor2"), who=C, titulo="SVALBARD", filas=[["Gatos: prohibidos", .5], ["Mejor, un perro", 1.8]])],
              [L("Si sales del pueblo, tienes que llevar algo para espantar a los osos polares.", ["espantar", "osos", "polares."], card=title("Cuidado con el oso", "Fuentes: Gobernador de Svalbard · Snopes", "NORMAS")),
               L("Y los gatos están prohibidos, para proteger a los animales de allí.", ["gatos", "prohibidos,", "animales"])]),
        story("mor", "Svalbard", [16, 74, 1700], ["no"], [pin(SVA, "SVALBARD")],
              [sc("periodico", "El bulo", titulo="PROHIBIDO MORIR", sello="FALSO", sello_t=2.2)],
              [L("¿Y eso de que está prohibido morirse? Es falso. No hay ninguna ley que lo diga.", ["prohibido", "morirse?", "falso."], card=title("Morirse no está prohibido", "Fuente: Snopes", "FALSO"))]),
        story("q", "Svalbard", [16, 74, 1500], ["no"], [pin(SVA, "SVALBARD")],
              [sc("artico", "¿Te irías?", oso=True)],
              [L("¿Te irías a vivir allí? Te leo en comentarios.", ["vivir", "comentarios."], card=title("¿Te irías?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🐻‍❄️ En estas islas puede vivir cualquiera, sin visado. Pero no te lleves al gato.\n\n• Svalbard es de Noruega, pero un tratado de 1920 deja trabajar allí a gente de muchos países\n• Dentro hay un pueblo ruso, Barentsburg, con unos 400 vecinos\n• Los gatos están prohibidos para proteger a los animales de allí\n• Que esté prohibido morirse es falso\n\nOjo: para llegar se suele pasar por Noruega continental, y ahí sí te pueden pedir visado.\n\n¿Te irías a vivir allí? 👇\n\nFuentes: Wikipedia, Snopes, Gateway to Russia, Gobernador de Svalbard. Animaciones: G24.\n#svalbard #noruega #artico #fronteras #g24",
}
