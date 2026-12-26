# «Los británicos intentaron volar una isla entera»
# Fuentes (26-12-2026, por el buscador): National Geographic, Wikipedia (Operation Big Bang), Deutschlandmuseum, The Local
#  Helgoland; 18-4-1947, unas 6.700 toneladas de munición; se perdió la punta sur; campo de tiro hasta 1952; dos estudiantes la ocuparon el 20-12-1950; devuelta el 1-3-1952; unos 1.500 habitantes en 2017
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

HEL = [7.89, 54.18]
C, E = "marino_uk", "estudiante_de"
GUION = {
    "name": "extra_helgoland",
    "cover_text": ["MAR DEL NORTE, 1947", "LA ISLA QUE QUISIERON", "HACER ESTALLAR"],
    "cover_cast": [{"who": C, "x": 540, "gest": "senala"}],
    "hook": {"cam": [8.5, 51.5, 1500], "drift": [0, 0, 1.15], "countries": ["de"], "pins": [pin(HEL, "HELGOLAND", 0.3)],
             "media": [sc("helgoland", "Helgoland, 1947", boom=1, bunker=1)],
             "lines": [L("Los británicos llenaron una isla de explosivos y la hicieron estallar. Y la isla sigue ahí.", ["británicos", "isla", "explosivos", "estallar.", "ahí."])]},
    "stories": [
        story("que", "Alemania", [8.5, 51.8, 1500], ["de"], [pin(HEL, "HELGOLAND")],
              [sc("helgoland", "Una roca alemana", bunker=1, text="Llena de búnkeres")],
              [L("Es Helgoland, una roca alemana en el mar del Norte. Hitler la había llenado de búnkeres.", ["Helgoland,", "alemana", "Norte.", "búnkeres."], card=title("Una fortaleza en el mar", "Fuente: National Geographic", "MAR DEL NORTE"))]),
        story("bum", "Alemania", [8.5, 51.8, 1500], ["de"], [pin(HEL, "HELGOLAND")],
              [sc("lista", "Abril de 1947", who=C, titulo="EL PLAN", filas=[["Isla ya vacía", .4], ["6.700 toneladas", 1.6], ["Un solo botón", 2.8]]), sc("helgoland", "18 de abril de 1947", at("bum2"), boom=1, bunker=1)],
              [L("Tras la guerra, los británicos metieron dentro seis mil setecientas toneladas de munición.", ["guerra,", "6.700", "toneladas", "munición."], "Tras la guerra, los británicos metieron dentro 6.700 toneladas de munición.", card=title("6.700 toneladas", "Fuente: Wikipedia", "ABRIL DE 1947")),
               L("Y le dieron al botón. Se hundió la punta sur. Pero la isla aguantó.", ["botón.", "punta", "sur.", "aguantó."])]),
        story("est", "Alemania", [8.5, 51.8, 1500], ["de"], [pin(HEL, "HELGOLAND")],
              [sc("helgoland", "Diciembre de 1950", corte=1, banderas=1), sc("atril", "Los estudiantes", at("est2"), who=E, fondo="liso")],
              [L("Luego la usaron para practicar bombardeos. Hasta que en mil novecientos cincuenta, dos estudiantes se colaron.", ["bombardeos.", "1950,", "dos", "estudiantes", "colaron."], "Luego la usaron para practicar bombardeos. Hasta que en 1950, dos estudiantes se colaron.", card=title("Dos chicos y unas banderas", "Fuente: Deutschlandmuseum", "DICIEMBRE DE 1950")),
               L("Plantaron banderas, y pidieron que la devolvieran.", ["banderas,", "devolvieran."])]),
        story("hoy", "Alemania", [8.5, 51.8, 1500], ["de"], [pin(HEL, "HELGOLAND")],
              [sc("helgoland", "La isla, hoy", corte=1, pueblo=1, text="Devuelta en 1952")],
              [L("En mil novecientos cincuenta y dos la devolvieron, y sus vecinos volvieron a casa. Hoy es una isla de turistas.", ["1952", "devolvieron,", "vecinos", "casa.", "turistas."], "En 1952 la devolvieron, y sus vecinos volvieron a casa. Hoy es una isla de turistas.", card=title("De vuelta a casa", "Fuente: The Local", "1 DE MARZO DE 1952"))]),
        story("q", "Alemania", [8.5, 51.5, 1500], ["de"], [pin(HEL, "HELGOLAND")],
              [sc("helgoland", "¿Irías?", corte=1, pueblo=1)],
              [L("¿Conocías esta isla? Te leo en comentarios.", ["isla?", "comentarios."], card=title("¿La conocías?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "💥 Los británicos llenaron una isla de explosivos y la hicieron estallar. Y la isla sigue ahí.\n\n• Es Helgoland, una isla alemana del mar del Norte que los nazis convirtieron en fortaleza\n• El 18 de abril de 1947, ya sin vecinos, la Marina británica hizo estallar unas 6.700 toneladas de munición. Desapareció la punta sur, pero la isla resistió\n• Después fue campo de prácticas de bombardeo. En diciembre de 1950 la ocuparon dos estudiantes para pedir su devolución\n• Volvió a Alemania el 1 de marzo de 1952\n\n¿La conocías? 👇\n\nFuentes: National Geographic, Wikipedia, Deutschlandmuseum. Caricaturas y animaciones: G24.\n#helgoland #alemania #historia #islas #g24",
}
