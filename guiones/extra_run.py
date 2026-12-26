# «Cambiaron Manhattan por una isla de especias»
# Fuentes (26-12-2026, por el buscador): National Geographic, Kompas, Wikipedia, The ASEAN Post
#  tratado de Breda, julio de 1667; Run, islas Banda; nuez moscada; los ingleses se quedan Nueva York (tomada en 1664); Run tiene unos 2.000 habitantes; Manhattan es 18 veces mayor
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

RUN, NYC = [129.68, -4.55], [-73.97, 40.78]
H, U = "holandes_1648", "marino_uk"
GUION = {
    "name": "extra_run",
    "cover_text": ["AÑO 1667", "MANHATTAN A CAMBIO", "DE UNA ISLA DE ESPECIAS"],
    "cover_cast": [{"who": H, "x": 540, "gest": "explica"}],
    "hook": {"cam": [-80, 41, 1500], "drift": [0, 0, 1.12], "countries": ["us"], "pins": [pin(NYC, "NUEVA YORK", 0.3)],
             "media": [sc("trueque78", "El peor trato de la historia")],
             "lines": [L("Holanda se quedó sin Manhattan a cambio de una isla diminuta. Y pensó que había ganado.", ["Holanda", "Manhattan", "isla", "diminuta.", "ganado."])]},
    "stories": [
        story("que", "Indonesia", [122, -3, 1700], ["id"], [pin(RUN, "ISLA DE RUN")],
              [sc("trueque78", "Lo que valía entonces", text="Nuez moscada")],
              [L("La isla se llama Run, y está en Indonesia. Allí crecía la nuez moscada, que en Europa valía una fortuna.", ["Run,", "Indonesia.", "nuez", "moscada,", "fortuna."], card=title("La isla de las especias", "Fuente: National Geographic", "ISLAS BANDA"))]),
        story("pac", "Indonesia", [122, -3, 1700], ["id"], [pin(RUN, "ISLA DE RUN")],
              [sc("duo", "Dos imperios", a=H, b=U, na="Holanda", nb="Inglaterra"), sc("pergamino", "Julio de 1667", at("pac2"), titulo="PAZ DE BREDA", sub="Cada uno, lo suyo", flags=["nl", "gb"], sello="FIRMADO", sello_t=1.8)],
              [L("Holandeses e ingleses estaban en guerra. Cada uno le había quitado algo al otro.", ["Holandeses", "ingleses", "guerra.", "quitado"], card=title("La paz de Breda", "Fuente: Wikipedia", "1667")),
               L("Al firmar la paz, Holanda se quedó con Run, e Inglaterra con Nueva York.", ["paz,", "Run,", "Inglaterra", "Nueva", "York."])]),
        story("hoy", "Estados Unidos", [-80, 41, 1500], ["us"], [pin(NYC, "NUEVA YORK")],
              [sc("trueque78", "Lo que vale ahora", modo="hoy", text="Hoy")],
              [L("Hoy en Run viven unas dos mil personas. Y en Manhattan, un piso cuesta una fortuna.", ["Run", "2.000", "Manhattan,", "fortuna."], "Hoy en Run viven unas 2.000 personas. Y en Manhattan, un piso cuesta una fortuna.", card=title("Tres siglos después", "Fuente: The ASEAN Post", "HOY"))]),
        story("q", "Estados Unidos", [-80, 41, 1500], ["us"], [pin(NYC, "NUEVA YORK")],
              [sc("trueque78", "¿Tú qué habrías elegido?", modo="hoy")],
              [L("¿Conoces un trato peor? Te leo en comentarios.", ["trato", "peor?", "comentarios."], card=title("¿Un trato peor?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🏝️ Holanda se quedó sin Manhattan a cambio de una isla diminuta. Y pensó que había ganado.\n\n• La isla se llama Run y está en las islas Banda, en Indonesia\n• Allí crecía la nuez moscada, carísima en la Europa del siglo XVII\n• Los ingleses habían tomado Nueva York en 1664, y los holandeses controlaban Run\n• La paz de Breda, en 1667, dejó a cada uno con lo que tenía\n• Hoy en Run viven unas 2.000 personas\n\n¿Conoces un trato peor? 👇\n\nFuentes: National Geographic, The ASEAN Post, Wikipedia. Caricaturas y animaciones: G24.\n#nuevayork #manhattan #indonesia #curiosidades #g24",
}
