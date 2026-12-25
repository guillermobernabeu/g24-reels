# «Por qué Rusia vendió Alaska»
# Fuentes (25-12-2026, por el buscador): El Orden Mundial, BBC Mundo (en Prensa Libre), Wikipedia (Alaska Purchase), La Opinión
#  tratado 30-3-1867, 7,2 millones de dólares; Rusia arruinada tras la guerra de Crimea y con miedo a perderla ante los británicos; «la locura de Seward»; fiebre del oro de Klondike, 1896
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

ALA, SPB = [-152.0, 64.5], [30.3, 59.9]
GUION = {
    "name": "extra_alaska",
    "cover_text": ["1867", "RUSIA VENDIÓ", "ALASKA"],
    "cover_cast": [{"who": "alejandro_ii", "x": 310, "gest": "explica"}, {"who": "william_seward", "x": 770, "gest": "brazos"}],
    "hook": {"cam": [-160, 62, 1500], "drift": [0, 0, 1.2], "countries": ["us", "ru"], "pins": [pin(ALA, "ALASKA", 0.4)],
             "media": [sc("pase", "La venta de Alaska", a="william_seward", b="alejandro_ii", na="Estados Unidos", nb="Rusia", obj="dolares", fondo="congreso")],
             "lines": [L("Alaska era de Rusia. Y se la vendió a Estados Unidos por siete millones de dólares.", ["Alaska", "Rusia.", "7", "millones"], "Alaska era de Rusia. Y se la vendió a Estados Unidos por 7 millones de dólares.")]},
    "stories": [
        story("por", "Rusia", [60, 60, 1200], ["ru"], [pin(SPB, "SAN PETERSBURGO")],
              [sc("atril", "Alejandro II, zar de Rusia", who="alejandro_ii", fondo="ru")],
              [L("El zar Alejandro Segundo estaba sin dinero, después de perder la guerra de Crimea.", ["zar", "Alejandro", "dinero,", "Crimea."], "El zar Alejandro II estaba sin dinero, después de perder la guerra de Crimea.",
                 title("Un zar sin dinero", "Fuentes: El Orden Mundial · BBC Mundo", "1867"))],
              [who("alejandro_ii", at("por1", "Alejandro"), "Alejandro II", "Zar de Rusia", "der", "duda")]),
        story("mie", "Alaska", [-150, 60, 1400], ["us", "ru"], [pin(ALA, "ALASKA")],
              [sc("cabana", "Una colonia muy lejana", flag="ru", text="A miles de kilómetros")],
              [L("Y Alaska estaba lejísimos. Tenía miedo de que los británicos se la quitaran gratis.", ["Alaska", "lejísimos.", "británicos", "gratis."], card=title("Mejor venderla que perderla", "Fuente: BBC Mundo"))]),
        story("ven", "Washington", [-95, 48, 1200], ["us"], [],
              [sc("pergamino", "El tratado de 1867", titulo="SE VENDE ALASKA", sub="30 de marzo de 1867", flags=["ru", "us"], sellos=[{"text": "7,2 MILLONES", "t": 1.6, "color": "verde"}]), sc("periodico", "Las burlas", at("ven2"), titulo="LA LOCURA DE SEWARD", sello="¡UNA NEVERA!", tachar=False, sello_t=1.6)],
              [L("El ministro William Seward la compró en mil ochocientos sesenta y siete.", ["William", "Seward", "compró", "1867."], "El ministro William Seward la compró en 1867.", title("«La locura de Seward»", "Fuentes: Wikipedia · El Orden Mundial", "MAR 1867")),
               L("Se rieron de él. Decían que había comprado una nevera gigante.", ["rieron", "nevera", "gigante."])],
              [who("william_seward", at("ven1", "William"), "William Seward", "Secretario de Estado de EE. UU.", "der", "explica")]),
        story("oro", "Alaska", [-150, 62, 1800], ["us"], [pin(ALA, "ALASKA")],
              [sc("oro", "La fiebre del oro", who="william_seward", text="Oro y, después, petróleo")],
              [L("Treinta años después apareció oro. Y luego, petróleo. Hoy nadie se ríe.", ["30", "oro.", "petróleo.", "ríe."], "30 años después apareció oro. Y luego, petróleo. Hoy nadie se ríe.", title("Primero el oro, luego el petróleo", "Fuente: Wikipedia", "DESDE 1896"))]),
        story("q", "Alaska", [-165, 62, 1400], ["us", "ru"], [pin(ALA, "ALASKA")],
              [sc("cabana", "Alaska cambia de bandera", flag="ru", flag2="us", cambia=1.3)],
              [L("¿Es el peor negocio de la historia? Te leo en comentarios.", ["peor", "negocio", "comentarios."], card=title("¿El peor negocio de la historia?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🧊 Alaska era de Rusia. Y se la vendió a Estados Unidos en 1867.\n\n• El zar Alejandro II estaba sin dinero tras la guerra de Crimea\n• Temía que los británicos se la quitaran gratis\n• Precio: 7,2 millones de dólares\n• En Estados Unidos se rieron: «la locura de Seward»\n• 30 años después apareció el oro\n\n¿El peor negocio de la historia? 👇\n\nFuentes: El Orden Mundial, BBC Mundo, Wikipedia. Caricaturas y animaciones: G24.\n#alaska #rusia #estadosunidos #historia #curiosidades #g24",
}
