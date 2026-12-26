# «La calle más libre de la España de Franco»
# Fuentes (26-12-2026, por el buscador): Junta de Andalucía, Wikipedia, Universidad Pablo de Olavide
#  Pasaje Begoña, Torremolinos; redada de junio de 1971 (24 o 25 según la fuente); más de 300 identificados, más de 100 detenidos; 23 locales cerrados; extranjeros expulsados; prensa europea; la calle cambió de nombre y lo recuperó en 2019
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

TOR = [-4.5, 36.62]
C = "camarera"
GUION = {
    "name": "extra_begona",
    "cover_text": ["TORREMOLINOS, 1971", "LA CALLE MÁS LIBRE", "DE LA ESPAÑA DE FRANCO"],
    "cover_cast": [{"who": C, "x": 540, "gest": "saluda"}],
    "hook": {"cam": [-4.2, 39, 2000], "drift": [0, 0, 1.15], "countries": ["es"], "pins": [pin(TOR, "TORREMOLINOS", 0.3)],
             "media": [sc("neones", "Pasaje Begoña")],
             "lines": [L("En la España de Franco hubo una calle donde se podía ser gay sin esconderse. Hasta una noche.", ["Franco", "calle", "gay", "esconderse.", "noche."])]},
    "stories": [
        story("que", "España", [-4.2, 39, 3000], ["es"], [pin(TOR, "TORREMOLINOS")],
              [sc("neones", "Los años 60", who=C, text="Música y turistas")],
              [L("Era el pasaje Begoña, en Torremolinos. Bares, música y gente de media Europa.", ["pasaje", "Begoña,", "Torremolinos.", "música", "Europa."], card=title("El pasaje Begoña", "Fuente: Junta de Andalucía", "TORREMOLINOS"))]),
        story("red", "España", [-4.2, 39, 3000], ["es"], [pin(TOR, "TORREMOLINOS")],
              [sc("neones", "Junio de 1971", luces=1), sc("neones", "Después de la redada", at("red2"), apaga=1, text="23 locales cerrados")],
              [L("En junio de mil novecientos setenta y uno llegó la policía. Detuvieron a más de cien personas.", ["junio", "1971", "policía.", "cien", "personas."], "En junio de 1971 llegó la policía. Detuvieron a más de cien personas.", card=title("La gran redada", "Fuente: Junta de Andalucía", "JUNIO DE 1971")),
               L("Y cerraron veintitrés locales.", ["cerraron", "23", "locales."], "Y cerraron 23 locales.")]),
        story("ext", "España", [-4.2, 39, 3000], ["es"], [pin(TOR, "TORREMOLINOS")],
              [sc("periodico", "La noticia salió fuera", titulo="REDADA EN LA COSTA", sello="EUROPA", sello_t=1.6, tachar=False)],
              [L("A muchos extranjeros los echaron del país. Y la noticia salió en la prensa europea.", ["extranjeros", "echaron", "prensa", "europea."], card=title("Expulsados de España", "Fuente: Wikipedia", "VERANO DE 1971"))]),
        story("nom", "España", [-4.2, 39, 3000], ["es"], [pin(TOR, "TORREMOLINOS")],
              [sc("rotulo", "Otro nombre", who=C, antes="PASAJE BEGOÑA", ahora="PASAJE GIL VICENTE"), sc("neones", "Hoy", at("nom2"), placa="PASAJE BEGOÑA")],
              [L("Años después, a la calle le quitaron hasta el nombre.", ["calle", "quitaron", "nombre."], card=title("Una calle borrada", "Fuente: Wikipedia", "AÑOS 80")),
               L("Lo recuperó en dos mil diecinueve.", ["recuperó", "2019."], "Lo recuperó en 2019.")]),
        story("q", "España", [-3.7, 39, 2200], ["es"], [pin(TOR, "TORREMOLINOS")],
              [sc("neones", "¿Lo sabías?")],
              [L("¿Conocías esta historia? Te leo en comentarios.", ["historia?", "comentarios."], card=title("¿La conocías?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🏳️‍🌈 En la España de Franco hubo una calle donde se podía ser gay sin esconderse. Hasta una noche.\n\n• El pasaje Begoña, en Torremolinos, reunía bares, música y turistas de media Europa\n• En junio de 1971 hubo una gran redada: más de 300 personas identificadas y más de 100 detenidas\n• 23 locales cerrados y muchos extranjeros expulsados. La prensa europea lo contó\n• La calle cambió de nombre en los años ochenta y lo recuperó en 2019\n\n¿Conocías esta historia? 👇\n\nFuentes: Junta de Andalucía, Wikipedia. Animaciones: G24.\n#torremolinos #pasajebegoña #memoria #historiadeespaña #g24",
}
