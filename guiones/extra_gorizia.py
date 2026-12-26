# «La plaza partida entre dos países»
# Fuentes (26-12-2026, por el buscador): BBC (vía El Observador), Wikipedia, The Week, Eurac
#  Gorizia (Italia) / Nova Gorica (Eslovenia); tratados de París de 1947; la estación quedó en Yugoslavia; Nova Gorica, ciudad planificada desde 1948; valla en la plaza hasta 2004; capital europea de la cultura 2025, la primera con dos ciudades de dos países
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

GOR = [13.63, 45.95]
C = "granjero_it"
GUION = {
    "name": "extra_gorizia",
    "cover_text": ["ITALIA Y ESLOVENIA", "UNA PLAZA", "PARTIDA EN DOS PAÍSES"],
    "cover_cast": [{"who": C, "x": 540, "gest": "brazos"}],
    "hook": {"cam": [13, 45, 2000], "drift": [0, 0, 1.12], "countries": ["it", "si"], "pins": [pin(GOR, "GORIZIA", 0.3)],
             "media": [sc("plaza80", "Una plaza, dos países")],
             "lines": [L("Cruzas esta plaza andando, y cambias de país. A un lado Italia, y al otro Eslovenia.", ["plaza", "país.", "Italia,", "Eslovenia."])]},
    "stories": [
        story("gue", "Italia", [13, 45, 2500], ["it", "si"], [pin(GOR, "GORIZIA")],
              [sc("pergamino", "París, 1947", titulo="LA NUEVA RAYA", sub="Después de la guerra", flags=["it", "si"], sello="FIRMADO", sello_t=2.4), sc("plaza80", "La estación, al otro lado", at("gue2"), valla=1)],
              [L("Tras la Segunda Guerra Mundial pusieron ahí la frontera. La ciudad vieja se quedó en Italia.", ["Segunda", "Guerra", "frontera.", "Italia."], card=title("La frontera, por en medio", "Fuente: BBC", "1947")),
               L("Y la estación de tren, en Yugoslavia. Pusieron una valla en la plaza.", ["estación", "Yugoslavia.", "valla"])]),
        story("nue", "Italia", [13, 45, 2500], ["it", "si"], [pin(GOR, "NOVA GORICA")],
              [sc("bloques80", "Una ciudad nueva", text="Nova Gorica")],
              [L("¿Y qué hicieron los que se quedaron sin ciudad? Construirse otra al lado, desde cero.", ["sin", "ciudad?", "otra", "cero."], card=title("Otra ciudad, desde cero", "Fuente: Wikipedia", "NOVA GORICA, 1948"))]),
        story("hoy", "Italia", [13, 45, 2500], ["it", "si"], [pin(GOR, "GORIZIA")],
              [sc("plaza80", "Sin valla desde 2004", text="Un pie en cada país")],
              [L("En dos mil cuatro quitaron la valla. Y en dos mil veinticinco fueron juntas capital europea de la cultura.", ["2004", "valla.", "2025", "juntas", "cultura."], "En 2004 quitaron la valla. Y en 2025 fueron juntas capital europea de la cultura.", card=title("Quitaron la valla", "Fuentes: Wikipedia · The Week", "HOY"))]),
        story("q", "Italia", [13, 45, 2000], ["it", "si"], [pin(GOR, "GORIZIA")],
              [sc("plaza80", "¿Te harías la foto?")],
              [L("¿Te harías la foto con un pie en cada país? Te leo en comentarios.", ["foto", "pie", "país?", "comentarios."], card=title("Un pie en cada país", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🇮🇹🇸🇮 Cruzas esta plaza andando, y cambias de país. A un lado Italia, y al otro Eslovenia.\n\n• Es la plaza de la Transalpina, entre Gorizia y Nova Gorica\n• La frontera se puso ahí en 1947, tras la Segunda Guerra Mundial\n• La ciudad vieja quedó en Italia, y la estación, en Yugoslavia\n• Al otro lado construyeron una ciudad nueva desde cero\n• La valla se quitó en 2004, y en 2025 fueron juntas capital europea de la cultura\n\n¿Te harías la foto con un pie en cada país? 👇\n\nFuentes: BBC, The Week, Wikipedia. Caricaturas y animaciones: G24.\n#italia #eslovenia #fronteras #curiosidades #g24",
}
