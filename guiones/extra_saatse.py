# «La carretera donde estaba prohibido parar»: la bota de Saatse, Estonia y Rusia
# Fuentes (25-12-2026, por el buscador): policía de Estonia (politsei.ee), kriis.ee, RFE/RL, Wikipedia (Saatse Boot)
#  cerca de 1 km por territorio ruso; sin parar ni bajarse; cerrada el 10-10-2025 al ver una unidad rusa más grande de lo normal y sigue cerrada
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

SAA = [27.72, 57.9]
C = "conductora"
GUION = {
    "name": "extra_saatse",
    "cover_text": ["ESTONIA Y RUSIA", "PROHIBIDO PARAR", "UN KILÓMETRO DE RUSIA"],
    "cover_cast": [{"who": C, "x": 540, "gest": "senala"}],
    "hook": {"cam": [29, 55.4, 2100], "drift": [0, 0, 1.12], "countries": ["ee", "ru"], "pins": [pin(SAA, "SAATSE", 0.3)],
             "media": [sc("saatse", "La carretera de Saatse")],
             "lines": [L("En esta carretera no te podías parar. Porque durante un kilómetro, estabas en Rusia.", ["carretera", "parar.", "kilómetro,", "Rusia."])]},
    "stories": [
        story("don", "Estonia", [29, 55.4, 2800], ["ee", "ru"], [pin(SAA, "SAATSE")],
              [sc("saatse", "Un trozo de Rusia en medio", text="La bota de Saatse")],
              [L("Une dos pueblos de Estonia. Pero en medio hay un trozo de Rusia con forma de bota.", ["2", "Estonia.", "Rusia", "bota."], "Une 2 pueblos de Estonia. Pero en medio hay un trozo de Rusia con forma de bota.", card=title("La bota de Saatse", "Fuente: Wikipedia", "ESTONIA"))]),
        story("reg", "Estonia", [29, 55.4, 2600], ["ee", "ru"], [pin(SAA, "SAATSE")],
              [sc("lista", "Las normas", who=C, titulo="LAS NORMAS", filas=[["Pasar en coche: sí", .5], ["Ir andando: no", 2], ["Parar o bajarse: no", 3.2]])],
              [L("Se podía pasar en coche y sin visado. Pero nada de ir andando, ni de parar, ni de bajarse.", ["coche", "visado.", "andando,", "parar,"], card=title("Pasa, pero no pares", "Fuente: Policía de Estonia", "LAS NORMAS"))]),
        story("cie", "Estonia", [29, 55.4, 3000], ["ee", "ru"], [pin(SAA, "SAATSE")],
              [sc("saatse", "Octubre de 2025", cierre=True, text="10 de octubre de 2025"), sc("periodico", "La carretera, cortada", at("cie2"), titulo="CARRETERA CORTADA", sello="CERRADO", sello_t=1.2, tachar=False)],
              [L("En octubre de dos mil veinticinco, los guardias vieron allí más soldados rusos de lo normal.", ["2025,", "guardias", "soldados", "rusos"], "En octubre de 2025, los guardias vieron allí más soldados rusos de lo normal.", card=title("Más soldados de lo normal", "Fuente: RFE/RL", "10 OCT 2025")),
               L("Y Estonia cortó la carretera. Ahora toca dar un rodeo.", ["Estonia", "cortó", "rodeo."])]),
        story("q", "Estonia", [29, 55.4, 2100], ["ee", "ru"], [pin(SAA, "SAATSE")],
              [sc("saatse", "¿Habrías pasado?")],
              [L("¿Tú habrías pasado por ahí? Te leo en comentarios.", ["pasado", "ahí?", "comentarios."], card=title("¿Habrías pasado?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🚗 En esta carretera no te podías parar. Porque durante un kilómetro, estabas en Rusia.\n\n• Une pueblos de Estonia, pero atraviesa un trozo de Rusia llamado la bota de Saatse\n• Se podía cruzar en coche, sin parar, sin bajarse y sin ir andando\n• El 10 de octubre de 2025, Estonia la cortó al ver más soldados rusos de lo normal\n\n¿Tú habrías pasado por ahí? 👇\n\nFuentes: Policía de Estonia, RFE/RL, Wikipedia. Animaciones: G24.\n#estonia #rusia #fronteras #geografia #g24",
}
