# «La biblioteca con una frontera en el suelo»: Haskell Free Library, Canadá y Estados Unidos
# Fuentes (25-12-2026, por el buscador): Wikipedia, Atlas Obscura, Al Jazeera, Vermont Public (21-3-2025), Global News (10-6-2026)
#  abierta en 1904; línea negra en el suelo; libros y escenario en Quebec, entrada y casi todos los asientos en Vermont; en 2025 EE. UU. restringe la entrada a los canadienses; en 2026 abre una entrada en el lado canadiense
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

HAS = [-72.1, 45.0]
C = "conductora"
GUION = {
    "name": "extra_haskell",
    "cover_text": ["CANADÁ Y EE. UU.", "UNA BIBLIOTECA", "CON LA FRONTERA DENTRO"],
    "cover_cast": [{"who": C, "x": 540, "gest": "brazos"}],
    "hook": {"cam": [-80, 41, 1000], "drift": [0, 0, 1.12], "countries": ["ca", "us"], "pins": [pin(HAS, "LA BIBLIOTECA", 0.3)],
             "media": [sc("biblioteca", "Biblioteca Haskell")],
             "lines": [L("En esta biblioteca coges un libro en Canadá, y lo lees en Estados Unidos.", ["biblioteca", "libro", "Canadá,", "Estados"])]},
    "stories": [
        story("lin", "La frontera", [-78, 42, 1500], ["ca", "us"], [pin(HAS, "LA BIBLIOTECA")],
              [sc("biblioteca", "La línea del suelo", text="La línea es la frontera")],
              [L("La raya negra del suelo es la frontera. La construyeron así aposta, para los vecinos de los dos países.", ["raya", "frontera.", "aposta,", "2"], "La raya negra del suelo es la frontera. La construyeron así aposta, para los vecinos de los 2 países.", card=title("Construida en la raya", "Fuente: Atlas Obscura", "1904"))]),
        story("ope", "La frontera", [-78, 42, 1400], ["ca", "us"], [pin(HAS, "LA BIBLIOTECA")],
              [sc("opera", "El teatro de arriba")],
              [L("Arriba hay un teatro. El público se sienta en Estados Unidos, y el cantante actúa en Canadá.", ["teatro.", "público", "cantante", "Canadá."], card=title("Un teatro, dos países", "Fuente: Wikipedia", "400 BUTACAS"))]),
        story("cie", "Estados Unidos", [-84, 40, 1100], ["us", "ca"], [pin(HAS, "LA BIBLIOTECA")],
              [sc("biblioteca", "Marzo de 2025", cierre=True, text="La puerta está en EE. UU."), sc("periodico", "La solución", at("cie2"), titulo="PUERTA NUEVA", sello="2026", sello_t=1.4, tachar=False)],
              [L("Pero la puerta está en Estados Unidos. Y en dos mil veinticinco, dejaron de permitir el paso libre a los canadienses.", ["puerta", "2025,", "paso", "canadienses."], "Pero la puerta está en Estados Unidos. Y en 2025, dejaron de permitir el paso libre a los canadienses.", card=title("Se acabó pasar sin más", "Fuente: Vermont Public", "2025")),
               L("¿La solución? Han abierto otra puerta, en el lado de Canadá.", ["solución?", "otra", "puerta,", "Canadá."])]),
        story("q", "La frontera", [-80, 41, 1000], ["ca", "us"], [pin(HAS, "LA BIBLIOTECA")],
              [sc("biblioteca", "¿La conocías?")],
              [L("¿Conoces otro edificio en dos países? Te leo en comentarios.", ["edificio", "países?", "comentarios."], card=title("¿Conoces otro?", "G24"))], drift=(0, 0, .95)),
    ],
    "post": "📚 En esta biblioteca coges un libro en Canadá y lo lees en Estados Unidos.\n\n• La Haskell se construyó a propósito sobre la frontera y abrió en 1904\n• Una raya negra en el suelo marca el límite\n• En su teatro, el escenario está en Canadá y casi todo el público en Estados Unidos\n• En 2025 EE. UU. restringió la entrada a los canadienses, y en 2026 abrió otra puerta en el lado de Canadá\n\n¿Conoces otro edificio en dos países? 👇\n\nFuentes: Atlas Obscura, Wikipedia, Vermont Public, Global News. Caricaturas y animaciones: G24.\n#biblioteca #canada #eeuu #fronteras #g24",
}
