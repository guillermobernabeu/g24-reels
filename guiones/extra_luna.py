# «El pueblo de Madrid que escuchó la Luna antes que Houston»: Fresnedillas de la Oliva, 1969
# Fuentes (25-12-2026, por el buscador): BBC Mundo, El Independiente, Agencia SINC, Atlas Obscura, El Español
#  una de las tres estaciones del Apolo (Goldstone, Canberra y Fresnedillas); antena de 26 m y unas 300 toneladas; el ingeniero Carlos González dice que lo oyó medio segundo antes que Houston
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

FRE, HOU = [-4.17, 40.49], [-95.37, 29.76]
I = "ingeniero_es"
GUION = {
    "name": "extra_luna",
    "cover_text": ["MADRID, 1969", "OYERON LA LUNA", "ANTES QUE HOUSTON"],
    "cover_cast": [{"who": I, "x": 540, "gest": "explica"}],
    "hook": {"cam": [-3.7, 39.6, 2500], "drift": [0, 0, 1.12], "countries": ["es"], "pins": [pin(FRE, "FRESNEDILLAS", 0.3)],
             "media": [sc("antena", "Fresnedillas, 1969", who=I)],
             "lines": [L("Cuando el hombre llegó a la Luna, un pueblo de Madrid se enteró antes que Houston.", ["Luna,", "pueblo", "Madrid", "Houston."])]},
    "stories": [
        story("ant", "Fresnedillas", [-3.8, 39.4, 3200], ["es"], [pin(FRE, "FRESNEDILLAS")],
              [sc("antena", "La estación del Apolo", text="26 metros de antena"), sc("lista", "Las tres antenas", at("ant2"), who=I, titulo="EL APOLO", filas=[["California", .4], ["Australia", 1.1], ["Madrid", 1.8]])],
              [L("Se llama Fresnedillas de la Oliva. Allí la NASA puso una antena gigante, en plena dictadura.", ["Fresnedillas", "NASA", "antena", "dictadura."], card=title("Una antena en la sierra", "Fuentes: SINC · El Independiente", "DESDE 1967")),
               L("Había tres en el mundo: California, Australia y Madrid. Así, siempre había una mirando a la Luna.", ["3", "California,", "Australia", "Madrid."], "Había 3 en el mundo: California, Australia y Madrid. Así, siempre había una mirando a la Luna.")]),
        story("ate", "La Luna", [-3.8, 39.4, 3000], ["es"], [pin(FRE, "FRESNEDILLAS")],
              [sc("luna", "20 de julio de 1969", frase="El águila ha\naterrizado"), sc("antena", "La señal llega a Madrid", at("ate2"), who=I)],
              [L("El veinte de julio de mil novecientos sesenta y nueve, Armstrong dijo: el águila ha aterrizado.", ["20", "1969,", "Armstrong", "águila"], "El 20 de julio de 1969, Armstrong dijo: el águila ha aterrizado.", card=title("«El águila ha aterrizado»", "Fuente: BBC Mundo", "20 JUL 1969")),
               L("La voz entró por Madrid, y de ahí siguió hasta Houston.", ["voz", "Madrid,", "Houston."])]),
        story("med", "España", [-20, 41, 1100], ["es", "us"], [pin(FRE, "MADRID"), pin(HOU, "HOUSTON", .5)],
              [sc("duo", "Medio segundo", a=I, b="chulapo", na="El ingeniero", nb="El vecino")],
              [L("Un ingeniero que estaba allí cuenta que lo oyó medio segundo antes que ellos.", ["ingeniero", "medio", "segundo", "antes"], card=title("Medio segundo de ventaja", "Fuente: BBC Mundo", "CARLOS GONZÁLEZ"))]),
        story("hoy", "Fresnedillas", [-3.8, 39.4, 2900], ["es"], [pin(FRE, "FRESNEDILLAS")],
              [sc("antena", "Hoy hay un museo", text="Hoy hay un museo lunar")],
              [L("Hoy el pueblo tiene un museo de la Luna.", ["pueblo", "museo", "Luna."], card=title("Un museo de la Luna", "Fuente: Atlas Obscura", "HOY"))]),
        story("q", "España", [-3.7, 39.6, 2500], ["es"], [pin(FRE, "FRESNEDILLAS")],
              [sc("luna", "¿Lo sabías?")],
              [L("¿Alguien de tu familia lo vio en directo? Te leo en comentarios.", ["familia", "directo?", "comentarios."], card=title("¿Quién lo vio en tu casa?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🌕 Cuando el hombre llegó a la Luna, un pueblo de Madrid se enteró antes que Houston.\n\n• Fresnedillas de la Oliva tenía una de las tres grandes antenas del programa Apolo, junto con California y Australia\n• El 20 de julio de 1969, la voz de Armstrong llegó por allí camino de Houston\n• El ingeniero Carlos González cuenta que la oyó medio segundo antes\n• Hoy el pueblo tiene un museo lunar\n\n¿Alguien de tu familia lo vio en directo? 👇\n\nFuentes: BBC Mundo, El Independiente, Agencia SINC, Atlas Obscura. Caricaturas y animaciones: G24.\n#apolo11 #luna #madrid #nasa #g24",
}
