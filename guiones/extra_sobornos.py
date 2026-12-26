# «Churchill pagó a los generales de Franco»
# Fuentes (26-12-2026, por el buscador): Cuadernos de Historia Contemporánea (UCM) y Hispania Nova (reseñas de «Sobornos», Ángel Viñas), Público, Routledge
#  junio de 1940 a finales de 1942; Juan March de intermediario; entre los receptores, según Viñas, varios generales y Nicolás Franco; pagos de medio millón a dos millones de dólares de la época
#  no se afirma que fuera la causa de la neutralidad; los generales van con un muñeco genérico, sin nombres
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

MAD, LON, NY = [-3.7, 40.4], [-0.13, 51.5], [-74, 40.7]
W, M, F, N, H = "winston_churchill", "juan_march", "franco_1940", "nicolas_franco", "adolf_hitler"
GUION = {
    "name": "extra_sobornos",
    "cover_text": ["ESPAÑA, 1940", "CHURCHILL PAGÓ", "A LOS GENERALES DE FRANCO"],
    "cover_cast": [{"who": W, "x": 300, "gest": "explica"}, {"who": "general_40", "x": 780, "gest": "quieto"}],
    "hook": {"cam": [-3, 45, 1500], "drift": [0, 0, 1.12], "countries": ["es", "gb"], "pins": [pin(LON, "LONDRES", 0.3), pin(MAD, "MADRID", 0.6)],
             "media": [sc("maletin40", "Madrid, 1940")],
             "lines": [L("Churchill pagó a generales de Franco para que España no entrara en la guerra.", ["Churchill", "generales", "Franco", "guerra."])]},
    "stories": [
        story("por", "España", [-3, 45, 1500], ["es", "gb"], [pin(LON, "LONDRES"), pin(MAD, "MADRID")],
              [sc("duo", "Verano de 1940", a=H, b=F, na="Hitler", nb="Franco")],
              [L("Verano de mil novecientos cuarenta. Hitler iba ganando, y Franco se le acercaba.", ["1940.", "Hitler", "ganando,", "Franco"], "Verano de 1940. Hitler iba ganando, y Franco se le acercaba.", card=title("Franco, cerca de Hitler", "Fuente: Hispania Nova", "VERANO DE 1940"))]),
        story("mar", "Reino Unido", [-3, 45, 1500], ["es", "gb"], [pin(LON, "LONDRES"), pin(MAD, "MADRID")],
              [sc("duo", "El intermediario", a=W, b=M, na="Churchill", nb="Juan March"), sc("maletin40", "El reparto", at("mar2"), text="Millones de dólares")],
              [L("Los británicos buscaron a Juan March, un banquero muy rico y con muchos amigos.", ["británicos", "Juan", "March,", "banquero"], card=title("El hombre del dinero", "Fuente: UCM", "JUAN MARCH")),
               L("Él repartió millones de dólares entre militares, para que le quitaran a Franco la idea.", ["millones", "dólares", "militares,", "Franco"])]),
        story("her", "España", [-3.7, 40, 3000], ["es"], [pin(MAD, "MADRID")],
              [sc("duo", "Los hermanos Franco", a=N, b="franco_1940", na="Nicolás", nb="Francisco")],
              [L("Según el historiador Ángel Viñas, cobró hasta Nicolás. El hermano de Franco.", ["Ángel", "Viñas,", "Nicolás.", "hermano"], card=title("Hasta su hermano", "Fuente: Público, Á. Viñas", "SEGÚN ÁNGEL VIÑAS"))]),
        story("fin", "España", [-3.7, 40, 3000], ["es"], [pin(MAD, "MADRID")],
              [sc("lista", "¿Funcionó?", who=M, titulo="¿QUÉ PESÓ MÁS?", filas=[["¿Los sobornos?", .6], ["¿El hambre?", 1.8], ["¿Lo que pedía?", 2.8]])],
              [L("España no entró. Si fue por el dinero, por el hambre, o porque Franco pedía demasiado, aún se discute.", ["España", "dinero,", "hambre,", "demasiado,", "discute."], card=title("Aún se discute", "Fuente: UCM", "1940 – 1942"))]),
        story("q", "España", [-3.7, 40, 2200], ["es"], [pin(MAD, "MADRID")],
              [sc("maletin40", "¿Lo sabías?")],
              [L("¿Tú qué crees? Te leo en comentarios.", ["crees?", "comentarios."], card=title("¿Tú qué crees?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "💼 Churchill pagó a generales de Franco para que España no entrara en la guerra.\n\n• En el verano de 1940 Hitler iba ganando y Franco se le acercaba\n• Los británicos movieron el dinero a través del banquero Juan March\n• Según el historiador Ángel Viñas, entre 1940 y 1942 se repartieron millones de dólares entre militares y personas próximas a Franco, incluido su hermano Nicolás\n• España no entró en la guerra. Cuánto pesaron los sobornos se sigue discutiendo\n\n¿Tú qué crees? 👇\n\nFuentes: Cuadernos de Historia Contemporánea (UCM), Hispania Nova, Público. Caricaturas y animaciones: G24.\n#franco #churchill #juanmarch #historiadeespaña #g24",
}
