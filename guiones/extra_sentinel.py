# «La isla que recibe a flechazos»
# Fuentes (26-12-2026, por el buscador): Wikipedia, Big Think, Quartz
#  Sentinel del Norte, islas Andamán (India); primer contacto pacífico el 4-1-1991, T. N. Pandit, cocos; fin de las visitas en 1997; flechas a un helicóptero tras el tsunami de 2004; prohibido acercarse
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

SEN = [92.24, 11.55]
GUION = {
    "name": "extra_sentinel",
    "cover_text": ["SENTINEL DEL NORTE", "PROHIBIDO ENTRAR", "LA ISLA DE LAS FLECHAS"],
    "cover_cast": [{"who": "conductora", "x": 540, "gest": "duda"}],
    "hook": {"cam": [86, 17, 1300], "drift": [0, 0, 1.12], "countries": ["in"], "pins": [pin(SEN, "SENTINEL DEL NORTE", 0.3)],
             "media": [sc("sentinel", "Sentinel del Norte", flechas=1)],
             "lines": [L("Si te acercas a esta isla, te reciben a flechazos. Y está prohibido ir.", ["isla,", "flechazos.", "prohibido"])]},
    "stories": [
        story("ind", "India", [86, 17, 1500], ["in"], [pin(SEN, "SENTINEL DEL NORTE")],
              [sc("sentinel", "Una isla de la India", text="No quieren visitas")],
              [L("Es de la India, pero la gente que vive allí no quiere saber nada de nadie.", ["India,", "gente", "nada", "nadie."], card=title("No quieren visitas", "Fuente: Wikipedia", "ISLAS ANDAMÁN"))]),
        story("coc", "India", [86, 17, 1500], ["in"], [pin(SEN, "SENTINEL DEL NORTE")],
              [sc("sentinel", "Cocos de regalo, 1991", cocos=1, text="4 de enero de 1991"), sc("sentinel", "Hasta aquí", at("coc2"), flechas=1)],
              [L("En mil novecientos noventa y uno, unos científicos les llevaron cocos. Y los cogieron.", ["1991,", "científicos", "cocos.", "cogieron."], "En 1991, unos científicos les llevaron cocos. Y los cogieron.", card=title("El día de los cocos", "Fuente: Quartz", "ENERO DE 1991")),
               L("Pero en cuanto se quedaban mucho rato, les echaban.", ["mucho", "rato,", "echaban."])]),
        story("hel", "India", [86, 17, 1500], ["in"], [pin(SEN, "SENTINEL DEL NORTE")],
              [sc("sentinel", "Tras el tsunami de 2004", heli=1, flechas=1), sc("sentinel", "Prohibido acercarse", at("hel2"), veto=1)],
              [L("Tras el tsunami de dos mil cuatro, un helicóptero fue a ver si seguían vivos. Le tiraron flechas.", ["tsunami", "2004,", "helicóptero", "vivos.", "flechas."], "Tras el tsunami de 2004, un helicóptero fue a ver si seguían vivos. Le tiraron flechas.", card=title("Seguían vivos", "Fuente: Big Think", "DICIEMBRE DE 2004")),
               L("Hoy la India prohíbe acercarse. También por ellos: un simple catarro podría matarlos.", ["India", "prohíbe", "catarro", "matarlos."])]),
        story("q", "India", [86, 17, 1350], ["in"], [pin(SEN, "SENTINEL DEL NORTE")],
              [sc("sentinel", "¿Los dejamos en paz?")],
              [L("¿Hacen bien en dejarlos en paz? Te leo en comentarios.", ["bien", "paz?", "comentarios."], card=title("¿Los dejamos en paz?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🏹 Si te acercas a esta isla, te reciben a flechazos. Y está prohibido ir.\n\n• Sentinel del Norte pertenece a la India, en las islas Andamán. Su pueblo vive aislado y rechaza las visitas\n• El 4 de enero de 1991 un equipo de antropólogos logró el primer contacto pacífico, con cocos de regalo. Las visitas acabaron en los años 90\n• Tras el tsunami de 2004, un helicóptero comprobó que seguían vivos: le lanzaron flechas\n• Acercarse es ilegal, para respetarlos y para no llevarles enfermedades\n\n¿Hacen bien en dejarlos en paz? 👇\n\nFuentes: Wikipedia, Quartz, Big Think. Animaciones: G24.\n#sentineldelnorte #india #geografia #curiosidades #g24",
}
