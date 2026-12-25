# «El yate de Franco acabó hecho cubos»: el Azor
# Fuentes (25-12-2026, por el buscador): elDiario.es, Canarias7, Última Hora
#  pesca de atunes; Felipe González, agosto de 1985; subasta para desguace a comienzos de los 90 (1990 según Canarias7, 1992 según elDiario.es); Cogollos (Burgos); «Síndrome de Guernica», de Fernando Sánchez Castillo, en Matadero Madrid
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

MAD, COG, PAL = [-3.7, 40.42], [-3.7, 42.2], [2.65, 39.57]
F, FG = "franco_mayor", "felipe_gonzalez"
GUION = {
    "name": "extra_azor",
    "cover_text": ["EL YATE DE FRANCO", "HECHO CUBOS", "DE CHATARRA"],
    "cover_cast": [{"who": F, "x": 540, "gest": "explica"}],
    "hook": {"cam": [-3.4, 39.8, 2400], "drift": [0, 0, 1.12], "countries": ["es"], "pins": [pin(MAD, "MADRID", 0.3)],
             "media": [sc("yate", "El yate de Franco", text="El Azor"), sc("yate", "Lo que queda", at("intro1", "cubos"), modo="cubos")],
             "lines": [L("El yate de Franco acabó en mitad del campo. Y luego, hecho cubos de chatarra.", ["yate", "Franco", "campo.", "cubos", "chatarra."])]},
    "stories": [
        story("usa", "España", [-2, 39.6, 2700], ["es"], [pin(MAD, "MADRID"), pin(PAL, "MALLORCA", 0.5)],
              [sc("yate", "Vacaciones en el mar", who=F), sc("yate", "Agosto de 1985", at("usa2"), who=FG)],
              [L("Se llamaba Azor, y Franco lo usaba para veranear y pescar atunes.", ["Azor,", "Franco", "pescar", "atunes."], card=title("Un yate para pescar", "Fuente: elDiario.es", "EL AZOR")),
               L("Casi diez años después de su muerte, Felipe González se fue en él de vacaciones. Y se lio una buena.", ["10", "Felipe", "González", "vacaciones.", "buena."], "Casi 10 años después de su muerte, Felipe González se fue en él de vacaciones. Y se lio una buena.", card=title("El verano de Felipe González", "Fuente: Última Hora", "AGO 1985"))]),
        story("cam", "Burgos", [-3.6, 40.4, 3300], ["es"], [pin(COG, "COGOLLOS")],
              [sc("pergamino", "La subasta", titulo="SE VENDE YATE", sub="Solo para desguace", flags=["es"], sellos=[{"text": "VENDIDO", "t": 1.8}]), sc("yate", "Cogollos, Burgos", at("cam2"), modo="campo", text="Aquí no hay mar")],
              [L("En los noventa, el Estado lo subastó para desguazarlo.", ["90,", "subastó", "desguazarlo."], "En los 90, el Estado lo subastó para desguazarlo.", card=title("Un barco en tierra seca", "Fuentes: Canarias7 · elDiario.es", "AÑOS 90")),
               L("Pero el que lo compró se lo llevó a un pueblo de Burgos, sin mar, para montar un negocio. Y nunca funcionó.", ["Burgos,", "sin", "mar,", "negocio.", "nunca"])]),
        story("cub", "Madrid", [-3.7, 39.6, 2900], ["es"], [pin(MAD, "MADRID"), pin(COG, "COGOLLOS", 0.3)],
              [sc("yate", "Años y años así", modo="campo"), sc("yate", "«Síndrome de Guernica»", at("cub2"), modo="cubos", text="Matadero, Madrid")],
              [L("Allí se quedó años, oxidándose entre campos de trigo.", ["años,", "oxidándose", "trigo."], card=title("De yate a obra de arte", "Fuente: Canarias7", "COGOLLOS")),
               L("Hasta que un artista lo compró, lo prensó y expuso los cubos en Madrid.", ["artista", "prensó", "cubos", "Madrid."])]),
        story("q", "España", [-3.4, 39.8, 2400], ["es"], [pin(MAD, "MADRID")],
              [sc("yate", "¿Arte o chatarra?", modo="cubos")],
              [L("¿Arte o chatarra? Te leo en comentarios.", ["Arte", "chatarra?", "comentarios."], card=title("¿Arte o chatarra?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🛥️ El yate de Franco acabó en mitad del campo. Y luego, hecho cubos de chatarra.\n\n• Franco usaba el Azor para veranear y pescar atunes\n• En 1985, Felipe González se fue en él de vacaciones y se lio una buena\n• En los 90 se subastó, y el comprador se lo llevó a Cogollos, un pueblo de Burgos sin mar\n• El artista Fernando Sánchez Castillo lo prensó y expuso los cubos en Matadero Madrid\n\n¿Arte o chatarra? 👇\n\nFuentes: elDiario.es, Canarias7, Última Hora. Caricaturas y animaciones: G24.\n#franco #azor #historiadeespaña #curiosidades #g24",
}
