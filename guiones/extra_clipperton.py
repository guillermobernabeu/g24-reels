# «La isla de México que un rey le dio a Francia»
# Fuentes (26-12-2026, por el buscador): Wikipedia (Clipperton Island case), El Universal, TIME, Oficina del Historiador (EE. UU.)
#  atolón del Pacífico; guarnición mexicana olvidada con la Revolución; rescate de once supervivientes en julio de 1917 (mujeres y niños); arbitraje de Víctor Manuel III: acuerdo de 1909, fallo el 28-1-1931 a favor de Francia; México lo aceptó
#  no se cuenta la violencia que sufrieron los supervivientes
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

CLI, MEX, ROM = [-109.2, 10.3], [-99.1, 19.4], [12.5, 41.9]
V, S = "victor_manuel", "marinero_is"
GUION = {
    "name": "extra_clipperton",
    "cover_text": ["MÉXICO CONTRA FRANCIA", "LA ISLA QUE REPARTIÓ", "EL REY DE ITALIA"],
    "cover_cast": [{"who": V, "x": 540, "gest": "explica"}],
    "hook": {"cam": [-103, 16, 1400], "drift": [0, 0, 1.12], "countries": ["mx"], "pins": [pin(CLI, "CLIPPERTON", 0.3)],
             "media": [sc("clipper", "Isla Clipperton", flags=["mx", "fr"])],
             "lines": [L("México y Francia se peleaban por una isla. Y lo decidió el rey de Italia.", ["México", "Francia", "isla.", "rey", "Italia."])]},
    "stories": [
        story("que", "México", [-103, 16, 1500], ["mx"], [pin(CLI, "CLIPPERTON")],
              [sc("clipper", "Un anillo en el Pacífico", flags=["mx"], text="A unos 1.000 km de la costa")],
              [L("Es Clipperton, un anillo de coral a mil kilómetros de México.", ["Clipperton,", "anillo", "mil", "México."], card=title("Un anillo de coral", "Fuente: Wikipedia", "OCÉANO PACÍFICO"))]),
        story("olv", "México", [-103, 16, 1500], ["mx"], [pin(CLI, "CLIPPERTON")],
              [sc("clipper", "La guarnición", flags=["mx"]), sc("clipper", "El rescate, 1917", at("olv2"), barco=1)],
              [L("México mandó soldados con sus familias. Pero empezó la Revolución, y dejaron de llegar los barcos.", ["soldados", "familias.", "Revolución,", "barcos."], card=title("Olvidados en la isla", "Fuente: El Universal", "DESDE 1914")),
               L("Los rescataron en mil novecientos diecisiete. Solo quedaban mujeres y niños.", ["1917.", "mujeres", "niños."], "Los rescataron en 1917. Solo quedaban mujeres y niños.")]),
        story("rey", "México", [-103, 16, 1500], ["mx"], [pin(CLI, "CLIPPERTON")],
              [sc("atril", "Víctor Manuel III", who=V, fondo="liso"), sc("clipper", "28 de enero de 1931", at("rey2"), flags=["mx", "fr"], gana="fr")],
              [L("Los dos países le habían pedido al rey de Italia que eligiera. Tardó veintidós años.", ["rey", "Italia", "eligiera.", "veintidós"], card=title("22 años pensando", "Fuente: Wikipedia", "1909 – 1931")),
               L("Y en mil novecientos treinta y uno lo dijo. Para Francia.", ["1931", "Francia."], "Y en 1931 lo dijo. Para Francia.")]),
        story("hoy", "México", [-103, 16, 1500], ["mx"], [pin(CLI, "CLIPPERTON")],
              [sc("clipper", "Hoy, sin vecinos", flags=["fr"], text="Hoy no vive nadie")],
              [L("Hoy es francesa, y no vive nadie. Pero con ella Francia controla un mar enorme.", ["francesa,", "nadie.", "mar", "enorme."], card=title("Una isla, un mar", "Fuente: Wikipedia", "HOY"))]),
        story("q", "México", [-103, 16, 1400], ["mx"], [pin(CLI, "CLIPPERTON")],
              [sc("clipper", "¿De quién debería ser?", flags=["mx", "fr"])],
              [L("¿De quién debería ser? Te leo en comentarios.", ["quién", "comentarios."], card=title("¿De quién debería ser?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🏝️ México y Francia se peleaban por una isla. Y lo decidió el rey de Italia.\n\n• Clipperton es un atolón del Pacífico, a unos 1.000 kilómetros de la costa mexicana\n• México tenía allí soldados con sus familias. Con la Revolución dejaron de llegar los barcos. En 1917 rescataron a los últimos: mujeres y niños\n• En 1909 los dos países pidieron a Víctor Manuel III de Italia que decidiera. Lo hizo en 1931, a favor de Francia\n• Hoy no vive nadie\n\n¿De quién debería ser? 👇\n\nFuentes: Wikipedia, El Universal, TIME. Caricaturas y animaciones: G24.\n#mexico #francia #clipperton #islas #g24",
}
