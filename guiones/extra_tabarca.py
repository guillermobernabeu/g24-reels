# «La isla española que se llenó con cautivos rescatados»: Nueva Tabarca
# Fuentes (25-12-2026, por el buscador): Ayuntamiento de Alicante, Cátedra Naval (La isla de Nueva Tabarca II), Biblioteca.org.ar, Barceló Guía
#  pescadores de coral genoveses de la isla de Tabarka, frente a Túnez; cautivos en Argel; rescatados por Carlos III, 1768-1769, 69 familias / más de 300 personas; apellidos genoveses hoy
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

NTA, TAB, ARG = [-0.48, 38.17], [8.76, 36.96], [3.06, 36.75]
C = "carlos_iii"
GUION = {
    "name": "extra_tabarca",
    "cover_text": ["TABARCA, ALICANTE", "LA ISLA POBLADA", "CON CAUTIVOS RESCATADOS"],
    "cover_cast": [{"who": C, "x": 540, "gest": "saluda"}],
    "hook": {"cam": [3, 38, 2200], "drift": [0, 0, 1.12], "countries": ["es"], "pins": [pin(NTA, "TABARCA", 0.3)],
             "media": [sc("tabarca", "Nueva Tabarca, Alicante")],
             "lines": [L("Esta isla española se llenó con cautivos rescatados. Y todos venían de otra isla.", ["isla", "cautivos", "rescatados.", "otra"])]},
    "stories": [
        story("ori", "Tabarka", [5, 37.5, 2700], ["es", "tn", "dz"], [pin(TAB, "TABARKA"), pin(ARG, "ARGEL")],
              [sc("tabarca", "La otra Tabarca", text="Pescadores de coral"), sc("lista", "Su viaje", at("ori2"), who="pescador", titulo="EL VIAJE", filas=[["De Génova", .2], ["A Túnez", .8], ["Presos en Argel", 1.6]])],
              [L("Eran familias de Génova que pescaban coral en Tabarka, una isla de Túnez.", ["Génova", "coral", "Tabarka,", "Túnez."], card=title("Pescadores de coral", "Fuente: Ayuntamiento de Alicante", "SIGLO XVIII")),
               L("Los capturaron, y acabaron presos en Argel durante años.", ["capturaron,", "presos", "Argel"])]),
        story("rey", "Alicante", [2, 38.4, 2900], ["es", "dz"], [pin(ARG, "ARGEL"), pin(NTA, "NUEVA TABARCA")],
              [sc("tabarca", "El rescate", who=C, text="Hacia 1769")],
              [L("El rey Carlos Tercero pagó el rescate de más de trescientos. Y les dio esta isla vacía, frente a Alicante.", ["Carlos", "rescate", "300.", "Alicante."], "El rey Carlos III pagó el rescate de más de 300. Y les dio esta isla vacía, frente a Alicante.", card=title("Una isla para ellos", "Fuente: Cátedra Naval", "1769"))]),
        story("hoy", "Alicante", [2, 38.2, 2500], ["es"], [pin(NTA, "NUEVA TABARCA")],
              [sc("tabarca", "Le pusieron el mismo nombre", barcas=False, text="Nueva Tabarca")],
              [L("La llamaron Nueva Tabarca, como la suya. Y hoy sus vecinos aún tienen apellidos de Génova.", ["Nueva", "Tabarca,", "apellidos", "Génova."], card=title("Apellidos de Génova", "Fuente: Barceló Guía", "HOY"))]),
        story("q", "Alicante", [3, 38, 2200], ["es"], [pin(NTA, "TABARCA")],
              [sc("tabarca", "¿Has estado?")],
              [L("¿Has estado en Tabarca? Te leo en comentarios.", ["estado", "Tabarca?", "comentarios."], card=title("¿Has estado?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🏝️ Esta isla española se llenó con cautivos rescatados. Y todos venían de otra isla.\n\n• Eran familias de Génova que pescaban coral en Tabarka, una isla de Túnez\n• Acabaron cautivas en Argel, hasta que Carlos III pagó su rescate hacia 1769\n• Les dio una isla vacía frente a Alicante, y la llamaron Nueva Tabarca\n• Muchos vecinos conservan apellidos genoveses\n\n¿Has estado? 👇\n\nFuentes: Ayuntamiento de Alicante, Cátedra Naval, Barceló Guía. Caricaturas y animaciones: G24.\n#tabarca #alicante #islas #historia #g24",
}
