# «La carretera más larga del mundo tiene un agujero»
# Fuentes (26-12-2026, por el buscador): JSTOR Daily, GAO (1977), Semana, La Prensa de Panamá, Universidad de Kansas
#  Panamericana, de Alaska a Argentina; se corta entre Yaviza (Panamá) y Turbo (Colombia), algo más de 100 km de selva; no se terminó por la fiebre aftosa, la selva protegida y la seguridad; hubo un ferri entre Colón y Cartagena en los 90
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

YAV, TUR = [-77.69, 8.16], [-76.73, 8.09]
C = "conductora"
GUION = {
    "name": "extra_darien",
    "cover_text": ["PANAMÁ – COLOMBIA", "LA CARRETERA ROTA", "FALTAN 100 KILÓMETROS"],
    "cover_cast": [{"who": C, "x": 540, "gest": "brazos"}],
    "hook": {"cam": [-88, 20, 420], "drift": [0, 0, 1.15], "countries": ["pa", "co"], "pins": [pin(YAV, "EL DARIÉN", 0.3)],
             "media": [sc("panam", "La Panamericana", km="FIN")],
             "lines": [L("Puedes ir en coche de Alaska a Argentina. Bueno, casi.", ["coche", "Alaska", "Argentina.", "casi."])]},
    "stories": [
        story("cor", "Panamá", [-76.5, 7, 1500], ["pa", "co"], [pin(YAV, "YAVIZA"), pin(TUR, "TURBO", 0.5)],
              [sc("panam", "Aquí se acaba", km="FIN", text="Yaviza, Panamá"), sc("panam", "Selva, ríos y barro", at("cor2"), km="100 km", text="El tapón del Darién")],
              [L("La carretera se corta entre Panamá y Colombia. Faltan unos cien kilómetros.", ["corta", "Panamá", "Colombia.", "100", "kilómetros."], "La carretera se corta entre Panamá y Colombia. Faltan unos 100 kilómetros.", card=title("El tapón del Darién", "Fuente: JSTOR Daily", "PANAMÁ – COLOMBIA")),
               L("Ahí solo hay selva, ríos y barro. Se llama el tapón del Darién.", ["selva,", "ríos", "barro.", "Darién."])]),
        story("vac", "Colombia", [-76.5, 7, 1500], ["pa", "co"], [pin(YAV, "YAVIZA"), pin(TUR, "TURBO")],
              [sc("lista", "Por qué no se acabó", who=C, titulo="LOS MOTIVOS", filas=[["Las vacas", .4], ["La selva", 1.2], ["La seguridad", 2.0]]), sc("periodico", "El miedo a la aftosa", at("vac2"), titulo="VACAS ENFERMAS", sello="AFTOSA", sello_t=1.6, tachar=False), sc("panam", "Selva protegida", at("vac3"), km="STOP")],
              [L("¿Por qué no se acabó? Al principio, por las vacas.", ["acabó?", "vacas."], card=title("Culpa de las vacas", "Fuente: GAO, 1977", "AÑOS 70")),
               L("Estados Unidos temía que por ahí subiera una enfermedad del ganado, la fiebre aftosa.", ["Estados", "Unidos", "enfermedad", "ganado,", "aftosa."]),
               L("Luego se protegió la selva, y la carretera se quedó sin hacer.", ["protegió", "selva,", "carretera", "sin", "hacer."])]),
        story("bar", "Panamá", [-76.5, 7, 1500], ["pa", "co"], [pin(YAV, "YAVIZA"), pin(TUR, "TURBO")],
              [sc("panam", "El coche, en barco", barco=1, text="El coche va por mar")],
              [L("Así que, si haces el viaje, tu coche tiene que ir ese trozo en barco.", ["viaje,", "coche", "trozo", "barco."], card=title("Ese trozo, en barco", "Fuente: JSTOR Daily", "HOY"))]),
        story("q", "Panamá", [-80, 9, 380], ["pa", "co"], [pin(YAV, "EL DARIÉN")],
              [sc("panam", "¿La terminarías?", km="¿?")],
              [L("¿Tú terminarías la carretera? Te leo en comentarios.", ["terminarías", "carretera?", "comentarios."], card=title("¿La terminarías?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🚗 Puedes ir en coche de Alaska a Argentina. Bueno, casi.\n\n• La Panamericana se corta entre Yaviza (Panamá) y Turbo (Colombia): algo más de 100 kilómetros de selva sin carretera\n• En los años 70 no se terminó, entre otras cosas, por miedo a que la fiebre aftosa del ganado llegara a Norteamérica\n• Después pesaron la protección de la selva y la seguridad\n• Quien hace el viaje completo manda el coche en barco\n\n¿Tú la terminarías? 👇\n\nFuentes: JSTOR Daily, GAO, Semana, La Prensa (Panamá). Animaciones: G24.\n#panamericana #darien #geografia #curiosidades #g24",
}
