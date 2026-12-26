# «Franco anuló los divorcios»
# Fuentes (26-12-2026, por el buscador): BOE (ley de 23-9-1939, vía Derechos.org), Wikipedia, Cahiers de civilisation espagnole contemporaine (Ana Conde)
#  divorcio legal desde 1932; derogado el 23-9-1939, con disposiciones para los divorcios ya dados: a petición de una de las partes quedaban anulados; volvió con la ley de 7-7-1981
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

MAD = [-3.7, 40.4]
F = "franco_1940"
GUION = {
    "name": "extra_divorcio",
    "cover_text": ["ESPAÑA, 1939", "DIVORCIADOS", "Y CASADOS OTRA VEZ"],
    "cover_cast": [{"who": F, "x": 540, "gest": "explica"}],
    "hook": {"cam": [-3.7, 40, 2000], "drift": [0, 0, 1.12], "countries": ["es"], "pins": [pin(MAD, "MADRID", 0.3)],
             "media": [sc("anillos81", "España, 1939", modo="pega")],
             "lines": [L("Te divorcias. Y unos años después llega Franco, y te dice que sigues casada.", ["divorcias.", "Franco,", "sigues", "casada."])]},
    "stories": [
        story("rep", "España", [-3.7, 40, 2900], ["es"], [pin(MAD, "MADRID")],
              [sc("anillos81", "Ley de 1932", modo="rompe", text="Divorcio legal")],
              [L("La República aprobó el divorcio en mil novecientos treinta y dos. Era la primera vez en España.", ["República", "divorcio", "1932.", "primera"], "La República aprobó el divorcio en 1932. Era la primera vez en España.", card=title("Divorcio legal", "Fuente: Wikipedia", "1932"))]),
        story("fra", "España", [-3.7, 40, 2900], ["es"], [pin(MAD, "MADRID")],
              [sc("atril", "Franco", who=F, fondo="liso"), sc("anillos81", "Valía hacia atrás", at("fra2"), modo="pega")],
              [L("Franco lo prohibió en mil novecientos treinta y nueve. Pero no solo los nuevos.", ["Franco", "prohibió", "1939.", "nuevos."], "Franco lo prohibió en 1939. Pero no solo los nuevos.", card=title("También los de antes", "Fuente: BOE", "SEPTIEMBRE DE 1939")),
               L("Si uno de los dos lo pedía, su divorcio ya no contaba. Seguían casados.", ["uno", "pedía,", "divorcio", "casados."])]),
        story("dem", "España", [-3.7, 40, 2900], ["es"], [pin(MAD, "MADRID")],
              [sc("linea78", "La vuelta del divorcio", hitos=[[1932, "Legal", .2], [1939, "Prohibido", .8], [1981, "Legal|otra vez", 1.6]], marca=2)],
              [L("El divorcio no volvió hasta mil novecientos ochenta y uno. Cuarenta y dos años después.", ["divorcio", "1981.", "42", "años"], "El divorcio no volvió hasta 1981. 42 años después.", card=title("42 años sin divorcio", "Fuente: OpenEdition Journals", "JULIO DE 1981"))]),
        story("q", "España", [-3.7, 40, 2200], ["es"], [pin(MAD, "MADRID")],
              [sc("anillos81", "¿Lo sabías?")],
              [L("¿Sabías que se podía anular un divorcio? Te leo en comentarios.", ["anular", "divorcio?", "comentarios."], card=title("¿Lo sabías?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "💍 Te divorcias. Y unos años después llega Franco, y te dice que sigues casada.\n\n• La República aprobó la primera ley del divorcio en 1932\n• Franco la derogó en septiembre de 1939\n• La nueva ley también tocaba los divorcios ya concedidos: si una de las partes lo pedía, quedaban anulados\n• El divorcio no volvió hasta julio de 1981\n\n¿Lo sabías? 👇\n\nFuentes: BOE, Wikipedia, OpenEdition Journals. Caricaturas y animaciones: G24.\n#historiadeespaña #divorcio #franco #curiosidades #g24",
}
