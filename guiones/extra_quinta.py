# «De dónde sale lo de la quinta columna»
# Fuentes (26-12-2026, por el buscador): Merriam-Webster, Muy Interesante, Mundo Obrero (3-10-1936, citado), phrases.org.uk
#  Mola, otoño de 1936: cuatro columnas hacia Madrid y otra escondida dentro; Mundo Obrero 3-oct-1936; New York Times, oct 1936; Hemingway, 1938
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

MA = [-3.7, 40.42]
M = "emilio_mola"
GUION = {
    "name": "extra_quinta",
    "cover_text": ["MADRID, 1936", "LA QUINTA COLUMNA", "NACIÓ AQUÍ"],
    "cover_cast": [{"who": M, "x": 540, "gest": "senala"}],
    "hook": {"cam": [-3.7, 40, 2100], "drift": [0, 0, 1.12], "countries": ["es"], "pins": [pin(MA, "MADRID", 0.3)],
             "media": [sc("columnas92", "Cuatro columnas… y otra", quinta=1.6)],
             "lines": [L("Quinta columna se dice en medio mundo. Y la frase nació en Madrid.", ["Quinta", "columna", "mundo.", "Madrid."])]},
    "stories": [
        story("que", "Madrid", [-3.7, 40, 2400], ["es"], [pin(MA, "MADRID")],
              [sc("atril", "El general Mola", who=M, fondo="liso"), sc("columnas92", "La que no se ve", at("que2"), quinta=.9, text="Dentro de la ciudad")],
              [L("Otoño de mil novecientos treinta y seis. Cuatro columnas de tropas van hacia Madrid.", ["1936.", "Cuatro", "columnas", "Madrid."], "Otoño de 1936. Cuatro columnas de tropas van hacia Madrid.", card=title("Cuatro, más una", "Fuente: Merriam-Webster", "GUERRA CIVIL")),
               L("Y el general Mola presume de tener una quinta: los partidarios escondidos dentro.", ["Mola", "quinta:", "escondidos", "dentro."])]),
        story("mie", "Madrid", [-3.7, 40, 2400], ["es"], [pin(MA, "MADRID")],
              [sc("periodico", "Octubre de 1936", titulo="LA QUINTA COLUMNA", tachar=0, sello="1936", sello_t=1.2)],
              [L("La frase se volvió en su contra. En Madrid empezaron a buscar enemigos en cada casa. Y muchos acabaron detenidos.", ["contra.", "Madrid", "enemigos", "casa.", "detenidos."], card=title("Todos sospechosos", "Fuente: Muy Interesante", "OCTUBRE DE 1936"))]),
        story("hem", "El mundo", [-35, 42, 1100], ["es", "us"], [pin(MA, "MADRID"), pin([-74, 40.7], "NUEVA YORK", .8)],
              [sc("cine", "El título de Hemingway", titulo="LA QUINTA COLUMNA", sub="Ernest Hemingway, 1938")],
              [L("La prensa de Nueva York la contó, y Hemingway la puso de título en mil novecientos treinta y ocho. Y ya no hubo quien la parara.", ["Nueva", "York", "Hemingway", "título", "1938."], "La prensa de Nueva York la contó, y Hemingway la puso de título en 1938. Y ya no hubo quien la parara.", card=title("La hizo famosa Hemingway", "Fuente: Merriam-Webster", "AÑO 1938"))]),
        story("q", "Madrid", [-3.7, 40, 2100], ["es"], [pin(MA, "MADRID")],
              [sc("columnas92", "¿Lo sabías?", quinta=.4)],
              [L("¿Sabías de dónde venía? Te leo en comentarios.", ["dónde", "venía?", "comentarios."], card=title("¿Lo sabías?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🕵️ «Quinta columna» se dice en medio mundo. Y la frase nació en Madrid.\n\n• En otoño de 1936 cuatro columnas de tropas sublevadas avanzaban hacia la capital\n• El general Mola presumió de contar con una quinta: sus partidarios escondidos dentro\n• En octubre ya hablaba de ella la prensa de Madrid, y desató la caza de sospechosos\n• El New York Times la llevó al inglés, y Hemingway la usó como título en 1938\n\n¿Sabías de dónde venía? 👇\n\nFuentes: Merriam-Webster, Muy Interesante. Caricaturas y animaciones: G24.\n#guerracivil #madrid #hemingway #historiadeespaña #g24",
}
