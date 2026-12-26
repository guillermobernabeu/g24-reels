# «El país enorme que solo tiene una hora»: la hora única de China
# Fuentes (26-12-2026, por el buscador): El Orden Mundial, Quartz, timeanddate, Canal 26, Wikipedia (Xinjiang Time)
#  5 husos por tamaño; hora única (UTC+8) desde 1949; en Xinjiang, hora no oficial dos horas por detrás; amanece hacia las 10 en invierno
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

PK, KA = [116.4, 39.9], [87.6, 43.8]
GUION = {
    "name": "extra_husochina",
    "cover_text": ["CHINA", "UN PAÍS GIGANTE", "CON UNA SOLA HORA"],
    "hook": {"cam": [103, 34, 900], "drift": [0, 0, 1.12], "countries": ["cn"], "pins": [pin(PK, "PEKÍN", 0.3)],
             "media": [sc("manana99", "Las diez de la mañana")],
             "lines": [L("Aquí son las diez de la mañana, y todavía es de noche. La culpa es de un reloj.", ["diez", "mañana,", "noche.", "reloj."])]},
    "stories": [
        story("que", "China", [103, 34, 950], ["cn"], [pin(PK, "PEKÍN")],
              [sc("husos99", "Antes, cinco horas distintas")],
              [L("China es tan ancha que le tocarían cinco horas distintas. Y antes las tenía.", ["China", "ancha", "cinco", "horas"], card=title("Cinco husos horarios", "Fuente: El Orden Mundial", "CHINA"))]),
        story("una", "China", [103, 34, 950], ["cn"], [pin(PK, "PEKÍN")],
              [sc("husos99", "Desde 1949", una=True)],
              [L("En mil novecientos cuarenta y nueve, el nuevo gobierno comunista las juntó en una. Todos con la hora de Pekín.", ["1949,", "comunista", "una.", "Pekín."], "En 1949, el nuevo gobierno comunista las juntó en una. Todos con la hora de Pekín.", card=title("Una hora para todos", "Fuente: timeanddate", "DESDE 1949"))]),
        story("dos", "Sinkiang", [92, 38, 1100], ["cn"], [pin(KA, "URUMCHI"), pin(PK, "PEKÍN")],
              [sc("manana99", "Invierno, en el oeste", text="Sale el sol a las diez"), sc("linea78", "A la misma hora", at("dos2"), hitos=[["12:00", "Hora|oficial", .4], ["10:00", "Hora|local", 1.4]], marca=1)],
              [L("El problema está en el oeste, donde en invierno amanece sobre las diez.", ["oeste,", "invierno", "diez."], card=title("Amanece a las diez", "Fuentes: Quartz · Canal 26", "EN EL OESTE")),
               L("Así que allí muchos usan otra hora, dos menos. Y al quedar hay que preguntar en cuál.", ["otra", "hora,", "dos", "menos.", "cuál."])]),
        story("q", "China", [103, 34, 900], ["cn"], [pin(PK, "PEKÍN")],
              [sc("husos99", "¿Y tú?", una=True)],
              [L("¿Aguantarías desayunar de noche? Te leo en comentarios.", ["desayunar", "noche?", "comentarios."], card=title("¿Aguantarías?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🕙 Aquí son las diez de la mañana, y todavía es de noche.\n\n• Por su tamaño, a China le corresponderían unos cinco husos horarios, y los tuvo\n• Desde 1949 solo hay una hora oficial: la de Pekín\n• En el extremo oeste, en invierno, el sol sale hacia las diez\n• Allí mucha gente usa una hora no oficial, dos horas por detrás\n\n¿Aguantarías desayunar de noche? 👇\n\nFuentes: El Orden Mundial, Quartz, timeanddate, Canal 26. Animaciones: G24.\n#china #geografia #curiosidades #mapas #g24",
}
