# «Franco llamó a la puerta de Europa»: la carta de 1962
# Fuentes (25-12-2026, por el buscador): CVCE (Universidad de Luxemburgo), Real Academia de la Historia, Universitat Jaume I
#  carta de Castiella a Couve de Murville, 9-02-1962; acuse de recibo, 7-03-1962; segunda petición, 14-02-1964; respuesta, 2-06-1964; informe Birkelbach: solo democracias. España entró el 1-01-1986
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

MAD, BRU = [-3.7, 40.42], [4.35, 50.85]
F = "franco_mayor"
GUION = {
    "name": "extra_europa",
    "cover_text": ["FRANCO, 1962", "QUISO ENTRAR", "EN LA EUROPA UNIDA"],
    "cover_cast": [{"who": F, "x": 540, "gest": "saluda"}],
    "hook": {"cam": [1, 44.5, 2100], "drift": [0, 0, 1.12], "countries": ["es"], "pins": [pin(MAD, "MADRID", 0.3)],
             "media": [sc("puerta", "La carta de 1962", who=F)],
             "lines": [L("Franco también quiso entrar en lo que hoy es la Unión Europea.", ["Franco", "entrar", "Unión", "Europea."])]},
    "stories": [
        story("car", "Europa", [1.5, 45, 2200], ["es", "fr", "de", "it", "be", "nl", "lu"], [pin(MAD, "MADRID"), pin(BRU, "BRUSELAS", 0.5)],
              [sc("pergamino", "La petición", titulo="CARTA A EUROPA", sub="9 de febrero de 1962", flags=["es"], sellos=[{"text": "ENVIADA", "t": 2}]), sc("puerta", "Eran seis países", at("car2"), who=F)],
              [L("En febrero de mil novecientos sesenta y dos, su gobierno mandó una carta para pedir negociar.", ["1962,", "carta", "negociar."], "En febrero de 1962, su gobierno mandó una carta para pedir negociar.", card=title("Una carta a Europa", "Fuente: Real Academia de la Historia", "9 FEB 1962")),
               L("El club tenía entonces seis países, y mucho comercio. España no quería quedarse fuera.", ["6", "países,", "comercio.", "fuera."], "El club tenía entonces 6 países, y mucho comercio. España no quería quedarse fuera.", card=title("El club de los seis", "Fuente: CVCE", "LA CEE"))]),
        story("no", "Europa", [1.5, 45, 2300], ["es", "fr", "de", "it", "be", "nl", "lu"], [pin(MAD, "MADRID"), pin(BRU, "BRUSELAS", 0.5)],
              [sc("puerta", "El problema", who=F, cartel="SOLO DEMOCRACIAS", gest="duda"), sc("lista", "La respuesta", at("no2"), who=F, titulo="LA RESPUESTA", filas=[["1962: recibida", .5], ["1964: otra carta", 1.6], ["Entrar: no", 2.8]])],
              [L("Pero había un problema: era una dictadura. Y allí decían que solo podían entrar democracias.", ["problema:", "dictadura.", "democracias."], card=title("Solo para democracias", "Fuente: CVCE, informe Birkelbach", "EL REQUISITO")),
               L("Le contestaron que habían recibido la carta, y poco más. Dos años después, tuvo que insistir.", ["recibido", "carta,", "2", "insistir."], "Le contestaron que habían recibido la carta, y poco más. 2 años después, tuvo que insistir.", card=title("Recibida, y poco más", "Fuente: CVCE", "1962 – 1964"))]),
        story("fin", "España", [-2, 41.5, 2500], ["es"], [pin(MAD, "MADRID")],
              [sc("atril", "Felipe González", who="felipe_gonzalez", fondo="es")],
              [L("España entró en mil novecientos ochenta y seis, con Felipe González y ya en democracia.", ["España", "1986,", "Felipe", "González", "democracia."], "España entró en 1986, con Felipe González y ya en democracia.", card=title("La puerta se abrió en 1986", "Fuente: CVCE", "1 ENE 1986"))]),
        story("q", "Europa", [1, 44.5, 2100], ["es"], [pin(MAD, "MADRID")],
              [sc("puerta", "¿Y si hubiera entrado?", who=F)],
              [L("¿Nos ha ido bien dentro? Te leo en comentarios.", ["bien", "dentro?", "comentarios."], card=title("¿Nos ha ido bien dentro?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🇪🇺 Franco también quiso entrar en lo que hoy es la Unión Europea.\n\n• En febrero de 1962 su Gobierno mandó una carta para pedir negociar\n• El problema: era una dictadura, y en Europa defendían que solo podían entrar democracias\n• Le confirmaron que la habían recibido, y poco más. En 1964 tuvo que insistir\n• España entró el 1 de enero de 1986, ya en democracia\n\n¿Nos ha ido bien dentro? 👇\n\nFuentes: CVCE (Universidad de Luxemburgo), Real Academia de la Historia. Caricaturas y animaciones: G24.\n#unioneuropea #franco #historiadeespaña #europa #g24",
}
