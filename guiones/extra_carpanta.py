# «En la España de Franco nadie pasa hambre»: Carpanta y la censura
# Fuentes (26-12-2026, por el buscador): La Vanguardia (1994, en Humoristan), Enciclopedia Libre (US), Rúbrica Contemporánea (UAB, 2025), Wikipedia
#  Creado por José Escobar en 1947 (Pulgarcito); vive bajo un puente y sueña con un pollo; la censura hizo cambiar «hambre» por «apetito»
#  El muñeco del puente es un vagabundo dibujado por nosotros, no el personaje original
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

BA = [2.17, 41.39]
E = "jose_escobar"
GUION = {
    "name": "extra_carpanta",
    "cover_text": ["ESPAÑA, AÑOS 50", "PROHIBIDO DECIR", "«TENGO HAMBRE»"],
    "cover_cast": [{"who": "censor", "x": 540, "gest": "senala"}],
    "hook": {"cam": [-2, 40, 2100], "drift": [0, 0, 1.12], "countries": ["es"], "pins": [pin(BA, "BARCELONA", 0.3)],
             "media": [sc("palabra104", "La censura del tebeo")],
             "lines": [L("La censura de Franco le prohibió a un personaje de tebeo decir que tenía hambre.", ["censura", "Franco", "prohibió", "tebeo", "hambre."])]},
    "stories": [
        story("que", "Barcelona", [-2, 40, 2300], ["es"], [pin(BA, "BARCELONA")],
              [sc("puente104", "Soñando con un pollo", text="Tebeos de 1947"), sc("atril", "José Escobar", at("que2"), who=E, fondo="liso")],
              [L("Se llamaba Carpanta. Vivía debajo de un puente y soñaba con comerse un pollo.", ["Carpanta.", "puente", "pollo."], card=title("Carpanta", "Fuente: La Vanguardia", "TEBEO PULGARCITO, 1947")),
               L("Lo dibujaba Escobar, el de Zipi y Zape, en plena posguerra.", ["Escobar,", "Zipi", "Zape,", "posguerra."])]),
        story("cen", "Madrid", [-3.7, 40, 2300], ["es"], [pin([-3.7, 40.42], "MADRID")],
              [sc("atril", "El censor", who="censor", fondo="liso"), sc("palabra104", "La solución", at("cen2"), text="Cambio de palabra")],
              [L("Hasta que la censura dijo: en la España de Franco, nadie pasa hambre.", ["censura", "España", "Franco,", "nadie", "hambre."], card=title("Nadie pasa hambre", "Fuente: La Vanguardia, 1994", "LA CENSURA")),
               L("Casi lo quitan. Al final, tuvo que cambiar una palabra: ya no tenía hambre, tenía apetito.", ["Casi", "palabra:", "hambre,", "apetito."])]),
        story("q", "España", [-2, 40, 2100], ["es"], [pin(BA, "BARCELONA")],
              [sc("puente104", "¿Lo leías?")],
              [L("¿Tú leías a Carpanta? Te leo en comentarios.", ["Carpanta?", "comentarios."], card=title("¿Lo leías?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🍗 La censura de Franco le prohibió a un personaje de tebeo decir que tenía hambre.\n\n• Carpanta, de José Escobar, nació en 1947 en el tebeo Pulgarcito: un vagabundo que vivía bajo un puente y soñaba con un pollo asado\n• La censura protestó: en la España de Franco nadie pasaba hambre\n• El personaje estuvo a punto de desaparecer. Se salvó cambiando «hambre» por «apetito»\n\n¿Lo leías? 👇\n\nFuentes: La Vanguardia (1994), Rúbrica Contemporánea (UAB), Wikipedia. Dibujos propios: G24.\n#carpanta #tebeos #censura #historiadeespaña #g24",
}
