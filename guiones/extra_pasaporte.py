# «Tu pasaporte servía para todo el mundo, menos…»
# Fuentes (26-12-2026, por el buscador): memorias de Javier Rupérez, Fundación Juan March (recorte de prensa), Wikipedia (Spanish passport)
#  la lista varió con los años; aquí se dicen la Unión Soviética y sus países satélite, China, Albania y Mongolia
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

MAD, MOS = [-3.7, 40.4], [37.6, 55.75]
C, G = "periodista_75", "guardia_civil"
V = ["RUSIA", "SUS SATÉLITES", "CHINA", "MONGOLIA"]
GUION = {
    "name": "extra_pasaporte",
    "cover_text": ["ESPAÑA DE FRANCO", "EL PASAPORTE", "QUE NO VALÍA PARA RUSIA"],
    "cover_cast": [{"who": C, "x": 300, "gest": "duda"}, {"who": G, "x": 780, "gest": "quieto"}],
    "hook": {"cam": [16, 48, 1000], "drift": [0, 0, 1.12], "countries": ["es", "ru"], "pins": [pin(MAD, "MADRID", 0.3), pin(MOS, "MOSCÚ", 0.6)],
             "media": [sc("pasaporte", "Un pasaporte español", who=C, vetos=V[:1])],
             "lines": [L("El pasaporte español valía para todo el mundo. Menos para Rusia.", ["pasaporte", "mundo.", "Rusia."])]},
    "stories": [
        story("que", "España", [16, 48, 1050], ["es", "ru"], [pin(MAD, "MADRID"), pin(MOS, "MOSCÚ")],
              [sc("pasaporte", "Lo ponía dentro", who=C, vetos=V)],
              [L("Lo ponía por escrito, en las primeras páginas. Prohibido ir a la Unión Soviética y a los países de su lado.", ["escrito,", "Prohibido", "Soviética", "lado."], card=title("Todo el mundo, excepto…", "Fuente: memorias de J. Rupérez", "CON FRANCO"))]),
        story("lis", "España", [60, 46, 700], ["es", "ru", "cn", "mn"], [pin(MOS, "MOSCÚ")],
              [sc("lista", "La lista negra", who=G, titulo="PROHIBIDO", filas=[["Polonia y Hungría", .4], ["China y Albania", 1.6], ["Hasta Mongolia", 2.8]]), sc("duo", "¿Mongolia?", at("lis2"), a=C, b=G, na="Viajero", nb="Guardia")],
              [L("La lista cambió con los años: Polonia, Hungría, China, Albania… Y hasta Mongolia.", ["Polonia,", "Hungría,", "China,", "Albania", "Mongolia."], card=title("Una lista larguísima", "Fuente: memorias de J. Rupérez", "LOS PROHIBIDOS")),
               L("Como si alguien de Cuenca se fuera de puente a Mongolia.", ["Cuenca", "puente", "Mongolia."])]),
        story("fin", "España", [16, 48, 1050], ["es", "ru"], [pin(MAD, "MADRID"), pin(MOS, "MOSCÚ")],
              [sc("periodico", "La lista se acorta", titulo="YA SE PUEDE IR", tachar=0, sello="POLONIA, HUNGRÍA", sello_t=.8)],
              [L("Poco a poco abrieron la mano. Primero, con Rumanía, Hungría y Polonia.", ["abrieron", "Rumanía,", "Hungría", "Polonia."], card=title("Se abre la mano", "Fuente: Fundación Juan March", "LA LISTA SE ACORTA"))]),
        story("q", "España", [-3.7, 40, 2200], ["es"], [pin(MAD, "MADRID")],
              [sc("pasaporte", "¿Queda alguno en casa?", who=C, vetos=V)],
              [L("¿Queda algún pasaporte de esos en tu casa? Te leo en comentarios.", ["pasaporte", "casa?", "comentarios."], card=title("¿Tenéis uno en casa?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🛂 El pasaporte español valía para todo el mundo. Menos para Rusia.\n\n• Durante el franquismo, el propio pasaporte decía en qué países no se podía usar\n• Estaban la Unión Soviética y los países de su órbita, y también China, Albania o Mongolia. La lista cambió con los años\n• Rumanía, Hungría y Polonia fueron de los primeros en salir de ella\n\n¿Queda alguno en tu casa? 👇\n\nFuentes: memorias del diplomático Javier Rupérez, Fundación Juan March. Caricaturas y animaciones: G24.\n#pasaporte #franquismo #historiadeespaña #viajes #g24",
}
