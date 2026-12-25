# «Dos capitales que se ven desde la ventana»: Brazzaville y Kinsasa
# Fuentes (25-12-2026, por el buscador): Xataka, Billiken, Wikipedia, AP (8-11-2018), NEPAD
#  entre uno y tres km; las capitales más cercanas tras Roma y el Vaticano; colonias de Francia y Bélgica; ferry; acuerdo de 2018 para un puente (550 M$), con retrasos
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

BRA, KIN = [15.27, -4.26], [15.31, -4.33]
C = "conductora"
GUION = {
    "name": "extra_congos",
    "cover_text": ["RÍO CONGO", "DOS CAPITALES", "FRENTE A FRENTE"],
    "cover_cast": [{"who": C, "x": 540, "gest": "brazos"}],
    "hook": {"cam": [17, -7, 1400], "drift": [0, 0, 1.12], "countries": ["cg", "cd"], "pins": [pin(KIN, "KINSASA", 0.3)],
             "media": [sc("congo", "Dos países, un río")],
             "lines": [L("Estas dos capitales se ven desde la ventana. Y no hay ni un puente entre ellas.", ["2", "capitales", "ventana.", "puente"], "Estas 2 capitales se ven desde la ventana. Y no hay ni un puente entre ellas.")]},
    "stories": [
        story("don", "Río Congo", [17, -7, 1900], ["cg", "cd"], [pin(KIN, "KINSASA")],
              [sc("congo", "Una a cada lado", text="Entre 1 y 3 kilómetros")],
              [L("Son Brazzaville y Kinsasa, en África. Las separa un río, y pertenecen a dos países distintos.", ["Brazzaville", "Kinsasa,", "río,", "2"], "Son Brazzaville y Kinsasa, en África. Las separa un río, y pertenecen a 2 países distintos.", card=title("Un río en medio", "Fuente: Xataka", "RÍO CONGO"))]),
        story("nom", "Los dos Congos", [17, -7, 1700], ["cg", "cd"], [pin(BRA, "BRAZZAVILLE")],
              [sc("lista", "Los dos se llaman Congo", who=C, titulo="DOS CONGOS", filas=[["Uno fue de Francia", 1.8], ["El otro, de Bélgica", 3.2]])],
              [L("Lo mejor es que los dos países se llaman Congo. Uno era colonia de Francia, y el otro, de Bélgica.", ["Congo.", "colonia", "Francia,", "Bélgica."], "Lo mejor es que los 2 países se llaman Congo. Uno era colonia de Francia, y el otro, de Bélgica.", card=title("Dos países, un nombre", "Fuente: Billiken", "LOS DOS CONGOS"))]),
        story("pue", "Río Congo", [17, -7, 1900], ["cg", "cd"], [pin(KIN, "KINSASA")],
              [sc("congo", "Hoy se cruza en barco"), sc("congo", "El puente prometido", at("pue2"), puente=True, text="Acuerdo de 2018")],
              [L("Para ir de una a otra tienes que coger un barco, o un avión.", ["barco,", "avión."], card=title("En barco o en avión", "Fuente: Xataka", "HOY")),
               L("Llevan décadas hablando de un puente. En dos mil dieciocho hasta firmaron un acuerdo, y ha ido con retraso.", ["puente.", "2018", "acuerdo,", "retraso."], "Llevan décadas hablando de un puente. En 2018 hasta firmaron un acuerdo, y ha ido con retraso.")]),
        story("q", "Río Congo", [17, -7, 1400], ["cg", "cd"], [pin(KIN, "KINSASA")],
              [sc("congo", "¿Lo sabías?")],
              [L("¿Sabías que hay dos Congos? Te leo en comentarios.", ["2", "Congos?", "comentarios."], "¿Sabías que hay 2 Congos? Te leo en comentarios.", card=title("¿Lo sabías?", "G24"))], drift=(0, 0, .95)),
    ],
    "post": "🌍 Estas dos capitales se ven desde la ventana. Y no hay ni un puente entre ellas.\n\n• Brazzaville y Kinsasa están una frente a otra, con el río Congo en medio\n• Son capitales de dos países que se llaman Congo: uno fue colonia de Francia y el otro, de Bélgica\n• Se cruza en barco o en avión\n• En 2018 se firmó un acuerdo para construir un puente, que ha ido con retraso\n\n¿Sabías que hay dos Congos? 👇\n\nFuentes: Xataka, Billiken, AP, Wikipedia. Animaciones: G24.\n#congo #africa #capitales #geografia #g24",
}
