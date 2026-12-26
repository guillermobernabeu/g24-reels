# «El mapa de internet que se coló en un conflicto»: isla Calero, Costa Rica y Nicaragua, 2010
# Fuentes (26-12-2026, por el buscador): La Nación (Costa Rica), The Tico Times, swissinfo, Semanario Universidad, El Financiero CR
#  Nov-2010: Google reconoce el error; Pastora dirigía el dragado y negó basarse en Google; La Haya da la razón a Costa Rica (16-12-2015) y fija 378.890,59 dólares (2-2-2018)
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

IC = [-83.68, 10.92]
E = "eden_pastora"
GUION = {
    "name": "extra_calero",
    "cover_text": ["COSTA RICA, 2010", "GOOGLE MAPS", "LES CAMBIÓ LA FRONTERA"],
    "cover_cast": [{"who": E, "x": 540, "gest": "senala"}],
    "hook": {"cam": [-84.5, 11.5, 2300], "drift": [0, 0, 1.12], "countries": ["cr", "ni"], "pins": [pin(IC, "ISLA CALERO", 0.3)],
             "media": [sc("pantalla99", "El mapa equivocado")],
             "lines": [L("Un fallo de Google Maps acabó en medio de una pelea entre dos países.", ["fallo", "Google", "Maps", "pelea", "países."])]},
    "stories": [
        story("que", "Río San Juan", [-84.5, 11.5, 2500], ["cr", "ni"], [pin(IC, "ISLA CALERO")],
              [sc("draga99", "La draga, en el río", text="Octubre de 2010"), sc("atril", "Edén Pastora", at("que2"), who=E, fondo="ni")],
              [L("En dos mil diez, Nicaragua dragaba un río y se metió en una isla que Costa Rica dice que es suya.", ["2010,", "Nicaragua", "isla", "Costa", "Rica"], "En 2010, Nicaragua dragaba un río y se metió en una isla que Costa Rica dice que es suya.", card=title("La isla Calero", "Fuente: The Tico Times", "OTOÑO DE 2010")),
               L("Al mando iba un exguerrillero, Edén Pastora.", ["exguerrillero,", "Edén", "Pastora."])]),
        story("goo", "Río San Juan", [-84.5, 11.5, 2500], ["cr", "ni"], [pin(IC, "ISLA CALERO")],
              [sc("pantalla99", "Google rectifica", arregla=True), sc("periodico", "La respuesta de Pastora", at("goo2"), titulo="«ES UNA TONTERÍA»", tachar=0, sello="2010", sello_t=1.0)],
              [L("Y en Google Maps la isla salía en Nicaragua. Google admitió el error y lo cambió.", ["Google", "Maps", "error", "cambió."], card=title("Google admite el fallo", "Fuente: La Nación", "NOVIEMBRE DE 2010")),
               L("Pastora lo negó: decía que él miraba los tratados, no el mapa.", ["negó:", "tratados,", "mapa."])]),
        story("jue", "La Haya", [-84.5, 11.5, 2500], ["cr", "ni"], [pin(IC, "ISLA CALERO")],
              [sc("linea78", "Los jueces deciden", hitos=[["2010", "Empieza|la pelea", .3], ["2015", "Gana|Costa Rica", 1.6], ["2018", "Nicaragua|paga", 3.8]], marca=1)],
              [L("Lo resolvió el tribunal de La Haya. La isla era de Costa Rica, y Nicaragua tuvo que pagar los daños.", ["La", "Haya.", "Costa", "Rica,", "pagar"], card=title("Gana Costa Rica", "Fuentes: swissinfo · El Financiero", "2015 Y 2018"))]),
        story("q", "Costa Rica", [-84.5, 11.5, 2300], ["cr", "ni"], [pin(IC, "ISLA CALERO")],
              [sc("pantalla99", "¿Te fías?")],
              [L("¿A ti dónde te ha metido el GPS? Te leo en comentarios.", ["GPS?", "comentarios."], card=title("¿Te fías del mapa?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🗺️ Un fallo de Google Maps acabó en medio de una pelea entre dos países.\n\n• En 2010 Nicaragua dragaba el río San Juan y entró en una zona que Costa Rica consideraba suya\n• Google Maps situaba la isla Calero en Nicaragua. La empresa reconoció el error y lo corrigió\n• Edén Pastora, jefe del dragado, negó haberse guiado por ese mapa\n• En 2015 la Corte de La Haya dio la razón a Costa Rica, y en 2018 fijó una indemnización de unos 379.000 dólares\n\n¿A ti dónde te ha metido el GPS? 👇\n\nFuentes: La Nación (Costa Rica), The Tico Times, swissinfo, El Financiero. Caricaturas y animaciones: G24.\n#costarica #nicaragua #googlemaps #fronteras #g24",
}
