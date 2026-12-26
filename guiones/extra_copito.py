# «Copito de Nieve, el gorila blanco que vino de la Guinea española»
# Fuentes (26-12-2026, por el buscador): IFLScience, NBC News, Guinness World Records, Wikipedia
#  octubre de 1966, Río Muni (Guinea española): un agricultor, Benito Mañé, mata al grupo y encuentra la cría; la compra Jordi Sabater Pi; Barcelona; portada de National Geographic en marzo de 1967; 37 años en el zoo; más de 20 hijos, ninguno albino; muere el 24-11-2003
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

BAR, RIO = [2.17, 41.39], [10.1, 1.6]
P = "sabater_pi"
GUION = {
    "name": "extra_copito",
    "cover_text": ["GUINEA ESPAÑOLA, 1966", "EL GORILA BLANCO", "NO HUBO OTRO IGUAL"],
    "cover_cast": [{"who": P, "x": 540, "gest": "saluda"}],
    "hook": {"cam": [6, 10, 1300], "drift": [0, 0, 1.12], "countries": ["es", "gq"], "pins": [pin(RIO, "RÍO MUNI", 0.3)],
             "media": [sc("copito", "Copito de Nieve")],
             "lines": [L("El gorila más famoso del mundo era blanco. Y salió de una colonia española.", ["gorila", "blanco.", "colonia", "española."])]},
    "stories": [
        story("sel", "Guinea", [6, 10, 1450], ["es", "gq"], [pin(RIO, "RÍO MUNI")],
              [sc("copito", "Río Muni, octubre de 1966"), sc("atril", "Jordi Sabater Pi", at("sel2"), who=P, fondo="liso")],
              [L("En mil novecientos sesenta y seis, un agricultor mató a su grupo. La cría era blanca, y se la llevó.", ["1966,", "agricultor", "cría", "blanca,"], "En 1966, un agricultor mató a su grupo. La cría era blanca, y se la llevó.", card=title("Una cría blanca", "Fuente: Wikipedia", "GUINEA, 1966")),
               L("Se la compró un naturalista español, que la tuvo en casa jugando con sus hijos.", ["naturalista", "casa", "jugando", "hijos."])]),
        story("zoo", "España", [2.2, 40, 2600], ["es"], [pin(BAR, "BARCELONA")],
              [sc("copito", "Zoo de Barcelona", zoo=1, flashes=1, text="Copito de Nieve")],
              [L("Acabó en el zoo de Barcelona. Le pusieron Copito de Nieve, y salió en portadas de medio mundo.", ["zoo", "Barcelona.", "Copito", "Nieve,", "portadas"], card=title("Portada en 1967", "Fuente: IFLScience", "NATIONAL GEOGRAPHIC"))]),
        story("fin", "España", [2.2, 40, 2700], ["es"], [pin(BAR, "BARCELONA")],
              [sc("lista", "37 años en el zoo", who=P, titulo="COPITO", filas=[["Más de 20 hijos", 0.4], ["Ninguno blanco", 1.2], ["Murió en 2003", 2.0]])],
              [L("Tuvo más de veinte hijos, y ninguno salió blanco. Murió en dos mil tres.", ["veinte", "ninguno", "blanco.", "2003."], "Tuvo más de veinte hijos, y ninguno salió blanco. Murió en 2003.", card=title("No ha habido otro", "Fuentes: NBC News · Guinness", "1966 – 2003"))]),
        story("q", "España", [2.2, 40, 2400], ["es"], [pin(BAR, "BARCELONA")],
              [sc("copito", "¿Lo viste?", zoo=1)],
              [L("¿Llegaste a verlo? Te leo en comentarios.", ["verlo?", "comentarios."], card=title("¿Llegaste a verlo?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🦍 El gorila más famoso del mundo era blanco. Y salió de una colonia española.\n\n• En octubre de 1966, un agricultor de Río Muni (Guinea española) mató a su grupo y se quedó con la cría\n• Se la compró el naturalista Jordi Sabater Pi, que la envió al zoo de Barcelona\n• En marzo de 1967 fue portada de National Geographic\n• Tuvo más de 20 hijos, ninguno albino. Murió en noviembre de 2003\n• Es el único gorila albino que se conoce\n\n¿Llegaste a verlo? 👇\n\nFuentes: IFLScience, NBC News, Guinness World Records, Wikipedia. Caricaturas y animaciones: G24.\n#copitodenieve #barcelona #guineaecuatorial #curiosidades #g24",
}
