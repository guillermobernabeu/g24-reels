# «El país sin país: la Orden de Malta»
# Fuentes (26-12-2026, por el buscador): CNN en Español, El Orden Mundial, Universidad Comillas
#  unos 500 pasaportes; relaciones con más de 100 países; observador en la ONU; sellos y moneda; Napoleón los echó de Malta en 1798; sede en Roma con extraterritorialidad; no es un Estado propiamente dicho
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

ROM, MAL = [12.48, 41.9], [14.4, 35.9]
N, D = "napoleon", "archivero"
GUION = {
    "name": "extra_malta",
    "cover_text": ["LA ORDEN DE MALTA", "TIENE PASAPORTE", "PERO NO TIENE PAÍS"],
    "cover_cast": [{"who": D, "x": 540, "gest": "explica"}],
    "hook": {"cam": [12, 41, 2300], "drift": [0, 0, 1.12], "countries": ["it", "mt"], "pins": [pin(ROM, "ROMA", 0.3)],
             "media": [sc("pasaporte", "Orden de Malta", who=D, text="Solo unos 500")],
             "lines": [L("Tiene pasaportes, sellos y embajadas. Lo que no tiene es país.", ["pasaportes,", "sellos", "embajadas.", "no", "país."])]},
    "stories": [
        story("que", "Italia y Malta", [12, 41, 2500], ["it", "mt"], [pin(MAL, "MALTA")],
              [sc("palacio75", "Una orden de caballeros", text="Orden de Malta")],
              [L("Es la Orden de Malta. Unos caballeros que nacieron en las Cruzadas, y mandaban en la isla de Malta.", ["Orden", "Malta.", "caballeros", "Cruzadas,", "isla"], card=title("Caballeros de Malta", "Fuente: El Orden Mundial", "CASI MIL AÑOS"))]),
        story("nap", "Italia y Malta", [12, 41, 2500], ["it", "mt"], [pin(MAL, "MALTA"), pin(ROM, "ROMA")],
              [sc("atril", "Napoleón, 1798", who=N, fondo="fr"), sc("palacio75", "Roma", at("nap2"), who=D, text="Su palacio")],
              [L("Napoleón los echó en mil setecientos noventa y ocho, y se quedaron sin tierra.", ["Napoleón", "echó", "1798,", "tierra."], "Napoleón los echó en 1798, y se quedaron sin tierra.", card=title("Los echa Napoleón", "Fuente: CNN", "1798")),
               L("Hoy viven en un palacio en Roma, que funciona casi como una embajada.", ["palacio", "Roma,", "embajada."])]),
        story("hoy", "Italia y Malta", [12, 41, 2500], ["it", "mt"], [pin(ROM, "ROMA")],
              [sc("lista", "Sin territorio, pero...", who=D, titulo="TIENEN", filas=[["Silla en la ONU", .3], ["500 pasaportes", 1.3], ["Sellos propios", 2.3]])],
              [L("Tienen silla de observador en la ONU, y relaciones con más de cien países.", ["observador", "ONU,", "cien", "países."], "Tienen silla de observador en la ONU, y relaciones con más de 100 países.", card=title("Más de 100 países", "Fuente: El Orden Mundial", "HOY"))]),
        story("q", "Italia y Malta", [12, 41, 2300], ["it", "mt"], [pin(ROM, "ROMA")],
              [sc("palacio75", "¿País o no?")],
              [L("¿Para ti es un país? Te leo en comentarios.", ["país?", "comentarios."], card=title("¿Es un país?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🛂 Tiene pasaportes, sellos y embajadas. Lo que no tiene es país.\n\n• La Orden de Malta es una orden de caballeros nacida en la época de las Cruzadas\n• Gobernó Malta hasta que Napoleón la echó en 1798\n• Su sede está en Roma y funciona de forma parecida a una embajada\n• Es observadora en la ONU y tiene relaciones con más de 100 países\n• Su pasaporte lo llevan unas 500 personas\n• No es un Estado como los demás: no tiene territorio propio\n\n¿Para ti es un país? 👇\n\nFuentes: CNN, El Orden Mundial. Caricaturas y animaciones: G24.\n#ordendemalta #roma #curiosidades #geopolitica #g24",
}
