# «El pasillo que separa dos imperios que ya no existen»
# Fuentes (26-12-2026, por el buscador): Wikipedia, Al Jazeera, Pakistan Observer
#  corredor de Wakhan, Afganistán; 1895, colchón entre el Imperio ruso y la India británica; unos 350 km de largo y 15 en lo más estrecho; termina en China; husos: Afganistán UTC+4:30, China UTC+8 → 3 h y media
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

WAK, KAB = [73.3, 37.1], [69.2, 34.5]
C = "conductora"
GUION = {
    "name": "extra_wakhan",
    "cover_text": ["AFGANISTÁN", "EL PASILLO RARO", "QUE LLEGA A CHINA"],
    "cover_cast": [{"who": C, "x": 540, "gest": "brazos"}],
    "hook": {"cam": [68, 33, 1400], "drift": [0, 0, 1.15], "countries": ["af"], "pins": [pin(WAK, "ESTE PASILLO", 0.3)],
             "media": [sc("pasillo", "Corredor de Wakhan")],
             "lines": [L("¿Ves este pasillo de Afganistán? Lo hicieron para que dos imperios no se tocaran.", ["pasillo", "Afganistán?", "dos", "imperios", "tocaran."])]},
    "stories": [
        story("imp", "Afganistán", [70, 34, 1500], ["af"], [pin(WAK, "WAKHAN")],
              [sc("pasillo", "El Gran Juego", a="ru", b="gb", na="RUSIA", nb="REINO UNIDO")],
              [L("A finales del siglo diecinueve, Rusia bajaba por Asia, y los ingleses tenían la India.", ["siglo", "XIX,", "Rusia", "ingleses", "India."], "A finales del siglo XIX, Rusia bajaba por Asia, y los ingleses tenían la India.", card=title("Dos imperios, muy cerca", "Fuente: Al Jazeera", "SIGLO XIX"))]),
        story("col", "Afganistán", [70, 34, 1500], ["af"], [pin(WAK, "WAKHAN")],
              [sc("pergamino", "El acuerdo", titulo="ACUERDO DE 1895", sub="Rusia y Reino Unido", flags=["ru", "gb"], sello="NO SE TOCAN", sello_t=1.6), sc("lista", "Las medidas", at("col2"), who=C, titulo="EL PASILLO", filas=[["350 km de largo", .4], ["15 km en lo estrecho", 1.6]])],
              [L("Para no chocar, pusieron en medio una tira de tierra y se la dieron a Afganistán.", ["chocar,", "medio", "tira", "Afganistán."], card=title("Un colchón de montañas", "Fuente: Wikipedia", "1895")),
               L("Mide trescientos cincuenta kilómetros de largo. Y en un punto, solo quince de ancho.", ["trescientos", "cincuenta", "largo.", "quince", "ancho."], "Mide 350 kilómetros de largo. Y en un punto, solo 15 de ancho.")]),
        story("hoy", "Afganistán", [72, 35, 1500], ["af", "cn"], [pin(WAK, "WAKHAN")],
              [sc("pasillo", "Al final, China", a="af", b="cn", na="AFGANISTÁN", nb="CHINA", text="3 horas y media de diferencia")],
              [L("Al final del pasillo está China. Y al cruzar, el reloj salta tres horas y media.", ["final", "China.", "reloj", "tres", "horas", "media."], card=title("Un salto en el reloj", "Fuente: Wikipedia", "FRONTERA CON CHINA")),
               L("Los dos imperios desaparecieron. El pasillo sigue ahí.", ["imperios", "desaparecieron.", "pasillo", "ahí."])]),
        story("q", "Afganistán", [68, 33, 1400], ["af"], [pin(WAK, "ESTE PASILLO")],
              [sc("pasillo", "¿Lo habías visto?")],
              [L("¿Te habías fijado en él? Te leo en comentarios.", ["fijado", "comentarios."], card=title("¿Te habías fijado?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🏔️ ¿Ves este pasillo de Afganistán? Lo hicieron para que dos imperios no se tocaran.\n\n• A finales del siglo XIX, el Imperio ruso y la India británica estaban cada vez más cerca\n• En 1895 quedó fijado el corredor de Wakhan, una franja afgana que los separaba\n• Mide unos 350 kilómetros de largo y, en lo más estrecho, unos 15 de ancho\n• Acaba en China: al cruzar, el reloj cambia tres horas y media\n\n¿Te habías fijado? 👇\n\nFuentes: Wikipedia, Al Jazeera. Animaciones: G24.\n#afganistan #mapas #fronteras #geografia #g24",
}
