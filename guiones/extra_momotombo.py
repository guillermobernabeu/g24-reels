# «El sello que cambió el canal de sitio»: Nicaragua, Panamá, 1902
# Fuentes (26-12-2026, por el buscador): Museo Postal Smithsonian, JSTOR Daily, La Estrella de Panamá
#  Sello de 1900 con el volcán Momotombo; Bunau-Varilla lo manda a los senadores; 1902: erupción en Martinica; se discute cuánto influyó
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

NI, PA = [-86.5, 12.4], [-79.7, 9.1]
B = "bunau_varilla"
GUION = {
    "name": "extra_momotombo",
    "cover_text": ["NICARAGUA, 1902", "UN SELLO LE QUITÓ", "EL CANAL"],
    "cover_cast": [{"who": B, "x": 540, "gest": "explica"}],
    "hook": {"cam": [-84, 9, 1300], "drift": [0, 0, 1.12], "countries": ["ni"], "pins": [pin(NI, "NICARAGUA", 0.3)],
             "media": [sc("sello108", "El sello del volcán")],
             "lines": [L("El canal de Panamá iba a estar en Nicaragua. Y un sello ayudó a cambiarlo.", ["canal", "Panamá", "Nicaragua.", "sello"])]},
    "stories": [
        story("que", "Nicaragua y Panamá", [-83, 9, 1500], ["ni", "pa"], [pin(NI, "NICARAGUA"), pin(PA, "PANAMÁ")],
              [sc("periodico", "Washington, 1902", titulo="¿DÓNDE EL CANAL?", sello="A VOTAR", sello_t=1.0, tachar=0)],
              [L("En mil novecientos dos, Estados Unidos tenía que elegir. Y muchos preferían Nicaragua.", ["1902,", "Estados", "Unidos", "Nicaragua."], "En 1902, Estados Unidos tenía que elegir. Y muchos preferían Nicaragua.", card=title("Dos sitios para un canal", "Fuente: Museo Postal Smithsonian", "ESTADOS UNIDOS, 1902"))]),
        story("fra", "Panamá", [-83, 9, 1500], ["ni", "pa"], [pin(NI, "NICARAGUA"), pin(PA, "PANAMÁ")],
              [sc("atril", "Philippe Bunau-Varilla", who=B, fondo="liso"), sc("sello108", "La prueba", at("fra2"), marca=True, text="Un volcán echando humo")],
              [L("Un ingeniero francés quería que fuera Panamá. Y encontró un sello de Nicaragua.", ["ingeniero", "francés", "Panamá.", "sello"], card=title("El francés de los sellos", "Fuente: JSTOR Daily", "PHILIPPE BUNAU-VARILLA")),
               L("Salía un volcán echando humo. Compró un montón, y mandó uno a cada senador.", ["volcán", "humo.", "uno", "senador."])]),
        story("mie", "Nicaragua", [-83, 9, 1500], ["ni", "pa"], [pin(NI, "NICARAGUA"), pin(PA, "PANAMÁ")],
              [sc("lista", "El mensaje", who=B, titulo="NICARAGUA", filas=[["Tiene volcanes", .3], ["Tiembla la tierra", 1.2], ["Mejor Panamá", 2.4]])],
              [L("El mensaje era claro: ¿de verdad queréis hacer un canal al lado de esto?", ["claro:", "verdad", "canal", "esto?"], card=title("Miedo al volcán", "Fuente: JSTOR Daily", "UNA CARTA PARA CADA SENADOR"))]),
        story("fin", "Panamá", [-83, 9, 1500], ["pa"], [pin(PA, "PANAMÁ")],
              [sc("linea78", "Y ganó Panamá", hitos=[["1902", "Votan por|Panamá", .3], ["1904", "Empiezan|las obras", 1.2], ["1914", "Se abre|el canal", 2.0]], marca=0)],
              [L("Ganó Panamá. Se discute cuánto pesó el sello, pero Nicaragua se quedó sin canal.", ["Panamá.", "discute", "sello,", "sin"], card=title("Ganó Panamá", "Fuente: JSTOR Daily", "JUNIO DE 1902"))]),
        story("q", "Panamá", [-84, 9, 1300], ["ni", "pa"], [pin(NI, "NICARAGUA"), pin(PA, "PANAMÁ")],
              [sc("sello108", "¿Te habría convencido?")],
              [L("¿A ti te habría convencido? Te leo en comentarios.", ["convencido?", "comentarios."], card=title("¿Te habría convencido?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🌋 El canal de Panamá iba a estar en Nicaragua. Y un sello ayudó a cambiarlo.\n\n• En 1902, el Congreso de Estados Unidos debatía por dónde abrir el canal\n• El ingeniero francés Philippe Bunau-Varilla, interesado en Panamá, mandó a los senadores un sello de Nicaragua con el volcán Momotombo echando humo\n• Ese mismo año, un volcán había arrasado una ciudad en Martinica, y el miedo estaba reciente\n• Los historiadores discuten cuánto influyó el sello: también hubo mucha presión política\n\n¿A ti te habría convencido? 👇\n\nFuentes: Museo Postal Smithsonian, JSTOR Daily, La Estrella de Panamá. Caricaturas y animaciones: G24.\n#panama #nicaragua #canaldepanama #sellos #curiosidades #g24",
}
