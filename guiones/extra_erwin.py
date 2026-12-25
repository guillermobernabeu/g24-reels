# «El niño que movilizó a un ejército para no ir a clase»: Eiskeller, Berlín, 1961
# Fuentes (25-12-2026, por el buscador): tip Berlin, realtime1960s (prensa de la época), berlin.de
#  Erwin Schabe, 12 años; Eiskeller unido a Berlín Oeste por un pasillo de 4 m por 800 m; escolta británica varios días, agosto de 1961; según tip Berlin, treinta años después confesó que se lo inventó (una sola fuente: se atribuye en pantalla)
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

EIS, BER = [13.13, 52.58], [13.4, 52.52]
E, P = "erwin", "conductora"
GUION = {
    "name": "extra_erwin",
    "cover_text": ["BERLÍN, 1961", "AL COLE", "CON UN BLINDADO"],
    "cover_cast": [{"who": E, "x": 540, "gest": "brazos"}],
    "hook": {"cam": [11, 50.6, 2600], "drift": [0, 0, 1.12], "countries": ["de"], "pins": [pin(EIS, "BERLÍN", 0.3)],
             "media": [sc("escolta", "Camino del cole, 1961")],
             "lines": [L("Este niño iba al colegio escoltado por un blindado británico. Y todo empezó con una mentira.", ["niño", "colegio", "blindado", "mentira."])]},
    "stories": [
        story("pas", "Berlín", [11.5, 50.8, 3600], ["de"], [pin(EIS, "EISKELLER")],
              [sc("escolta", "Eiskeller", solo=True, text="Un pasillo de 4 metros"), sc("escolta", "«¡Atrás!»", at("pas2"), para=True)],
              [L("Erwin tenía doce años, y vivía en un trocito de Berlín Oeste rodeado por la Alemania comunista.", ["12", "Berlín", "Oeste", "comunista."], "Erwin tenía 12 años, y vivía en un trocito de Berlín Oeste rodeado por la Alemania comunista.", card=title("Un trozo suelto de Berlín", "Fuente: tip Berlin", "1961")),
               L("Acababan de levantar el Muro. Y un día dijo que los guardias no le dejaban pasar.", ["Muro.", "guardias", "pasar."], card=title("«No me dejan pasar»", "Fuente: realtime1960s", "AGOSTO 1961"))]),
        story("esc", "Berlín", [11.5, 50.8, 3400], ["de"], [pin(EIS, "EISKELLER")],
              [sc("escolta", "Con escolta militar", text="Varios días así")],
              [L("Los soldados británicos se lo tomaron muy en serio. Durante varios días, él iba en bici y ellos detrás.", ["británicos", "serio.", "bici", "detrás."], card=title("La bici y el blindado", "Fuente: realtime1960s", "AGOSTO 1961"))]),
        story("ver", "Berlín", [11.5, 50.8, 3200], ["de"], [pin(EIS, "EISKELLER")],
              [sc("periodico", "Treinta años después", titulo="NO QUERÍA CLASE", sello="INVENTADO", sello_t=3.2, tachar=False)],
              [L("Treinta años después, según una revista de Berlín, confesó la verdad.", ["30", "revista", "verdad."], "30 años después, según una revista de Berlín, confesó la verdad.", card=title("La confesión de Erwin", "Fuente: tip Berlin", "30 AÑOS DESPUÉS")),
               L("Se lo había inventado. Solo quería saltarse las clases.", ["inventado.", "clases."])]),
        story("q", "Berlín", [11, 50.6, 2600], ["de"], [pin(EIS, "BERLÍN")],
              [sc("escolta", "¿Y tu mejor excusa?")],
              [L("¿Cuál fue tu mejor excusa para no ir a clase? Te leo en comentarios.", ["excusa", "clase?", "comentarios."], card=title("¿Tu mejor excusa?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🚲 Este niño iba al colegio escoltado por un blindado británico. Y todo empezó con una mentira.\n\n• Erwin tenía 12 años y vivía en Eiskeller, un trocito de Berlín Oeste rodeado por la Alemania comunista\n• En agosto de 1961, recién levantado el Muro, dijo que los guardias no le dejaban pasar\n• Los soldados británicos lo escoltaron varios días\n• Según la revista tip Berlin, 30 años después confesó que se lo inventó para no ir a clase\n\n¿Cuál fue tu mejor excusa? 👇\n\nFuentes: tip Berlin, realtime1960s, berlin.de. Caricaturas y animaciones: G24.\n#berlin #murodeberlin #guerrafria #curiosidades #g24",
}
