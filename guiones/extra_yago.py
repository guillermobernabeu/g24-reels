# «La película prohibida que se coló en Santiago»
# Fuentes (26-12-2026, por el buscador): Público; J. E. Villalobos Graillet, Hispanic Studies Review (2025); ISU
#  «Las melancólicas»; cine Yago, Santiago de Compostela, enero de 1973; versión internacional sin censurar; quizá iba a Santiago de Chile; retirada y sanciones; reestreno en 1979
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

SAN, CHI = [-8.54, 42.88], [-70.65, -33.45]
C, E = "censor", "estudiante_de"
GUION = {
    "name": "extra_yago",
    "cover_text": ["SANTIAGO, 1973", "LA PELÍCULA PROHIBIDA", "QUE SE COLÓ EN EL CINE"],
    "cover_cast": [{"who": C, "x": 540, "gest": "brazos"}],
    "hook": {"cam": [-4.5, 41, 2400], "drift": [0, 0, 1.12], "countries": ["es"], "pins": [pin(SAN, "SANTIAGO", 0.3)],
             "media": [sc("cine", "Cine Yago, Santiago", titulo="SIN CENSURA", sub="Enero de 1973")],
             "lines": [L("En plena dictadura, un cine puso una película sin censurar. Por error.", ["dictadura,", "cine", "censurar.", "error."])]},
    "stories": [
        story("que", "España", [-4.5, 41, 2700], ["es"], [pin(SAN, "SANTIAGO")],
              [sc("cine", "«Las melancólicas»", titulo="LAS MELANCÓLICAS", sub="Versión para el extranjero"), sc("lista", "Dos versiones", at("que2"), who=C, titulo="LA PELÍCULA", filas=[["España: con ropa", .5], ["Fuera: sin ropa", 2.0]])],
              [L("Pasó en Santiago de Compostela, en mil novecientos setenta y tres. La película era Las melancólicas.", ["Santiago", "1973.", "melancólicas."], "Pasó en Santiago de Compostela, en 1973. La película era Las melancólicas.", card=title("Un error en el cine Yago", "Fuente: Público", "ENERO DE 1973")),
               L("Había dos versiones: una para España, y otra más atrevida para el extranjero.", ["dos", "España,", "atrevida", "extranjero."])]),
        story("err", "España y Chile", [-38, 4, 760], ["es", "cl"], [pin(SAN, "SANTIAGO"), pin(CHI, "SANTIAGO DE CHILE")],
              [sc("rollo64", "El rollo equivocado", para="SANTIAGO DE CHILE", malo="SANTIAGO (GALICIA)", cambia=2.6)],
              [L("Se cree que el rollo iba a Santiago de Chile. Y acabó en Santiago de Galicia.", ["rollo", "Santiago", "Chile.", "Galicia."], card=title("Santiago equivocado", "Fuente: Público", "¿ERROR DE ENVÍO?"))]),
        story("fin", "España", [-4.5, 41, 2700], ["es"], [pin(SAN, "SANTIAGO")],
              [sc("cine", "Silencio en la sala", titulo="...", sub="Nadie dijo nada", text="Pero se corrió la voz"), sc("atril", "Llega la censura", at("fin2"), who=C, fondo="liso")],
              [L("El público se quedó mudo. Pero se corrió la voz, y el cine se llenó.", ["mudo.", "voz,", "llenó."], card=title("Se corrió la voz", "Fuente: Hispanic Studies Review", "COLAS EN EL CINE")),
               L("Al final la retiraron, y hubo multas. No volvió a los cines hasta morir Franco.", ["retiraron,", "multas.", "Franco."])]),
        story("q", "España", [-3.7, 40, 2200], ["es"], [pin(SAN, "SANTIAGO")],
              [sc("cine", "¿Tú qué harías?", titulo="CONTINUARÁ", sub="Cine Yago")],
              [L("¿Tú te habrías ido de la sala, o te quedas? Te leo en comentarios.", ["ido", "quedas?", "comentarios."], card=title("¿Te vas o te quedas?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🎞️ En plena dictadura, un cine puso una película sin censurar. Por error.\n\n• En enero de 1973, el cine Yago de Santiago de Compostela proyectó «Las melancólicas» en la versión preparada para el extranjero\n• Se cree que aquel rollo debía ir a Santiago de Chile\n• Se corrió la voz y fue mucha más gente de la habitual\n• Las autoridades la retiraron y hubo sanciones. Se reestrenó en 1979\n\n¿Tú te habrías quedado? 👇\n\nFuentes: Público, Hispanic Studies Review (J. E. Villalobos Graillet). Caricaturas y animaciones: G24.\n#cine #censura #santiagodecompostela #historiadeespaña #g24",
}
