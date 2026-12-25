# «El pueblo italiano dentro de Suiza que vivía de un casino»: Campione d'Italia
# Fuentes (25-12-2026, por el buscador): Swissinfo, Wikipedia, The Citizen (AFP), idealista.it
#  enclave en el lago de Lugano, cantón del Tesino; casino fundado en 1917 para sacar información a diplomáticos; quiebra en julio de 2018 y 482 despidos; reabre el 26-01-2022; sueldos en francos
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

CAM, MIL, BRN = [8.97, 45.97], [9.19, 45.46], [7.45, 46.95]
K, C = "crupier", "conductora"
GUION = {
    "name": "extra_campione",
    "cover_text": ["ITALIA, DENTRO DE SUIZA", "UN PUEBLO", "CON UN CASINO DE ESPÍAS"],
    "cover_cast": [{"who": K, "x": 540, "gest": "explica"}],
    "hook": {"cam": [9, 44.8, 3000], "drift": [0, 0, 1.12], "countries": ["it", "ch"], "pins": [pin(CAM, "CAMPIONE", 0.3)],
             "media": [sc("lago", "Croquis del pueblo")],
             "lines": [L("Este pueblo es de Italia, está dentro de Suiza, y se arruinó por un casino.", ["Italia,", "Suiza,", "arruinó", "casino."])]},
    "stories": [
        story("lag", "Campione", [9, 45, 4400], ["it", "ch"], [pin(CAM, "CAMPIONE"), pin(MIL, "MILÁN", 0.5)],
              [sc("lago", "A orillas del lago de Lugano"), sc("lista", "El día a día", at("lag2"), who=C, titulo="CAMPIONE", filas=[["País: Italia", .4], ["Sueldo: francos", 1.2], ["Hospital: suizo", 2.2]])],
              [L("Se llama Campione, y para ir al resto de Italia hay que cruzar Suiza.", ["Campione,", "Italia", "Suiza."], card=title("Italia, rodeada de Suiza", "Fuente: Wikipedia", "CAMPIONE")),
               L("Allí se cobra en francos suizos, y si te pones malo vas a un hospital suizo.", ["francos", "suizos,", "hospital"])]),
        story("cas", "Campione", [9, 45, 4100], ["it", "ch"], [pin(CAM, "CAMPIONE")],
              [sc("ruleta", "El casino", who=K), sc("pergamino", "Para eso se abrió", at("cas1", "sacar"), titulo="CASINO DE CAMPIONE", sub="Abierto en 1917", flags=["it"], sellos=[{"text": "ESPÍAS", "t": 1.2}]), sc("ruleta", "El dinero", at("cas2"), who=K)],
              [L("En mil novecientos diecisiete, en plena guerra, abrieron un casino para sacar información a los diplomáticos.", ["1917,", "casino", "información", "diplomáticos."], "En 1917, en plena guerra, abrieron un casino para sacar información a los diplomáticos.", card=title("Un casino para espiar", "Fuente: Wikipedia", "1917")),
               L("Después, el pueblo entero vivió de él. La ruleta pagaba el ayuntamiento.", ["pueblo", "ruleta", "ayuntamiento."], card=title("La ruleta pagaba el pueblo", "Fuente: Swissinfo", "EL CASINO"))]),
        story("qui", "Campione", [9, 45, 3900], ["it", "ch"], [pin(CAM, "CAMPIONE")],
              [sc("periodico", "Julio de 2018", titulo="EL CASINO QUIEBRA", sello="CERRADO", sello_t=1.6, tachar=False), sc("ruleta", "Enero de 2022", at("qui2"), who=K)],
              [L("Hasta que en dos mil dieciocho quebró, y casi quinientas personas se quedaron sin trabajo.", ["2018", "quebró,", "500", "trabajo."], "Hasta que en 2018 quebró, y casi 500 personas se quedaron sin trabajo.", card=title("Quiebra y casi 500 despidos", "Fuente: Swissinfo", "2018")),
               L("Volvió a abrir en dos mil veintidós.", ["abrir", "2022."], "Volvió a abrir en 2022.", card=title("La ruleta vuelve a girar", "Fuente: Wikipedia", "2022"))]),
        story("q", "Campione", [9, 44.8, 3000], ["it", "ch"], [pin(CAM, "CAMPIONE")],
              [sc("lago", "¿Italia o Suiza?")],
              [L("¿Tú lo dejarías en Italia o se lo darías a Suiza? Te leo en comentarios.", ["Italia", "Suiza?", "comentarios."], card=title("¿Italia o Suiza?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🎰 Este pueblo es de Italia, está dentro de Suiza, y se arruinó por un casino.\n\n• Para ir de Campione al resto de Italia hay que cruzar Suiza\n• El casino abrió en 1917 para sacar información a los diplomáticos\n• En 2018 quebró: casi 500 personas sin trabajo. Reabrió en 2022\n\n¿Tú lo dejarías en Italia o se lo darías a Suiza? 👇\n\nFuentes: Swissinfo, Wikipedia. Animaciones: G24.\n#campione #italia #suiza #fronteras #g24",
}
