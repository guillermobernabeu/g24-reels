# «La única bandera que no es un rectángulo… y viene con instrucciones»
# Fuentes (26-12-2026, por el buscador): Il Post, Billiken
#  Adoptada 16-dic-1962, rey Mahendra encargó a un matemático las proporciones; la construcción va paso a paso en la Constitución
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

KA = [85.32, 27.7]
R = "rey_mahendra"
GUION = {
    "name": "extra_nepal",
    "cover_text": ["NEPAL", "LA BANDERA", "CON INSTRUCCIONES"],
    "cover_cast": [{"who": R, "x": 540, "gest": "explica"}],
    "hook": {"cam": [84.5, 28, 2000], "drift": [0, 0, 1.12], "countries": ["np"], "pins": [pin(KA, "NEPAL", 0.3)],
             "media": [sc("mastiles93", "Una no es como las demás")],
             "lines": [L("Es la única bandera de un país que no tiene cuatro esquinas rectas. Y viene con instrucciones.", ["única", "bandera", "cuatro", "esquinas", "instrucciones."])]},
    "stories": [
        story("que", "Nepal", [84.5, 28.3, 2400], ["np"], [pin(KA, "KATMANDÚ")],
              [sc("mastiles93", "La de Nepal", text="Dos picos")],
              [L("Es la de Nepal. Son dos banderines triangulares, uno encima de otro, como los que usaban sus reyes. Mucha gente ve ahí el Himalaya.", ["Nepal.", "dos", "triangulares,", "reyes.", "Himalaya."], card=title("Dos triángulos", "Fuente: Billiken", "NEPAL"))]),
        story("mat", "Nepal", [84.5, 28.3, 2400], ["np"], [pin(KA, "KATMANDÚ")],
              [sc("atril", "El rey Mahendra", who=R, fondo="liso"), at("mat2", sc("regla93", "Con regla y compás", text="Paso a paso"))],
              [L("En mil novecientos sesenta y dos, el rey le pidió a un matemático que fijara las medidas.", ["1962,", "rey", "matemático", "medidas."], "En 1962, el rey le pidió a un matemático que fijara las medidas.", card=title("Llamaron a un matemático", "Fuente: Il Post", "DICIEMBRE DE 1962")),
               L("Y las instrucciones para dibujarla están en la Constitución, paso a paso: traza esta línea, marca este punto.", ["instrucciones", "Constitución,", "paso", "línea,", "punto."])]),
        story("car", "Nepal", [84.5, 28.3, 2400], ["np"], [pin(KA, "KATMANDÚ")],
              [sc("lista", "Hasta 1962", who=R, titulo="ANTES", filas=[["El sol, con cara", 1.0], ["La luna, también", 1.9]])],
              [L("Antes, el sol y la luna tenían hasta cara. Se la quitaron.", ["sol", "luna", "cara.", "quitaron."], card=title("Se quedaron sin cara", "Fuente: Il Post", "EL SOL Y LA LUNA"))]),
        story("q", "Nepal", [84.5, 28, 2000], ["np"], [pin(KA, "NEPAL")],
              [sc("regla93", "¿Te saldría?")],
              [L("¿Sabrías dibujarla de memoria? Te leo en comentarios.", ["dibujarla", "memoria?", "comentarios."], card=title("¿Te saldría?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🇳🇵 Es la única bandera de un país que no es un rectángulo. Y viene con instrucciones.\n\n• La de Nepal son dos banderines triangulares, uno encima de otro\n• Se adoptó en diciembre de 1962. El rey Mahendra encargó las proporciones a un matemático\n• La Constitución explica cómo dibujarla paso a paso\n• Hasta entonces, el sol y la luna tenían rostro\n\n¿Sabrías dibujarla de memoria? 👇\n\nFuentes: Il Post, Billiken. Caricaturas y animaciones: G24.\n#nepal #banderas #vexilologia #curiosidades #g24",
}
