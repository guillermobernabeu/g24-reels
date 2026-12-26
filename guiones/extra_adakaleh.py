# «La isla que olvidaron en un tratado»
# Fuentes (26-12-2026, por el buscador): Wikipedia, Daily Sabah, Sygic
#  Ada Kaleh, Danubio, 3 km aguas abajo de Orșova; olvidada en el Congreso de Berlín de 1878: siguió siendo de derecho del sultán hasta 1923 (Lausana, a Rumanía); vecinos turcos en su mayoría; sumergida en 1970 por la presa Puertas de Hierro; se fueron a Turquía o a ciudades de los Balcanes
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

ADA = [22.46, 44.72]
T = "isleno_tr"
GUION = {
    "name": "extra_adakaleh",
    "cover_text": ["RÍO DANUBIO, 1878", "LA ISLA", "QUE OLVIDARON REPARTIR"],
    "cover_cast": [{"who": T, "x": 540, "gest": "duda"}],
    "hook": {"cam": [22, 44, 2000], "drift": [0, 0, 1.12], "countries": ["ro"], "pins": [pin(ADA, "ADA KALEH", 0.3)],
             "media": [sc("isla79", "La isla de Ada Kaleh")],
             "lines": [L("Al repartir Europa, se olvidaron de una isla. Y siguió siendo turca, en medio del Danubio.", ["olvidaron", "isla.", "turca,", "Danubio."])]},
    "stories": [
        story("tra", "Rumanía", [22, 44, 2500], ["ro", "rs"], [pin(ADA, "ADA KALEH")],
              [sc("mesa79", "Berlín, 1878", text="Nadie la vio en el mapa")],
              [L("Pasó en mil ochocientos setenta y ocho. Las potencias se juntaron en Berlín para repartir el Danubio, y nadie nombró la isla.", ["1878.", "Berlín", "Danubio,", "nadie"], "Pasó en 1878. Las potencias se juntaron en Berlín para repartir el Danubio, y nadie nombró la isla.", card=title("Se les olvidó la isla", "Fuente: Wikipedia", "CONGRESO DE BERLÍN"))]),
        story("tur", "Rumanía", [22, 44, 2500], ["ro", "rs"], [pin(ADA, "ADA KALEH")],
              [sc("isla79", "Mezquita, casas y murallas", text="Ada Kaleh"), sc("linea78", "Hasta 1923", at("tur2"), hitos=[[1878, "Olvidada", .2], [1923, "Pasa a|Rumanía", 1.1]], marca=1)],
              [L("Así que siguió siendo del sultán. Con su mezquita, y con vecinos turcos.", ["sultán.", "mezquita,", "turcos."], card=title("Una isla del sultán", "Fuente: Daily Sabah", "ADA KALEH")),
               L("Hasta que en mil novecientos veintitrés se la quedó Rumanía.", ["1923", "Rumanía."], "Hasta que en 1923 se la quedó Rumanía.")]),
        story("agu", "Rumanía", [22, 44, 2500], ["ro"], [pin(ADA, "ADA KALEH")],
              [sc("isla79", "1970", hunde=1, text="Bajo el agua")],
              [L("Hoy no la puedes visitar. En mil novecientos setenta hicieron una presa, y la isla entera quedó bajo el agua.", ["visitar.", "1970", "presa,", "agua."], "Hoy no la puedes visitar. En 1970 hicieron una presa, y la isla entera quedó bajo el agua.", card=title("Bajo el agua", "Fuente: Wikipedia", "PUERTAS DE HIERRO"))]),
        story("q", "Rumanía", [22, 44, 2000], ["ro"], [pin(ADA, "ADA KALEH")],
              [sc("isla79", "¿Habías oído hablar de ella?")],
              [L("¿Conoces otro pueblo que esté bajo el agua? Te leo en comentarios.", ["pueblo", "agua?", "comentarios."], card=title("¿Conoces otro?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🏝️ Al repartir Europa, se olvidaron de una isla. Y siguió siendo turca, en medio del Danubio.\n\n• Se llamaba Ada Kaleh y tenía mezquita, casas y murallas\n• En el Congreso de Berlín de 1878 nadie la nombró, y siguió siendo del sultán\n• En 1923 pasó a Rumanía\n• En 1970 la presa de Puertas de Hierro la dejó bajo el agua\n• Sus vecinos se fueron a Turquía o a otras ciudades de los Balcanes\n\n¿Conoces otro pueblo que esté bajo el agua? 👇\n\nFuentes: Wikipedia, Daily Sabah. Caricaturas y animaciones: G24.\n#adakaleh #rumania #danubio #curiosidades #g24",
}
