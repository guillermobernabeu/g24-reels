# «El lago que no tiene frontera»
# Fuentes (26-12-2026, por el buscador): Wikipedia (Lake Constance, Germany–Switzerland border), Geography Realm
#  sin acuerdo sobre la frontera en el Obersee; Suiza: por la mitad; Austria: de todos (condominio); Alemania: sin postura clara. Solo afecta a la parte principal
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

LAG = [9.4, 47.6]
C = "conductora"
GUION = {
    "name": "extra_constanza",
    "cover_text": ["SUIZA, ALEMANIA, AUSTRIA", "NADIE SABE", "DÓNDE ESTÁ LA FRONTERA"],
    "cover_cast": [{"who": C, "x": 540, "gest": "duda"}],
    "hook": {"cam": [10, 48, 2000], "drift": [0, 0, 1.12], "countries": ["de", "ch", "at"], "pins": [pin(LAG, "LAGO CONSTANZA", 0.3)],
             "media": [sc("tres61", "El lago de Constanza")],
             "lines": [L("En medio de este lago no sabes en qué país estás. Y los gobiernos, tampoco.", ["lago", "país", "gobiernos,", "tampoco."])]},
    "stories": [
        story("que", "Lago de Constanza", [10, 48, 2300], ["de", "ch", "at"], [pin(LAG, "LAGO CONSTANZA")],
              [sc("tres61", "Tres orillas, tres países", duda=0)],
              [L("Es el lago de Constanza. Tiene tres países alrededor, y nunca han firmado dónde está la frontera.", ["Constanza.", "tres", "países", "nunca", "frontera."], card=title("La frontera sin firmar", "Fuente: Geography Realm", "EN EL CORAZÓN DE EUROPA"))]),
        story("cad", "Lago de Constanza", [10, 48, 2300], ["de", "ch", "at"], [pin(LAG, "LAGO CONSTANZA")],
              [sc("lista", "Cada uno a lo suyo", who=C, titulo="¿DE QUIÉN ES?", filas=[["Suiza: por la mitad", .5], ["Austria: de los tres", 2.2], ["Alemania: no lo aclara", 4.2]])],
              [L("Suiza dice que va por la mitad. Austria, que el agua es de los tres. Y Alemania no lo aclara.", ["Suiza", "mitad.", "Austria,", "tres.", "Alemania", "aclara."], card=title("Tres opiniones", "Fuente: Wikipedia", "¿DE QUIÉN ES EL AGUA?"))]),
        story("asi", "Lago de Constanza", [10, 48, 2300], ["de", "ch", "at"], [pin(LAG, "LAGO CONSTANZA")],
              [sc("tres61", "Y no pasa nada", duda=0, text="Pescan y navegan juntos")],
              [L("Y no se pelean. Se reparten la pesca y los barcos con acuerdos, y tan amigos.", ["pelean.", "pesca", "barcos", "acuerdos,", "amigos."], card=title("Y tan amigos", "Fuente: Wikipedia", "SIN PELEAS"))]),
        story("q", "Lago de Constanza", [10, 48, 2000], ["de", "ch", "at"], [pin(LAG, "LAGO CONSTANZA")],
              [sc("tres61", "¿Tú qué harías?")],
              [L("¿Lo dejarías así, o pondrías una raya? Te leo en comentarios.", ["así,", "raya?", "comentarios."], card=title("¿Pondrías una raya?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🚣 En medio de este lago no sabes en qué país estás. Y los gobiernos, tampoco.\n\n• El lago de Constanza toca Suiza, Alemania y Austria\n• En su parte principal, los tres países nunca han acordado por dónde pasa la frontera\n• Suiza defiende que va por la mitad. Austria, que esa agua es de los tres. Alemania no tiene una postura clara\n• La pesca y la navegación se regulan con acuerdos\n\n¿Lo dejarías así? 👇\n\nFuentes: Wikipedia, Geography Realm. Animaciones: G24.\n#fronteras #lago #suiza #alemania #austria #g24",
}
