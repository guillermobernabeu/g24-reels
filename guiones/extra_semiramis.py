# «El barco de los presos de Stalin»: el Semíramis, 1954
# Fuentes (25-12-2026, por el buscador): El Debate, Memoria de Madrid (prensa de 1954), Wikipedia (Blue Division)
#  División Azul, 1941-1943; barco Semíramis de Odesa a Barcelona, abril de 1954; 286 repatriados, 248 de la División Azul; más de diez años de cautiverio
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, clip, im, pin, sc, story, title, who

BAR, ODE, LEN = [2.17, 41.38], [30.73, 46.48], [30.3, 59.9]
GUION = {
    "name": "extra_semiramis",
    "cover_text": ["BARCELONA, 1954", "VOLVIERON", "MÁS DE 10 AÑOS DESPUÉS"],
    "cover_cast": [{"who": "soldado_azul", "x": 540, "gest": "saluda"}],
    "hook": {"cam": [17, 46, 1200], "drift": [0, 0, 1.2], "countries": ["es", "ru"], "pins": [pin(BAR, "BARCELONA", 0.4)],
             "media": [sc("barcos", "El Semíramis", flag="lr")],
             "lines": [L("En mil novecientos cincuenta y cuatro llegó a Barcelona un barco con españoles a los que muchos daban por muertos.", ["1954", "Barcelona", "muertos."], "En 1954 llegó a Barcelona un barco con españoles a los que muchos daban por muertos.")]},
    "stories": [
        story("div", "Frente de Leningrado", [26, 56, 1500], ["es", "ru"], [pin(LEN, "LENINGRADO")],
              [sc("atril", "Francisco Franco, 1941", who="franco_1940", fondo="es"), sc("duo", "La División Azul", at("div1", "mandó"), a="franco_1940", b="soldado_azul", na="Franco", nb="División Azul", fondo="nieve")],
              [L("Eran de la División Azul, los voluntarios que Franco mandó en mil novecientos cuarenta y uno a luchar contra los rusos.", ["División", "Azul,", "Franco", "1941"],
                 "Eran de la División Azul, los voluntarios que Franco mandó en 1941 a luchar contra los rusos.", title("Voluntarios en el frente ruso", "Fuentes: El Debate · Wikipedia", "1941"))],
              [who("franco_1940", at("div1", "Franco"), "Francisco Franco", "Dictador de España", "der", "senala")]),
        story("pre", "Unión Soviética", [48, 57, 1400], ["ru"], [],
              [sc("duo", "La retirada de 1943", a="franco_1940", b="soldado_azul", na="Franco", nb="División Azul", fondo="vagon"), sc("duo", "Prisioneros de Stalin", at("pre1", "Pero"), a="iosif_stalin", b="soldado_azul", na="Stalin", nb="Prisioneros", fondo="nieve")],
              [L("Franco los retiró en mil novecientos cuarenta y tres. Pero cientos habían caído presos y acabaron en los campos de Stalin.", ["1943.", "presos", "Stalin."],
                 "Franco los retiró en 1943. Pero cientos habían caído presos y acabaron en los campos de Stalin.", title("Presos en los campos de Stalin", "Fuente: El Debate", "1943 – 1954"))],
              [who("iosif_stalin", at("pre1", "Stalin", -.4), "Iósif Stalin", "Líder de la Unión Soviética", "der", "quieto")]),
        story("mue", "Moscú", [38, 55, 1900], ["ru"], [pin([37.62, 55.75], "MOSCÚ")],
              [sc("atril", "Iósif Stalin", who="iosif_stalin", fondo="ru"), sc("pergamino", "La orden de salida", at("mue1", "y", 0), titulo="REPATRIACIÓN", sub="Tras la muerte de Stalin", flags=["ru"], sellos=[{"text": "LIBRES", "t": 1.6, "color": "verde"}])],
              [L("Allí pasaron más de diez años. Stalin murió en mil novecientos cincuenta y tres y un año después los soltaron.", ["10", "1953", "soltaron."],
                 "Allí pasaron más de 10 años. Stalin murió en 1953 y un año después los soltaron.", title("Más de diez años sin volver a casa", "Fuentes: Memoria de Madrid · El Debate", "1954"))]),
        story("bar", "Odesa – Barcelona", [17, 42, 1300], ["es"], [pin(ODE, "ODESA"), pin(BAR, "BARCELONA")],
              [sc("barcos", "De Odesa a Barcelona", flag="lr"), sc("marcha", "El puerto de Barcelona", at("bar1", "puerto", -0.6), flag="es", puerto=True, text="2 de abril de 1954")],
              [L("El Semíramis los trajo desde Odesa. Venían doscientos ochenta y seis, y en el puerto los esperaba una multitud.", ["Semíramis", "286,", "multitud."],
                 "El Semíramis los trajo desde Odesa. Venían 286, y en el puerto los esperaba una multitud.", title("286 españoles vuelven a casa", "Fuente: El Debate", "ABR 1954"))],
              arcs=[{"from": ODE, "to": BAR, "at": .6, "dur": 3.0}]),
        story("rep", "Barcelona", [2.0, 41.3, 3600], ["es"], [pin(BAR, "BARCELONA")],
              [sc("marcha", "El puerto de Barcelona", flag="es", puerto=True, text="Barcelona, 1954")],
              [L("No todos eran soldados. También había pilotos de la República que se habían quedado atrapados allí.", ["No", "pilotos", "República"], card=title("Dos bandos en el mismo barco", "Fuente: El Debate", "ABR 1954"))]),
        story("q", "Barcelona", [5, 42, 2000], ["es"], [pin(BAR, "BARCELONA")],
              [sc("barcos", "El Semíramis", flag="lr")],
              [L("¿Hubo alguien de tu familia allí? Te leo en comentarios.", ["familia", "comentarios."], card=title("¿Alguien de tu familia?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🚢 En 1954 llegó a Barcelona un barco con españoles a los que muchos daban por muertos.\n\n• La mayoría eran de la División Azul, los voluntarios que Franco mandó a Rusia en 1941\n• Pasaron más de 10 años presos en los campos de Stalin\n• El barco se llamaba Semíramis y traía a 286 personas\n• También venían pilotos de la República\n\n¿Hubo alguien de tu familia? 👇\n\nFuentes: El Debate, Memoria de Madrid. Caricaturas y animaciones: G24.\n#divisionazul #semiramis #historia #barcelona #franco #g24",
}
