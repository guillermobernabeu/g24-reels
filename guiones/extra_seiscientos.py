# «El coche que ponía a España en lista de espera»: SEAT 600, 1957
# Fuentes (25-12-2026, por el buscador): Tinsa, Autofácil, Mapfre
#  a la venta el 27-6-1957; 65.000-70.000 pesetas según la fuente; depósito de 20.000; espera de 6 meses (1957) a 2 años (1960). No se da equivalencia en sueldos: las fuentes no coinciden
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

BCN = [2.17, 41.38]
GUION = {
    "name": "extra_seiscientos",
    "cover_text": ["EL COCHE QUE", "CAMBIÓ ESPAÑA", "CON 2 AÑOS DE ESPERA"],
    "cover_cast": [{"who": "franco_mayor", "x": 540, "gest": "senala"}],
    "hook": {"cam": [-3, 41, 3200], "drift": [0, 0, 1.12], "countries": ["es"], "pins": [pin(BCN, "BARCELONA", 0.3)],
             "media": [sc("seiscientos", "El Seiscientos")],
             "lines": [L("Este coche costaba una fortuna, medía tres metros, y había que esperar hasta dos años para tenerlo.", ["coche", "fortuna,", "3", "2", "años"], "Este coche costaba una fortuna, medía 3 metros, y había que esperar hasta 2 años para tenerlo.")]},
    "stories": [
        story("nac", "Barcelona", [0, 41, 3600], ["es"], [pin(BCN, "BARCELONA")],
              [sc("seiscientos", "Sale a la venta", text="Junio de 1957"), sc("lista", "El precio", at("nac2"), who="directivo_tv", titulo="PARA TENERLO", filas=[["Unas 65.000 pesetas", 0.4], ["20.000 por adelantado", 2.4]])],
              [L("El Seiscientos salió a la venta en mil novecientos cincuenta y siete, en plena dictadura de Franco.", ["Seiscientos", "1957,", "Franco."], "El 600 salió a la venta en 1957, en plena dictadura de Franco.", title("Nace el Seiscientos", "Fuente: Autofácil", "27 JUN 1957")),
               L("Costaba unas sesenta y cinco mil pesetas. Y solo para apuntarte tenías que dejar veinte mil.", ["65.000", "pesetas.", "20.000."], "Costaba unas 65.000 pesetas. Y solo para apuntarte tenías que dejar 20.000.")],
              [who("franco_mayor", at("nac1", "Franco."), "Francisco Franco", "Dictador de España", "der", "senala", at("nac2"))]),
        story("esp", "España", [-3, 41, 3460], ["es"], [pin(BCN, "BARCELONA")],
              [sc("seiscientos", "La lista de espera", fase="cola", text="Hasta 2 años de espera")],
              [L("Lo quería todo el mundo, y la fábrica no daba abasto. Se apuntaron treinta mil personas.", ["mundo,", "fábrica", "30.000"], "Lo quería todo el mundo, y la fábrica no daba abasto. Se apuntaron 30.000 personas.", title("Todo el mundo quiere uno", "Fuentes: Tinsa · Mapfre", "1957-1960"))]),
        story("cam", "España", [-2, 39.5, 3300], ["es"], [],
              [sc("seiscientos", "Las primeras vacaciones", text="Rumbo a la playa")],
              [L("Pero cuando llegaba, cabían los padres, los hijos, la abuela y las maletas. Y muchos vieron el mar por primera vez.", ["padres,", "hijos,", "abuela", "maletas.", "mar"], card=title("Toda la familia dentro", "Fuente: Mapfre", "AÑOS 60"))]),
        story("q", "España", [-3, 41, 3100], ["es"], [],
              [sc("seiscientos", "El Seiscientos")],
              [L("¿Hubo un Seiscientos en tu casa? Te leo en comentarios.", ["Seiscientos", "casa?", "comentarios."], card=title("¿Hubo un 600 en tu casa?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🚗 Costaba una fortuna, medía 3 metros y había que esperar hasta 2 años.\n\n• El Seat 600 salió a la venta el 27 de junio de 1957\n• Costaba unas 65.000 pesetas (hay fuentes que dicen 70.000) y para apuntarse había que adelantar 20.000\n• Llegó a haber 30.000 personas en lista de espera\n• Fue el primer coche de muchísimas familias\n\n¿Hubo un 600 en tu casa? 👇\n\nFuentes: Tinsa, Autofácil, Mapfre. Animaciones: G24.\n#seat600 #españa #historia #nostalgia #g24",
}
