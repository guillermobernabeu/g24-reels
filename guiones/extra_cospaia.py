# «El país que nació por un despiste»
# Fuentes (26-12-2026, por el buscador): Finestre sull'Arte, Wikipedia (Republic of Cospaia), Umbria Tourism
#  Cospaia; 1440-1441; Eugenio IV cede Sansepolcro a Florencia; frontera en el torrente Rio, y había dos; 2,5 km por 500 m; sin ejército ni cárcel; tabaco; 1826, 14 cabezas de familia, una moneda de plata
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

COS = [12.18, 43.55]
G = "granjero_it"
GUION = {
    "name": "extra_cospaia",
    "cover_text": ["COSPAIA, ITALIA", "UN PAÍS NACIDO", "POR UN DESPISTE"],
    "cover_cast": [{"who": G, "x": 540, "gest": "brazos"}],
    "hook": {"cam": [12.5, 43, 1900], "drift": [0, 0, 1.12], "countries": ["it"], "pins": [pin(COS, "COSPAIA", 0.3)],
             "media": [sc("rios70", "Una frontera, dos ríos", franja=1, a=1.6, text="COSPAIA")],
             "lines": [L("Un país nació porque dos vecinos se confundieron de río. Y duró casi cuatrocientos años.", ["país", "confundieron", "río.", "cuatrocientos", "años."], "Un país nació porque dos vecinos se confundieron de río. Y duró casi 400 años.")]},
    "stories": [
        story("que", "Italia", [12.5, 43, 2400], ["it"], [pin(COS, "COSPAIA")],
              [sc("pergamino", "El trato", titulo="LA FRONTERA", sub="Será el río Rio", flags=[], sello="FIRMADO", sello_t=2.4), sc("rios70", "Pero había dos", at("que2"), franja=1, a=2.6, text="¿DE QUIÉN?")],
              [L("Hacia mil cuatrocientos cuarenta, el papa entregó unas tierras a Florencia. La frontera sería un arroyo llamado Rio.", ["1440,", "papa", "Florencia.", "arroyo", "Rio."], "Hacia 1440, el papa entregó unas tierras a Florencia. La frontera sería un arroyo llamado Rio.", card=title("Un arroyo de frontera", "Fuente: Finestre sull’Arte", "HACIA 1440")),
               L("Pero había dos arroyos con ese nombre. Y cada uno eligió el suyo.", ["dos", "arroyos", "nombre.", "suyo."])]),
        story("lib", "Italia", [12.5, 43, 2400], ["it"], [pin(COS, "COSPAIA")],
              [sc("lista", "Cospaia, un país libre", who=G, titulo="NO HAY…", filas=[["Impuestos", .3], ["Ejército", 1.2], ["Cárcel", 2.0]])],
              [L("La franja de en medio quedó sin dueño, y sus vecinos se declararon independientes. Sin impuestos ni ejército.", ["sin", "dueño,", "independientes.", "impuestos", "ejército."], card=title("Medio kilómetro de ancho", "Fuente: Finestre sull’Arte", "SIN DUEÑO"))]),
        story("fin", "Italia", [12.5, 43, 2400], ["it"], [pin(COS, "COSPAIA")],
              [sc("rios70", "Un país de tabaco", franja=1, a=0, tabaco=1)],
              [L("Se hicieron famosos por el tabaco. Hasta que en mil ochocientos veintiséis se lo repartieron los vecinos.", ["tabaco.", "1826", "repartieron"], "Se hicieron famosos por el tabaco. Hasta que en 1826 se lo repartieron los vecinos.", card=title("Adiós a Cospaia", "Fuente: Umbria Tourism", "1826"))]),
        story("q", "Italia", [12.5, 43, 1900], ["it"], [pin(COS, "COSPAIA")],
              [sc("rios70", "¿Lo sabías?", franja=1, a=0, text="COSPAIA")],
              [L("¿Te habrías quedado a vivir? Te leo en comentarios.", ["quedado", "vivir?", "comentarios."], card=title("¿Te habrías quedado?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🗺️ Un país nació porque dos vecinos se confundieron de río.\n\n• Hacia 1440 el papa Eugenio IV cedió unas tierras a Florencia, con un arroyo llamado Rio como frontera\n• Había dos arroyos con ese nombre, y la franja de en medio quedó sin dueño\n• Los vecinos de Cospaia se declararon independientes: sin ejército ni cárcel\n• Vivieron del tabaco hasta 1826, cuando se repartió entre la Toscana y el papa\n\n¿Te habrías quedado a vivir? 👇\n\nFuentes: Finestre sull’Arte, Wikipedia, Umbria Tourism. Caricaturas y animaciones: G24.\n#cospaia #italia #fronteras #historia #g24",
}
