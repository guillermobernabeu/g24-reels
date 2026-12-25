# «Lo que Rick no decía en España»: la censura de Casablanca
# Fuentes (25-12-2026, por el buscador): SensaCine, Diario de Avisos (El Español), eCartelera, Universidad Pontificia Comillas
#  película de 1942, estrenada en España el 19-12-1946; en el original Rick ayudó a la República; en el doblaje, se opuso a la anexión de Austria
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

CAS, MAD, VIE = [-7.59, 33.57], [-3.7, 40.42], [16.37, 48.21]
R, Z = "rick", "censor"
FR = {"antes": "Ayudó a la República", "ahora": "Defendió a Austria"}
GUION = {
    "name": "extra_casablanca",
    "cover_text": ["CASABLANCA", "LO QUE CORTÓ", "LA CENSURA DE FRANCO"],
    "cover_cast": [{"who": R, "x": 300, "gest": "explica"}, {"who": Z, "x": 780, "gest": "brazos"}],
    "hook": {"cam": [-5, 37, 2300], "drift": [0, 0, 1.12], "countries": ["es", "ma"], "pins": [pin(CAS, "CASABLANCA", 0.3)],
             "media": [sc("cine", "En un cine español", titulo="CASABLANCA", sub="1942")],
             "lines": [L("En la España de Franco, a Casablanca le cambiaron una frase, y casi nadie se enteró.", ["Franco,", "Casablanca", "frase,", "enteró."])]},
    "stories": [
        story("pel", "Casablanca", [-5, 36, 2700], ["es", "ma"], [pin(CAS, "CASABLANCA"), pin(MAD, "MADRID", .4)],
              [sc("bar", "El bar de Rick", who=R, text="El dueño del bar"), sc("bar", "Lo que decía en inglés", at("pel2"), who=R, antes=FR["antes"])],
              [L("Rick es el dueño de un bar, y tiene un pasado.", ["Rick", "bar,", "pasado."], card=title("Rick tenía un pasado", "Fuente: SensaCine", "1942")),
               L("En la película original, había ayudado a la República en la guerra de España.", ["original,", "República", "España."])]),
        story("cen", "España", [5, 42, 1800], ["es", "at"], [pin(MAD, "MADRID"), pin(VIE, "AUSTRIA", .6)],
              [sc("rollo", "La tijera", corta=1.6, rotulos=["ESPAÑA", "AUSTRIA"], cast=[R, Z]), sc("bar", "Lo que oyeron aquí", at("cen2"), who=R, **FR)],
              [L("Pero Franco había ganado esa guerra, y un héroe del otro bando no gustaba.", ["Franco", "guerra,", "héroe", "bando"], card=title("Un héroe del otro bando", "Fuentes: SensaCine · eCartelera", "ESPAÑA")),
               L("Así que en el doblaje, Rick ya no hablaba de España. Había defendido a Austria contra los nazis.", ["doblaje,", "España.", "Austria", "nazis."])],
              [who(Z, at("cen1"), "Un censor", "Años cuarenta", "der", "explica", until=at("cen2"))]),
        story("est", "España", [-3.7, 39.4, 2700], ["es"], [pin(MAD, "MADRID")],
              [sc("cine", "Diciembre de 1946", titulo="ESTRENO", sub="19 de diciembre de 1946")],
              [L("Además llegó con cuatro años de retraso. Se estrenó en diciembre de mil novecientos cuarenta y seis.", ["4", "retraso.", "1946."], "Además llegó con 4 años de retraso. Se estrenó en diciembre de 1946.", card=title("Cuatro años tarde", "Fuente: Diario de Avisos", "19 DIC 1946"))]),
        story("hoy", "España", [-3.7, 39.4, 2900], ["es"], [pin(MAD, "MADRID")],
              [sc("bar", "Si la ves doblada", who=R, **FR)],
              [L("Si la ves con el doblaje antiguo, fíjate en esa frase.", ["doblaje", "antiguo,", "frase."], card=title("Fíjate en esa frase", "Fuente: SensaCine", "HOY"))]),
        story("q", "España", [-5, 37, 2300], ["es", "ma"], [pin(CAS, "CASABLANCA")],
              [sc("cine", "¿La has visto?", titulo="CASABLANCA", sub="¿Original o doblada?")],
              [L("¿Tú las ves dobladas o en versión original? Te leo en comentarios.", ["dobladas", "original?", "comentarios."], card=title("¿Doblada u original?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🎬 En la España de Franco, a Casablanca le cambiaron una frase, y casi nadie se enteró.\n\n• En la original, Rick había ayudado a la República en la guerra civil\n• En el doblaje español, lo que había hecho era oponerse a que los nazis se quedaran con Austria\n• La película es de 1942 y aquí se estrenó el 19 de diciembre de 1946\n\n¿Doblada o en versión original? 👇\n\nFuentes: SensaCine, Diario de Avisos, eCartelera. Caricaturas y animaciones: G24.\n#casablanca #cine #censura #franco #g24",
}
