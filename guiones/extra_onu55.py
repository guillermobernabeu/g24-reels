# «España entró en la ONU en un pack de 16»
# Fuentes (26-12-2026, por el buscador): UNED (Historia y Política), UCM (Lleonart), Wikipedia, El Orden Mundial
#  1946 la ONU recomienda retirar embajadores; 1950 lo revoca; 14-12-1955 entran 16 países de golpe; Japón y Mongolia se quedan fuera
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

MAD, NYC = [-3.7, 40.4], [-73.97, 40.75]
F, R = "franco_1940", "dean_rusk"
P16 = ["al", "at", "bg", "kh", "lk", "fi", "hu", "ie", "it", "jo", "la", "ly", "np", "pt", "ro", "es"]
GUION = {
    "name": "extra_onu55",
    "cover_text": ["DICIEMBRE DE 1955", "FRANCO ENTRÓ EN LA ONU", "EN UN PACK DE 16"],
    "cover_cast": [{"who": F, "x": 540, "gest": "saluda"}],
    "hook": {"cam": [-3.7, 40, 2000], "drift": [0, 0, 1.12], "countries": ["es"], "pins": [pin(MAD, "MADRID", 0.3)],
             "media": [sc("lote73", "Naciones Unidas, 1955", flags=P16)],
             "lines": [L("La España de Franco entró en la ONU en un lote, con otros quince países.", ["Franco", "ONU", "lote,", "quince"], "La España de Franco entró en la ONU en un lote, con otros 15 países.")]},
    "stories": [
        story("que", "España", [-3.7, 40, 2900], ["es"], [pin(MAD, "MADRID")],
              [sc("periodico", "Diciembre de 1946", titulo="ESPAÑA, AISLADA", sello="SIN EMBAJADORES", sello_t=1.8, tachar=0)],
              [L("Nueve años antes, la ONU no quería ni verla. Pidió a todos que sacaran a sus embajadores de Madrid.", ["Nueve", "años", "ONU", "embajadores", "Madrid."], card=title("España, aislada", "Fuente: El Orden Mundial", "1946"))]),
        story("por", "España", [-3.7, 40, 2900], ["es"], [pin(MAD, "MADRID")],
              [sc("duo", "La Guerra Fría", a="dwight_eisenhower", b=F, na="Estados Unidos", nb="Franco"), sc("lote73", "Todos a la vez", at("por2"), flags=P16, text="Unos por otros")],
              [L("Pero llegó la Guerra Fría, y Estados Unidos necesitaba amigos.", ["Guerra", "Fría,", "Estados", "Unidos", "amigos."], card=title("Todos a la vez", "Fuente: UNED", "DICIEMBRE DE 1955")),
               L("Los dos bloques se vetaban a sus países. Así que los metieron a todos juntos.", ["bloques", "vetaban", "todos", "juntos."])]),
        story("jun", "España", [-3.7, 40, 2900], ["es"], [pin(MAD, "MADRID")],
              [sc("lista", "En el mismo lote", who=F, titulo="LOS NUEVOS", filas=[["Italia y Portugal", .3], ["Albania y Hungría", 1.3], ["Nepal y Camboya", 2.3]])],
              [L("En el mismo paquete iban Italia, la Albania comunista, y hasta Nepal.", ["paquete", "Italia,", "Albania", "comunista,", "Nepal."], card=title("Un pack muy raro", "Fuente: Wikipedia", "16 PAÍSES"))]),
        story("q", "España", [-3.7, 40, 2200], ["es"], [pin(MAD, "MADRID")],
              [sc("lote73", "¿Hicieron bien?", flags=P16)],
              [L("¿Hicieron bien en dejarla entrar? Te leo en comentarios.", ["bien", "entrar?", "comentarios."], card=title("¿Hicieron bien?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🇺🇳 La España de Franco entró en la ONU en un lote, con otros 15 países.\n\n• En 1946 la ONU recomendó retirar a los embajadores de Madrid\n• En plena Guerra Fría, cada bloque frenaba a los candidatos del otro\n• El 14 de diciembre de 1955 se desbloqueó con un paquete de 16 países\n• Iban juntos Italia, Portugal, Irlanda, Austria, Albania, Hungría, Nepal o Camboya\n• Japón y Mongolia se quedaron fuera\n\n¿Hicieron bien en dejarla entrar? 👇\n\nFuentes: UNED, UCM, El Orden Mundial. Caricaturas y animaciones: G24.\n#onu #franco #guerrafria #historiadeespaña #g24",
}
