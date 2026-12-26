# «Se pelearon por una isla y el mar se la llevó»
# Fuentes (26-12-2026, por el buscador): CBS News, The Daily Star, Wikipedia
#  New Moore / South Talpatti; aparece tras el ciclón de 1970; India planta la bandera en mayo de 1980, Bangladesh pide que se vaya en 1981; bajo el agua en marzo de 2010; tribunal de La Haya, 7-7-2014
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

ISL = [89.14, 21.62]
P = "pescador_bd"
GUION = {
    "name": "extra_newmoore",
    "cover_text": ["INDIA Y BANGLADÉS", "PELEARON POR UNA ISLA", "Y SE LA TRAGÓ EL MAR"],
    "cover_cast": [{"who": P, "x": 540, "gest": "brazos"}],
    "hook": {"cam": [87, 21, 1700], "drift": [0, 0, 1.12], "countries": ["in", "bd"], "pins": [pin(ISL, "LA ISLA", 0.3)],
             "media": [sc("banco80", "Golfo de Bengala", flags=["in", "bd"])],
             "lines": [L("Dos países se pelearon treinta años por esta isla. Hasta que el mar se la tragó.", ["Dos", "30", "isla.", "mar", "tragó."], "Dos países se pelearon 30 años por esta isla. Hasta que el mar se la tragó.")]},
    "stories": [
        story("sal", "India", [87, 21, 2000], ["in", "bd"], [pin(ISL, "LA ISLA")],
              [sc("banco80", "Un trozo de arena nuevo", text="Sin una sola casa")],
              [L("Salió del agua después de un ciclón, en mil novecientos setenta. Era un trozo de arena, justo en la frontera.", ["ciclón,", "1970.", "arena,", "frontera."], "Salió del agua después de un ciclón, en 1970. Era un trozo de arena, justo en la frontera.", card=title("Una isla nueva", "Fuente: Wikipedia", "GOLFO DE BENGALA"))]),
        story("pel", "India", [87, 21, 2000], ["in", "bd"], [pin(ISL, "LA ISLA")],
              [sc("banco80", "Mayo de 1980", flags=["in"]), sc("banco80", "Los dos la querían", at("pel2"), flags=["in", "bd"], text="¿Petróleo?")],
              [L("La India mandó a su marina a plantar la bandera. Bangladés le dijo que se fuera.", ["India", "marina", "bandera.", "Bangladés"], card=title("Una bandera en la arena", "Fuente: The Daily Star", "1980 – 1981")),
               L("Creían que debajo podía haber petróleo.", ["debajo", "petróleo."])]),
        story("fin", "India", [87, 21, 2000], ["in", "bd"], [pin(ISL, "LA ISLA")],
              [sc("banco80", "2010", flags=["in", "bd"], hunde=1, text="Se acabó la pelea")],
              [L("En dos mil diez miraron las fotos del satélite, y ya no estaba. El mar la había tapado entera.", ["2010", "satélite,", "mar", "entera."], "En 2010 miraron las fotos del satélite, y ya no estaba. El mar la había tapado entera.", card=title("Ya no estaba", "Fuente: CBS News", "2010"))]),
        story("q", "India", [87, 21, 1700], ["in", "bd"], [pin(ISL, "LA ISLA")],
              [sc("banco80", "¿Tú de quién dirías que era?", flags=["in", "bd"])],
              [L("¿Conoces una pelea más tonta por una isla? Te leo en comentarios.", ["pelea", "isla?", "comentarios."], card=title("¿Una más tonta?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🏝️ Dos países se pelearon 30 años por esta isla. Hasta que el mar se la tragó.\n\n• Salió del agua tras un ciclón, en 1970, en el golfo de Bengala\n• La India la llamó New Moore, y Bangladés, South Talpatti\n• La marina india plantó su bandera en 1980\n• En 2010 las fotos de satélite mostraron que estaba bajo el agua\n• Un tribunal de La Haya repartió la zona en 2014, cuando ya no había isla\n\n¿Conoces una pelea más tonta por una isla? 👇\n\nFuentes: CBS News, The Daily Star, Wikipedia. Caricaturas y animaciones: G24.\n#india #banglades #islas #curiosidades #g24",
}
