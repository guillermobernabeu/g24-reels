# «La última estatua de Franco»
# Fuentes (26-12-2026, por el buscador): 3Cat, Reuters (La Patilla), El Desconcierto
#  Melilla, 23-2-2021; puesta en 1978, tres años después de su muerte; aniversario del 23F; pleno del día anterior 14 a favor, 10 abstenciones (PP), 1 en contra (Vox); lo representaba como comandante de la Legión; almacén municipal
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

MEL = [-2.94, 35.29]
F = "franco_1940"
GUION = {
    "name": "extra_estatua",
    "cover_text": ["MELILLA, 2021", "LA ÚLTIMA ESTATUA", "DE FRANCO"],
    "cover_cast": [{"who": F, "x": 540, "gest": "duda"}],
    "hook": {"cam": [-3.5, 38.5, 2000], "drift": [0, 0, 1.12], "countries": ["es"], "pins": [pin(MEL, "MELILLA", 0.3)],
             "media": [sc("estatua77", "Melilla", quita=1)],
             "lines": [L("La última estatua de Franco en la calle aguantó hasta dos mil veintiuno.", ["última", "estatua", "Franco", "2021."], "La última estatua de Franco en la calle aguantó hasta 2021.")]},
    "stories": [
        story("que", "España", [-3.5, 38.5, 2800], ["es"], [pin(MEL, "MELILLA")],
              [sc("estatua77", "Junto a la muralla", text="Puesta en 1978")],
              [L("Estaba en Melilla. Y lo más raro: la pusieron en mil novecientos setenta y ocho, cuando él ya llevaba tres años muerto.", ["Melilla.", "1978,", "tres", "años", "muerto."], "Estaba en Melilla. Y lo más raro: la pusieron en 1978, cuando él ya llevaba tres años muerto.", card=title("La pusieron después", "Fuente: 3Cat", "MELILLA, 1978"))]),
        story("vot", "España", [-3.5, 38.5, 2800], ["es"], [pin(MEL, "MELILLA")],
              [sc("lista", "La votación", who="archivero", titulo="EL PLENO", filas=[["14 a favor", .3], ["10 abstenciones", 1.1], ["1 en contra", 1.9]])],
              [L("Un lunes votaron quitarla. Catorce a favor, diez abstenciones, y uno en contra.", ["votaron", "14", "diez", "uno"], "Un lunes votaron quitarla. 14 a favor, diez abstenciones, y uno en contra.", card=title("Catorce a favor", "Fuente: 3Cat", "22 DE FEBRERO DE 2021"))]),
        story("gru", "España", [-3.5, 38.5, 2800], ["es"], [pin(MEL, "MELILLA")],
              [sc("estatua77", "23 de febrero de 2021", quita=1, text="Al almacén")],
              [L("Al día siguiente llegó la grúa, sin avisar. Era veintitrés de febrero, el aniversario del golpe de Tejero.", ["grúa,", "avisar.", "23", "febrero,", "golpe", "Tejero."], "Al día siguiente llegó la grúa, sin avisar. Era 23 de febrero, el aniversario del golpe de Tejero.", card=title("Llega la grúa", "Fuente: Reuters", "23 DE FEBRERO DE 2021"))]),
        story("q", "España", [-3.5, 38.5, 2200], ["es"], [pin(MEL, "MELILLA")],
              [sc("estatua77", "¿Museo o almacén?", quita=1)],
              [L("¿Tú la llevarías a un museo, o la dejarías en el almacén? Te leo en comentarios.", ["museo,", "almacén?", "comentarios."], card=title("¿Museo o almacén?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🗿 La última estatua de Franco en la calle aguantó hasta 2021.\n\n• Estaba en Melilla, junto a la muralla\n• Se puso en 1978, tres años después de su muerte\n• Lo mostraba como comandante de la Legión en la guerra del Rif\n• El 22 de febrero de 2021 el pleno votó quitarla: 14 a favor, 10 abstenciones y 1 en contra\n• La grúa llegó al día siguiente, aniversario del 23F\n• Se guardó en un almacén municipal\n\n¿Museo o almacén? 👇\n\nFuentes: 3Cat, Reuters. Caricaturas y animaciones: G24.\n#melilla #franco #memoria #historiadeespaña #g24",
}
