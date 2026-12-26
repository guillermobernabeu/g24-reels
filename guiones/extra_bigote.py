# «El hombre del tiempo que se jugó el bigote»: Eugenio Martín Rubio, TVE, años 60
# Fuentes (26-12-2026, por el buscador): entrevista a José Antonio Maldonado (The Objective, 2023), Wikipedia (cita el obituario del diario Información y un libro de 2015)
#  Sequía larga en Madrid; prometió lluvia para el día siguiente o se afeitaba; no llovió y salió afeitado. Sin fecha exacta: se dice «años sesenta»
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

MA = [-3.7, 40.42]
R = "martin_rubio"
GUION = {
    "name": "extra_bigote",
    "cover_text": ["TVE, AÑOS 60", "SE JUGÓ EL BIGOTE", "Y NO LLOVIÓ"],
    "cover_cast": [{"who": R, "x": 540, "gest": "duda"}],
    "hook": {"cam": [-3.7, 40, 2100], "drift": [0, 0, 1.12], "countries": ["es"], "pins": [pin(MA, "MADRID", 0.3)],
             "media": [sc("bigote104", "Una promesa en la tele")],
             "lines": [L("El hombre del tiempo se jugó el bigote en la tele. Y lo perdió.", ["tiempo", "bigote", "tele.", "perdió."])]},
    "stories": [
        story("que", "Madrid", [-3.7, 40, 2300], ["es"], [pin(MA, "MADRID")],
              [sc("tiempo104", "Meses sin llover", text="Madrid, años 60"), sc("atril", "Eugenio Martín Rubio", at("que2"), who=R, fondo="liso")],
              [L("Era Eugenio Martín Rubio, de Televisión Española. En Madrid llevaba mucho sin llover.", ["Eugenio", "Martín", "Rubio,", "Madrid", "llover."], card=title("Eugenio Martín Rubio", "Fuente: Wikipedia", "TVE, AÑOS SESENTA")),
               L("Y una noche lo prometió: mañana llueve, y si no, me afeito el bigote.", ["prometió:", "llueve,", "afeito", "bigote."])]),
        story("dia", "Madrid", [-3.7, 40, 2300], ["es"], [pin(MA, "MADRID")],
              [sc("tiempo104", "Al día siguiente", text="Ni una gota"), sc("bigote104", "Palabra es palabra", at("dia2"))],
              [L("Al día siguiente no cayó ni una gota.", ["siguiente", "ni", "gota."], card=title("Ni una gota", "Fuente: The Objective", "AL DÍA SIGUIENTE")),
               L("Y salió en la tele afeitado, delante de toda España.", ["afeitado,", "España."])]),
        story("q", "España", [-3.7, 40, 2100], ["es"], [pin(MA, "MADRID")],
              [sc("tiempo104", "¿Te acuerdas?", lluvia=True)],
              [L("¿Te acuerdas de él? Te leo en comentarios.", ["acuerdas", "comentarios."], card=title("¿Te acuerdas de él?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🌧️ El hombre del tiempo se jugó el bigote en la tele. Y lo perdió.\n\n• Eugenio Martín Rubio daba el tiempo en Televisión Española, primero como sustituto de Mariano Medina\n• Durante una larga sequía en Madrid prometió que al día siguiente llovería, y que si no se afeitaba el bigote\n• No llovió, y al día siguiente salió sin él\n\n¿Te acuerdas? 👇\n\nFuentes: The Objective (entrevista a José Antonio Maldonado), Wikipedia. Caricaturas y animaciones: G24.\n#tve #eltiempo #nostalgia #años60 #g24",
}
