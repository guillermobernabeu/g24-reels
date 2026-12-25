# «Cuando Jordi estaba prohibido»: los nombres propios durante la dictadura
# Fuentes (25-12-2026, por el buscador): Deia (orden de 18-5-1938), Wikipedia (Language policies of Francoist Spain), Ara Balears, BOE 29-3-1977 (Ley 17/1977), Nació Digital
#  1938: solo nombres en castellano; 1939: nulas las inscripciones en otra lengua; 1977: la ley permite inscribirlos en cualquier lengua española
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

MAD, BCN, BIL = [-3.7, 40.42], [2.17, 41.39], [-2.93, 43.26]
F, C = "franco_1940", "censor"
GUION = {
    "name": "extra_nombres",
    "cover_text": ["ESPAÑA, 1938", "JORDI, PROHIBIDO", "NI JOSEP, NI MIREN"],
    "cover_cast": [{"who": C, "x": 540, "gest": "senala"}],
    "hook": {"cam": [-3.7, 39.6, 2400], "drift": [0, 0, 1.12], "countries": ["es"], "pins": [pin(MAD, "ESPAÑA", 0.3)],
             "media": [sc("registro", "Registro Civil", who=C, pares=[["Jordi", "Jorge"]])],
             "lines": [L("Con Franco no podías llamar Jordi a tu hijo. Estaba prohibido.", ["Franco", "Jordi", "hijo.", "prohibido."])]},
    "stories": [
        story("ord", "España", [-3.7, 39.4, 3000], ["es"], [pin(MAD, "MADRID")],
              [sc("atril", "Francisco Franco", who=F), sc("registro", "Lo que se apuntaba", at("ord2"), pares=[["Jordi", "Jorge"], ["Josep", "José"], ["Miren", "María"]])],
              [L("En mil novecientos treinta y ocho, una orden dijo que los niños españoles solo podían tener nombre en castellano.", ["1938,", "orden", "niños", "castellano."], "En 1938, una orden dijo que los niños españoles solo podían tener nombre en castellano.", card=title("Solo en castellano", "Fuente: Deia", "18 MAYO 1938")),
               L("Así que Jordi pasaba a ser Jorge, y Josep, José.", ["Jordi", "Jorge,", "Josep,", "José."])]),
        story("bor", "España", [-2.2, 40, 3000], ["es"], [pin(BCN, "BARCELONA"), pin(BIL, "BILBAO", .5)],
              [sc("registro", "Año 1939", who=C, pares=[["Miren", "María"], ["Josep", "José"]])],
              [L("Un año después fueron a por los que ya estaban apuntados. Esas inscripciones dejaban de valer.", ["año", "apuntados.", "inscripciones", "valer."], card=title("También los ya inscritos", "Fuente: Deia", "1939"))]),
        story("cas", "España", [-3.7, 39.4, 3200], ["es"], [pin(MAD, "ESPAÑA")],
              [sc("duo", "En casa y en los papeles", a="pensionista", b="camarera", na="En el DNI: Jorge", nb="En casa: Jordi")],
              [L("Y mucha gente vivió con dos nombres: uno en los papeles, y otro en casa.", ["dos", "nombres:", "papeles,", "casa."], "Y mucha gente vivió con 2 nombres: uno en los papeles, y otro en casa.", card=title("Dos nombres", "Fuente: Ara Balears", "LA DICTADURA"))]),
        story("ley", "España", [-3.7, 39.4, 2900], ["es"], [pin(MAD, "MADRID")],
              [sc("registro", "La ley de 1977", ok=True, pares=[["Jordi", ""], ["Ainhoa", ""], ["Xoán", ""]])],
              [L("Se acabó en mil novecientos setenta y siete. Una ley permitió los nombres en catalán, en vasco y en gallego.", ["1977.", "ley", "catalán,", "gallego."], "Se acabó en 1977. Una ley permitió los nombres en catalán, en vasco y en gallego.", card=title("Vuelven los nombres", "Fuente: BOE", "1977"))]),
        story("q", "España", [-3.7, 39.6, 2400], ["es"], [pin(MAD, "ESPAÑA")],
              [sc("registro", "¿Y en tu familia?", who=C, pares=[["Jordi", "Jorge"]])],
              [L("¿Conoces a alguien con dos nombres? Te leo en comentarios.", ["alguien", "nombres?", "comentarios."], card=title("¿Y en tu familia?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "✍️ Con Franco no podías llamar Jordi a tu hijo. Estaba prohibido.\n\n• El 18 de mayo de 1938, una orden limitó los nombres de los niños españoles al castellano\n• En 1939 se dejaron sin valor las inscripciones que ya estaban en otra lengua\n• En 1977 una ley permitió de nuevo los nombres en catalán, vasco y gallego\n\n¿Conoces a alguien con dos nombres? 👇\n\nFuentes: Deia, Ara Balears, BOE. Caricaturas y animaciones: G24.\n#nombres #franco #historia #españa #g24",
}
