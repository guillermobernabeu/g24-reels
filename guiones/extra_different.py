# «Spain is different no lo inventó Fraga»
# Fuentes (25-12-2026, por el buscador): Público (con el historiador Sasha D. Pack), Barcelona Metropolitan, Universidad de Murcia, La Marea, Museo Reina Sofía
#  se atribuye a Fraga (ministro 1962-1969); carteles de Rafael Calleja ya en 1932-1933 según una investigación; usado en la España de los cuarenta con Luis Bolín; Fraga lo recuperó, según La Marea y el Reina Sofía, en 1964
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

MAD = [-3.7, 40.42]
G, B, F = "fraga_traje", "luis_bolin", "franco_mayor"
GUION = {
    "name": "extra_different",
    "cover_text": ["ESPAÑA", "SPAIN IS DIFFERENT", "NO LO INVENTÓ FRAGA"],
    "cover_cast": [{"who": G, "x": 540, "gest": "duda"}],
    "hook": {"cam": [-3.7, 39.6, 2400], "drift": [0, 0, 1.12], "countries": ["es"], "pins": [pin(MAD, "ESPAÑA", 0.3)],
             "media": [sc("cartel", "El lema más famoso", who=G)],
             "lines": [L("Todos creen que «Spain is different» lo inventó Fraga. Y no.", ["Todos", "different»", "Fraga.", "no."])]},
    "stories": [
        story("fra", "España", [-3.7, 39.4, 3000], ["es"], [pin(MAD, "MADRID")],
              [sc("duo", "Los años del turismo", a=F, b=G, na="Franco", nb="Manuel Fraga"), sc("benidorm", "Llegan los turistas", at("fra2"))],
              [L("Manuel Fraga era el ministro de Turismo de Franco, en los años sesenta.", ["Fraga", "Turismo", "Franco,", "60."], "Manuel Fraga era el ministro de Turismo de Franco, en los años 60.", card=title("El ministro del turismo", "Fuente: Público", "1962 – 1969")),
               L("España se llenó de turistas, y la frase se quedó pegada a él.", ["turistas,", "frase", "pegada"])]),
        story("car", "España", [-3.7, 39.4, 3300], ["es"], [pin(MAD, "MADRID")],
              [sc("cartel", "Carteles de los años treinta", ano="1932"), sc("cartel", "Luis Bolín", at("car2"), who=B, ano="Años 40")],
              [L("Pero la frase es más vieja. Ya salía en unos carteles de mil novecientos treinta y dos.", ["vieja.", "carteles", "1932."], "Pero la frase es más vieja. Ya salía en unos carteles de 1932.", card=title("Treinta años antes", "Fuente: Barcelona Metropolitan", "1932")),
               L("Era la República. Y después de la guerra, la dictadura siguió usándola.", ["República.", "guerra,", "dictadura", "usándola."])]),
        story("rec", "España", [-3.7, 39.4, 2900], ["es"], [pin(MAD, "MADRID")],
              [sc("cartel", "Fraga la recupera", who=G, ano="1964")],
              [L("O sea, que Fraga no la inventó. Como mucho, la volvió a poner de moda.", ["Fraga", "no", "inventó.", "moda."], card=title("La puso de moda", "Fuentes: La Marea · Reina Sofía", "1964"))]),
        story("q", "España", [-3.7, 39.6, 2400], ["es"], [pin(MAD, "ESPAÑA")],
              [sc("cartel", "¿Sigue valiendo?", who="conductora")],
              [L("¿Tú crees que España es diferente? Te leo en comentarios.", ["España", "diferente?", "comentarios."], card=title("¿Es diferente?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🌞 Todos creen que «Spain is different» lo inventó Fraga. Y no.\n\n• Manuel Fraga fue ministro de Información y Turismo de Franco entre 1962 y 1969\n• Pero la frase ya aparecía en unos carteles de 1932, en plena República, según una investigación\n• La dictadura la usó después de la guerra, y Fraga la recuperó en los 60\n\n¿Tú crees que España es diferente? 👇\n\nFuentes: Público, Barcelona Metropolitan, La Marea, Museo Reina Sofía. Caricaturas y animaciones: G24.\n#spainisdifferent #turismo #fraga #historia #g24",
}
