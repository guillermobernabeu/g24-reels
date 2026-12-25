# «El refresco que nació porque no llegaba la Coca-Cola»: Fanta, 1940
# Fuentes (25-12-2026, por el buscador): The Local Alemania, Wikipedia, Infranken, El Cronista
#  bloqueo: la filial alemana sin jarabe; Max Keith; suero de leche y restos de manzana; 3 millones de cajas en 1943; naranja en Nápoles, 1955
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

ESS, NAP, ATL = [7.01, 51.46], [14.27, 40.85], [-84.39, 33.75]
KEI = "max_keith"
GUION = {
    "name": "extra_fanta",
    "cover_text": ["LA FANTA", "NACIÓ EN LA", "ALEMANIA NAZI"],
    "cover_cast": [{"who": KEI, "x": 540, "gest": "explica"}],
    "hook": {"cam": [10, 50, 2700], "drift": [0, 0, 1.12], "countries": ["de"], "pins": [pin(ESS, "ESSEN", 0.4)],
             "media": [sc("refresco", "La fábrica", text="Alemania, 1940")],
             "lines": [L("La Fanta nació en la Alemania nazi. Y no llevaba naranja, llevaba sobras.", ["Fanta", "Alemania", "nazi.", "naranja,", "sobras."])]},
    "stories": [
        story("gue", "Essen", [-35, 46, 1250], ["de", "us"], [pin(ESS, "ESSEN"), pin(ATL, "ATLANTA", 0.4)],
              [sc("barcos", "El bloqueo", flag="us"), sc("refresco", "La fábrica alemana", at("gue2"), who=KEI, vacia=True, sello="SIN JARABE")],
              [L("En la Segunda Guerra Mundial, a Alemania dejó de llegarle el jarabe de la Coca-Cola.", ["Guerra", "Alemania", "jarabe", "Coca-Cola."], card=title("Alemania se queda sin jarabe", "Fuentes: The Local · Wikipedia", "1940")),
               L("El jefe de la fábrica, Max Keith, tenía las botellas y las máquinas, pero nada que meter dentro.", ["Max", "Keith,", "botellas", "nada"])],
              [who(KEI, at("gue2", "Keith,"), "Max Keith", "Jefe de Coca-Cola en Alemania", "der", "duda")]),
        story("inv", "Essen", [10, 50.5, 3300], ["de"], [pin(ESS, "ESSEN")],
              [sc("refresco", "La primera receta", who=KEI, ingredientes=["Restos de manzana", "Suero de leche"]), sc("lista", "El concurso del nombre", at("inv2"), who=KEI, titulo="EL NOMBRE", filas=[["Usad la fantasía", 0.4], ["¡Fanta!", 1.8]])],
              [L("Así que usó lo que sobraba. Restos de manzana de hacer sidra, y suero de leche de hacer queso.", ["sobraba.", "manzana", "sidra,", "suero", "queso."], card=title("Un refresco hecho con sobras", "Fuentes: Wikipedia · Infranken", "1940")),
               L("Pidió a sus empleados que usaran la fantasía para ponerle nombre. Y uno gritó, ¡Fanta!", ["fantasía", "nombre.", "¡Fanta!"])]),
        story("nar", "Nápoles", [13, 44, 2500], ["it", "de"], [pin(NAP, "NÁPOLES")],
              [sc("refresco", "La Fanta de naranja", color=[255, 146, 40], text="Nápoles, 1955")],
              [L("La de naranja llegó después. En mil novecientos cincuenta y cinco, en Nápoles.", ["naranja", "1955,", "Nápoles."], "La de naranja llegó después. En 1955, en Nápoles.", title("La naranja llegó en Italia", "Fuentes: The Local · Politecnico di Milano", "1955"))]),
        story("q", "Essen", [10, 48, 2200], ["de", "it"], [],
              [sc("refresco", "Naranja o limón", color=[255, 146, 40], who=KEI)],
              [L("¿Tú de cuál eres, de naranja o de limón? Te leo en comentarios.", ["naranja", "limón?", "comentarios."], card=title("¿Naranja o limón?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🍊 La Fanta nació en la Alemania nazi. Y no llevaba naranja.\n\n• En la guerra, a la fábrica alemana dejó de llegarle el jarabe de Coca-Cola\n• Su jefe, Max Keith, inventó un refresco con restos de manzana y suero de leche\n• El nombre viene de «fantasía»\n• La de naranja llegó en 1955, en Nápoles\n\n¿Naranja o limón? 👇\n\nFuentes: The Local, Infranken, Wikipedia. Animaciones: G24.\n#fanta #alemania #historia #curiosidades #g24",
}
