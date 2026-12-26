# «La película española que el Gobierno intentó parar en Venecia»
# Fuentes (26-12-2026, por el buscador): Universidad CEU Cardenal Herrera, Louvre, Instituto Cervantes, Wikipedia
#  El verdugo, Berlanga, 1963; Mostra de Venecia, premio de la crítica; el Gobierno intentó impedir la proyección sin éxito y luego ordenó numerosos cortes
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

VE, MA = [12.34, 45.44], [-3.7, 40.42]
B = "luis_berlanga"
GUION = {
    "name": "extra_verdugo",
    "cover_text": ["VENECIA, 1963", "LA PELÍCULA QUE", "QUISIERON PARAR"],
    "cover_cast": [{"who": B, "x": 540, "gest": "duda"}],
    "hook": {"cam": [4, 43, 1900], "drift": [0, 0, 1.12], "countries": ["es", "it"], "pins": [pin(VE, "VENECIA", 0.3)],
             "media": [sc("venecia94", "La Mostra de 1963")],
             "lines": [L("El Gobierno de Franco intentó parar una película española en Venecia. Y le salió mal.", ["Franco", "parar", "española", "Venecia.", "mal."])]},
    "stories": [
        story("que", "España", [-3.7, 40, 2200], ["es"], [pin(MA, "MADRID")],
              [sc("cine", "La película", titulo="EL VERDUGO", sub="Luis García Berlanga, 1963"), sc("atril", "Berlanga", at("que2"), who=B, fondo="liso")],
              [L("Era El verdugo, de Berlanga. Un hombre acepta el oficio de su suegro para que le den un piso.", ["verdugo,", "Berlanga.", "suegro", "piso."], card=title("Por un piso", "Fuente: Instituto Cervantes", "AÑO 1963")),
               L("Pero el suegro era verdugo. Te reías, y luego se te helaba la risa.", ["suegro", "verdugo.", "reías,", "helaba"])]),
        story("ven", "Venecia", [10, 44, 2100], ["it"], [pin(VE, "VENECIA")],
              [sc("venecia94", "El festival", cartel="PREMIO DE LA CRÍTICA", text="Verano de 1963")],
              [L("Justo ese verano hubo ejecuciones en España. El Gobierno quiso que no se viera en el festival. Se vio, y ganó el premio de la crítica.", ["ejecuciones", "España.", "festival.", "premio", "crítica."], card=title("Y encima, premio", "Fuente: Univ. CEU Cardenal Herrera", "FESTIVAL DE VENECIA"))]),
        story("cor", "España", [-3.7, 40, 2200], ["es"], [pin(MA, "MADRID")],
              [sc("tijera94", "De vuelta en casa", corta=1.6, text="La censura")],
              [L("En España la censura sacó las tijeras y le metió un montón de cortes.", ["España", "censura", "tijeras", "cortes."], card=title("En España, tijera", "Fuentes: Louvre · Wikipedia", "LA CENSURA"))]),
        story("fin", "España", [-3.7, 40, 2200], ["es"], [pin(MA, "MADRID")],
              [sc("cine", "¿La has visto?", titulo="EL VERDUGO", sub="Un clásico del cine español")],
              [L("Hoy es un clásico. ¿La has visto? Te leo en comentarios.", ["clásico.", "visto?", "comentarios."], card=title("¿La has visto?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🎬 El Gobierno de Franco intentó parar una película española en Venecia. Y le salió mal.\n\n• «El verdugo», de Luis García Berlanga, es de 1963: un hombre acepta el oficio de su suegro para conseguir un piso\n• Llegó al Festival de Venecia el mismo verano en que hubo ejecuciones en España\n• El Gobierno trató de impedir la proyección. Se vio y ganó el premio de la crítica\n• En España se estrenó con numerosos cortes\n\n¿La has visto? 👇\n\nFuentes: Universidad CEU Cardenal Herrera, Instituto Cervantes, Louvre, Wikipedia. Caricaturas y animaciones: G24.\n#berlanga #elverdugo #cineespañol #franco #g24",
}
