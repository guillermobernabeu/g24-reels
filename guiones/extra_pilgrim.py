# «El día que Churchill planeó invadir Canarias»: Operación Pilgrim
# Fuentes (25-12-2026, por el buscador): Wikipedia (Operation Pilgrim), elDiario.es (Canarias Ahora), Revista General de Marina
#  plan de 1941 por si caía Gibraltar; desembarco en el Puerto de la Luz, aeropuerto de Gando, después Tenerife; Churchill avisó a EE. UU. de que empezaría en septiembre de 1941; no se llegó a hacer
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

LPA, GIB, TFE = [-15.43, 28.12], [-5.35, 36.14], [-16.6, 28.3]
C, F = "winston_churchill", "franco_1940"
GUION = {
    "name": "extra_pilgrim",
    "cover_text": ["CANARIAS, 1941", "CHURCHILL TENÍA", "UN PLAN PARA INVADIRLAS"],
    "cover_cast": [{"who": C, "x": 540, "gest": "duda"}],
    "hook": {"cam": [-8, 33, 2300], "drift": [0, 0, 1.12], "countries": ["es"], "pins": [pin(LPA, "GRAN CANARIA", 0.3)],
             "media": [sc("desembarco", "El plan secreto")],
             "lines": [L("Churchill tenía un plan para invadir Canarias. Y estuvo a punto de usarlo.", ["Churchill", "invadir", "Canarias.", "punto"])]},
    "stories": [
        story("gib", "Gibraltar", [-7, 34, 3000], ["es", "gb"], [pin(GIB, "GIBRALTAR"), pin(LPA, "GRAN CANARIA")],
              [sc("duo", "Año 1941", a=C, b=F, na="Churchill", nb="Franco"), sc("penon", "El Peñón, en peligro", at("gib2"), flag="gb", text="¿Y si cae Gibraltar?")],
              [L("Era mil novecientos cuarenta y uno, en plena guerra mundial. Franco se llevaba bien con Hitler.", ["1941,", "guerra", "Franco", "Hitler."], "Era 1941, en plena guerra mundial. Franco se llevaba bien con Hitler.", card=title("El miedo de Londres", "Fuente: elDiario.es", "1941")),
               L("Y Londres temía perder Gibraltar. Si caía, necesitaba otro puerto para sus barcos.", ["Londres", "Gibraltar.", "puerto", "barcos."])]),
        story("pla", "Canarias", [-10, 31, 2900], ["es"], [pin(LPA, "GRAN CANARIA"), pin(TFE, "TENERIFE")],
              [sc("lista", "El plan", who=C, titulo="PLAN PILGRIM", filas=[["Puerto de la Luz", .4], ["Aeropuerto de Gando", 1.8], ["Después, Tenerife", 3.4]])],
              [L("El plan era entrar por el puerto de Las Palmas y tomar el aeropuerto. Y luego, ir a por Tenerife.", ["puerto", "Palmas", "aeropuerto.", "Tenerife."], card=title("Primero, Gran Canaria", "Fuente: Wikipedia", "OPERACIÓN PILGRIM"))]),
        story("fin", "Canarias", [-8, 33, 2700], ["es", "gb"], [pin(LPA, "GRAN CANARIA"), pin(GIB, "GIBRALTAR")],
              [sc("desembarco", "Septiembre de 1941", who=C, text="Todo listo"), sc("desembarco", "Nunca salieron", at("fin2"), parados=1, text="Cancelado")],
              [L("Churchill hasta avisó a Estados Unidos de que sería en septiembre.", ["Churchill", "avisó", "Estados", "septiembre."], card=title("Con fecha y todo", "Fuente: Wikipedia", "SEPTIEMBRE 1941")),
               L("Pero nadie atacó Gibraltar, y los barcos no llegaron a salir.", ["nadie", "Gibraltar,", "barcos", "salir."])]),
        story("q", "Canarias", [-8, 33, 2300], ["es"], [pin(LPA, "GRAN CANARIA")],
              [sc("desembarco", "¿Y si hubiera pasado?")],
              [L("¿Serían hoy británicas las Canarias? Te leo en comentarios.", ["británicas", "Canarias?", "comentarios."], card=title("¿Serían británicas?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🏝️ Churchill tenía un plan para invadir Canarias. Y estuvo a punto de usarlo.\n\n• En 1941, Londres temía que los alemanes tomaran Gibraltar con la ayuda de Franco\n• La Operación Pilgrim preveía desembarcar en Las Palmas, tomar el aeropuerto de Gando y seguir hacia Tenerife\n• Churchill avisó a Estados Unidos de que sería en septiembre, pero Gibraltar no fue atacado y el plan no se usó\n\n¿Serían hoy británicas? 👇\n\nFuentes: Wikipedia, elDiario.es, Revista General de Marina. Caricaturas y animaciones: G24.\n#canarias #churchill #franco #historia #g24",
}
