# «El país que le dijo que no a Napoleón»: San Marino
# Fuentes (25-12-2026, por el buscador): Wikipedia (History of San Marino), Gobierno de San Marino (gov.sm), Universidad de Milán (Rondelli), weecheng.com
#  1797: Napoleón ofrece ampliar el territorio hasta el mar y lo rechazan; 1849: refugio a Garibaldi; Garibaldi respeta que no entre en Italia; tratado de 1862
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

SMR = [12.45, 43.94]
N, G = "napoleon", "garibaldi"
GUION = {
    "name": "extra_sanmarino",
    "cover_text": ["SAN MARINO", "LE DIJO QUE NO", "A NAPOLEÓN"],
    "cover_cast": [{"who": N, "x": 540, "gest": "duda"}],
    "hook": {"cam": [12, 40.6, 2300], "drift": [0, 0, 1.12], "countries": ["it", "sm"], "pins": [pin(SMR, "SAN MARINO", 0.3)],
             "media": [sc("titano", "San Marino, dentro de Italia")],
             "lines": [L("Napoleón le ofreció más tierras a este país enano. Y le dijeron que no.", ["Napoleón", "tierras", "enano.", "no."])]},
    "stories": [
        story("nap", "San Marino", [12, 40.8, 3000], ["it", "sm"], [pin(SMR, "SAN MARINO")],
              [sc("duo", "La oferta de 1797", a=N, b="burgues", na="Napoleón", nb="San Marino"), sc("titano", "Se quedan como están", at("nap2"), text="Gracias, pero no")],
              [L("Es San Marino, y está dentro de Italia. Napoleón les ofreció terreno hasta el mar.", ["San", "Marino,", "Italia.", "mar."], card=title("Terreno hasta el mar", "Fuente: Gobierno de San Marino", "1797")),
               L("Prefirieron seguir pequeños y no meterse en líos. Y cuando Napoleón cayó, ellos seguían ahí.", ["pequeños", "líos.", "Napoleón", "ahí."])]),
        story("gar", "San Marino", [12, 40.8, 3300], ["it", "sm"], [pin(SMR, "SAN MARINO")],
              [sc("titano", "Garibaldi pide refugio", who=G, text="Año 1849")],
              [L("Medio siglo después llegó Garibaldi, huyendo de los austriacos. Y le dieron refugio.", ["Garibaldi,", "huyendo", "austriacos.", "refugio."], card=title("Refugio para Garibaldi", "Fuente: Wikipedia", "1849"))]),
        story("uni", "Italia", [12, 40.8, 2700], ["it", "sm"], [pin(SMR, "SAN MARINO")],
              [sc("pergamino", "Tratado de amistad", titulo="SAN MARINO E ITALIA", sub="Tratado de amistad, 1862", flags=["sm", "it"], sellos=[{"text": "AMIGOS", "t": 1.8}])],
              [L("Cuando Garibaldi unió Italia, se acordó del favor. Y San Marino se quedó fuera, como quería.", ["Garibaldi", "Italia,", "favor.", "fuera,"], card=title("Favor con favor se paga", "Fuente: Wikipedia", "1862"))]),
        story("q", "San Marino", [12, 40.6, 2300], ["it", "sm"], [pin(SMR, "SAN MARINO")],
              [sc("titano", "¿Tú qué habrías dicho?")],
              [L("¿Tú le habrías dicho que no a Napoleón? Te leo en comentarios.", ["no", "Napoleón?", "comentarios."], card=title("¿Tú qué habrías dicho?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🏰 Napoleón le ofreció más tierras a este país enano. Y le dijeron que no.\n\n• En 1797, Napoleón ofreció a San Marino ampliar su territorio hasta el mar, y lo rechazaron\n• En 1849 dieron refugio a Garibaldi, que huía de los austriacos\n• Cuando se unificó Italia, Garibaldi defendió que San Marino siguiera fuera, y en 1862 firmaron un tratado de amistad\n\n¿Tú le habrías dicho que no? 👇\n\nFuentes: Gobierno de San Marino, Wikipedia. Caricaturas y animaciones: G24.\n#sanmarino #napoleon #italia #historia #g24",
}
