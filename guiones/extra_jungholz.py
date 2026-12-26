# «El pueblo que toca su país en un solo punto»
# Fuentes (26-12-2026, por el buscador): Wikipedia (Jungholz, Sorgschrofen), Atlas Obscura
#  Jungholz, Tirol, Austria; unido al resto solo por la cima del Sorgschrofen (unos 1.636 m); en coche solo por Alemania; marco alemán hasta 2002; códigos postales 6691 y 87491; 301 habitantes en 2018
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

JUN = [10.45, 47.57]
C = "conductora"
GUION = {
    "name": "extra_jungholz",
    "cover_text": ["JUNGHOLZ, AUSTRIA", "UNIDO A SU PAÍS", "POR UN SOLO PUNTO"],
    "cover_cast": [{"who": C, "x": 540, "gest": "brazos"}],
    "hook": {"cam": [11.5, 47, 2400], "drift": [0, 0, 1.15], "countries": ["at", "de"], "pins": [pin(JUN, "JUNGHOLZ", 0.3)],
             "media": [sc("jungholz", "El mapa más raro")],
             "lines": [L("Este pueblo es de Austria, pero solo toca Austria en un punto. En uno.", ["pueblo", "Austria,", "punto.", "uno."])]},
    "stories": [
        story("pun", "Austria", [11.5, 47, 3000], ["at", "de"], [pin(JUN, "JUNGHOLZ")],
              [sc("jungholz", "La cima del Sorgschrofen", lupa=1)],
              [L("Se llama Jungholz. Y ese punto es la cima de una montaña, a mil seiscientos metros.", ["Jungholz.", "cima", "montaña,", "1.600"], "Se llama Jungholz. Y ese punto es la cima de una montaña, a 1.600 metros.", card=title("Cero metros de ancho", "Fuente: Atlas Obscura", "TIROL"))]),
        story("coc", "Alemania", [11.5, 47, 3000], ["at", "de"], [pin(JUN, "JUNGHOLZ")],
              [sc("jungholz", "El rodeo", coche=1)],
              [L("Por ahí no pasa ninguna carretera. Para ir en coche a su propio país, cruzan Alemania.", ["carretera.", "coche", "propio", "país,", "Alemania."], card=title("Por Alemania, siempre", "Fuente: Wikipedia", "SIN CARRETERA"))]),
        story("dos", "Austria", [11.5, 47, 3000], ["at", "de"], [pin(JUN, "JUNGHOLZ")],
              [sc("buzon", "Dos códigos postales", ta="6691", tb="87491"), sc("buzon", "El dinero, hasta 2002", at("dos2"), a="de", b="eu", ta="MARCO", tb="EURO")],
              [L("Tiene dos códigos postales: uno austriaco, y otro alemán.", ["dos", "códigos", "austriaco,", "alemán."], card=title("Una carta, dos códigos", "Fuente: Wikipedia", "6691 Y 87491")),
               L("Y hasta que llegó el euro, allí se pagaba en marcos alemanes.", ["euro,", "marcos", "alemanes."])]),
        story("viv", "Austria", [11.5, 47, 3000], ["at", "de"], [pin(JUN, "JUNGHOLZ")],
              [sc("jungholz", "Unos 300 vecinos", coche=1, text="Unos 300 vecinos")],
              [L("Viven unas trescientas personas. Y para ver a su Gobierno, tienen que salir del país.", ["300", "Gobierno,", "salir", "país."], "Viven unas 300 personas. Y para ver a su Gobierno, tienen que salir del país.", card=title("Salir para volver", "Fuente: Wikipedia", "UN PUEBLO DEL TIROL"))]),
        story("q", "Austria", [11.5, 47, 2400], ["at", "de"], [pin(JUN, "JUNGHOLZ")],
              [sc("jungholz", "¿Vivirías aquí?")],
              [L("¿Vivirías aquí? Te leo en comentarios.", ["Vivirías", "comentarios."], card=title("¿Vivirías aquí?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "📍 Este pueblo es de Austria, pero solo toca Austria en un punto. En uno.\n\n• Se llama Jungholz y está en el Tirol\n• Se une al resto del país en la cima de una montaña, el Sorgschrofen, a unos 1.600 metros\n• Por ahí no hay carretera: en coche hay que pasar por Alemania\n• Tiene dos códigos postales, el austriaco y el alemán, y hasta 2002 usó el marco\n\n¿Vivirías aquí? 👇\n\nFuentes: Wikipedia, Atlas Obscura. Animaciones: G24.\n#austria #alemania #fronteras #mapas #g24",
}
