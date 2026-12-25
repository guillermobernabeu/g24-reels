# «La guerra que paró el Papa»: canal Beagle, 1978
# Fuentes (25-12-2026, por el buscador): Wikipedia (Operation Soberanía; Papal mediation in the Beagle conflict), La Nación, Infobae, Meganoticias
#  laudo de 1977 a favor de Chile; Argentina lo rechaza en enero de 1978; operación del 22-12-1978; temporal; Samoré; tratado de 1984
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

ISL, BUE, SCL, ROM = [-66.8, -55.15], [-58.4, -34.6], [-70.65, -33.45], [12.45, 41.9]
VID, PIN, JP = "jorge_videla", "augusto_pinochet", "juan_pablo_ii"
GUION = {
    "name": "extra_beagle",
    "cover_text": ["CHILE Y ARGENTINA, 1978", "LA GUERRA", "QUE PARÓ EL PAPA"],
    "cover_cast": [{"who": VID, "x": 210, "gest": "senala"}, {"who": JP, "x": 540, "gest": "explica"}, {"who": PIN, "x": 870, "gest": "brazos"}],
    "hook": {"cam": [-68, -44, 1300], "drift": [0, 0, 1.12], "countries": ["cl", "ar"], "pins": [pin(ISL, "CANAL BEAGLE", 0.3)],
             "media": [sc("canal", "Diciembre de 1978", ar=True, cl=True)],
             "lines": [L("Chile y Argentina estuvieron a unas horas de la guerra por tres islas. Y la paró el Papa.", ["Chile", "Argentina", "horas", "guerra", "tres", "Papa."])]},
    "stories": [
        story("isl", "Canal Beagle", [-67.5, -51, 2600], ["cl", "ar"], [pin(ISL, "LAS TRES ISLAS")],
              [sc("canal", "Picton, Nueva y Lennox"), sc("pergamino", "La decisión de 1977", at("isl2"), titulo="LAS ISLAS", sub="Son de Chile", flags=["cl"], sellos=[{"text": "1977", "t": 1.4, "color": "verde"}])],
              [L("Son tres islas muy pequeñas, en la punta sur de América.", ["pequeñas,", "sur", "América."], card=title("Tres islas en el fin del mundo", "Fuentes: Wikipedia · La Nación", "1977")),
               L("En mil novecientos setenta y siete, un tribunal dijo que eran de Chile.", ["1977,", "tribunal", "Chile."], "En 1977, un tribunal dijo que eran de Chile.")]),
        story("gue", "Tierra del Fuego", [-67, -48, 1900], ["cl", "ar"], [pin(BUE, "BUENOS AIRES"), pin(ISL, "LAS TRES ISLAS", 0.5)],
              [sc("atril", "Jorge Videla, 1978", who=VID, fondo="ar"), sc("canal", "La flota argentina", at("gue2"), ar=True, cl=True, text="22 de diciembre de 1978"), sc("atril", "Augusto Pinochet, 1978", at("gue2", "Enfrente"), who=PIN, fondo="cl")],
              [L("El dictador argentino, Videla, no lo aceptó.", ["Videla,", "no", "aceptó."], card=title("La orden de invadir", "Fuentes: Wikipedia · La Nación", "DIC 1978")),
               L("En diciembre de mil novecientos setenta y ocho mandó sus barcos. Enfrente esperaban los de Pinochet, el dictador de Chile.", ["1978", "barcos.", "Pinochet,", "Chile."], "En diciembre de 1978 mandó sus barcos. Enfrente esperaban los de Pinochet, el dictador de Chile.")],
              [who(VID, at("gue1", "Videla"), "Jorge Videla", "Dictador de Argentina", "der", "senala", until=at("gue2")), who(PIN, at("gue2", "Pinochet"), "Augusto Pinochet", "Dictador de Chile", "der", "brazos")]),
        story("pap", "Canal Beagle", [-67, -48, 1800], ["cl", "ar"], [pin(ISL, "CANAL BEAGLE")],
              [sc("canal", "El temporal", ar=True, temporal=True), sc("atril", "Juan Pablo II", at("pap2"), who=JP, fondo="va"), sc("canal", "Media vuelta", at("pap3"), ar=True, vuelve=.6)],
              [L("Primero, un temporal retrasó el ataque.", ["temporal", "ataque."], card=title("Un temporal y un mensaje", "Fuentes: Meganoticias · Infobae", "22 DIC 1978")),
               L("Y entonces llegó un mensaje del Vaticano. El Papa Juan Pablo Segundo se ofrecía a poner paz.", ["mensaje", "Vaticano.", "Juan", "Pablo", "paz."], "Y entonces llegó un mensaje del Vaticano. El Papa Juan Pablo II se ofrecía a poner paz."),
               L("Argentina aceptó y los barcos dieron la vuelta.", ["aceptó", "vuelta."])],
              [who(JP, at("pap2", "Juan"), "Juan Pablo II", "Papa", "der", "explica")]),
        story("paz", "Canal Beagle", [-67.5, -50, 2300], ["cl", "ar"], [pin(ISL, "ISLAS DE CHILE")],
              [sc("pergamino", "La paz", titulo="TRATADO DE PAZ", sub="Noviembre de 1984", flags=["cl", "ar"], sellos=[{"text": "FIRMADO", "t": 1.2, "color": "verde"}])],
              [L("En mil novecientos ochenta y cuatro firmaron la paz. Y las islas se quedaron en Chile.", ["1984", "paz.", "Chile."], "En 1984 firmaron la paz. Y las islas se quedaron en Chile.", card=title("La paz, seis años después", "Fuentes: Wikipedia · La Nación", "1984"))]),
        story("q", "Canal Beagle", [-67, -46, 1500], ["cl", "ar"], [pin(ISL, "CANAL BEAGLE")],
              [sc("canal", "La guerra que no fue", ar=True, vuelve=.4)],
              [L("¿Conocías esta historia? Te leo en comentarios.", ["historia?", "comentarios."], card=title("La guerra que no fue", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🕊️ Chile y Argentina estuvieron a unas horas de la guerra por tres islas.\n\n• En 1977 un tribunal dio a Chile las islas Picton, Nueva y Lennox\n• Videla no lo aceptó y en diciembre de 1978 mandó su flota\n• Un temporal retrasó el ataque y el Papa Juan Pablo II se ofreció a mediar\n• En 1984 firmaron la paz y las islas quedaron en Chile\n\n¿Conocías esta historia? 👇\n\nFuentes: Wikipedia, La Nación, Infobae, Meganoticias. Caricaturas y animaciones: G24.\n#chile #argentina #historia #beagle #g24",
}
