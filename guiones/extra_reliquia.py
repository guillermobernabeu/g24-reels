# «Franco tenía en El Pardo la mano de una santa»
# Fuentes (26-12-2026, por el buscador): El Independiente, ACI Prensa, Hispanopedia, archivo Linz (Fundación Juan March)
#  mano izquierda de santa Teresa, en un relicario; carmelitas de Ronda desde 1924; en 1936 se la llevan milicianos; aparece en Málaga en 1937; Franco pide quedársela mientras fuera jefe de Estado; capilla de El Pardo; vuelve a las monjas tras su muerte (1975-1976); hoy el convento, casi sin monjas
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

RON, MAL, PAR = [-5.17, 36.74], [-4.42, 36.72], [-3.77, 40.52]
FR, F2, M = "franco_1940", "franco_mayor", "monja"
GUION = {
    "name": "extra_reliquia",
    "cover_text": ["PALACIO DE EL PARDO", "LA MANO DE UNA SANTA", "SE LA QUEDÓ FRANCO"],
    "cover_cast": [{"who": FR, "x": 300, "gest": "duda"}, {"who": M, "x": 780, "gest": "senala"}],
    "hook": {"cam": [-3.7, 39.4, 2400], "drift": [0, 0, 1.12], "countries": ["es"], "pins": [pin(PAR, "EL PARDO", 0.3)],
             "media": [sc("reliquia", "La mano de santa Teresa")],
             "lines": [L("Franco guardaba en su palacio la mano de una santa. Una mano de verdad.", ["Franco", "mano", "santa.", "verdad."])]},
    "stories": [
        story("ron", "España", [-3.7, 38.8, 3000], ["es"], [pin(RON, "RONDA")],
              [sc("reliquia", "Las carmelitas de Ronda", text="Siglo XVI"), sc("periodico", "Málaga, 1937", at("ron2"), titulo="APARECE LA MANO", sello="MÁLAGA", sello_t=1.6, tachar=False)],
              [L("Era la mano de santa Teresa de Jesús, y la tenían unas monjas de Ronda.", ["santa", "Teresa", "monjas", "Ronda."], card=title("Las monjas de Ronda", "Fuente: El Independiente", "DESDE 1924")),
               L("En la guerra se la llevaron unos milicianos. Y luego la encontraron las tropas de Franco, en Málaga.", ["guerra", "milicianos.", "tropas", "Málaga."])]),
        story("par", "España", [-3.7, 39.4, 3000], ["es"], [pin(PAR, "EL PARDO")],
              [sc("duo", "La petición", a=FR, b=M, na="Franco", nb="Las monjas"), sc("reliquia", "También de vacaciones", at("par2"), viaja=1)],
              [L("Franco pidió quedársela mientras mandara. Y mandó casi cuarenta años.", ["quedársela", "mandara.", "cuarenta", "años."], card=title("Un préstamo muy largo", "Fuente: ACI Prensa", "1937 – 1975")),
               L("La tenía en la capilla de El Pardo. Y cuentan que se la llevaba hasta en verano.", ["capilla", "Pardo.", "llevaba", "verano."])]),
        story("vue", "España", [-3.7, 38.8, 3000], ["es"], [pin(RON, "RONDA")],
              [sc("reliquia", "De vuelta en Ronda", text="De vuelta en Ronda")],
              [L("Cuando murió, su familia la devolvió. Y las monjas la recuperaron.", ["murió,", "familia", "devolvió.", "monjas"], card=title("De vuelta a casa", "Fuente: El Independiente", "TRAS 1975"))]),
        story("q", "España", [-3.7, 39.4, 2400], ["es"], [pin(PAR, "EL PARDO")],
              [sc("lista", "¿Lo sabías?", who=F2, titulo="LA MANO", filas=[["¿Devoción?", 0.4], ["¿Amuleto?", 1.2]])],
              [L("¿Fe o superstición? Te leo en comentarios.", ["Fe", "superstición?", "comentarios."], card=title("¿Tú qué crees?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🕯️ Franco guardaba en su palacio la mano de una santa. Una mano de verdad.\n\n• Es la mano izquierda de santa Teresa de Jesús, dentro de un relicario de plata. La custodiaban las carmelitas de Ronda\n• Se la llevaron en 1936, y en 1937 apareció en Málaga\n• Franco pidió quedársela mientras fuera jefe del Estado, y la tuvo en El Pardo hasta su muerte, en 1975\n• Después volvió a las monjas\n\n¿Fe o superstición? 👇\n\nFuentes: El Independiente, ACI Prensa, Hispanopedia. Caricaturas y animaciones: G24.\n#franco #santateresa #ronda #historiadeespaña #g24",
}
