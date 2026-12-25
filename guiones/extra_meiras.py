# «El palacio de Franco»: Pazo de Meirás, 1938-2026
# Fuentes (25-12-2026, por el buscador): BOE-A-2026-17754 (14-08-2026), Moncloa, eldiario.es, El Español, Estrella Digital, NPR
#  aportaciones forzosas de ayuntamientos, funcionarios y particulares; entrega a Franco: 05-12-1938; escritura simulada: 1941;
#  vuelve al Estado: 10-12-2020; el Supremo lo confirma el 12-03-2026, con indemnización a la familia por gastos
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

MEI, MAD = [-8.28, 43.35], [-3.7, 40.42]
FR, EM = "franco_1940", "emilia_pardo_bazan"
GUION = {
    "name": "extra_meiras",
    "cover_text": ["A FRANCO LE REGALARON", "UN PALACIO", "¿QUIÉN LO PAGÓ?"],
    "cover_cast": [{"who": FR, "x": 540, "gest": "brazos"}],
    "hook": {"cam": [-5, 41, 2100], "drift": [0, 0, 1.12], "countries": ["es"], "pins": [pin(MEI, "PAZO DE MEIRÁS", 0.3)],
             "media": [sc("pazo", "El Pazo de Meirás", monedas=True)],
             "lines": [L("A Franco le regalaron un palacio. Y mucha gente lo pagó a la fuerza.", ["Franco", "palacio.", "fuerza."])]},
    "stories": [
        story("paz", "Galicia", [-6, 42, 3200], ["es"], [pin(MEI, "PAZO DE MEIRÁS")],
              [sc("pazo", "Emilia Pardo Bazán", who=EM), sc("pazo", "El regalo de 1938", at("paz2"), cartel="PARA FRANCO", text="Diciembre de 1938")],
              [L("Es el Pazo de Meirás, en Galicia. Era de la familia de la escritora Emilia Pardo Bazán.", ["Pazo", "Meirás,", "Galicia.", "Emilia", "Pardo", "Bazán."], card=title("Un regalo en plena guerra", "Fuente: BOE, 14-08-2026", "1938")),
               L("En mil novecientos treinta y ocho, en plena guerra, se lo dieron a Franco.", ["1938,", "guerra,", "Franco."], "En 1938, en plena guerra, se lo dieron a Franco.")],
              [who(FR, at("paz2", "Franco"), "Francisco Franco", "Dictador de España", "der", "brazos")]),
        story("pag", "Galicia", [-6, 42, 2900], ["es"], [pin(MEI, "PAZO DE MEIRÁS")],
              [sc("lista", "¿Quién lo pagó?", who="archivero", titulo="QUIÉN PAGÓ", filas=[["Ayuntamientos", .8], ["Funcionarios", 1.8], ["Vecinos", 2.6]]), sc("pazo", "La segunda escritura", at("pag2"), cartel="COMPRA FALSA", text="1941")],
              [L("Lo pagaron ayuntamientos, funcionarios y vecinos, obligados.", ["ayuntamientos,", "funcionarios", "vecinos,", "obligados."], card=title("Dinero sacado a la fuerza", "Fuente: BOE, 14-08-2026", "1938 – 1941")),
               L("Y en mil novecientos cuarenta y uno firmaron una compra falsa, para ponerlo a su nombre.", ["1941", "falsa,", "nombre."], "Y en 1941 firmaron una compra falsa, para ponerlo a su nombre.")]),
        story("dev", "Galicia", [-5.5, 41.8, 2700], ["es"], [pin(MEI, "PAZO DE MEIRÁS"), pin(MAD, "MADRID", 0.5)],
              [sc("pazo", "Vuelve al Estado", cartel="ES DE TODOS", text="Diciembre de 2020"), sc("pergamino", "El Tribunal Supremo", at("dev2"), titulo="SENTENCIA", sub="Tribunal Supremo, 12 de marzo de 2026", flags=["es"], sellos=[{"text": "CONFIRMADO", "t": 1.4, "color": "verde"}])],
              [L("Su familia lo tuvo hasta dos mil veinte. Ese año, un juez se lo devolvió al Estado.", ["2020.", "juez", "Estado."], "Su familia lo tuvo hasta 2020. Ese año, un juez se lo devolvió al Estado.", card=title("El palacio vuelve al Estado", "Fuentes: NPR · eldiario.es", "2020 – 2026")),
               L("En dos mil veintiséis, el Supremo lo confirmó. Eso sí, a la familia hay que pagarle los gastos.", ["2026,", "Supremo", "confirmó.", "pagarle", "gastos."], "En 2026, el Supremo lo confirmó. Eso sí, a la familia hay que pagarle los gastos.")]),
        story("q", "Galicia", [-5, 41, 2100], ["es"], [pin(MEI, "PAZO DE MEIRÁS")],
              [sc("pazo", "¿Qué harías con él?")],
              [L("¿Qué harías tú con este palacio? Te leo en comentarios.", ["palacio?", "comentarios."], card=title("¿Qué harías con el palacio?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🏰 A Franco le regalaron un palacio. Y mucha gente lo pagó a la fuerza.\n\n• El Pazo de Meirás era de la familia de la escritora Emilia Pardo Bazán\n• En 1938 se lo entregaron a Franco, con dinero de ayuntamientos, funcionarios y vecinos obligados a pagar\n• En 1941 se firmó una compra falsa para ponerlo a su nombre\n• Volvió al Estado en 2020 y el Supremo lo confirmó en marzo de 2026. A la familia hay que pagarle los gastos\n\n¿Qué harías tú con el palacio? 👇\n\nFuentes: BOE, La Moncloa, eldiario.es, NPR. Caricaturas y animaciones: G24.\n#franco #galicia #pazodemeiras #historiadeespaña #g24",
}
