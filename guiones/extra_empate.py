# «La Eurovisión que ganaron cuatro»: Madrid, 1969
# Fuentes (25-12-2026, por el buscador): Wikipedia (Eurovision 1969, Spain 1969), The World
#  Teatro Real, 29-3-1969; empate a 18 de España (Salomé), Reino Unido (Lulu), Países Bajos (Lenny Kuhr) y Francia (Frida Boccara); no había norma de desempate; Austria no fue y se rumoreó que por Franco
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

MAD = [-3.7, 40.42]
S_, F = "salome", "franco_mayor"
Q = [["España", "es", 18], ["Reino Unido", "gb", 18], ["Países Bajos", "nl", 18], ["Francia", "fr", 18]]
GUION = {
    "name": "extra_empate",
    "cover_text": ["MADRID, 1969", "CUATRO GANADORES", "EN UNA EUROVISIÓN"],
    "cover_cast": [{"who": S_, "x": 540, "gest": "saluda"}],
    "hook": {"cam": [-3.7, 39.6, 2400], "drift": [0, 0, 1.12], "countries": ["es"], "pins": [pin(MAD, "MADRID", 0.3)],
             "media": [sc("empate", "Eurovisión 1969", filas=Q)],
             "lines": [L("Una Eurovisión la ganaron cuatro países a la vez. Y fue en Madrid.", ["Eurovisión", "4", "países", "Madrid."], "Una Eurovisión la ganaron 4 países a la vez. Y fue en Madrid.")]},
    "stories": [
        story("mad", "Madrid", [-3.7, 39.4, 3000], ["es"], [pin(MAD, "TEATRO REAL")],
              [sc("atril", "La España de Franco", who=F), sc("concurso", "Salomé, por España", at("mad2"), who=S_, canta=True)],
              [L("España había ganado el año anterior. Así que en mil novecientos sesenta y nueve le tocó organizarla a la dictadura.", ["ganado", "1969", "organizarla", "dictadura."], "España había ganado el año anterior. Así que en 1969 le tocó organizarla a la dictadura.", card=title("Le toca a Madrid", "Fuente: Wikipedia", "29 MARZO 1969")),
               L("Por España salió Salomé, con «Vivo cantando».", ["Salomé,", "«Vivo", "cantando»."])]),
        story("aus", "Austria", [6, 43.6, 1700], ["at", "es"], [pin([16.37, 48.21], "VIENA")],
              [sc("periodico", "Austria se queda en casa", titulo="AUSTRIA NO VA", sello="RUMOR", sello_t=2.2, tachar=False)],
              [L("Austria no fue. Se dijo que no quería cantar en el país de Franco.", ["Austria", "no", "cantar", "Franco."], card=title("Austria no va", "Fuente: Wikipedia", "UN RUMOR"))]),
        story("vot", "Europa", [1, 45, 1500], ["es", "gb", "nl", "fr"], [pin(MAD, "MADRID")],
              [sc("empate", "El recuento final", filas=Q, sello="¡EMPATE!"), sc("pergamino", "Las normas", at("vot2"), titulo="NORMAS", sub="¿Qué pasa si hay empate?", flags=[], sellos=[{"text": "NO LO PONE", "t": 1.6}])],
              [L("Y al contar los votos, empate a dieciocho entre España, Reino Unido, Países Bajos y Francia.", ["votos,", "empate", "18", "Francia."], "Y al contar los votos, empate a 18 entre España, Reino Unido, Países Bajos y Francia.", card=title("Empate a dieciocho", "Fuente: Wikipedia", "18 PUNTOS")),
               L("Nadie había pensado qué hacer si pasaba eso. Así que ganaron los cuatro.", ["Nadie", "pensado", "ganaron", "4."], "Nadie había pensado qué hacer si pasaba eso. Así que ganaron los 4.")]),
        story("q", "Madrid", [-3.7, 39.6, 2400], ["es"], [pin(MAD, "MADRID")],
              [sc("concurso", "¿Te la sabes?", who=S_, canta=True)],
              [L("¿Te sabes la canción de Salomé? Te leo en comentarios.", ["canción", "Salomé?", "comentarios."], card=title("¿Te la sabes?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🎤 Una Eurovisión la ganaron cuatro países a la vez. Y fue en Madrid.\n\n• El 29 de marzo de 1969, la España de Franco organizó el festival en el Teatro Real\n• Austria no participó. Se rumoreó que no quería cantar en una dictadura\n• España, Reino Unido, Países Bajos y Francia empataron a 18 puntos\n• No había ninguna norma para desempatar, así que ganaron los cuatro\n\n¿Te sabes la canción de Salomé? 👇\n\nFuentes: Wikipedia, The World. Caricaturas y animaciones: G24.\n#eurovision #salome #madrid #historia #g24",
}
