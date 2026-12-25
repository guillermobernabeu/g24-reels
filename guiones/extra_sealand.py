# «El país que cabe en una plataforma»: Sealand
# Fuentes (25-12-2026, por el buscador): Wikipedia (Principality of Sealand, Paddy Roy Bates), NPR, Público, History on the Net
#  fuerte británico de la II Guerra Mundial; Bates lo ocupa en septiembre de 1967; 1968, un tribunal británico dice que está fuera de sus aguas; 1978, Achenbach manda un grupo, toman de rehén a Michael y Bates lo recupera; ningún país lo reconoce
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

SEA = [1.48, 51.895]
GUION = {
    "name": "extra_sealand",
    "cover_text": ["MAR DEL NORTE", "EL PAÍS QUE CABE", "EN UNA PLATAFORMA"],
    "cover_cast": [{"who": "roy_bates", "x": 540, "gest": "brazos"}],
    "hook": {"cam": [1.0, 52.0, 2400], "drift": [0, 0, 1.25], "countries": ["gb"], "pins": [pin(SEA, "SEALAND", 0.4)],
             "media": [sc("plataforma", "Sealand, mar del Norte")],
             "lines": [L("Esta plataforma en medio del mar dice que es un país. Tiene bandera, moneda y hasta príncipe.", ["plataforma", "país.", "bandera,", "príncipe."])]},
    "stories": [
        story("roy", "Mar del Norte", [1.2, 51.9, 4600], ["gb"], [pin(SEA, "SEALAND")],
              [sc("plataforma", "Un fuerte de la guerra", text="Segunda Guerra Mundial"), sc("plataforma", "Roy Bates, 1967", at("roy2"), who="roy_bates")],
              [L("Era un viejo fuerte británico de la Segunda Guerra Mundial, abandonado.", ["fuerte", "británico", "abandonado."], card=title("Un fuerte abandonado, un país nuevo", "Fuentes: Wikipedia · NPR", "SEP 1967")),
               L("En mil novecientos sesenta y siete, Roy Bates lo ocupó y se proclamó príncipe.", ["1967,", "Roy", "Bates", "príncipe."], "En 1967, Roy Bates lo ocupó y se proclamó príncipe.")],
              [who("roy_bates", at("roy2", "Roy"), "Roy Bates", "Príncipe de Sealand", "der", "brazos")]),
        story("jui", "Reino Unido", [0.5, 52.2, 2800], ["gb"], [pin(SEA, "SEALAND")],
              [sc("pergamino", "Lo que dijo el juez", titulo="LA SENTENCIA", sub="Reino Unido, 1968", flags=["gb"], sellos=[{"text": "NO ES NUESTRO", "t": 2.0}])],
              [L("Los británicos lo llevaron a juicio. Y el juez dijo que aquello estaba fuera de sus aguas.", ["juicio.", "juez", "fuera", "aguas."], card=title("El juez: «No son nuestras aguas»", "Fuente: Público", "1968"))]),
        story("ata", "Mar del Norte", [2.6, 52.2, 2600], ["gb", "de", "nl"], [pin(SEA, "SEALAND")],
              [sc("periodico", "El ataque de 1978", titulo="ATACAN SEALAND", sello="REHÉN", tachar=False, sello_t=1.8), sc("plataforma", "El contraataque", at("ata2"), heli=True, who="roy_bates")],
              [L("En mil novecientos setenta y ocho, unos hombres la asaltaron y se llevaron a su hijo de rehén.", ["1978,", "asaltaron", "hijo", "rehén."], "En 1978, unos hombres la asaltaron y se llevaron a su hijo de rehén.", title("Asalto al país más pequeño", "Fuentes: Wikipedia · Público", "AGO 1978")),
               L("Bates volvió de madrugada y la recuperó.", ["Bates", "madrugada", "recuperó."])],
              [who("roy_bates", at("ata2", "Bates"), "Roy Bates", "Príncipe de Sealand", "der", "senala")]),
        story("hoy", "Sealand", [1.4, 51.9, 5200], ["gb"], [pin(SEA, "SEALAND")],
              [sc("plataforma", "Sealand, hoy", text="Reconocido por: nadie")],
              [L("Ningún país lo reconoce. Pero ahí sigue, y ahora manda su hijo.", ["Ningún", "reconoce.", "sigue,", "hijo."], card=title("Ningún país lo reconoce", "Fuente: Wikipedia", "HOY"))]),
        story("q", "Sealand", [1.0, 52.0, 2800], ["gb"], [pin(SEA, "SEALAND")],
              [sc("plataforma", "Sealand, mar del Norte", who="roy_bates")],
              [L("¿Es un país o una broma? Te leo en comentarios.", ["país", "broma?", "comentarios."], card=title("¿País o broma?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🏴 Una plataforma en medio del mar dice que es un país. Tiene bandera, moneda y príncipe.\n\n• Era un fuerte británico de la Segunda Guerra Mundial\n• 1967: Roy Bates lo ocupa y se proclama príncipe\n• 1968: un juez británico dice que está fuera de sus aguas\n• 1978: lo asaltan, toman a su hijo de rehén y Bates lo recupera\n• Ningún país lo reconoce\n\n¿País o broma? 👇\n\nFuentes: Wikipedia, NPR, Público. Caricaturas y animaciones: G24.\n#sealand #fronteras #curiosidades #historia #g24",
}
