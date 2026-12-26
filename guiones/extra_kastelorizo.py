# «La isla griega que está pegada a Turquía»: Kastelórizo
# Fuentes (26-12-2026, por el buscador): Daily Sabah, Arab News, Wikipedia (Kastellorizo)
#  A unos 2 km de Kaş; unos 500 habitantes (cerca de la mitad militares, según Arab News); disputa sobre la zona económica marítima
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

KA, AT = [29.59, 36.15], [23.73, 37.98]
GUION = {
    "name": "extra_kastelorizo",
    "cover_text": ["GRECIA O TURQUÍA", "LA ISLA QUE ESTÁ", "A 2 KM DEL RIVAL"],
    "hook": {"cam": [28, 35.5, 2100], "drift": [0, 0, 1.12], "countries": ["gr", "tr"], "pins": [pin(KA, "KASTELÓRIZO", 0.3)],
             "media": [sc("isleta106", "Kastelórizo")],
             "lines": [L("Esta isla es de Grecia, pero está a dos kilómetros de Turquía.", ["isla", "Grecia,", "2", "kilómetros", "Turquía."], "Esta isla es de Grecia, pero está a 2 kilómetros de Turquía.")]},
    "stories": [
        story("que", "Kastelórizo", [27, 35.5, 2200], ["gr", "tr"], [pin(KA, "KASTELÓRIZO"), pin(AT, "ATENAS")],
              [sc("isleta106", "Una isla diminuta", text="Unos 500 vecinos")],
              [L("Se llama Kastelórizo. Viven unas quinientas personas, y muchas son militares.", ["Kastelórizo.", "500", "militares."], "Se llama Kastelórizo. Viven unas 500 personas, y muchas son militares.", card=title("Tan lejos de Atenas", "Fuente: Arab News", "MAR MEDITERRÁNEO"))]),
        story("mar", "Mediterráneo", [28, 35.5, 2100], ["gr", "tr"], [pin(KA, "KASTELÓRIZO")],
              [sc("lista", "El choque", who="pescador", titulo="EL MAR", filas=[["Grecia: es mío", 1.6], ["Turquía: no", 3.4], ["Sin acuerdo", 5.0]])],
              [L("El lío es el mar. Grecia dice que esa isla le da derecho a un trozo enorme. Turquía dice que ni hablar.", ["mar.", "Grecia", "derecho", "enorme.", "Turquía"], card=title("Una isla, mucho mar", "Fuente: Daily Sabah", "LA DISPUTA"))]),
        story("vec", "Kaş", [28, 35.5, 2300], ["gr", "tr"], [pin([29.64, 36.2], "KAŞ, TURQUÍA")],
              [sc("isleta106", "Vecinos", text="Uno enfrente del otro")],
              [L("Mientras los Gobiernos discuten, la costa turca se ve desde la ventana.", ["Gobiernos", "costa", "turca", "ventana."], card=title("Enfrente de casa", "Fuente: Wikipedia", "KASTELÓRIZO Y KAŞ"))]),
        story("q", "Kastelórizo", [28, 35.5, 2100], ["gr", "tr"], [pin(KA, "KASTELÓRIZO")],
              [sc("isleta106", "¿De quién es el mar?")],
              [L("¿Quién crees que tiene razón? Te leo en comentarios.", ["razón?", "comentarios."], card=title("¿De quién es el mar?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🏝️ Esta isla es de Grecia, pero está a 2 kilómetros de Turquía.\n\n• Kastelórizo tiene unos 500 habitantes y una guarnición militar\n• Grecia defiende que la isla le da derecho a una amplia zona de mar. Turquía responde que una isla tan pequeña y tan cerca de su costa no puede generar tanto\n• La disputa afecta a posibles recursos del Mediterráneo oriental\n\n¿Quién crees que tiene razón? 👇\n\nFuentes: Arab News, Daily Sabah, Wikipedia. Animaciones: G24.\n#grecia #turquia #fronteras #geopolitica #g24",
}
