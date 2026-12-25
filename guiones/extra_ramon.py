# «El hermano republicano de Franco»: Ramón Franco
# Fuentes (25-12-2026, por el buscador): Biografías y Vidas, Wikipedia, The Spectator (20-12-1930), Universidad Internacional de Andalucía
#  Plus Ultra, enero-febrero de 1926, de Palos a Buenos Aires; 15-12-1930, Cuatro Vientos: octavillas sobre Madrid, quería bombardear el Palacio Real y no lo hizo; en la guerra acaba con su hermano; muere en octubre de 1938
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

MAD, PAL, BUE = [-3.7, 40.42], [-6.89, 37.23], [-58.38, -34.6]
R, F = "ramon_franco", "franco_1940"
GUION = {
    "name": "extra_ramon",
    "cover_text": ["RAMÓN FRANCO", "EL HERMANO", "REPUBLICANO DE FRANCO"],
    "cover_cast": [{"who": R, "x": 300, "gest": "brazos"}, {"who": F, "x": 780, "gest": "explica"}],
    "hook": {"cam": [-3.4, 39.8, 2400], "drift": [0, 0, 1.12], "countries": ["es"], "pins": [pin(MAD, "MADRID", 0.3)],
             "media": [sc("duo", "Los hermanos Franco", a=R, b=F, na="Ramón", nb="Francisco")],
             "lines": [L("Franco tenía un hermano republicano, que quiso bombardear el palacio del rey.", ["Franco", "hermano", "republicano,", "palacio"])]},
    "stories": [
        story("vue", "Atlántico", [-30, 8, 780], ["es", "ar"], [pin(PAL, "PALOS"), pin(BUE, "BUENOS AIRES", 0.5)],
              [sc("hidro", "El Plus Ultra", text="Plus Ultra, 1926"), sc("periodico", "Un héroe", at("vue2"), titulo="¡LLEGAN A AMÉRICA!", sello="1926", tachar=False)],
              [L("Se llamaba Ramón, y en mil novecientos veintiséis voló de España a Argentina en un hidroavión.", ["Ramón,", "1926", "Argentina", "hidroavión."], "Se llamaba Ramón, y en 1926 voló de España a Argentina en un hidroavión.", card=title("De España a Argentina, volando", "Fuente: Universidad Int. de Andalucía", "1926")),
               L("Se hizo famosísimo. Por entonces, el famoso de la familia era él.", ["famosísimo.", "familia", "él."])]),
        story("oct", "Madrid", [-3.4, 39.6, 3000], ["es"], [pin(MAD, "MADRID")],
              [sc("hidro", "15 de diciembre de 1930", madrid=True), sc("atril", "Ramón Franco", at("oct2"), who=R, fondo="liso")],
              [L("En mil novecientos treinta se rebeló contra el rey: cogió un avión, y voló hacia el Palacio Real.", ["1930", "rey:", "avión,", "Palacio", "Real."], "En 1930 se rebeló contra el rey: cogió un avión, y voló hacia el Palacio Real.", card=title("Un avión contra el rey", "Fuente: Biografías y Vidas", "DIC 1930")),
               L("Al final no tiró bombas. Tiró papeles, anunciando la República.", ["no", "bombas.", "papeles,", "República."], card=title("No cayeron bombas, sino papeles", "Fuente: The Spectator", "DIC 1930"))]),
        story("gue", "España", [-3, 39.8, 2700], ["es"], [pin(MAD, "MADRID"), pin([2.65, 39.57], "MALLORCA", 0.5)],
              [sc("duo", "En el mismo bando", a=R, b=F, na="Ramón", nb="Francisco"), sc("hidro", "Octubre de 1938", at("gue2"))],
              [L("Pero en la Guerra Civil acabó en el bando de su hermano.", ["Guerra", "Civil", "hermano."], card=title("Se pasó al bando de Franco", "Fuente: Wikipedia", "GUERRA CIVIL")),
               L("Y murió en octubre de mil novecientos treinta y ocho, pilotando un hidroavión.", ["murió", "1938,", "hidroavión."], "Y murió en octubre de 1938, pilotando un hidroavión.", card=title("Murió volando", "Fuente: Wikipedia", "OCT 1938"))]),
        story("q", "España", [-3.4, 39.8, 2400], ["es"], [pin(MAD, "MADRID")],
              [sc("hidro", "Ramón Franco")],
              [L("¿Sabías que Franco tenía este hermano? Te leo en comentarios.", ["Franco", "hermano?", "comentarios."], card=title("¿Lo sabías?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "✈️ Franco tenía un hermano republicano, que quiso bombardear el palacio del rey.\n\n• En 1926, Ramón Franco voló de España a Argentina en el hidroavión Plus Ultra y se hizo famosísimo\n• En diciembre de 1930 se rebeló contra el rey y voló hacia el Palacio Real. No tiró bombas, tiró papeles anunciando la República\n• En la Guerra Civil acabó en el bando de su hermano, y murió en 1938 pilotando un hidroavión\n\n¿Lo sabías? 👇\n\nFuentes: Biografías y Vidas, The Spectator, Universidad Internacional de Andalucía, Wikipedia. Caricaturas y animaciones: G24.\n#franco #ramonfranco #plusultra #historiadeespaña #g24",
}
