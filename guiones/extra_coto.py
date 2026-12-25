# «El país que hubo entre España y Portugal»: Coto Mixto
# Fuentes (25-12-2026, por el buscador): Wikipedia (Couto Misto), revista Minius (Univ. de Vigo), Boletín de la AGE, Executive Digest
#  tres pueblos: Santiago de Rubiás, Rubiás y Meaus (Ourense); sin impuestos ni servicio militar; tabaco; Tratado de Lisboa, 29-09-1864
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

COT, MAD, LIS = [-7.8, 41.87], [-3.7, 40.42], [-9.14, 38.72]
JU = "juez_coto"
GUION = {
    "name": "extra_coto",
    "cover_text": ["ESPAÑA Y PORTUGAL", "EL PAÍS PERDIDO", "QUE HUBO EN MEDIO"],
    "cover_cast": [{"who": JU, "x": 540, "gest": "brazos"}],
    "hook": {"cam": [-6, 40.4, 2100], "drift": [0, 0, 1.12], "countries": ["es", "pt"], "pins": [pin(COT, "COTO MIXTO", 0.3)],
             "media": [sc("tabaco", "Un país de tres pueblos", who=JU)],
             "lines": [L("Entre España y Portugal hubo un país diminuto que no obedecía a ningún rey.", ["España", "Portugal", "país", "diminuto", "ningún", "rey."])]},
    "stories": [
        story("pue", "Ourense", [-7, 41, 3600], ["es", "pt"], [pin(COT, "COTO MIXTO")],
              [sc("tabaco", "El Coto Mixto", text="Tres pueblos"), sc("lista", "La vida en el Coto", at("pue2"), who=JU, titulo="EN EL COTO", filas=[["Sin impuestos", .4], ["Sin ir a la mili", 1.6], ["Tabaco libre", 3.0]])],
              [L("Se llamaba Coto Mixto y eran tres pueblos, en lo que hoy es Ourense.", ["Coto", "Mixto", "3", "Ourense."], "Se llamaba Coto Mixto y eran 3 pueblos, en lo que hoy es Ourense.", card=title("Tres pueblos, ningún rey", "Fuentes: Wikipedia · Universidad de Vigo", "HASTA 1864")),
               L("No pagaban impuestos, no hacían el servicio militar y plantaban tabaco libremente.", ["impuestos,", "militar", "tabaco"])],
              [who(JU, at("pue2"), "El juez del Coto", "Mandaba en los tres pueblos", "der", "explica")]),
        story("nac", "Coto Mixto", [-7, 41, 3300], ["es", "pt"], [pin(COT, "COTO MIXTO")],
              [sc("garita", "¿Español o portugués?", a="es", b="pt", who="guardia_civil", who2=JU, na="España", nb="Portugal"), sc("arca", "El arca de las tres llaves", at("nac2"), text="Una llave por pueblo")],
              [L("Cada vecino elegía si era español, portugués o ninguna de las dos cosas.", ["elegía", "español,", "portugués", "ninguna"], card=title("La nacionalidad, a elegir", "Fuentes: Executive Digest · Wikipedia", "COTO MIXTO")),
               L("Sus papeles los guardaban en un arca con tres llaves, una por pueblo.", ["arca", "3", "llaves,"], "Sus papeles los guardaban en un arca con 3 llaves, una por pueblo.")]),
        story("fin", "Coto Mixto", [-6.5, 40.6, 2800], ["es", "pt"], [pin(COT, "COTO MIXTO"), pin(MAD, "MADRID", 0.5), pin(LIS, "LISBOA", 0.7)],
              [sc("pergamino", "El reparto", titulo="TRATADO DE LISBOA", sub="29 de septiembre de 1864", flags=["es", "pt"], sellos=[{"text": "SE ACABÓ", "t": 2.2}]), sc("tabaco", "Hoy, en Ourense", at("fin2"), text="Hoy es España")],
              [L("Duró siglos. Pero en mil ochocientos sesenta y cuatro, los dos países se lo repartieron.", ["siglos.", "1864,", "repartieron."], "Duró siglos. Pero en 1864, los dos países se lo repartieron.", card=title("El fin de un país diminuto", "Fuentes: Universidad de Vigo · Wikipedia", "1864")),
               L("Los tres pueblos se quedaron en España.", ["3", "España."], "Los 3 pueblos se quedaron en España.")]),
        story("q", "Coto Mixto", [-6, 40.4, 2100], ["es", "pt"], [pin(COT, "COTO MIXTO")],
              [sc("tabaco", "Un país de tres pueblos", who=JU)],
              [L("¿Te habrías mudado allí? Te leo en comentarios.", ["mudado", "comentarios."], card=title("¿Te habrías mudado?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🗝️ Entre España y Portugal hubo un país diminuto que no obedecía a ningún rey.\n\n• Se llamaba Coto Mixto: tres pueblos en lo que hoy es Ourense\n• Sin impuestos, sin servicio militar y con tabaco libre\n• Cada vecino elegía si era español, portugués o ninguna de las dos cosas\n• En 1864, España y Portugal se lo repartieron\n\n¿Te habrías mudado allí? 👇\n\nFuentes: Wikipedia, revista Minius (Universidad de Vigo), Executive Digest. Caricaturas y animaciones: G24.\n#cotomixto #galicia #portugal #historia #g24",
}
