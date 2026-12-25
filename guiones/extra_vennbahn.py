# «La vía de tren que es un país»: Vennbahn, Bélgica y Alemania
# Fuentes (25-12-2026, por el buscador): Wikipedia (Vennbahn, frontera Bélgica-Alemania), Atlas Obscura, Visit Ardenne
#  tratado de Versalles, 1919-1922: la vía pasa a Bélgica y deja trozos alemanes al oeste; quedan cinco; carril bici de unos 125 km por tres países
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

VEN = [6.24, 50.55]
C = "conductora"
GUION = {
    "name": "extra_vennbahn",
    "cover_text": ["BÉLGICA Y ALEMANIA", "UNA VÍA DE TREN", "PARTE UN PAÍS"],
    "cover_cast": [{"who": C, "x": 540, "gest": "duda"}],
    "hook": {"cam": [7.6, 48.8, 2500], "drift": [0, 0, 1.12], "countries": ["be", "de"], "pins": [pin(VEN, "LA VÍA", 0.3)],
             "media": [sc("trenraya", "La línea Vennbahn")],
             "lines": [L("Esta vía de tren es de Bélgica, aunque pase por medio de Alemania.", ["vía", "Bélgica,", "Alemania."])]},
    "stories": [
        story("gue", "Bélgica", [7.6, 48.8, 3400], ["be", "de"], [pin(VEN, "LA VÍA")],
              [sc("pergamino", "El tratado de Versalles", titulo="VERSALLES", sub="La vía, para Bélgica", flags=["be", "de"], sellos=[{"text": "FIRMADO", "t": 1.6}]), sc("trenraya", "Solo la vía", at("gue2"))],
              [L("Alemania perdió la Primera Guerra Mundial, y Bélgica pidió esta línea de tren.", ["Alemania", "perdió", "Bélgica", "tren."], card=title("Una vía como premio", "Fuente: Wikipedia", "1919")),
               L("Le dieron la vía y las estaciones. Pero las casas de alrededor siguieron siendo alemanas.", ["vía", "estaciones.", "casas", "alemanas."])]),
        story("tro", "Alemania", [7.6, 48.8, 3700], ["be", "de"], [pin(VEN, "LA VÍA")],
              [sc("trenraya", "Trozos sueltos", trozos=True, text="Alemania, rodeada de Bélgica")],
              [L("¿Qué pasó? Que varios trozos de Alemania se quedaron al otro lado, sueltos. Todavía quedan cinco.", ["trozos", "Alemania", "sueltos.", "5."], "¿Qué pasó? Que varios trozos de Alemania se quedaron al otro lado, sueltos. Todavía quedan 5.", card=title("Cinco trozos sueltos", "Fuente: Wikipedia", "QUEDAN 5"))]),
        story("bic", "Bélgica", [7.6, 48.8, 3400], ["be", "de"], [pin(VEN, "LA VÍA")],
              [sc("trenraya", "Hoy, un carril bici", bici=True), sc("lista", "Una ruta, tres países", at("bic2"), who=C, titulo="LA RUTA", filas=[["Alemania", .3], ["Bélgica", .9], ["Luxemburgo", 1.5], ["125 kilómetros", 2.1]])],
              [L("Ya no pasan trenes. Es un carril bici, y el asfalto sigue siendo belga.", ["trenes.", "bici,", "asfalto", "belga."], card=title("Un carril bici belga", "Fuente: Atlas Obscura", "HOY")),
               L("Puedes pedalear ciento veinticinco kilómetros, y cruzar tres países.", ["125", "kilómetros,", "3", "países."], "Puedes pedalear 125 kilómetros, y cruzar 3 países.")]),
        story("q", "Bélgica", [7.6, 48.8, 2500], ["be", "de"], [pin(VEN, "LA VÍA")],
              [sc("trenraya", "¿Te animas?", bici=True)],
              [L("¿Harías esta ruta? Te leo en comentarios.", ["ruta?", "comentarios."], card=title("¿La harías?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🚂 Esta vía de tren es de Bélgica, aunque pase por medio de Alemania.\n\n• Tras la Primera Guerra Mundial, el tratado de Versalles le dio a Bélgica la línea Vennbahn: la vía y las estaciones\n• Varios trozos de Alemania quedaron sueltos al otro lado. Hoy quedan cinco\n• Ya no hay trenes: es un carril bici de unos 125 km que cruza Alemania, Bélgica y Luxemburgo\n\n¿Harías esta ruta? 👇\n\nFuentes: Wikipedia, Atlas Obscura. Caricaturas y animaciones: G24.\n#belgica #alemania #fronteras #bici #g24",
}
