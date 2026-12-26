# «El país que echó a su ejército a mazazos»
# Fuentes (26-12-2026, por el buscador): The Tico Times, La Nación (Costa Rica), CNN en Español
#  1-12-1948: José Figueres rompe con un mazo un muro del Cuartel Bellavista; hoy es el Museo Nacional; artículo 12 de la Constitución de 1949; dinero a educación, salud y cultura; tiene policía
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

SJ = [-84.07, 9.93]
P = "jose_figueres"
GUION = {
    "name": "extra_costarica",
    "cover_text": ["COSTA RICA, 1948", "ADIÓS AL EJÉRCITO", "A GOLPE DE MAZO"],
    "cover_cast": [{"who": P, "x": 540, "gest": "saluda"}],
    "hook": {"cam": [-84, 16, 1300], "drift": [0, 0, 1.15], "countries": ["cr"], "pins": [pin(SJ, "COSTA RICA", 0.3)],
             "media": [sc("cuartel", "San José, 1948", who=P, mazo=True)],
             "lines": [L("Este país se quedó sin ejército a propósito. Su presidente cogió un mazo.", ["sin", "ejército", "propósito.", "presidente", "mazo."])]},
    "stories": [
        story("maz", "Costa Rica", [-84, 16, 1500], ["cr"], [pin(SJ, "SAN JOSÉ")],
              [sc("atril", "José Figueres", who=P, fondo="liso"), sc("cuartel", "Cuartel Bellavista", at("maz2"), who=P, mazo=True, text="1 de diciembre de 1948")],
              [L("Era Costa Rica, en mil novecientos cuarenta y ocho. Acababa de salir de una guerra civil.", ["Costa", "Rica,", "1948.", "guerra", "civil."], "Era Costa Rica, en 1948. Acababa de salir de una guerra civil.", card=title("Costa Rica, 1948", "Fuente: The Tico Times", "TRAS LA GUERRA")),
               L("José Figueres fue al cuartel más importante, y le pegó un mazazo al muro.", ["Figueres", "cuartel", "mazazo", "muro."])]),
        story("mus", "Costa Rica", [-84, 16, 1500], ["cr"], [pin(SJ, "SAN JOSÉ")],
              [sc("cuartel", "De cuartel a museo", museo=True, text="Museo Nacional"), sc("lista", "El dinero, a otra cosa", at("mus2"), who=P, titulo="EL DINERO, A", filas=[["Escuelas", .4], ["Hospitales", 1.1], ["Cultura", 1.8]])],
              [L("El cuartel hoy es un museo.", ["cuartel", "museo."], card=title("El cuartel, un museo", "Fuente: La Nación", "HOY")),
               L("Y el dinero de los soldados se fue a escuelas y a hospitales.", ["dinero", "soldados", "escuelas", "hospitales."])]),
        story("ley", "Costa Rica", [-84, 16, 1500], ["cr"], [pin(SJ, "SAN JOSÉ")],
              [sc("pergamino", "La Constitución", titulo="CONSTITUCIÓN", sub="Artículo 12, 1949", flags=["cr"], sello="SIN EJÉRCITO", sello_t=1.6)],
              [L("Lo pusieron en la Constitución. Tienen policía, pero ejército no.", ["Constitución.", "policía,", "ejército", "no."], card=title("Está en la Constitución", "Fuente: CNN en Español", "DESDE 1949"))]),
        story("q", "Costa Rica", [-84, 16, 1300], ["cr"], [pin(SJ, "COSTA RICA")],
              [sc("cuartel", "¿Tú lo harías?", museo=True)],
              [L("¿Podría España hacer lo mismo? Te leo en comentarios.", ["España", "mismo?", "comentarios."], card=title("¿Lo haría España?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🔨 Este país se quedó sin ejército a propósito. Su presidente cogió un mazo.\n\n• El 1 de diciembre de 1948, José Figueres rompió un muro del Cuartel Bellavista, en San José, para anunciar el fin del ejército de Costa Rica\n• El cuartel es hoy el Museo Nacional\n• La Constitución de 1949 lo prohíbe como institución permanente. Sí hay policía\n• El dinero se orientó a educación, salud y cultura\n\n¿Podría España hacer lo mismo? 👇\n\nFuentes: The Tico Times, La Nación (Costa Rica), CNN en Español. Caricaturas y animaciones: G24.\n#costarica #ejercito #historia #curiosidades #g24",
}
