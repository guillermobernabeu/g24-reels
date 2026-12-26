# «El Guernica volvió en un avión y los pasajeros no lo sabían»
# Fuentes (26-12-2026, por el buscador): Iberia, History.com, Madrid Secreto
#  en 1968 el Gobierno de Franco lo pide; Picasso se niega hasta que haya democracia; 9-9-1981 sale del MoMA; 10-9-1981 aterriza en Barajas un 747 de Iberia, «Lope de Vega», con 319 pasajeros que no lo sabían
#  el cuadro no se dibuja (derechos de autor): solo la caja
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

NY, MAD = [-74.0, 40.71], [-3.7, 40.42]
FR, P = "franco_mayor", "pablo_picasso"
GUION = {
    "name": "extra_guernica",
    "cover_text": ["NUEVA YORK – MADRID, 1981", "EL GUERNICA VOLÓ", "Y NADIE LO SABÍA"],
    "cover_cast": [{"who": P, "x": 540, "gest": "brazos"}],
    "hook": {"cam": [-38, 44, 560], "drift": [0, 0, 1.12], "countries": ["us", "es"], "pins": [pin(NY, "NUEVA YORK", 0.3), pin(MAD, "MADRID", 0.6)],
             "media": [sc("bodega", "Vuelo Nueva York – Madrid", rotulo="¿?")],
             "lines": [L("Trescientas personas volaron a Madrid con el Guernica. Y nadie se lo dijo.", ["300", "Madrid", "Guernica.", "nadie"], "300 personas volaron a Madrid con el Guernica. Y nadie se lo dijo.")]},
    "stories": [
        story("fra", "España", [-3.7, 39.4, 2400], ["es"], [pin(MAD, "MADRID")],
              [sc("duo", "Franco lo pide, 1968", a=FR, b=P, na="Franco", nb="Picasso"), sc("atril", "Pablo Picasso", at("fra2"), who=P, fondo="liso")],
              [L("El cuadro llevaba años en Nueva York. Y en mil novecientos sesenta y ocho, Franco lo pidió.", ["cuadro", "Nueva", "York.", "1968,", "Franco"], "El cuadro llevaba años en Nueva York. Y en 1968, Franco lo pidió.", card=title("Franco quería el Guernica", "Fuente: History.com", "1968")),
               L("Picasso dijo que no. Que volvería cuando hubiera democracia.", ["Picasso", "no.", "volvería", "democracia."])]),
        story("vue", "Nueva York", [-38, 44, 560], ["us", "es"], [pin(NY, "NUEVA YORK"), pin(MAD, "MADRID")],
              [sc("bodega", "Septiembre de 1981", rotulo="¿?", text="319 pasajeros"), sc("bodega", "Aterriza en Barajas", at("vue2"), rotulo="GUERNICA", text="10 de septiembre de 1981")],
              [L("En mil novecientos ochenta y uno lo descolgaron en secreto, y lo metieron en un avión normal.", ["1981", "descolgaron", "secreto,", "avión"], "En 1981 lo descolgaron en secreto, y lo metieron en un avión normal.", card=title("En un vuelo normal", "Fuente: Iberia", "SEPTIEMBRE DE 1981")),
               L("Los pasajeros se enteraron al llegar. Habían cruzado el mar con el cuadro debajo.", ["pasajeros", "llegar.", "mar", "cuadro", "debajo."])]),
        story("q", "España", [-3.7, 39.4, 2400], ["es"], [pin(MAD, "MADRID")],
              [sc("lista", "¿Lo has visto?", who=P, titulo="EL GUERNICA", filas=[["Hoy, en Madrid", .5], ["Museo Reina Sofía", 1.3]])],
              [L("¿Lo has visto en persona? Te leo en comentarios.", ["visto", "persona?", "comentarios."], card=title("¿Lo has visto?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "✈️ Más de 300 personas volaron a Madrid con el Guernica. Y nadie se lo dijo.\n\n• En 1968 el Gobierno de Franco intentó llevarse el cuadro a España. Picasso se negó: solo volvería cuando hubiera democracia\n• El 9 de septiembre de 1981 lo descolgaron del MoMA de Nueva York en secreto\n• Viajó en un vuelo regular de Iberia con 319 pasajeros, y aterrizó en Barajas el 10 de septiembre\n\n¿Lo has visto en persona? 👇\n\nFuentes: Iberia, History.com, Madrid Secreto. Caricaturas y animaciones: G24.\n#guernica #picasso #historiadeespaña #madrid #g24",
}
