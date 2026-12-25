# «El supermercado de Franco»: la Operación Supermercado
# Fuentes (25-12-2026, por el buscador): Público, Valencia Bonita, Universitat de Barcelona (Revista de Historia Industrial), Emprendedores
#  viaje de industriales a EE. UU. en 1956; primeros autoservicios en 1957 (Madrid o Valencia, se discute); red pública desde 1958 (San Sebastián); una docena en 1959; Caprabo, 11-07-1959
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

MAD, SS, BCN, WAS = [-3.7, 40.42], [-1.98, 43.32], [2.17, 41.38], [-77.04, 38.9]
C, F = "conductora", "franco_mayor"
GUION = {
    "name": "extra_super",
    "cover_text": ["ESPAÑA, 1957", "EL SÚPER", "LO TRAJO EL ESTADO"],
    "cover_cast": [{"who": F, "x": 300, "gest": "explica"}, {"who": C, "x": 780, "gest": "brazos"}],
    "hook": {"cam": [-3.4, 39.8, 2400], "drift": [0, 0, 1.12], "countries": ["es"], "pins": [pin(MAD, "MADRID", 0.3)],
             "media": [sc("super", "Un invento de fuera", who=C)],
             "lines": [L("Los primeros supermercados de España los trajo el gobierno de Franco, copiados de Estados Unidos.", ["supermercados", "Franco,", "copiados", "Estados", "Unidos."])]},
    "stories": [
        story("eeu", "España", [-3, 39.8, 2300], ["es"], [pin(MAD, "MADRID")],
              [sc("lista", "La tienda de antes", who="chulapo", titulo="EN LA TIENDA", filas=[["Haces cola", .5], ["Pides", 1.4], ["Te despachan", 2.2]]), sc("super", "El modelo americano", at("eeu2"), who="escolar_us", text="Estados Unidos")],
              [L("Antes ibas a la tienda, hacías cola y te lo daban todo desde el mostrador.", ["tienda,", "cola", "mostrador."], card=title("Todo, desde el mostrador", "Fuente: Público", "ANTES")),
               L("En mil novecientos cincuenta y seis, un grupo de españoles viajó a Estados Unidos, y vio que allí la gente cogía las cosas sola.", ["1956,", "Estados", "Unidos,", "sola."], "En 1956, un grupo de españoles viajó a Estados Unidos, y vio que allí la gente cogía las cosas sola.", card=title("El viaje a Estados Unidos", "Fuente: Universitat de Barcelona", "1956"))]),
        story("ope", "España", [-3, 39.8, 2700], ["es"], [pin(MAD, "MADRID"), pin(SS, "SAN SEBASTIÁN", 0.5)],
              [sc("pergamino", "El plan", titulo="OPERACIÓN SÚPER", sub="«Operación Supermercado»", flags=["es"], sellos=[{"text": "1957", "t": 2.0}]), sc("super", "Los del Estado", at("ope2"), who=C, text="San Sebastián, 1958")],
              [L("El gobierno montó un plan para traerlos. Lo llamó Operación Supermercado.", ["plan", "Operación", "Supermercado."], card=title("Operación Supermercado", "Fuente: Público", "1957")),
               L("Y al año siguiente abrió los suyos. El primero, en San Sebastián.", ["suyos.", "primero,", "San", "Sebastián."], card=title("Supermercados del Estado", "Fuente: Público", "1958"))]),
        story("doc", "España", [-2, 39.8, 2700], ["es"], [pin(MAD, "MADRID"), pin(BCN, "BARCELONA", 0.5)],
              [sc("lista", "España, 1959", who=C, titulo="CUÁNTOS HAY", filas=[["Unos doce", .6], ["En todo el país", 1.6]])],
              [L("En mil novecientos cincuenta y nueve solo había una docena en toda España. Hoy tienes uno en cada esquina.", ["1959", "docena", "España.", "esquina."], "En 1959 solo había una docena en toda España. Hoy tienes uno en cada esquina.", card=title("Solo una docena", "Fuente: Universitat de Barcelona", "1959"))]),
        story("q", "España", [-3.4, 39.8, 2400], ["es"], [pin(MAD, "MADRID")],
              [sc("super", "¿Súper o tienda?", who=C)],
              [L("¿Tú eres de súper o de tienda de barrio? Te leo en comentarios.", ["súper", "barrio?", "comentarios."], card=title("¿Súper o tienda de barrio?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🛒 Los primeros supermercados de España los trajo el gobierno de Franco, copiados de Estados Unidos.\n\n• En 1956, un grupo de industriales y comerciantes viajó a verlos allí\n• En 1957 llegó la «Operación Supermercado», y en 1958 el Estado abrió el suyo en San Sebastián\n• En 1959 solo había una docena en todo el país\n\nOjo: cuál fue el primero se discute. Unos dicen Madrid y otros, Valencia.\n\n¿Súper o tienda de barrio? 👇\n\nFuentes: Público, Universitat de Barcelona, Valencia Bonita. Animaciones: G24.\n#supermercado #franco #historiadeespaña #años50 #g24",
}
