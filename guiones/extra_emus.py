# «La guerra que Australia perdió contra unos pájaros»: guerra del emú, 1932
# Fuentes (25-12-2026, por el buscador): Wikipedia, Australian Geographic, All That's Interesting
#  Campion, Australia Occidental; ametralladoras Lewis; mayor Meredith; retirada el 8-11 y vuelta el 13-11; informe: 986 emús con 9.860 balas (es su propia cifra, otras fuentes dan menos)
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

CAM = [118.6, -31.1]
GUION = {
    "name": "extra_emus",
    "cover_text": ["AUSTRALIA, 1932", "LA GUERRA", "CONTRA LOS PÁJAROS"],
    "cover_cast": [{"who": "mayor_meredith", "x": 310, "gest": "duda"}, {"who": "granjero_au", "x": 770, "gest": "brazos"}],
    "hook": {"cam": [130, -27, 1890], "drift": [0, 0, 1.15], "countries": ["au"], "pins": [pin(CAM, "CAMPION", 0.4)],
             "media": [sc("emus", "Los emús", text="Australia, 1932")],
             "lines": [L("Australia le declaró la guerra a unos pájaros. Con ametralladoras. Y ganaron los pájaros.", ["Australia", "pájaros.", "ametralladoras."])]},
    "stories": [
        story("pro", "Campion", [127, -27, 1850], ["au"], [pin(CAM, "CAMPION")],
              [sc("emus", "Los campos de trigo", n=12, text="Unos 20.000 emús"), sc("emus", "Los granjeros", at("pro2"), who="granjero_au", text="Piden ayuda")],
              [L("En mil novecientos treinta y dos, unos veinte mil emús invadieron los campos de trigo.", ["1932,", "20.000", "emús", "trigo."], "En 1932, unos 20.000 emús invadieron los campos de trigo.", title("20.000 emús contra el trigo", "Fuentes: Wikipedia · Australian Geographic", "1932")),
               L("Son como avestruces. Los granjeros estaban arruinados y pidieron ayuda al ejército.", ["avestruces.", "granjeros", "ejército."])],
              [who("granjero_au", at("pro2", "granjeros"), "Los granjeros", "Australia Occidental", "der", "brazos")]),
        story("gue", "Campion", [125, -27.5, 2050], ["au"], [pin(CAM, "CAMPION")],
              [sc("atril", "El mayor Meredith", who="mayor_meredith", fondo="au"), sc("emus", "La batalla", at("gue2"), n=14, text="Los emús se dispersan")],
              [L("El mayor Meredith llegó con soldados, dos ametralladoras y diez mil balas.", ["Meredith", "2", "ametralladoras", "10.000"], "El mayor Meredith llegó con soldados, 2 ametralladoras y 10.000 balas.", title("El ejército contra los emús", "Fuentes: Wikipedia · Australian Geographic", "NOV 1932")),
               L("Pero los emús corrían en todas direcciones, y casi no acertaban. A los pocos días se retiraron.", ["emús", "acertaban.", "retiraron."])],
              [who("mayor_meredith", at("gue1", "Meredith"), "Mayor Meredith", "Ejército de Australia", "der", "explica", at("gue2"))]),
        story("fin", "Campion", [128, -27, 1900], ["au"], [pin(CAM, "CAMPION")],
              [sc("emus", "El informe final", who="mayor_meredith", contador=["10 balas", "por cada emú"], text="Según Meredith"), sc("emus", "Los ganadores", at("fin2"), n=14, text="Siguen allí")],
              [L("Lo intentaron otra vez. Según el propio Meredith, gastaban diez balas por cada emú.", ["Meredith,", "10", "balas", "emú."], "Lo intentaron otra vez. Según el propio Meredith, gastaban 10 balas por cada emú.", title("Diez balas por cada emú", "Fuente: Wikipedia", "DIC 1932")),
               L("Al final el ejército se fue, y los emús se quedaron.", ["ejército", "emús", "quedaron."])],
              [who("mayor_meredith", at("fin1", "Meredith,"), "Mayor Meredith", "Ejército de Australia", "der", "duda", at("fin2"))]),
        story("q", "Australia", [132, -26, 1710], ["au"], [pin(CAM, "CAMPION")],
              [sc("emus", "Los emús", n=12)],
              [L("¿Qué animal ganaría una guerra en tu pueblo? Te leo en comentarios.", ["animal", "guerra", "comentarios."], card=title("¿Qué animal ganaría en tu pueblo?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🐦 Australia le declaró la guerra a unos pájaros. Y ganaron los pájaros.\n\n• En 1932, unos 20.000 emús arrasaron los campos de trigo\n• El ejército fue con 2 ametralladoras y 10.000 balas\n• Los emús se dispersaban y casi no acertaban\n• Según el informe del mayor Meredith: 10 balas por cada emú\n\n¿Qué animal ganaría una guerra en tu pueblo? 👇\n\nFuentes: Wikipedia, Australian Geographic. Animaciones: G24.\n#australia #emu #historia #curiosidades #g24",
}
