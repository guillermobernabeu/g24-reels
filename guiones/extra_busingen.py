# «El pueblo alemán atrapado en Suiza»: Büsingen
# Fuentes (25-12-2026, por el buscador): Swissinfo, Wikipedia, Amusing Planet, Billiken
#  exclave a unos 680 m de Alemania; 1918: 96 % a favor de unirse a Suiza; acuerdo de 1967; dos códigos postales y teléfonos de los dos países; en la guerra los soldados guardaban armas y casco para cruzar
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

BUS, BER, BRN = [8.69, 47.7], [13.4, 52.52], [7.45, 46.95]
S, D = "soldado_suizo", "soldado_azul"
GUION = {
    "name": "extra_busingen",
    "cover_text": ["ALEMANIA", "UN PUEBLO", "ATRAPADO EN SUIZA"],
    "cover_cast": [{"who": S, "x": 540, "gest": "explica"}],
    "hook": {"cam": [9, 46.4, 3000], "drift": [0, 0, 1.12], "countries": ["de", "ch"], "pins": [pin(BUS, "BÜSINGEN", 0.3)],
             "media": [sc("busingen", "Croquis del pueblo")],
             "lines": [L("Este pueblo es de Alemania, pero no puedes salir de él sin pisar Suiza.", ["Alemania,", "salir", "Suiza."])]},
    "stories": [
        story("vot", "Büsingen", [8.8, 46.6, 4600], ["de", "ch"], [pin(BUS, "BÜSINGEN")],
              [sc("busingen", "A 700 metros de casa", text="Suiza por todos lados"), sc("periodico", "La votación", at("vot2"), titulo="QUEREMOS SER SUIZOS", sello="96 %", sello_t=1.6, tachar=False)],
              [L("Se llama Büsingen, y está a unos setecientos metros del resto de Alemania.", ["Büsingen,", "700", "metros", "Alemania."], "Se llama Büsingen, y está a unos 700 metros del resto de Alemania.", card=title("Alemania, a 700 metros", "Fuente: Swissinfo", "BÜSINGEN")),
               L("En mil novecientos dieciocho votaron. Noventa y seis de cada cien querían ser suizos.", ["1918", "votaron.", "96", "100", "suizos."], "En 1918 votaron. 96 de cada 100 querían ser suizos.", card=title("El 96 % quería ser suizo", "Fuentes: Amusing Planet · Billiken", "1918"))]),
        story("no", "Büsingen", [8.8, 46.6, 4300], ["de", "ch"], [pin(BUS, "BÜSINGEN")],
              [sc("pergamino", "El cambio que no salió", titulo="CAMBIO DE PAÍS", sub="Büsingen, a Suiza", flags=["de", "ch"], sellos=[{"text": "SIN TRATO", "t": 1.8}]), sc("garita", "Para volver a casa", at("no2"), a="ch", b="de", who=S, who2=D, na="Suiza", nb="Alemania")],
              [L("Pero Suiza no tenía nada que dar a cambio, y se quedó en Alemania.", ["Suiza", "cambio,", "Alemania."], card=title("Sin trato", "Fuente: Amusing Planet", "1918")),
               L("En la guerra, los soldados alemanes que volvían a casa guardaban el arma y el casco para poder cruzar.", ["guerra,", "soldados", "arma", "casco", "cruzar."], card=title("A casa, sin casco", "Fuente: Amusing Planet", "GUERRA"))]),
        story("hoy", "Büsingen", [8.8, 46.6, 4000], ["de", "ch"], [pin(BUS, "BÜSINGEN")],
              [sc("lista", "Todo por dos", who="conductora", titulo="TODO POR DOS", filas=[["2 códigos postales", .5], ["2 teléfonos", 1.6], ["2 monedas", 2.6]])],
              [L("Hoy tiene dos códigos postales, teléfonos de los dos países, y se paga en euros o en francos.", ["2", "postales,", "teléfonos", "euros", "francos."], "Hoy tiene 2 códigos postales, teléfonos de los 2 países, y se paga en euros o en francos.", card=title("Un pueblo, todo doble", "Fuentes: Swissinfo · Wikipedia", "HOY"))]),
        story("q", "Büsingen", [9, 46.4, 3000], ["de", "ch"], [pin(BUS, "BÜSINGEN")],
              [sc("busingen", "Croquis del pueblo")],
              [L("¿Tú serías alemán o suizo? Te leo en comentarios.", ["alemán", "suizo?", "comentarios."], card=title("¿Alemán o suizo?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🇩🇪🇨🇭 Este pueblo es de Alemania, pero no puedes salir de él sin pisar Suiza.\n\n• Büsingen está a unos 700 metros del resto de Alemania\n• En 1918, el 96 % votó por ser suizo, pero no hubo trato\n• En la guerra, los soldados alemanes guardaban el arma y el casco para cruzar\n• Tiene dos códigos postales y teléfonos de los dos países\n\n¿Tú serías alemán o suizo? 👇\n\nFuentes: Swissinfo, Wikipedia, Amusing Planet, Billiken. Animaciones: G24.\n#busingen #alemania #suiza #fronteras #g24",
}
