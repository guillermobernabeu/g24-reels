# «India dentro de Bangladés, dentro de India, dentro de Bangladés»: Dahala Khagrabari
# Fuentes (25-12-2026, por el buscador): Wikipedia
#  único enclave de tercer orden del mundo; campo de cultivo sin habitantes; 162 enclaves intercambiados el 1-08-2015; unas 50.000 personas cambian de nacionalidad (14.000 + 36.000)
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

ENC, DEL, DAC = [88.75, 26.2], [77.2, 28.6], [90.4, 23.8]
C = "conductora"
GUION = {
    "name": "extra_enclaves",
    "cover_text": ["INDIA Y BANGLADÉS", "LA FRONTERA", "MÁS LIADA DEL MUNDO"],
    "cover_cast": [{"who": C, "x": 540, "gest": "brazos"}],
    "hook": {"cam": [86, 22, 1500], "drift": [0, 0, 1.12], "countries": ["in", "bd"], "pins": [pin(ENC, "AQUÍ", 0.3)],
             "media": [sc("enclaves", "Como una muñeca rusa", paso=[0, 1.4, 2.6, 3.8])],
             "lines": [L("Había un trozo de India dentro de Bangladés, dentro de India, dentro de Bangladés.", ["India", "Bangladés,", "India,", "Bangladés."])]},
    "stories": [
        story("dah", "Bangladés", [88.5, 23.4, 2600], ["in", "bd"], [pin(ENC, "DAHALA KHAGRABARI"), pin(DAC, "DACA", 0.5)],
              [sc("enclaves", "Dahala Khagrabari", paso=[0, 0, 0, .8]), sc("lista", "Qué había", at("dah2"), who=C, titulo="DENTRO", filas=[["Un campo", .5], ["Nadie viviendo", 1.4]])],
              [L("Era el único lugar así del mundo.", ["único", "mundo."], card=title("Único en el mundo", "Fuente: Wikipedia", "HASTA 2015")),
               L("¿Y qué había dentro? Un campo de cultivo, donde no vivía nadie.", ["campo", "nadie."])]),
        story("pas", "Frontera", [88.5, 23.4, 2300], ["in", "bd"], [pin(ENC, "LA FRONTERA")],
              [sc("garita", "Salir de casa", a="in", b="bd", who="soldado_es", who2="soldado_azul", na="India", nb="Bangladés"), sc("lista", "Sin país", at("pas2"), who=C, titulo="ATRAPADOS", filas=[["162 trozos", .4], ["Rodeados por otro", 1.4]])],
              [L("Pero trozos sueltos había muchos más: ciento sesenta y dos, y en otros sí vivía gente.", ["162,", "gente."], "Pero trozos sueltos había muchos más: 162, y en otros sí vivía gente.", card=title("162 trozos sueltos", "Fuente: Wikipedia", "INDIA Y BANGLADÉS")),
               L("Para ir a su propio país, tenían que cruzar el otro.", ["propio", "país,", "otro."])]),
        story("cam", "India y Bangladés", [88.5, 23.4, 2100], ["in", "bd"], [pin(ENC, "EL CAMBIO")],
              [sc("pergamino", "El arreglo", titulo="CAMBIO DE TERRENOS", sub="1 de agosto de 2015", flags=["in", "bd"], sellos=[{"text": "HECHO", "t": 1.8}]), sc("lista", "Cada uno elige", at("cam2"), who=C, titulo="ELIGE PAÍS", filas=[["¿India?", .5], ["¿Bangladés?", 1.3]])],
              [L("En dos mil quince, los dos países se los cambiaron, y se acabó el lío.", ["2015,", "cambiaron,", "lío."], "En 2015, los 2 países se los cambiaron, y se acabó el lío.", card=title("Tú el mío, yo el tuyo", "Fuente: Wikipedia", "1 AGO 2015")),
               L("La gente pudo elegir país. Unas cincuenta mil personas cambiaron de nacionalidad sin mudarse.", ["elegir", "50.000", "sin", "mudarse."], "La gente pudo elegir país. Unas 50.000 personas cambiaron de nacionalidad sin mudarse.", card=title("Otro país, sin mudarse", "Fuente: Wikipedia", "50.000 PERSONAS"))]),
        story("q", "India y Bangladés", [86, 22, 1500], ["in", "bd"], [pin(ENC, "AQUÍ")],
              [sc("enclaves", "¿Lo has pillado?", paso=[0, .4, .9, 1.4])],
              [L("¿Lo has entendido a la primera? Te leo en comentarios.", ["entendido", "primera?", "comentarios."], card=title("¿A la primera?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🪆 Había un trozo de India dentro de Bangladés, dentro de India, dentro de Bangladés.\n\n• Se llamaba Dahala Khagrabari y era el único lugar así del mundo: un campo donde no vivía nadie\n• Había 162 trozos sueltos, y en otros sí vivía gente que tenía que cruzar otro país para ir al suyo\n• En 2015 se los cambiaron, y unas 50.000 personas cambiaron de nacionalidad sin mudarse\n\n¿Lo has entendido a la primera? 👇\n\nFuente: Wikipedia. Animaciones: G24.\n#india #bangladesh #fronteras #mapas #g24",
}
