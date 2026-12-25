# «Cuando Franco ocupó Tánger»: 14 de junio de 1940
# Fuentes (25-12-2026, por el buscador): Público, UNED (Susana Sueiro), Biblioteca Virtual de Defensa, Carta de España
#  ciudad internacional; ocupación el 14-06-1940 con la excusa de la neutralidad; Reino Unido acepta el hecho consumado; ciudad de espías; el régimen internacional vuelve en 1945
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

MAD, TAN, PAR = [-3.7, 40.42], [-5.81, 35.77], [2.35, 48.86]
F = "franco_1940"
GUION = {
    "name": "extra_tanger",
    "cover_text": ["TÁNGER, 1940", "LA CIUDAD", "QUE OCUPÓ FRANCO"],
    "cover_cast": [{"who": F, "x": 540, "gest": "explica"}],
    "hook": {"cam": [-5, 34.6, 2600], "drift": [0, 0, 1.12], "countries": ["es", "ma"], "pins": [pin(TAN, "TÁNGER", 0.3)],
             "media": [sc("tanger", "Tánger", cambia=1.8)],
             "lines": [L("En plena guerra mundial, Franco ocupó una ciudad que era de varios países a la vez.", ["Franco", "ocupó", "varios", "países"])]},
    "stories": [
        story("int", "Tánger", [-5.4, 34.4, 3200], ["es", "ma"], [pin(TAN, "TÁNGER")],
              [sc("tanger", "La ciudad de todos", text="Ciudad internacional"), sc("periodico", "14 de junio de 1940", at("int2"), titulo="ALEMANIA TOMA PARÍS", sello="14 JUN 1940", sello_t=1.8, tachar=False)],
              [L("Tánger, en Marruecos, la gobernaban entre varios: Francia, Reino Unido, España y otros más.", ["Tánger,", "Francia,", "Reino", "Unido,", "España"], card=title("Una ciudad de varios países", "Fuente: UNED", "ANTES DE 1940")),
               L("En junio de mil novecientos cuarenta, los alemanes entraron en París. Franco vio su oportunidad.", ["1940,", "París.", "Franco", "oportunidad."], "En junio de 1940, los alemanes entraron en París. Franco vio su oportunidad.", card=title("Francia cae, Franco se mueve", "Fuente: UNED", "JUN 1940"))]),
        story("ocu", "Tánger", [-5.4, 34.4, 3500], ["es", "ma"], [pin(TAN, "TÁNGER")],
              [sc("tanger", "Entran las tropas", cambia=1.4, who=F), sc("pergamino", "La excusa", at("ocu2"), titulo="NOTA OFICIAL", sub="Es para vigilar, y es provisional", flags=["es"], sellos=[{"text": "PROVISIONAL", "t": 1.6}])],
              [L("Ese mismo día, sus tropas entraron en Tánger.", ["mismo", "tropas", "Tánger."], card=title("El mismo día que París", "Fuente: Público", "14 JUN 1940")),
               L("Dijo que era para proteger la ciudad, y que era provisional.", ["proteger", "provisional."])]),
        story("esp", "Tánger", [-5.4, 34.4, 3300], ["es", "ma"], [pin(TAN, "TÁNGER")],
              [sc("lista", "Quién andaba por allí", who="conductora", titulo="CIUDAD DE ESPÍAS", filas=[["Británicos", .5], ["Alemanes", 1.2], ["Italianos", 1.9]])],
              [L("Los británicos protestaron poco, y la ciudad se llenó de espías.", ["británicos", "espías."], card=title("La ciudad de los espías", "Fuente: UNED", "1940 – 1945"))]),
        story("fin", "Tánger", [-5.4, 34.4, 3000], ["es", "ma"], [pin(TAN, "TÁNGER")],
              [sc("tanger", "1945: vuelta a lo de antes", text="Se acabó"), sc("tanger", "Hoy, Marruecos", at("fin2"), banderas=["ma", "ma", "ma"])],
              [L("Lo provisional duró cinco años. Cuando Hitler perdió la guerra, Franco se tuvo que ir.", ["5", "Hitler", "Franco", "ir."], "Lo provisional duró 5 años. Cuando Hitler perdió la guerra, Franco se tuvo que ir.", card=title("Se tuvo que marchar", "Fuente: Biblioteca Virtual de Defensa", "1945")),
               L("Tánger es de Marruecos desde mil novecientos cincuenta y seis.", ["Marruecos", "1956."], "Tánger es de Marruecos desde 1956.")]),
        story("q", "Tánger", [-5, 34.6, 2600], ["es", "ma"], [pin(TAN, "TÁNGER")],
              [sc("tanger", "Tánger")],
              [L("¿Sabías que Franco ocupó Tánger? Te leo en comentarios.", ["Franco", "Tánger?", "comentarios."], card=title("¿Lo sabías?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🕵️ En plena guerra mundial, Franco ocupó una ciudad que era de varios países a la vez.\n\n• Tánger la gobernaban entre Francia, Reino Unido, España y otros más\n• El 14 de junio de 1940, el día que los alemanes entraron en París, las tropas de Franco entraron en Tánger\n• Dijo que era provisional. Duró cinco años\n• En 1945 se tuvo que ir, y desde 1956 Tánger es de Marruecos\n\n¿Lo sabías? 👇\n\nFuentes: UNED, Público, Biblioteca Virtual de Defensa. Caricaturas y animaciones: G24.\n#tanger #franco #marruecos #historiadeespaña #g24",
}
