# «El país con la vía de tren más corta del mundo»
# Fuentes (26-12-2026, por el buscador): vatican.va (Governatorato), Wikipedia (Vatican Railway), Billiken
#  300 m de vía dentro; puerta en la muralla; Tratado de Letrán 1929; entrega 2-10-1934
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

ROM = [12.45, 41.9]
C = "conductora"
GUION = {
    "name": "extra_trenvat",
    "cover_text": ["EL VATICANO", "UN PAÍS CON", "300 METROS DE VÍA"],
    "cover_cast": [{"who": C, "x": 540, "gest": "brazos"}],
    "hook": {"cam": [12, 42, 2200], "drift": [0, 0, 1.12], "countries": ["it"], "pins": [pin(ROM, "VATICANO", 0.3)],
             "media": [sc("trenvat", "Ciudad del Vaticano")],
             "lines": [L("Este país tiene tren. Pero toda su vía mide trescientos metros.", ["tren.", "vía", "300", "metros."], "Este país tiene tren. Pero toda su vía mide 300 metros.")]},
    "stories": [
        story("que", "Vaticano", [12, 42, 2500], ["it"], [pin(ROM, "VATICANO")],
              [sc("trenvat", "La puerta de la muralla", text="El tren sale por aquí")],
              [L("Es el Vaticano. Las vías entran por una puerta en la muralla, que se abre solo para el tren.", ["Vaticano.", "puerta", "muralla,", "tren."], card=title("Una puerta para el tren", "Fuente: vatican.va", "EL PAÍS MÁS PEQUEÑO"))]),
        story("por", "Vaticano", [12, 42, 2500], ["it"], [pin(ROM, "VATICANO")],
              [sc("pergamino", "El pacto de 1929", titulo="TRATADO DE LETRÁN", sub="Italia y el Vaticano, 1929", flags=["it"], sello="CON TREN", sello_t=1.2), sc("trenvat", "Lista en 1934", at("por2"), text="1934")],
              [L("En mil novecientos veintinueve Italia lo reconoció como país. Y le prometió una estación.", ["1929", "Italia", "país.", "estación."], "En 1929 Italia lo reconoció como país. Y le prometió una estación.", card=title("Un país con estación", "Fuente: vatican.va", "TRATADO DE LETRÁN")),
               L("La abrieron cinco años después. Casi siempre la han usado para mercancías.", ["cinco", "años", "mercancías."])]),
        story("com", "Vaticano", [12, 42, 2500], ["it"], [pin(ROM, "VATICANO")],
              [sc("lista", "Para comparar", who=C, titulo="300 METROS", filas=[["Tres campos de fútbol", .6], ["Un tren largo no cabe", 2.4]])],
              [L("Son tres campos de fútbol seguidos. Un tren muy largo ni siquiera cabe entero.", ["tres", "campos", "tren", "cabe", "entero."], card=title("La red más corta", "Fuente: Billiken", "RÉCORD MUNDIAL"))]),
        story("q", "Vaticano", [12, 42, 2200], ["it"], [pin(ROM, "VATICANO")],
              [sc("trenvat", "¿Lo sabías?")],
              [L("¿Sabías que el Vaticano tenía tren? Te leo en comentarios.", ["Vaticano", "tren?", "comentarios."], card=title("¿Lo sabías?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🚂 Este país tiene tren. Pero toda su vía mide 300 metros.\n\n• La red ferroviaria del Vaticano es la más corta del mundo\n• Las vías entran por una puerta abierta en la muralla y conectan con la estación Roma San Pietro\n• Italia se comprometió a construir la estación en el Tratado de Letrán, de 1929. Se entregó en 1934\n• Se ha usado sobre todo para mercancías\n\n¿Lo sabías? 👇\n\nFuentes: vatican.va, Wikipedia, Billiken. Animaciones: G24.\n#vaticano #trenes #roma #geografia #g24",
}
