# «Así se supo que Franco había muerto»
# Fuentes (26-12-2026, por el buscador): Público, The Objective, The Diplomat in Spain (libro de Jesús Frías)
#  20-11-1975, 4:58, Europa Press: «Franco ha muerto» tres veces; Marcelino Martín Arrosagaray; llamadas: «sabemos que Franco ha muerto»; «Si lo publico, ¿me equivoco?» — «No»
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

MAD = [-3.7, 40.42]
P = "periodista_75"
M = "FRANCO HA MUERTO"
GUION = {
    "name": "extra_teletipo",
    "cover_text": ["MADRID, 20-N DE 1975", "LA NOTICIA DEL SIGLO", "SALIÓ CON UN TRUCO"],
    "cover_cast": [{"who": P, "x": 540, "gest": "brazos"}],
    "hook": {"cam": [-3.7, 39.4, 2400], "drift": [0, 0, 1.12], "countries": ["es"], "pins": [pin(MAD, "MADRID", 0.3)],
             "media": [sc("teletipo", "20 de noviembre de 1975", lineas=[[M, .5], [M, 1.4], [M, 2.3]], hora=[4, 58])],
             "lines": [L("Un periodista se enteró de que Franco había muerto echándose un farol por teléfono.", ["periodista", "Franco", "muerto", "farol", "teléfono."])]},
    "stories": [
        story("noc", "España", [-3.7, 39.6, 3000], ["es"], [pin(MAD, "MADRID")],
              [sc("cama", "Hospital de La Paz")],
              [L("Franco llevaba semanas en el hospital. Aquella noche entraron coches oficiales, y alguien avisó.", ["semanas", "hospital.", "coches", "avisó."], card=title("Algo pasa en La Paz", "Fuente: The Objective", "NOVIEMBRE DE 1975"))]),
        story("far", "España", [-3.7, 39.6, 3000], ["es"], [pin(MAD, "MADRID")],
              [sc("atril", "El farol", who=P, fondo="liso"), sc("lista", "La última llamada", at("far2"), who=P, titulo="POR TELÉFONO", filas=[["«Si lo publico,", .5], ["¿me equivoco?»", 1.3], ["«No.»", 3.4]])],
              [L("En la agencia Europa Press llamaron a gente del régimen. Les decían: ya sabemos que ha muerto.", ["Europa", "Press", "régimen.", "sabemos", "muerto."], card=title("«Ya lo sabemos»", "Fuente: The Diplomat", "EL FAROL")),
               L("A un militar le preguntaron: si lo publico, ¿me equivoco? Dudó un momento, y dijo que no.", ["publico,", "equivoco?", "Dudó", "no."])]),
        story("tel", "España", [-3.7, 39.6, 3000], ["es"], [pin(MAD, "MADRID")],
              [sc("teletipo", "Las 4:58 de la madrugada", who=P, lineas=[[M, .5], [M, 1.5], [M, 2.5]])],
              [L("Lo mandaron a las cuatro y cincuenta y ocho. Tres palabras, repetidas tres veces.", ["cuatro", "cincuenta", "ocho.", "Tres", "palabras,", "veces."], "Lo mandaron a las 4:58. Tres palabras, repetidas tres veces.", card=title("Tres veces lo mismo", "Fuente: Público", "4:58 DE LA MADRUGADA"))]),
        story("q", "España", [-3.7, 39.4, 2400], ["es"], [pin(MAD, "ESPAÑA")],
              [sc("teletipo", "¿Te lo han contado?", lineas=[[M, .2], [M, .3], [M, .4]], hora=[4, 58])],
              [L("¿Cómo se enteraron en tu casa? Te leo en comentarios.", ["enteraron", "casa?", "comentarios."], card=title("¿Y en tu casa?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "📰 Un periodista se enteró de que Franco había muerto echándose un farol por teléfono.\n\n• En la madrugada del 20 de noviembre de 1975, la agencia Europa Press notó movimientos raros en el hospital de La Paz\n• El redactor Marcelino Martín llamó a personas cercanas al régimen como si ya tuviera la noticia\n• A un militar le preguntó: «Si lo publico, ¿me equivoco?». Le contestó que no\n• A las 4:58 salió el teletipo: «Franco ha muerto», tres veces\n\n¿Cómo se enteraron en tu casa? 👇\n\nFuentes: Público, The Objective, The Diplomat in Spain. Caricaturas y animaciones: G24.\n#20n #franco #periodismo #historiadeespaña #g24",
}
