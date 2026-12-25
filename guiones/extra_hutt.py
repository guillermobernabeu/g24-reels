# «El granjero que se hizo príncipe por el trigo»: Hutt River, 1970-2020
# Fuentes (25-12-2026, por el buscador): CNN, Atlas Obscura, Wikipedia, Gobierno de Australia Occidental (inHerit)
#  21-04-1970; cuota de unas 40 ha para una cosecha de unas 4.000; en 1977 declaró la guerra unos días por los impuestos; fin el 3-08-2020 por la pandemia y la deuda con Hacienda; nunca reconocido
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

HUT, PER, CAN = [114.47, -28.09], [115.86, -31.95], [149.13, -35.28]
A, R = "casley", "casley_rey"
GUION = {
    "name": "extra_hutt",
    "cover_text": ["AUSTRALIA, 1970", "SE HIZO PRÍNCIPE", "POR UNA COSECHA DE TRIGO"],
    "cover_cast": [{"who": R, "x": 540, "gest": "brazos"}],
    "hook": {"cam": [127, -26, 1800], "drift": [0, 0, 1.12], "countries": ["au"], "pins": [pin(HUT, "HUTT RIVER", 0.3)],
             "media": [sc("trigal", "Hutt River", who=R, flag=True)],
             "lines": [L("Un granjero se enfadó por el trigo, y convirtió su granja en un país.", ["granjero", "trigo,", "granja", "país."])]},
    "stories": [
        story("cuo", "Australia", [121, -28, 2000], ["au"], [pin(HUT, "HUTT RIVER"), pin(PER, "PERTH", 0.5)],
              [sc("trigal", "La granja de Casley", who=A), sc("trigal", "El límite", at("cuo2"), who=A, tope=True, gest="duda")],
              [L("Fue en Australia, en mil novecientos setenta. El granjero se llamaba Leonard Casley y tenía la cosecha lista.", ["Australia,", "1970.", "cosecha"], "Fue en Australia, en 1970. El granjero se llamaba Leonard Casley y tenía la cosecha lista.", card=title("Una granja enorme", "Fuente: Wikipedia", "1970")),
               L("Pero el gobierno le puso un límite: solo podía vender una parte muy pequeña.", ["gobierno", "límite:", "pequeña."], card=title("Solo una parte del trigo", "Fuente: Wikipedia", "LA CUOTA"))]),
        story("pai", "Hutt River", [122, -28, 2100], ["au"], [pin(HUT, "HUTT RIVER")],
              [sc("trigal", "El príncipe Leonard", who=R, flag=True, text="Independencia"), sc("pergamino", "Declaración de guerra", at("pai2"), titulo="GUERRA", sub="A Australia, 1977", flags=["au"], sellos=[{"text": "UNOS DÍAS", "t": 2}])],
              [L("Así que se declaró independiente, y se nombró a sí mismo príncipe.", ["independiente,", "príncipe."], card=title("Príncipe de su granja", "Fuente: CNN", "ABRIL 1970")),
               L("Cuando le reclamaron impuestos, le declaró la guerra a Australia. Duró unos días.", ["impuestos,", "guerra", "días,"], "Cuando le reclamaron impuestos, le declaró la guerra a Australia. Duró unos días.", card=title("Una guerra por los impuestos", "Fuente: Atlas Obscura", "1977"))]),
        story("fin", "Hutt River", [121, -28, 2100], ["au"], [pin(HUT, "HUTT RIVER")],
              [sc("trigal", "Cincuenta años", who=R, flag=True, text="Sin que nadie lo reconociera"), sc("periodico", "Agosto de 2020", at("fin2"), titulo="ADIÓS AL PAÍS", sello="AGOSTO 2020", sello_t=1.8, tachar=False)],
              [L("Ningún país lo reconoció. Pero aguantó cincuenta años, y hasta tuvo turistas.", ["país", "50", "turistas."], "Ningún país lo reconoció. Pero aguantó 50 años, y hasta tuvo turistas.", card=title("50 años de principado", "Fuente: CNN", "1970 – 2020")),
               L("Lo cerraron en dos mil veinte, por la pandemia y por una deuda enorme con Hacienda.", ["2020,", "pandemia", "deuda", "Hacienda."], "Lo cerraron en 2020, por la pandemia y por una deuda enorme con Hacienda.", card=title("Ganó Hacienda", "Fuente: CNN", "AGOSTO 2020"))]),
        story("q", "Hutt River", [127, -26, 1900], ["au"], [pin(HUT, "HUTT RIVER")],
              [sc("trigal", "Hutt River", who=R, flag=True)],
              [L("¿Cómo llamarías a tu país? Te leo en comentarios.", ["país?", "comentarios."], card=title("¿Cómo llamarías a tu país?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "👑 Un granjero se enfadó por el trigo, y convirtió su granja en un país.\n\n• Fue en Australia, en 1970: a Leonard Casley solo le dejaban vender una parte pequeña de su cosecha\n• Se declaró independiente y se nombró príncipe de Hutt River\n• En 1977 le declaró la guerra a Australia por los impuestos. Duró unos días\n• Ningún país lo reconoció. Cerró en agosto de 2020, por la pandemia y una deuda con Hacienda\n\n¿Cómo llamarías a tu país? 👇\n\nFuentes: CNN, Atlas Obscura, Wikipedia. Caricaturas y animaciones: G24.\n#australia #huttriver #micronaciones #curiosidades #g24",
}
