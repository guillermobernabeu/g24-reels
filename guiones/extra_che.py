# «El día que el Che se fue de compras por el Madrid de Franco»
# Fuentes (26-12-2026, por el buscador): ESdiario, Diário de Notícias, SPAIN arts & culture (César Lucas), Cubanet
#  13-14 de junio de 1959, de paso hacia El Cairo; periodista Antonio Olano y fotógrafo César Lucas (18 años); Ciudad Universitaria, plaza de toros, Galerías Preciados
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

MA = [-3.7, 40.42]
C = "che_guevara"
GUION = {
    "name": "extra_che",
    "cover_text": ["MADRID, 1959", "EL CHE, DE COMPRAS", "CON FRANCO EN EL PODER"],
    "cover_cast": [{"who": C, "x": 540, "gest": "saluda"}],
    "hook": {"cam": [-3.7, 40, 2100], "drift": [0, 0, 1.12], "countries": ["es"], "pins": [pin(MA, "MADRID", 0.3)],
             "media": [sc("paseo96", "Un turista raro")],
             "lines": [L("El Che Guevara se fue de compras por Madrid. Con Franco en el poder.", ["Che", "Guevara", "compras", "Madrid.", "Franco"])]},
    "stories": [
        story("que", "Madrid", [-3.7, 40, 2400], ["es"], [pin(MA, "MADRID")],
              [sc("paseo96", "De paso", text="Junio de 1959")],
              [L("Fue en junio de mil novecientos cincuenta y nueve. Iba de viaje a Egipto, y tenía unas horas libres.", ["junio", "1959.", "Egipto,", "horas", "libres."], "Fue en junio de 1959. Iba de viaje a Egipto, y tenía unas horas libres.", card=title("Una escala de un día", "Fuente: ESdiario", "13 DE JUNIO DE 1959"))]),
        story("tur", "Madrid", [-3.7, 40, 2400], ["es"], [pin(MA, "MADRID")],
              [sc("lista", "Su ruta", who=C, titulo="MADRID", filas=[["La universidad", 1.2], ["Plaza de toros", 2.2], ["De tiendas", 3.6]])],
              [L("Vio la universidad y una plaza de toros. Y acabó en Galerías Preciados, vestido de guerrillero.", ["universidad", "toros.", "Galerías", "Preciados,", "guerrillero."], card=title("De turismo", "Fuente: SPAIN arts & culture", "LA RUTA"))]),
        story("fot", "Madrid", [-3.7, 40, 2400], ["es"], [pin(MA, "MADRID")],
              [sc("atril", "El régimen", who="franco_mayor", fondo="liso"), sc("paseo96", "Las fotos", at("fot2"), text="Foto: César Lucas, 18 años")],
              [L("El régimen no quería ni que se notara.", ["régimen", "no", "notara."], card=title("Sin hacer ruido", "Fuente: Cubanet", "VISITA DISCRETA")),
               L("Pero lo seguía un fotógrafo de dieciocho años. Por eso hoy tenemos las fotos.", ["fotógrafo", "18", "fotos."], "Pero lo seguía un fotógrafo de 18 años. Por eso hoy tenemos las fotos.")]),
        story("q", "Madrid", [-3.7, 40, 2100], ["es"], [pin(MA, "MADRID")],
              [sc("paseo96", "¿Lo sabías?")],
              [L("¿Sabías que estuvo aquí? Te leo en comentarios.", ["aquí?", "comentarios."], card=title("¿Lo sabías?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🧥 El Che Guevara se fue de compras por Madrid. Con Franco en el poder.\n\n• El 13 de junio de 1959 hizo escala en Madrid, de camino a Egipto\n• Visitó la Ciudad Universitaria y una plaza de toros, y compró en Galerías Preciados\n• El Gobierno quería que la visita pasara desapercibida\n• Lo acompañaron el periodista Antonio Olano y un fotógrafo de 18 años, César Lucas\n\n¿Sabías que estuvo aquí? 👇\n\nFuentes: ESdiario, SPAIN arts & culture, Diário de Notícias, Cubanet. Caricaturas y animaciones: G24.\n#cheguevara #madrid #franco #historiadeespaña #g24",
}
