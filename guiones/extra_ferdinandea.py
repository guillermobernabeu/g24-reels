# «La isla que quisieron cuatro países y se hundió»: Ferdinandea, 1831
# Fuentes (25-12-2026, por el buscador): Wikipedia (Graham Island), Muy Interesante, Amusing Planet, 3B Meteo
#  sale en julio de 1831; británicos, franceses, Dos Sicilias; España también mostró interés; desaparece entre diciembre de 1831 y enero de 1832
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

FER = [12.7, 37.17]
GUION = {
    "name": "extra_ferdinandea",
    "cover_text": ["LA ISLA QUE", "SE HUNDIÓ", "MIENTRAS PELEABAN"],
    "cover_cast": [{"who": "marino_uk", "x": 310, "gest": "senala"}, {"who": "marino_fr", "x": 770, "gest": "brazos"}],
    "hook": {"cam": [11, 39.5, 2700], "drift": [0, 0, 1.12], "countries": ["it"], "pins": [pin(FER, "FERDINANDEA", 0.4)],
             "media": [sc("volcan", "La isla nueva")],
             "lines": [L("Varios países se pelearon por esta isla. Y mientras discutían, la isla se hundió.", ["países", "isla.", "discutían,", "hundió."])]},
    "stories": [
        story("sal", "Sicilia", [13, 38.4, 4300], ["it"], [pin(FER, "FERDINANDEA")],
              [sc("volcan", "Sale del mar", text="Julio de 1831"), sc("periodico", "La noticia", at("sal1", "De"), titulo="UNA ISLA NUEVA", sello="1831", sello_t=1.0, tachar=False)],
              [L("En julio de mil ochocientos treinta y uno, un volcán salió del mar cerca de Sicilia. De la nada, había una isla nueva.", ["1831,", "volcán", "Sicilia.", "isla", "nueva."], "En julio de 1831, un volcán salió del mar cerca de Sicilia. De la nada, había una isla nueva.", title("Una isla sale del mar", "Fuentes: Wikipedia · Muy Interesante", "JUL 1831"))]),
        story("pel", "Mediterráneo", [6, 43.5, 1900], ["it", "gb", "fr", "es"], [pin(FER, "FERDINANDEA")],
              [sc("velero", "Llegan los barcos", flag="gb"), sc("velero", "Llegan más barcos", at("pel2"), flag="fr"), sc("volcan", "Cada uno, su bandera", at("pel2", "Cada"), fase="banderas", flags=["gb", "fr", "it", "es"])],
              [L("Estaba en un sitio perfecto para controlar el Mediterráneo. Así que todos la querían.", ["perfecto", "Mediterráneo.", "todos"], card=title("Todos la quieren", "Fuentes: Wikipedia · Amusing Planet", "1831")),
               L("Llegaron los británicos, los franceses y los del sur de Italia. Cada uno le puso un nombre. Y España también le echó el ojo.", ["británicos,", "franceses", "Italia.", "nombre.", "España"])]),
        story("hun", "Sicilia", [13, 38, 4700], ["it"], [pin(FER, "FERDINANDEA")],
              [sc("volcan", "Vuelve al fondo", fase="hunde", text="Duró unos 5 meses"), sc("pergamino", "Bajo el agua", at("hun2"), titulo="SE BUSCA ISLA", sub="A pocos metros de la superficie", sellos=[{"text": "HUNDIDA", "t": 1.2}])],
              [L("Pero era de ceniza, y las olas se la comieron. A los cinco meses ya no estaba.", ["ceniza,", "olas", "5", "meses"], "Pero era de ceniza, y las olas se la comieron. A los 5 meses ya no estaba.", title("Se la tragó el mar", "Fuentes: Muy Interesante · Wikipedia", "INVIERNO 1831")),
               L("Sigue ahí abajo, a pocos metros de la superficie.", ["abajo,", "metros"])]),
        story("q", "Sicilia", [11, 39.5, 2700], ["it"], [pin(FER, "FERDINANDEA")],
              [sc("volcan", "¿Y si vuelve a salir?")],
              [L("Si vuelve a salir, ¿de quién será? Te leo en comentarios.", ["salir,", "quién", "comentarios."], card=title("¿De quién será si vuelve?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🌋 Varios países se pelearon por esta isla. Y mientras discutían, la isla se hundió.\n\n• En julio de 1831, un volcán salió del mar cerca de Sicilia\n• Británicos, franceses y el reino del sur de Italia la reclamaron, y cada uno le puso un nombre. España también mostró interés\n• Era de ceniza y el mar se la comió en unos 5 meses\n\nSi vuelve a salir, ¿de quién será? 👇\n\nFuentes: Muy Interesante, Amusing Planet, Wikipedia. Animaciones: G24.\n#volcan #sicilia #italia #curiosidades #g24",
}
