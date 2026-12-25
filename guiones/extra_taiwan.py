# «El país que casi nadie reconoce»: Taiwán
# Fuentes (25-12-2026, por el buscador): CommonWealth Magazine (lista de 2026), Wikipedia (Resolución 2758; Taiwán y la ONU), FPRI
#  1949: el bando de Chiang Kai-shek se retira a Taiwán; 25-10-1971: la ONU da el asiento de China a Pekín; 2026: 12 países, el último en irse Nauru (15-01-2024)
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

TAI, PEK, ASU, GUA = [121.5, 25.04], [116.4, 39.9], [-57.6, -25.3], [-90.5, 14.6]
CH = "chiang_kai_shek"
GUION = {
    "name": "extra_taiwan",
    "cover_text": ["TAIWÁN", "EL PAÍS", "QUE CASI NADIE RECONOCE"],
    "cover_cast": [{"who": CH, "x": 540, "gest": "explica"}],
    "hook": {"cam": [120.5, 25, 3400], "drift": [0, 0, 1.1], "countries": ["tw", "cn"], "pins": [pin(TAI, "TAIPÉI", 0.3)],
             "media": [sc("lista", "Taiwán", who="conductora", titulo="TAIWÁN TIENE", filas=[["Presidente", .7], ["Ejército", 1.4], ["Pasaporte", 2.1]])],
             "lines": [L("Taiwán tiene presidente, ejército y pasaporte. Pero solo la reconocen doce países.", ["Taiwán", "presidente,", "ejército", "pasaporte.", "12", "países."], "Taiwán tiene presidente, ejército y pasaporte. Pero solo la reconocen 12 países.")]},
    "stories": [
        story("gue", "China, 1949", [117, 30, 1900], ["tw", "cn"], [pin(PEK, "PEKÍN"), pin(TAI, "TAIPÉI", 0.4)],
              [sc("periodico", "El final de la guerra", titulo="CHINA, COMUNISTA", sello="1949", tachar=False), sc("barcos", "La retirada a la isla", at("gue2"), flag="tw")],
              [L("En mil novecientos cuarenta y nueve, los comunistas ganaron la guerra en China.", ["1949,", "comunistas", "ganaron", "China."], "En 1949, los comunistas ganaron la guerra en China.", card=title("Los que perdieron se van a la isla", "Fuentes: Wikipedia · FPRI", "1949")),
               L("El bando que perdió, el de Chiang Kai-shek, se refugió en la isla de Taiwán.", ["perdió,", "Chiang", "Kai-shek,", "isla", "Taiwán."])],
              [who(CH, at("gue2", "Chiang"), "Chiang Kai-shek", "Líder nacionalista chino", "der", "explica")]),
        story("onu", "Naciones Unidas", [117, 29, 2100], ["tw", "cn"], [pin(PEK, "PEKÍN"), pin(TAI, "TAIPÉI", 0.3)],
              [sc("silla", "El asiento de China", a="tw", b="cn", t0=99), sc("silla", "25 de octubre de 1971", at("onu2"), a="tw", b="cn", t0=1.0)],
              [L("Aun así, durante años, el asiento de China en la ONU fue suyo.", ["asiento", "China", "ONU", "suyo."], card=title("El asiento de la ONU", "Fuente: Wikipedia, Resolución 2758", "1971")),
               L("Hasta que en mil novecientos setenta y uno, la ONU se lo dio a Pekín.", ["1971,", "ONU", "Pekín."], "Hasta que en 1971, la ONU se lo dio a Pekín.")]),
        story("ele", "China y Taiwán", [119, 27, 2700], ["tw", "cn"], [pin(TAI, "TAIPÉI")],
              [sc("pergamino", "China o Taiwán", titulo="ELIGE A UNA", sub="China no acepta a las dos", flags=["cn", "tw"], sellos=[{"text": "O UNA U OTRA", "t": 2.4}]), sc("lista", "Los que quedan", at("ele2"), who="embajador_dk", titulo="QUEDAN 12", filas=[["Paraguay", .8], ["Guatemala", 1.6], ["Vaticano", 2.4]])],
              [L("China dice que Taiwán es suya, y no quiere tratos con quien la reconozca.", ["China", "suya,", "tratos", "reconozca."], card=title("O China, o Taiwán", "Fuentes: Wikipedia · CommonWealth Magazine", "2026")),
               L("Casi todos eligieron a China. Quedan doce, como Paraguay, Guatemala o el Vaticano.", ["China.", "12,", "Paraguay,", "Guatemala", "Vaticano."], "Casi todos eligieron a China. Quedan 12, como Paraguay, Guatemala o el Vaticano.")]),
        story("esp", "Taiwán", [120.5, 25, 3300], ["tw", "cn"], [pin(TAI, "TAIPÉI")],
              [sc("garita", "Ni una ni otra", a="cn", b="tw", who="soldado_azul", who2="soldado_azul", na="China", nb="Taiwán")],
              [L("España no está en esa lista. Y Estados Unidos, tampoco.", ["España", "no", "Estados", "Unidos,", "tampoco."], card=title("España no la reconoce", "Fuente: CommonWealth Magazine", "2026"))]),
        story("q", "Taiwán", [120.5, 25, 3000], ["tw", "cn"], [pin(TAI, "TAIPÉI")],
              [sc("silla", "¿Y tú?", a="tw", b="cn", t0=99, text="¿Un país más?")],
              [L("¿Tú la reconocerías como país? Te leo en comentarios.", ["reconocerías", "país?", "comentarios."], card=title("¿Tú la reconocerías?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🇹🇼 Taiwán tiene presidente, ejército y pasaporte. Pero solo la reconocen 12 países.\n\n• 1949: los comunistas ganan la guerra en China y el bando de Chiang Kai-shek se refugia en la isla\n• 1971: la ONU le da el asiento de China a Pekín\n• China no quiere tratos con quien reconozca a Taiwán\n• Quedan 12, como Paraguay, Guatemala o el Vaticano. España no está\n\n¿Tú la reconocerías como país? 👇\n\nFuentes: CommonWealth Magazine, Wikipedia, FPRI. Caricaturas y animaciones: G24.\n#taiwan #china #geopolitica #historia #g24",
}
