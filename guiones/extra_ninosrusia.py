# «Los niños de Rusia»
# Fuentes (26-12-2026, por el buscador): ninosderusia.org, Wikipedia
#  2.895 niños en cuatro expediciones, 1937-1938; el Habana sale de Santurce el 13-6-1937; estancia pensada como temporal; evacuados en 1941; regreso desde 1956; 239 seguían en la antigua URSS en 2004
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

BIL, LEN = [-3.03, 43.33], [30.3, 59.9]
GUION = {
    "name": "extra_ninosrusia",
    "cover_text": ["GUERRA CIVIL, 1937", "SE IBAN POR POCO TIEMPO", "TARDARON 20 AÑOS"],
    "cover_cast": [{"who": "escolar_us", "x": 540, "gest": "saluda"}],
    "hook": {"cam": [10, 50, 3400], "drift": [0, 0, 1.1], "countries": ["es"], "pins": [pin(BIL, "SANTURCE", 0.3), pin(LEN, "LENINGRADO", 0.6)],
             "media": [sc("muelle73", "Santurce, 1937")],
             "lines": [L("Casi tres mil niños españoles se fueron a Rusia por poco tiempo. Muchos tardaron veinte años en volver.", ["tres", "mil", "niños", "Rusia", "veinte", "volver."], "Casi 3.000 niños españoles se fueron a Rusia por poco tiempo. Muchos tardaron 20 años en volver.")]},
    "stories": [
        story("que", "España y Rusia", [10, 48, 4000], ["es", "ru"], [pin(BIL, "SANTURCE"), pin(LEN, "LENINGRADO")],
              [sc("muelle73", "Lejos de las bombas", text="Guerra Civil")],
              [L("Era la Guerra Civil. La República los mandó lejos de las bombas.", ["Guerra", "Civil.", "República", "lejos", "bombas."], card=title("Lejos de las bombas", "Fuente: Niños de Rusia", "1937 – 1938"))]),
        story("rus", "La Unión Soviética", [30, 55, 4000], ["ru"], [pin(LEN, "LENINGRADO")],
              [sc("muelle73", "La llegada", nieve=1, text="Las casas de niños"), sc("pergamino", "Abril de 1939", at("rus2"), titulo="FIN DE LA GUERRA", sub="Gana Franco", flags=["es", "es"], sello="SIN VUELTA", sello_t=1.6)],
              [L("Allí los recibieron bien, en casas solo para ellos.", ["recibieron", "bien,", "casas"], card=title("Las casas de niños", "Fuente: Niños de Rusia", "UNIÓN SOVIÉTICA")),
               L("Pero ganó Franco, y ya no pudieron volver.", ["ganó", "Franco,", "volver."])]),
        story("vue", "España y Rusia", [10, 48, 4000], ["es", "ru"], [pin(BIL, "ESPAÑA")],
              [sc("maletas", "Desde 1956", destino="ESPAÑA")],
              [L("La mayoría no pudo volver hasta mil novecientos cincuenta y seis. Ya eran adultos.", ["volver", "1956.", "adultos."], "La mayoría no pudo volver hasta 1956. Ya eran adultos.", card=title("Volvieron adultos", "Fuente: Wikipedia", "1956")),
               L("Otros se quedaron allí para siempre.", ["quedaron", "siempre."])]),
        story("q", "España y Rusia", [10, 48, 3600], ["es", "ru"], [pin(BIL, "ESPAÑA")],
              [sc("muelle73", "¿Te habrías ido?")],
              [L("¿Conocías su historia? Te leo en comentarios.", ["historia?", "comentarios."], card=title("¿La conocías?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🧳 Casi 3.000 niños españoles se fueron a Rusia por poco tiempo. Muchos tardaron 20 años en volver.\n\n• Entre 1937 y 1938 la República evacuó a la URSS a 2.895 niños en cuatro viajes\n• El 13 de junio de 1937 salió de Santurce el barco Habana\n• Con la victoria de Franco, lo temporal se convirtió en exilio\n• La mayoría no tuvo ocasión de volver hasta 1956\n• En 2004 todavía vivían 239 en la antigua Unión Soviética\n\n¿Conocías su historia? 👇\n\nFuentes: Asociación Niños de Rusia, Wikipedia. Caricaturas y animaciones: G24.\n#niñosderusia #guerracivil #historiadeespaña #g24",
}
