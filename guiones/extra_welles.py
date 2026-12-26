# «Orson Welles está enterrado en un pozo de Ronda»
# Fuentes (26-12-2026, por el buscador): UPI (8-5-1987), The Olive Press, Vozpópuli, Waymarking (El País)
#  Murió en 1985; cenizas en el pozo del Recreo de San Cayetano, finca del torero Antonio Ordóñez, mayo de 1987; ceremonia con su hija Beatrice
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

RO = [-5.17, 36.74]
O = "orson_welles"
GUION = {
    "name": "extra_welles",
    "cover_text": ["RONDA, MÁLAGA", "ORSON WELLES", "ESTÁ EN ESTE POZO"],
    "cover_cast": [{"who": O, "x": 540, "gest": "quieto"}],
    "hook": {"cam": [-4.5, 38.5, 2300], "drift": [0, 0, 1.12], "countries": ["es"], "pins": [pin(RO, "RONDA", 0.3)],
             "media": [sc("pozo97", "Un pozo en Ronda")],
             "lines": [L("Uno de los grandes del cine está enterrado en un pozo. En Ronda, Málaga.", ["grandes", "cine", "pozo.", "Ronda,", "Málaga."])]},
    "stories": [
        story("que", "Ronda", [-4.7, 38, 2600], ["es"], [pin(RO, "RONDA")],
              [sc("rodaje97", "Orson Welles", titulo="KANE", sub="1941"), sc("atril", "Enamorado de España", at("que2"), who=O, fondo="liso")],
              [L("Es Orson Welles, el de Ciudadano Kane.", ["Orson", "Welles,", "Ciudadano", "Kane."], card=title("El director de «Ciudadano Kane»", "Fuente: The Olive Press", "ORSON WELLES")),
               L("Le volvían loco España y los toros.", ["España", "toros."])]),
        story("poz", "Ronda", [-4.7, 38, 2600], ["es"], [pin(RO, "RONDA")],
              [sc("pozo97", "La finca de Ordóñez", text="Mayo de 1987")],
              [L("Murió en Hollywood. Pero su hija llevó las cenizas a la finca de un amigo torero, Antonio Ordóñez.", ["Hollywood.", "cenizas", "torero,", "Antonio", "Ordóñez."], card=title("La finca de un amigo", "Fuente: UPI", "MAYO DE 1987"))]),
        story("fra", "Ronda", [-4.7, 38, 2600], ["es"], [pin(RO, "RONDA")],
              [sc("pozo97", "Con arena de una plaza de toros")],
              [L("Las metieron en el pozo, y lo taparon con arena de una plaza de toros.", ["pozo,", "arena", "plaza", "toros."], card=title("Un pozo como tumba", "Fuente: UPI", "EN RONDA"))]),
        story("q", "Ronda", [-4.5, 38.5, 2300], ["es"], [pin(RO, "RONDA")],
              [sc("rodaje97", "¿Has estado en Ronda?", titulo="RONDA", sub="FIN")],
              [L("¿Has estado en Ronda? Te leo en comentarios.", ["Ronda?", "comentarios."], card=title("¿Has estado en Ronda?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🎬 Uno de los grandes del cine está enterrado en un pozo. En Ronda, Málaga.\n\n• Orson Welles, director de «Ciudadano Kane», murió en 1985\n• En mayo de 1987 sus cenizas se depositaron en el pozo de una finca de Ronda\n• La finca era de su amigo, el torero Antonio Ordóñez\n• Su hija Beatrice colocó el cofre, que se cubrió con tierra y arena de una plaza de toros\n\n¿Has estado en Ronda? 👇\n\nFuentes: UPI, The Olive Press, Vozpópuli. Caricaturas y animaciones: G24.\n#orsonwelles #ronda #malaga #cine #g24",
}
