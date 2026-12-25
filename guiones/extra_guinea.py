# «El país africano que fue español»: Guinea Ecuatorial
# Fuentes (25-12-2026, por el buscador): Diario de León, El Debate, Fundación March (materia reservada desde el 30-1-1971), Tufts, Wikipedia
#  Tratados de 1777-1778; independencia 12-10-1968 (Fraga y Macías); marzo de 1969, salida de la mayoría de españoles; 3-8-1979 golpe de Obiang
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, clip, im, pin, sc, story, title, who

MAL = [8.78, 3.75]
GUION = {
    "name": "extra_guinea",
    "cover_text": ["HASTA 1968", "EL PAÍS AFRICANO", "QUE FUE ESPAÑOL"],
    "cover_cast": [{"who": "fraga_traje", "x": 310, "gest": "explica"}, {"who": "francisco_macias", "x": 770, "gest": "duda"}],
    "hook": {"cam": [6, 10, 1300], "drift": [0, 0, 1.25], "countries": ["es", "gq"], "pins": [pin(MAL, "MALABO", 0.4)],
             "media": [sc("malabo", "Malabo, la capital")],
             "lines": [L("En el centro de África hay un país que habla español. Porque hace menos de sesenta años era de España.", ["África", "español.", "España."],
                         "En el centro de África hay un país que habla español. Porque hace menos de 60 años era de España.")]},
    "stories": [
        story("don", "Guinea Ecuatorial", [9.6, 2.6, 4200], ["gq"], [pin(MAL, "MALABO")],
              [sc("cacao", "Cacao de Guinea")],
              [L("Es Guinea Ecuatorial. Portugal se la cedió a España en el siglo dieciocho.", ["Guinea", "Ecuatorial.", "Portugal"], "Es Guinea Ecuatorial. Portugal se la cedió a España en el siglo XVIII.", title("Guinea Ecuatorial, colonia española", "Fuentes: Diario de León · Wikipedia", "1778")),
               L("De allí llegaban el cacao y la madera.", ["cacao", "madera."])]),
        story("ind", "Malabo", [9.2, 3.0, 3600], ["gq"], [pin(MAL, "MALABO")],
              [im("fraga_guinea.jpg", "Fraga firma la independencia")],
              [L("El doce de octubre de mil novecientos sesenta y ocho, el ministro Manuel Fraga fue a firmar la independencia.", ["12", "1968,", "Fraga", "independencia."],
                 "El 12 de octubre de 1968, el ministro Manuel Fraga fue a firmar la independencia.", title("España firma la independencia", "Fuente: Diario de León", "12 OCT 1968"))],
              [who("fraga_traje", at("ind1", "Manuel"), "Manuel Fraga", "Ministro de Franco", "der", "explica")]),
        story("mac", "Guinea Ecuatorial", [9.6, 2.6, 4200], ["gq"], [pin(MAL, "MALABO")],
              [sc("atril", "Francisco Macías", who="francisco_macias", fondo="gq"), sc("barcos", "La salida de los españoles", at("mac2"))],
              [L("El primer presidente, Francisco Macías, se convirtió en un dictador muy violento.", ["Macías,", "dictador", "violento."], card=title("De la independencia a la dictadura", "Fuentes: Tufts · El Debate", "1969")),
               L("En pocos meses huyeron casi todos los españoles.", ["huyeron", "españoles."])],
              [who("francisco_macias", at("mac1", "Francisco"), "Francisco Macías", "Presidente de 1968 a 1979", "der", "senala")]),
        story("cen", "Madrid", [-3.7, 40.0, 2800], ["es"], [pin([-3.7, 40.42], "MADRID")],
              [sc("periodico", "Prensa española", titulo="¿QUÉ PASA EN GUINEA?", sello="MATERIA RESERVADA")],
              [L("Y en España no se podía contar. Franco lo declaró secreto oficial.", ["no", "Franco", "secreto"], card=title("Prohibido hablar de Guinea", "Fuente: Fundación Juan March", "1971"))],
              [who("franco_mayor", at("cen1", "Franco"), "Francisco Franco", "Dictador de España", "der", "quieto")]),
        story("hoy", "Guinea Ecuatorial", [9.6, 2.6, 4200], ["gq"], [pin(MAL, "MALABO")],
              [sc("atril", "Teodoro Obiang", who="teodoro_obiang", fondo="gq")],
              [L("En mil novecientos setenta y nueve, su sobrino Teodoro Obiang lo derrocó. Y sigue mandando hoy.", ["1979,", "Obiang", "hoy."], "En 1979, su sobrino Teodoro Obiang lo derrocó. Y sigue mandando hoy.", title("El presidente que más dura del mundo", "Fuentes: El Comercio · Wikipedia", "1979 – HOY"))],
              [who("teodoro_obiang", at("hoy1", "Teodoro"), "Teodoro Obiang", "Presidente desde 1979", "der", "saluda")]),
        story("q", "Guinea Ecuatorial", [6, 14, 1300], ["es", "gq"], [pin(MAL, "MALABO")],
              [sc("duo", "Dos países, un idioma", a="fraga_traje", b="francisco_macias", na="España", nb="Guinea", fondo="sol")],
              [L("¿Te contaron esto en el colegio? Te leo en comentarios.", ["colegio?", "comentarios."], card=title("¿Te lo contaron en clase?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🇬🇶🇪🇸 En el centro de África hay un país que habla español. Porque hasta 1968 era de España.\n\n• Portugal se lo cedió a España en el siglo XVIII\n• 12 de octubre de 1968: independencia\n• Macías se convirtió en dictador y huyeron casi todos los españoles\n• Franco declaró el tema secreto oficial\n• Obiang gobierna desde 1979\n\n¿Te lo contaron en el colegio? 👇\n\nFuentes: Fundación Juan March, El Debate, Tufts University, Diario de León. Caricaturas y animaciones: G24. Fotos (Wikimedia Commons): @CRED@.\n#guineaecuatorial #historia #españa #africa #franco #g24",
}
