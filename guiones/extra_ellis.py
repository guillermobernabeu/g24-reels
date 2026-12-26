# «¿De quién es la isla de los inmigrantes?»
# Fuentes (26-12-2026, por el buscador): Wikipedia, NJ 101.5, Deseret News, JTA
#  Ellis Island; pacto de 1834: las islas del río, de Nueva York; la isla creció con relleno; Tribunal Supremo, mayo de 1998, 6 a 3: el relleno es de Nueva Jersey (cerca del 83 %); edificio principal repartido
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

ELL = [-74.04, 40.7]
N, J = "dwight_eisenhower", "escolar_us"
GUION = {
    "name": "extra_ellis",
    "cover_text": ["ISLA DE ELLIS", "NO ES", "DE NUEVA YORK"],
    "cover_cast": [{"who": J, "x": 540, "gest": "duda"}],
    "hook": {"cam": [-80, 40, 1500], "drift": [0, 0, 1.12], "countries": ["us"], "pins": [pin(ELL, "ELLIS", 0.3)],
             "media": [sc("ellis82", "La puerta de América", parte=2.6)],
             "lines": [L("Millones de personas entraron en Nueva York por esta isla. Pero casi toda es de otro estado.", ["Millones", "Nueva", "York", "isla.", "otro", "estado."])]},
    "stories": [
        story("que", "Estados Unidos", [-80, 40, 1700], ["us"], [pin(ELL, "ELLIS")],
              [sc("ellis82", "La isla de Ellis", text="Al lado de la Estatua de la Libertad"), sc("relleno82", "Le echaron tierra", at("que2"), text="Creció con relleno")],
              [L("Por un pacto muy antiguo, la isla era de Nueva York. Pero era diminuta.", ["pacto", "Nueva", "York.", "diminuta."], card=title("El pacto de 1834", "Fuente: Wikipedia", "ISLA DE ELLIS")),
               L("Así que le echaron tierra alrededor, para que cupieran todos.", ["tierra", "alrededor,", "todos."])]),
        story("jui", "Estados Unidos", [-80, 40, 1700], ["us"], [pin(ELL, "ELLIS")],
              [sc("pergamino", "Mayo de 1998", titulo="TRIBUNAL SUPREMO", sub="Nueva Jersey contra Nueva York", flags=["us"], sello="6 A 3", sello_t=2.4)],
              [L("Nueva Jersey, que está enfrente, dijo que esa tierra nueva era suya. Acabaron en el Tribunal Supremo.", ["Nueva", "Jersey,", "suya.", "Tribunal", "Supremo."], card=title("Al Tribunal Supremo", "Fuente: Deseret News", "1998"))]),
        story("fin", "Estados Unidos", [-80, 40, 1700], ["us"], [pin(ELL, "ELLIS")],
              [sc("ellis82", "Así quedó", parte=.6)],
              [L("Y ganó. Nueva York se quedó con el trocito original. La raya pasa hasta por dentro del edificio.", ["ganó.", "trocito", "raya", "edificio."], card=title("Más del 80 %", "Fuentes: NJ 101.5 · Wikipedia", "PARA NUEVA JERSEY"))]),
        story("q", "Estados Unidos", [-80, 40, 1500], ["us"], [pin(ELL, "ELLIS")],
              [sc("ellis82", "¿Tú qué habrías dicho?")],
              [L("¿Tienes familia que pasó por allí? Te leo en comentarios.", ["familia", "allí?", "comentarios."], card=title("¿Pasó alguien tuyo?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🗽 Millones de personas entraron en Nueva York por esta isla. Pero casi toda es de otro estado.\n\n• Un pacto de 1834 dejó la isla de Ellis en manos de Nueva York\n• Para recibir a los inmigrantes la agrandaron con relleno\n• Nueva Jersey reclamó la tierra nueva, y en 1998 el Tribunal Supremo le dio la razón por 6 votos a 3\n• Más del 80 % de la isla es hoy de Nueva Jersey\n\n¿Tienes familia que pasó por allí? 👇\n\nFuentes: Deseret News, NJ 101.5, Wikipedia. Caricaturas y animaciones: G24.\n#nuevayork #ellisisland #fronteras #curiosidades #g24",
}
