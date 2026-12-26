# «Por qué los trenes españoles no caben en Europa»
# Fuentes (26-12-2026, por el buscador): Xataka, Hispanopedia, Wikipedia (Track gauge in Spain)
#  Informe Subercase, 1844: seis pies castellanos (1.672 mm) frente a 1.435 mm; más caldera, más fuerza en cuestas; unificado en 1.668 mm en 1955
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

IR, MA = [-1.79, 43.34], [-3.7, 40.42]
I = "burgues"
GUION = {
    "name": "extra_anchovia",
    "cover_text": ["ESPAÑA, 1844", "VÍAS QUE NO ENCAJAN", "CON EUROPA"],
    "cover_cast": [{"who": I, "x": 540, "gest": "duda"}],
    "hook": {"cam": [-1, 43, 2000], "drift": [0, 0, 1.12], "countries": ["es", "fr"], "pins": [pin(IR, "LA FRONTERA", 0.3)],
             "media": [sc("corte94", "Fin de trayecto")],
             "lines": [L("Un tren francés llega a España y no puede seguir. Las vías no encajan.", ["francés", "España", "seguir.", "encajan."])]},
    "stories": [
        story("que", "España", [-2, 42, 2100], ["es", "fr"], [pin(IR, "LA FRONTERA")],
              [sc("vias94", "La diferencia")],
              [L("Las nuestras son más anchas. Unos veintitrés centímetros más que las europeas.", ["anchas.", "23", "centímetros", "europeas."], "Las nuestras son más anchas. Unos 23 centímetros más que las europeas.", card=title("Un palmo de diferencia", "Fuente: Xataka", "ANCHO DE VÍA"))]),
        story("por", "España", [-3.7, 40, 2300], ["es"], [pin(MA, "MADRID")],
              [sc("vias94", "El informe de 1844", na="ESTRECHA", nb="ANCHA"), at("por2", sc("lista", "La idea", who=I, titulo="VÍA ANCHA", filas=[["Caldera más gorda", 1.2], ["Más fuerza", 2.4]]))],
              [L("Lo decidieron en mil ochocientos cuarenta y cuatro. España tiene muchas cuestas.", ["1844.", "España", "cuestas."], "Lo decidieron en 1844. España tiene muchas cuestas.", card=title("Por las cuestas", "Fuente: Xataka", "INFORME SUBERCASE")),
               L("Y pensaron que en vías anchas cabrían máquinas más potentes.", ["vías", "anchas", "máquinas", "potentes."])]),
        story("res", "España", [-2, 42, 2100], ["es", "fr"], [pin(IR, "LA FRONTERA")],
              [sc("corte94", "En la frontera", text="Todos a cambiar de tren")],
              [L("Europa eligió otra medida. Y durante más de cien años tocó cambiar de tren en la frontera.", ["Europa", "otra", "medida.", "cien", "frontera."], card=title("Todos abajo", "Fuente: Wikipedia", "Y EUROPA, A LO SUYO"))]),
        story("q", "España", [-2, 42, 2000], ["es"], [pin(IR, "LA FRONTERA")],
              [sc("vias94", "¿Lo sabías?")],
              [L("¿Alguna vez te tocó cambiar de tren? Te leo en comentarios.", ["cambiar", "tren?", "comentarios."], card=title("¿Te tocó a ti?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🚂 Un tren francés llega a España y no puede seguir. Las vías no encajan.\n\n• El ancho ibérico mide 1.668 mm. El europeo, 1.435\n• Se eligió tras un informe de 1844, el de Subercase: seis pies castellanos\n• La idea era que cupieran calderas mayores y máquinas más potentes para un país montañoso\n• Los demás países eligieron otra medida, y en la frontera tocaba cambiar de tren\n• El AVE ya usa el ancho europeo\n\n¿Alguna vez te tocó cambiar de tren? 👇\n\nFuentes: Xataka, Wikipedia. Caricaturas y animaciones: G24.\n#trenes #renfe #historiadeespaña #curiosidades #g24",
}
