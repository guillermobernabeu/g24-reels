# «El pueblo de Almería que le declaró la guerra a Francia»: Líjar, 1883-1983
# Fuentes (25-12-2026, por el buscador): Wikipedia, The Diplomat in Spain, Escapada Rural, andalucia.org
#  14-10-1883; alcalde Miguel García Sáez; «600 hombres útiles», cada uno capaz con 10.000 franceses; paz en 1983
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

LIJ, PAR = [-2.22, 37.29], [2.35, 48.85]
GUION = {
    "name": "extra_lijar",
    "cover_text": ["UN PUEBLO DE ALMERÍA", "CONTRA FRANCIA", "100 AÑOS DE GUERRA"],
    "cover_cast": [{"who": "alcalde_lijar", "x": 310, "gest": "brazos"}, {"who": "alfonso_xii", "x": 770, "gest": "duda"}],
    "hook": {"cam": [0, 43, 2570], "drift": [0, 0, 1.12], "countries": ["es", "fr"], "pins": [pin(LIJ, "LÍJAR", 0.3), pin(PAR, "PARÍS", 1.0)],
             "media": [sc("pleno", "Líjar, Almería", who="alcalde_lijar", text="Líjar, 1883")],
             "lines": [L("Un pueblo de Almería le declaró la guerra a Francia. Y duró cien años.", ["Almería", "guerra", "Francia.", "100"], "Un pueblo de Almería le declaró la guerra a Francia. Y duró 100 años.")]},
    "stories": [
        story("rey", "París", [1.5, 46.5, 2770], ["es", "fr"], [pin(PAR, "PARÍS")],
              [sc("atril", "Alfonso XII en París", who="alfonso_xii", fondo="fr"), sc("marcha", "Los abucheos", at("rey2"), flag="fr", fondo="ciudad", text="París, 1883")],
              [L("En mil ochocientos ochenta y tres, el rey Alfonso Doce visitó París.", ["1883,", "Alfonso", "París."], "En 1883, el rey Alfonso XII visitó París.", title("Abucheos al rey de España", "Fuentes: The Diplomat · Wikipedia", "SEP 1883")),
               L("Lo recibieron con insultos y abucheos. Venía de Alemania, la gran enemiga de Francia.", ["insultos", "abucheos.", "Alemania,", "Francia."])],
              [who("alfonso_xii", at("rey1", "Alfonso"), "Alfonso XII", "Rey de España", "der", "saluda", at("rey2"))]),
        story("dec", "Líjar", [-2.2, 38.1, 3460], ["es"], [pin(LIJ, "LÍJAR")],
              [sc("pleno", "El pleno de Líjar", who="alcalde_lijar", titulo="GUERRA A FRANCIA", sub="14 de octubre de 1883", sello="APROBADO", sello_t=1.6), sc("lista", "El ejército de Líjar", at("dec2"), who="alcalde_lijar", titulo="NUESTRO EJÉRCITO", filas=[["600 hombres", 0.6], ["Cada uno, contra", 2.2], ["10.000 franceses", 2.8]])],
              [L("En Líjar no lo perdonaron. El alcalde reunió al pleno y le declaró la guerra a Francia.", ["Líjar", "alcalde", "guerra", "Francia."], card=title("Líjar declara la guerra a Francia", "Fuentes: The Diplomat · Wikipedia", "14 OCT 1883")),
               L("Decían que tenían seiscientos hombres, y que cada uno podía con diez mil franceses.", ["600", "hombres,", "10.000", "franceses."], "Decían que tenían 600 hombres, y que cada uno podía con 10.000 franceses.")],
              [who("alcalde_lijar", at("dec1", "alcalde"), "Miguel García Sáez", "Alcalde de Líjar", "der", "brazos", at("dec2"))]),
        story("paz", "Líjar", [0, 43, 2650], ["es", "fr"], [pin(LIJ, "LÍJAR")],
              [sc("pleno", "Cien años después", titulo="PAZ CON FRANCIA", sub="1983", sello="FIRMADO", sello_t=3.0, color=(30, 130, 70))],
              [L("No hubo ni un tiro. Y en mil novecientos ochenta y tres, cien años después, firmaron la paz.", ["tiro.", "1983,", "paz."], "No hubo ni un tiro. Y en 1983, 100 años después, firmaron la paz.", title("Un siglo de guerra sin un solo tiro", "Fuentes: Wikipedia · andalucia.org", "1983"))]),
        story("q", "Líjar", [-2.2, 39.5, 2860], ["es"], [pin(LIJ, "LÍJAR")],
              [sc("pleno", "Líjar, Almería", who="alcalde_lijar", text="Líjar, en paz")],
              [L("¿Conoces Líjar? Te leo en comentarios.", ["Líjar?", "comentarios."], card=title("¿Conocías esta guerra?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🇫🇷 Un pueblo de Almería le declaró la guerra a Francia. Duró 100 años.\n\n• En 1883 abuchearon a Alfonso XII en París\n• Líjar se lo tomó como algo personal y declaró la guerra\n• Presumían de 600 hombres, cada uno capaz con 10.000 franceses\n• No hubo ni un tiro y la paz se firmó en 1983\n\n¿Conocías esta guerra? 👇\n\nFuentes: The Diplomat in Spain, Wikipedia, andalucia.org. Caricaturas y animaciones: G24.\n#almeria #lijar #historia #curiosidades #g24",
}
