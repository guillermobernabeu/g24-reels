# «El país que nació por una mina»: Moresnet Neutral
# Fuentes (25-12-2026, por el buscador): VMZinc (historia de la Vieille Montagne), The Brussels Times, TheCollector, Ostbelgien
#  tratado de fronteras de 1816 entre Prusia y Países Bajos; mina de zinc agotada en 1895; 1908: proyecto de Estado esperantista «Amikejo»; 1914, invasión alemana; Versalles lo da a Bélgica (Kelmis)
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

MOR, BRU, AMS = [6.01, 50.72], [4.35, 50.85], [4.9, 52.37]
C, B = "conductora", "burgues"
GUION = {
    "name": "extra_moresnet",
    "cover_text": ["MORESNET", "EL PAÍS", "QUE NACIÓ POR UNA MINA"],
    "cover_cast": [{"who": B, "x": 540, "gest": "brazos"}],
    "hook": {"cam": [6, 49, 3000], "drift": [0, 0, 1.12], "countries": ["be", "nl"], "pins": [pin(MOR, "MORESNET", 0.3)],
             "media": [sc("moresnet", "Croquis de la zona")],
             "lines": [L("Dos países se pelearon tanto por una mina, que acabaron dejándola sin dueño.", ["2", "mina,", "sin", "dueño."], "2 países se pelearon tanto por una mina, que acabaron dejándola sin dueño.")]},
    "stories": [
        story("min", "Moresnet", [6, 49.4, 4000], ["be", "nl"], [pin(MOR, "MORESNET")],
              [sc("mina", "La mina de zinc"), sc("pergamino", "El trato", at("min2"), titulo="TRATADO DE FRONTERAS", sub="Moresnet, territorio neutral", flags=["nl"], sellos=[{"text": "1816", "t": 1.6}])],
              [L("Era una mina de zinc, un metal carísimo entonces. La querían Prusia y los Países Bajos.", ["zinc,", "Prusia", "Países", "Bajos."], card=title("Todos querían el zinc", "Fuente: VMZinc", "1816")),
               L("Como no había manera, en mil ochocientos dieciséis decidieron que sería de los dos, y de ninguno.", ["1816", "2,", "ninguno."], "Como no había manera, en 1816 decidieron que sería de los 2, y de ninguno.", card=title("De los dos y de ninguno", "Fuente: VMZinc", "1816"))]),
        story("viv", "Moresnet", [6, 49.4, 3700], ["be", "nl"], [pin(MOR, "MORESNET")],
              [sc("moresnet", "Un trocito neutral", text="Moresnet Neutral"), sc("lista", "Se apunta gente", at("viv2"), who=B, titulo="MORESNET", filas=[["Pocos impuestos", .5], ["Trabajo", 1.4], ["Sin dueño", 2.2]])],
              [L("Y así nació un trocito de tierra neutral, en medio de Europa.", ["neutral,", "Europa."], card=title("Un trocito neutral", "Fuente: The Brussels Times", "MORESNET")),
               L("Se pagaban pocos impuestos, y mandaba casi más la empresa de la mina que nadie.", ["pocos", "impuestos,", "empresa"], card=title("Mandaba la mina", "Fuente: TheCollector", "SIGLO XIX"))]),
        story("esp", "Moresnet", [6, 49.4, 3500], ["be", "nl"], [pin(MOR, "MORESNET")],
              [sc("periodico", "1908", titulo="UN PAÍS EN ESPERANTO", sello="AMIKEJO", sello_t=2.0, tachar=False), sc("pergamino", "Himno y bandera", at("esp1", "himno"), titulo="AMIKEJO", sub="«Lugar de amigos»", flags=[], sellos=[{"text": "CASI", "t": 1.4}])],
              [L("Cuando se acabó el zinc, quisieron hacer un país que hablara esperanto. Tenían hasta himno y bandera.", ["zinc,", "esperanto.", "himno", "bandera."], card=title("El país del esperanto", "Fuente: TheCollector", "1908"))]),
        story("fin", "Bélgica", [6, 49.4, 3300], ["be", "nl"], [pin(MOR, "KELMIS")],
              [sc("mina", "Hoy es Bélgica", banderas=["be"], text="Kelmis, Bélgica")],
              [L("Pero llegó la Primera Guerra Mundial. Alemania lo invadió, y después se lo quedó Bélgica.", ["Primera", "Guerra", "Alemania", "Bélgica."], card=title("Se lo quedó Bélgica", "Fuente: The Brussels Times", "1914 – 1919"))]),
        story("q", "Bélgica", [6, 49, 3000], ["be", "nl"], [pin(MOR, "MORESNET")],
              [sc("moresnet", "Moresnet")],
              [L("¿Tú te habrías mudado allí? Te leo en comentarios.", ["mudado", "comentarios."], card=title("¿Te habrías mudado?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "⛏️ Dos países se pelearon tanto por una mina, que acabaron dejándola sin dueño.\n\n• En 1816, Prusia y los Países Bajos decidieron que Moresnet sería de los dos y de ninguno\n• Se pagaban pocos impuestos y mandaba casi más la empresa de la mina que nadie\n• En 1908 quisieron convertirlo en un país que hablara esperanto, con himno y bandera\n• Tras la Primera Guerra Mundial se lo quedó Bélgica\n\n¿Tú te habrías mudado allí? 👇\n\nFuentes: VMZinc, The Brussels Times, TheCollector. Animaciones: G24.\n#moresnet #belgica #fronteras #historia #g24",
}
