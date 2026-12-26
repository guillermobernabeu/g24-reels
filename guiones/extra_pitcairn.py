# «La isla donde viven los nietos de unos amotinados»
# Fuentes (26-12-2026, por el buscador): Wikipedia (Pitcairn Islanders), IFLScience, Primera Hora, CIA World Factbook
#  1790, nueve amotinados del Bounty con tahitianos; quemaron el barco; máximo 233 en 1937; unos 50 habitantes; única colonia británica en el Pacífico
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

PIT = [-130.1, -25.07]
M = "marino_uk"
GUION = {
    "name": "extra_pitcairn",
    "cover_text": ["ISLA PITCAIRN, PACÍFICO", "50 VECINOS", "HIJOS DE UN MOTÍN"],
    "cover_cast": [{"who": M, "x": 540, "gest": "explica"}],
    "hook": {"cam": [-108, -29, 760], "drift": [0, 0, 1.12], "countries": ["cl"], "pins": [pin(PIT, "PITCAIRN", 0.3)],
             "media": [sc("isla69", "Año 1790", arde=1)],
             "lines": [L("Robaron un barco, lo quemaron, y se escondieron en una isla. Sus descendientes siguen allí.", ["Robaron", "barco,", "quemaron,", "isla.", "descendientes"])]},
    "stories": [
        story("que", "Océano Pacífico", [-108, -29, 760], ["cl"], [pin(PIT, "PITCAIRN")],
              [sc("isla69", "El Bounty", text="Llegan nueve amotinados"), sc("atril", "Marineros en motín", at("que2"), who=M, fondo="gb")],
              [L("Es Pitcairn, en mitad del Pacífico. En mil setecientos noventa llegó el Bounty.", ["Pitcairn,", "Pacífico.", "1790", "Bounty."], "Es Pitcairn, en mitad del Pacífico. En 1790 llegó el Bounty.", card=title("El motín del Bounty", "Fuente: Wikipedia", "AÑO 1790")),
               L("La tripulación se había rebelado contra su capitán, y huía de la justicia.", ["rebelado", "capitán,", "justicia."])]),
        story("que3", "Océano Pacífico", [-108, -29, 760], ["cl"], [pin(PIT, "PITCAIRN")],
              [sc("isla69", "Sin barco", arde=1, text="Que nadie los encuentre")],
              [L("Se quedaron nueve, con un grupo de tahitianos. Y quemaron el barco para que nadie los encontrara.", ["nueve,", "tahitianos.", "quemaron", "encontrara."], card=title("Quemaron su barco", "Fuente: Wikipedia", "SIN VUELTA ATRÁS"))]),
        story("hoy", "Océano Pacífico", [-108, -29, 760], ["cl"], [pin(PIT, "PITCAIRN")],
              [sc("isla69", "Pitcairn, hoy", casas=1, text="Unos 50 vecinos")],
              [L("Hoy es territorio británico, y viven unas cincuenta personas. Muchas descienden de aquellos marineros.", ["británico,", "cincuenta", "descienden", "marineros."], "Hoy es territorio británico, y viven unas 50 personas. Muchas descienden de aquellos marineros.", card=title("Unos 50 vecinos", "Fuente: IFLScience", "HOY"))]),
        story("q", "Océano Pacífico", [-108, -29, 760], ["cl"], [pin(PIT, "PITCAIRN")],
              [sc("isla69", "¿Te mudarías?", casas=1)],
              [L("¿Te irías a vivir allí? Te leo en comentarios.", ["vivir", "allí?", "comentarios."], card=title("¿Te mudarías?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🏝️ Robaron un barco, lo quemaron y se escondieron en una isla. Sus descendientes siguen allí.\n\n• En 1790, nueve amotinados del Bounty llegaron a Pitcairn con un grupo de tahitianos\n• Quemaron el barco para que nadie los encontrara\n• La isla llegó a tener 233 vecinos en 1937; hoy son unos 50\n• Es un territorio británico, el último que queda en el Pacífico\n\n¿Te irías a vivir allí? 👇\n\nFuentes: Wikipedia, IFLScience, CIA World Factbook. Caricaturas y animaciones: G24.\n#pitcairn #bounty #islas #pacifico #g24",
}
