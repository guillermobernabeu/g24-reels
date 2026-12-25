# «Suiza invadió Liechtenstein por error»: 2007, y los 80 que volvieron 81
# Fuentes (25-12-2026, por el buscador): ABC News/AP, War History Online, Wikipedia (Military history of Liechtenstein)
#  marzo de 2007: unos 170 soldados, 2 km, lluvia y de noche, sin munición; ejército disuelto 12-2-1868; 1866: 80 hombres, la leyenda dice que volvieron 81
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

VAD, ZUR = [9.52, 47.14], [8.54, 47.37]
GUION = {
    "name": "extra_liechtenstein",
    "cover_text": ["MARZO DE 2007", "SUIZA INVADE", "LIECHTENSTEIN SIN QUERER"],
    "cover_cast": [{"who": "soldado_suizo", "x": 310, "gest": "duda"}, {"who": "soldado_li", "x": 770, "gest": "brazos"}],
    "hook": {"cam": [9.2, 47.6, 3600], "drift": [0, 0, 1.15], "countries": ["ch", "li"], "pins": [pin(VAD, "LIECHTENSTEIN", 0.5)],
             "media": [sc("noche", "Suiza, de noche", text="Marzo de 2007")],
             "lines": [L("Suiza invadió un país sin querer. Y allí nadie se enteró.", ["Suiza", "querer.", "nadie", "enteró."])]},
    "stories": [
        story("inv", "Liechtenstein", [9.4, 47.3, 2600], ["ch", "li"], [pin(VAD, "LIECHTENSTEIN")],
              [sc("noche", "Una noche de lluvia", text="170 soldados"), sc("noche", "Dos kilómetros de más", at("inv2"), who="soldado_suizo", text="Al otro lado")],
              [L("Marzo de dos mil siete. Ciento setenta soldados suizos hacen prácticas de noche, y llueve a mares.", ["2007.", "170", "soldados", "noche,"], "Marzo de 2007. 170 soldados suizos hacen prácticas de noche, y llueve a mares.",
                 title("170 soldados se equivocan de camino", "Fuentes: ABC News · War History Online", "MAR 2007")),
               L("Se equivocan de camino y se meten dos kilómetros en Liechtenstein, con los fusiles y sin balas.", ["camino", "2", "Liechtenstein,", "balas."], "Se equivocan de camino y se meten 2 kilómetros en Liechtenstein, con los fusiles y sin balas.")],
              [who("soldado_suizo", at("inv2", "equivocan"), "Los soldados suizos", "Marzo de 2007", "der", "duda")]),
        story("per", "Vaduz", [9.4, 47.3, 2300], ["ch", "li"], [pin(VAD, "VADUZ")],
              [sc("duo", "Las disculpas", a="soldado_suizo", b="directivo_tv", na="Suiza", nb="Liechtenstein", fondo="congreso")],
              [L("Suiza llamó para pedir perdón. Y Liechtenstein contestó que ni se había dado cuenta.", ["Suiza", "perdón.", "Liechtenstein", "cuenta."], card=title("«No nos habíamos enterado»", "Fuente: ABC News", "MAR 2007"))]),
        story("eje", "Liechtenstein", [10, 47, 3000], ["li", "at", "ch"], [pin(VAD, "LIECHTENSTEIN")],
              [sc("pergamino", "El adiós al ejército", titulo="SIN EJÉRCITO", sub="Desde febrero de 1868", flags=["li"], sellos=[{"text": "SUPRIMIDO", "t": 1.2}]), sc("duo", "La última guerra", at("eje2"), a="soldado_li", b="granjero_it", na="Se fueron 80", nb="Volvieron 81", fondo="nieve")],
              [L("Normal. No tiene ejército desde mil ochocientos sesenta y ocho.", ["ejército", "1868."], "Normal. No tiene ejército desde 1868.", title("Fueron 80 y volvieron 81", "Fuente: Wikipedia", "1866 – 1868")),
               L("En su última guerra mandó a ochenta hombres. Cuenta la leyenda que volvieron ochenta y uno, porque hicieron un amigo.", ["80", "leyenda", "81,", "amigo."], "En su última guerra mandó a 80 hombres. Cuenta la leyenda que volvieron 81, porque hicieron un amigo.")],
              [who("soldado_li", at("eje2", "última"), "El ejército de Liechtenstein", "1866", "der", "saluda")]),
        story("q", "Liechtenstein", [9.4, 47.6, 3400], ["ch", "li"], [pin(VAD, "LIECHTENSTEIN")],
              [sc("noche", "Suiza, de noche", who="soldado_suizo")],
              [L("¿Dónde has acabado tú por equivocarte de camino? Te leo en comentarios.", ["equivocarte", "camino?", "comentarios."], card=title("¿Y tú, dónde has acabado?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🇱🇮 Suiza invadió un país sin querer. Y allí nadie se enteró.\n\n• En marzo de 2007, unos 170 soldados suizos se perdieron de noche y con lluvia\n• Se metieron 2 km en Liechtenstein, sin munición\n• Suiza pidió perdón y Liechtenstein contestó que no se había dado cuenta\n• No tiene ejército desde 1868. En su última guerra fueron 80 y, según la leyenda, volvieron 81\n\n¿Dónde has acabado tú por equivocarte de camino? 👇\n\nFuentes: ABC News, War History Online, Wikipedia. Animaciones: G24.\n#suiza #liechtenstein #historia #curiosidades #g24",
}
