# «Un país dentro de otro, dentro del primero»
# Fuentes (26-12-2026, por el buscador): The National (Emiratos), Wikipedia (Madha, Nahwa)
#  Madha (Omán) dentro de Emiratos; Nahwa (Emiratos) dentro de Madha; ancianos consultados hacia finales de los 30 o primeros 40; fronteras cerradas en 1969
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

MAD = [56.3, 25.28]
C = "conductora"
GUION = {
    "name": "extra_nahwa",
    "cover_text": ["EMIRATOS Y OMÁN", "LA FRONTERA", "CON FORMA DE ROSCO"],
    "cover_cast": [{"who": C, "x": 540, "gest": "brazos"}],
    "hook": {"cam": [54, 24, 1700], "drift": [0, 0, 1.15], "countries": ["ae", "om"], "pins": [pin(MAD, "MADHA", 0.3)],
             "media": [sc("rosco", "Un país dentro de otro", pasos=1.0)],
             "lines": [L("Aquí hay un país, dentro de otro país, que está dentro del primero.", ["país,", "dentro", "otro", "primero."])]},
    "stories": [
        story("que", "Emiratos Árabes", [54, 24, 1900], ["ae", "om"], [pin(MAD, "MADHA")],
              [sc("rosco", "De viaje en coche", coche=1)],
              [L("Vas en coche por Emiratos. Entras en un trozo de Omán. Y dentro, hay otro trozo de Emiratos.", ["Emiratos.", "Omán.", "dentro,", "otro", "Emiratos."], card=title("Tres capas", "Fuente: The National", "MADHA Y NAHWA"))]),
        story("pre", "Omán", [54, 24, 1900], ["ae", "om"], [pin(MAD, "MADHA")],
              [sc("lista", "La pregunta", who=C, titulo="¿CON QUIÉN VAIS?", filas=[["Madha: con Omán", .6], ["Nahwa: con Sharjah", 3.2]]), sc("rosco", "El resultado", at("pre2"), pasos=.7)],
              [L("Cuentan que hacia mil novecientos cuarenta preguntaron a los ancianos de Madha a quién querían obedecer.", ["1940", "ancianos", "Madha", "obedecer."], "Cuentan que hacia 1940 preguntaron a los ancianos de Madha a quién querían obedecer.", card=title("Decidieron los ancianos", "Fuente: The National", "HACIA 1940")),
               L("Dijeron que a Omán. Pero el pueblo de dentro, Nahwa, dijo que no.", ["Omán.", "pueblo", "dentro,", "Nahwa,", "no."])]),
        story("asi", "Emiratos Árabes", [54, 24, 1900], ["ae", "om"], [pin(MAD, "MADHA")],
              [sc("rosco", "Y así se quedó", text="Fijado en 1969")],
              [L("En mil novecientos sesenta y nueve lo dejaron así en el mapa. Con forma de rosco.", ["1969", "mapa.", "rosco."], "En 1969 lo dejaron así en el mapa. Con forma de rosco.", card=title("Un rosco en el mapa", "Fuente: Wikipedia", "1969"))]),
        story("q", "Emiratos Árabes", [54, 24, 1700], ["ae", "om"], [pin(MAD, "MADHA")],
              [sc("rosco", "¿Lo sabías?")],
              [L("¿Conocías otro sitio así? Te leo en comentarios.", ["otro", "sitio", "comentarios."], card=title("¿Conoces otro?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🍩 Aquí hay un país, dentro de otro país, que está dentro del primero.\n\n• Madha es un trozo de Omán rodeado por Emiratos Árabes Unidos\n• Dentro de Madha está Nahwa, que vuelve a ser de Emiratos (del emirato de Sharjah)\n• Se cuenta que, hacia 1940, preguntaron a los ancianos a quién querían ser leales. Madha eligió Omán. Nahwa, no\n• Los límites quedaron fijados en 1969\n\n¿Conocías otro sitio así? 👇\n\nFuentes: The National, Wikipedia. Animaciones: G24.\n#emiratos #oman #fronteras #mapas #g24",
}
