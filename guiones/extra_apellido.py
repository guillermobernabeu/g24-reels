# «El pueblo que se apellidaba "del Caudillo"»
# Fuentes (26-12-2026, por el buscador): Wikipedia y Kiddle (Ferrol), eldiario.es (2023), Diari de Tarragona / EFE
#  orden de 30-9-1938 (Serrano Suñer); el ayuntamiento lo retiró el 28-12-1982; decreto de 1958 con 14 pueblos nuevos de Franco; en 2023 se pidió cambiar siete; Guadiana lo quitó en 2020
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

FER, GUA = [-8.24, 43.48], [-6.69, 38.94]
F = "franco_1940"
GUION = {
    "name": "extra_apellido",
    "cover_text": ["FERROL, GALICIA", "UNA CIUDAD", "CON EL APELLIDO DE FRANCO"],
    "cover_cast": [{"who": F, "x": 540, "gest": "senala"}],
    "hook": {"cam": [-4.5, 41, 2600], "drift": [0, 0, 1.12], "countries": ["es"], "pins": [pin(FER, "FERROL", 0.3)],
             "media": [sc("pueblo61", "Ferrol, 1938", nombre="EL FERROL", apellido="DEL CAUDILLO", sale=1.0)],
             "lines": [L("A la ciudad donde nació Franco le cambiaron el nombre. Le pusieron apellido.", ["ciudad", "Franco", "nombre.", "apellido."])]},
    "stories": [
        story("que", "España", [-4.5, 41, 2800], ["es"], [pin(FER, "FERROL")],
              [sc("atril", "Franco, de Ferrol", who=F, fondo="es"), sc("pueblo61", "Hasta 1982", at("que2"), nombre="EL FERROL", apellido="DEL CAUDILLO", sale=0, tacha=1.6)],
              [L("Desde mil novecientos treinta y ocho, Ferrol se llamó El Ferrol del Caudillo. El Caudillo era él.", ["1938,", "Ferrol", "Caudillo.", "él."], "Desde 1938, Ferrol se llamó El Ferrol del Caudillo. El Caudillo era él.", card=title("El Ferrol del Caudillo", "Fuente: Wikipedia", "1938")),
               L("El Ayuntamiento quitó el apellido en mil novecientos ochenta y dos. Franco llevaba siete años muerto.", ["Ayuntamiento", "1982.", "siete", "muerto."], "El Ayuntamiento quitó el apellido en 1982. Franco llevaba siete años muerto.")]),
        story("mas", "España", [-4.5, 40.5, 2800], ["es"], [pin(GUA, "GUADIANA")],
              [sc("lista", "Decreto de 1958", who=F, titulo="CON SU NOMBRE", filas=[["Llanos del Caudillo", .6], ["Alberche del Caudillo", 1.8], ["Guadiana del Caudillo", 3.0]]), sc("pueblo61", "Guadiana, 2020", at("mas2"), nombre="GUADIANA", apellido="DEL CAUDILLO", sale=0, tacha=1.2)],
              [L("Y hubo más. A catorce pueblos nuevos les pusieron nombres en honor a Franco.", ["catorce", "pueblos", "honor", "Franco."], card=title("Catorce pueblos", "Fuente: eldiario.es", "AÑOS 50")),
               L("Guadiana lo quitó en dos mil veinte. Pero en otros, muchos vecinos no querían cambiarlo.", ["Guadiana", "2020.", "vecinos", "cambiarlo."], "Guadiana lo quitó en 2020. Pero en otros, muchos vecinos no querían cambiarlo.")]),
        story("q", "España", [-3.7, 40, 2200], ["es"], [pin(FER, "FERROL")],
              [sc("pueblo61", "¿Tú qué harías?", nombre="TU PUEBLO", apellido="¿DEL CAUDILLO?", sale=.4)],
              [L("Si fuera tu pueblo, ¿lo cambiarías? Te leo en comentarios.", ["pueblo,", "cambiarías?", "comentarios."], card=title("¿Lo cambiarías?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🪧 A la ciudad donde nació Franco le cambiaron el nombre. Le pusieron apellido.\n\n• En 1938, Ferrol pasó a llamarse El Ferrol del Caudillo. El Ayuntamiento lo retiró en 1982\n• En los años 50, catorce pueblos nuevos recibieron nombres en honor a Franco\n• Guadiana (Badajoz) quitó el «del Caudillo» en 2020. En Alberche y en Llanos, muchos vecinos preferían dejarlo como estaba\n\nSi fuera tu pueblo, ¿lo cambiarías? 👇\n\nFuentes: eldiario.es, EFE, Wikipedia. Caricaturas y animaciones: G24.\n#ferrol #franco #pueblos #historiadeespaña #g24",
}
