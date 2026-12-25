# «Los españoles de la guerra de Vietnam»: la misión sanitaria de Go Cong
# Fuentes (25-12-2026, por el buscador): ACAMI («Militares españoles en el delta del Mekong»), Valencia Plaza, defensa.com, The Objective
#  carta de Johnson del 26-07-1965; respuesta de Franco del 18-08-1965: EE. UU. no ganará una guerra de guerrillas; misión sanitaria 1966-1971, algo más de medio centenar de médicos y ATS; secreta en su día
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

MAD, GOC, WAS = [-3.7, 40.42], [106.67, 10.37], [-77.04, 38.9]
J, F, M = "lyndon_johnson", "franco_mayor", "medico_es"
GUION = {
    "name": "extra_vietnam",
    "cover_text": ["VIETNAM, 1966", "LOS ESPAÑOLES", "QUE MANDÓ FRANCO"],
    "cover_cast": [{"who": M, "x": 300, "gest": "explica"}, {"who": F, "x": 780, "gest": "explica"}],
    "hook": {"cam": [106.5, 13, 1800], "drift": [0, 0, 1.12], "countries": ["vn"], "pins": [pin(GOC, "GO CONG", 0.3)],
             "media": [sc("arrozal", "Vietnam, 1966", who=M, flag="es")],
             "lines": [L("Hubo militares españoles en la guerra de Vietnam. Los mandó Franco, y en secreto.", ["españoles", "Vietnam.", "Franco,", "secreto."])]},
    "stories": [
        story("car", "España", [-3, 39.8, 2400], ["es"], [pin(MAD, "MADRID")],
              [sc("atril", "Lyndon Johnson", who=J, fondo="us"), sc("atril", "La respuesta", at("car2"), who=F, fondo="es")],
              [L("En mil novecientos sesenta y cinco, el presidente Johnson escribió a Franco para pedirle ayuda.", ["1965,", "Johnson", "Franco", "ayuda."], "En 1965, el presidente Johnson escribió a Franco para pedirle ayuda.", card=title("Johnson pide ayuda a Franco", "Fuente: ACAMI", "JUL 1965")),
               L("Franco le contestó que no mandaba soldados a combatir, y que esa guerra no la iba a ganar.", ["Franco", "no", "soldados", "ganar."], card=title("«No la vais a ganar»", "Fuente: ACAMI", "AGO 1965"))]),
        story("med", "Vietnam", [106.5, 9, 2600], ["vn"], [pin(GOC, "GO CONG")],
              [sc("lista", "Lo que sí mandó", who=M, titulo="FRANCO MANDA", filas=[["Médicos", .5], ["Enfermeros", 1.2], ["Soldados: no", 2.1]]), sc("arrozal", "Hospital de Go Cong", at("med2"), who=M, flag="es")],
              [L("Lo que sí mandó fueron médicos y enfermeros militares.", ["médicos", "enfermeros", "militares."], card=title("Médicos, no soldados", "Fuente: Valencia Plaza", "1966")),
               L("Trabajaron en un hospital de Go Cong, al sur de Vietnam, y atendían a la gente de allí.", ["hospital", "Go", "Cong,", "gente"], card=title("Un hospital en el Mekong", "Fuentes: ACAMI · defensa.com", "GO CONG"))]),
        story("sec", "Vietnam", [106.5, 9, 2300], ["vn"], [pin(GOC, "GO CONG")],
              [sc("periodico", "Casi nadie lo supo", titulo="ESPAÑOLES EN VIETNAM", sello="SECRETO", sello_t=1.4), sc("arrozal", "Hasta 1971", at("sec2"), flag="es", text="Más de 50 sanitarios")],
              [L("En España casi nadie se enteró, porque no se contó.", ["España", "nadie", "contó."], card=title("Una misión sin contar", "Fuente: Valencia Plaza", "SECRETO")),
               L("Estuvieron hasta mil novecientos setenta y uno. Pasaron por allí más de cincuenta.", ["1971.", "50."], "Estuvieron hasta 1971. Pasaron por allí más de 50.", card=title("Cinco años en la guerra", "Fuente: Valencia Plaza", "1966 – 1971"))]),
        story("q", "Vietnam", [106.5, 13, 1800], ["vn"], [pin(GOC, "GO CONG")],
              [sc("arrozal", "Go Cong", flag="es")],
              [L("¿Sabías que hubo españoles en Vietnam? Te leo en comentarios.", ["españoles", "Vietnam?", "comentarios."], card=title("¿Lo sabías?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🩺 Hubo militares españoles en la guerra de Vietnam. Los mandó Franco, y en secreto.\n\n• En 1965, el presidente Johnson le pidió ayuda por carta\n• Franco contestó que no mandaba soldados a combatir y que esa guerra no se iba a ganar\n• Lo que sí mandó fueron médicos y enfermeros militares, a un hospital de Go Cong\n• Estuvieron de 1966 a 1971. Pasaron más de 50\n\n¿Lo sabías? 👇\n\nFuentes: ACAMI, Valencia Plaza, defensa.com. Caricaturas y animaciones: G24.\n#vietnam #franco #historiadeespaña #curiosidades #g24",
}
