# «La guerra de los pasteles»: Francia contra México
# Fuentes (25-12-2026, por el buscador): BBC Mundo (vía 24 Horas y La Nación), INEHRM (Gobierno de México), EcuRed
#  Remontel pedía 800 pesos; ultimátum de 600.000; bloqueo de Veracruz 16-04-1838; bombardeo de San Juan de Ulúa, noviembre de 1838; paz el 9-03-1839; Santa Anna pierde una pierna; los historiadores dudan de que fuera pastelero
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

MEX, VER = [-99.13, 19.43], [-96.13, 19.2]
P, SA = "pastelero", "santa_anna"
GUION = {
    "name": "extra_pasteles",
    "cover_text": ["FRANCIA CONTRA MÉXICO", "LA GUERRA", "DE LOS PASTELES"],
    "cover_cast": [{"who": P, "x": 300, "gest": "brazos"}, {"who": SA, "x": 780, "gest": "explica"}],
    "hook": {"cam": [-100, 19.5, 2000], "drift": [0, 0, 1.12], "countries": ["mx"], "pins": [pin(MEX, "MÉXICO", 0.3)],
             "media": [sc("pasteleria", "El origen del lío", rompe=1.6)],
             "lines": [L("Francia atacó México, y la culpa se la echaron a unos pasteles.", ["Francia", "México,", "pasteles."])]},
    "stories": [
        story("pas", "México", [-100, 20, 2500], ["mx"], [pin(MEX, "CIUDAD DE MÉXICO")],
              [sc("pasteleria", "Un local francés", who=P), sc("lista", "La factura", at("pas2"), who=P, titulo="ME DEBÉIS", filas=[["Pasteles rotos", .5], ["El local", 1.2], ["800 pesos", 2.0]])],
              [L("Un cocinero francés se quejó de que unos soldados mexicanos le habían destrozado el local.", ["cocinero", "soldados", "destrozado", "local."], card=title("Un cocinero muy enfadado", "Fuente: BBC Mundo", "AÑOS 1830")),
               L("Y pidió ochocientos pesos por los daños.", ["800", "pesos"], "Y pidió 800 pesos por los daños.")]),
        story("fra", "Veracruz", [-98, 19.6, 2900], ["mx"], [pin(VER, "VERACRUZ"), pin(MEX, "MÉXICO", 0.4)],
              [sc("nomina", "La cuenta de Francia", who="marino_fr", titulo="PAGAD", antes="Cocinero", de=800, a=600000, unit="$", nota="Pesos de la época", bueno=False), sc("velero", "Los barcos franceses", at("fra2"), flag="fr")],
              [L("Francia lo juntó con otras quejas y pidió seiscientos mil. México dijo que no.", ["Francia", "quejas", "600.000.", "no."], "Francia lo juntó con otras quejas y pidió 600.000. México dijo que no.", card=title("De 800 pesos a 600.000", "Fuentes: BBC Mundo · INEHRM", "1838")),
               L("Así que mandó sus barcos, cerró el puerto de Veracruz y lo bombardeó.", ["barcos,", "Veracruz", "bombardeó."])]),
        story("san", "Veracruz", [-98.5, 19.6, 2700], ["mx"], [pin(VER, "VERACRUZ")],
              [sc("atril", "Santa Anna", who=SA, fondo="mx"), sc("pergamino", "La paz", at("san2"), titulo="TRATADO DE PAZ", sub="9 de marzo de 1839", flags=["mx", "fr"], sellos=[{"text": "FIRMADO", "t": 1.6}])],
              [L("El general Santa Anna perdió una pierna en el combate.", ["general", "Santa", "Anna", "pierna"], card=title("Una pierna y mucho dinero", "Fuente: BBC Mundo", "1838 – 1839")),
               L("Y al final, México prometió pagar.", ["México", "pagar."])],
              [who(SA, at("san1"), "Santa Anna", "General mexicano", "der", "explica", until=at("san2"))]),
        story("dud", "México", [-100, 20, 2300], ["mx"], [pin(MEX, "MÉXICO")],
              [sc("periodico", "La duda", titulo="¿HUBO PASTELES?", sello="NO ESTÁ CLARO", sello_t=1.6, tachar=False)],
              [L("¿Y los pasteles? Los historiadores no están seguros ni de que fuera pastelero.", ["pasteles?", "historiadores", "no", "pastelero."], card=title("¿Hubo pasteles?", "Fuente: BBC Mundo", "SIN PRUEBAS"))]),
        story("q", "México", [-100, 19.5, 2000], ["mx"], [pin(MEX, "MÉXICO")],
              [sc("pasteleria", "La guerra de los pasteles", rompe=1.2)],
              [L("¿Conocías esta guerra? Te leo en comentarios.", ["guerra?", "comentarios."], card=title("¿La conocías?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🧁 Francia atacó México, y la culpa se la echaron a unos pasteles.\n\n• Un cocinero francés pidió 800 pesos por su local destrozado\n• Francia lo juntó con otras quejas y pidió 600.000\n• En 1838, sus barcos cerraron el puerto de Veracruz y lo bombardearon\n• Los historiadores no están seguros ni de que fuera pastelero\n\n¿Conocías esta guerra? 👇\n\nFuentes: BBC Mundo, INEHRM. Caricaturas y animaciones: G24.\n#mexico #francia #historia #curiosidades #g24",
}
