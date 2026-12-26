# «El pueblo valenciano que dice que inventó la Coca-Cola»
# Fuentes (26-12-2026, por el buscador): Ara, El Debate, Aquí Medios de Comunicación, Euro Weekly News, Coca-Cola España
#  Aielo de Malferit; destilería de 1880; «Nuez de Kola-Coca»; Filadelfia, 1885; Coca-Cola, 1886; visita en 1953 por la marca (según El Debate/ABC); NO hay pruebas de que la receta se copiara
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

AIE, FIL = [-0.59, 38.88], [-75.2, 39.95]
B = "botiquin_1880"
GUION = {
    "name": "extra_kolacoca",
    "cover_text": ["UN PUEBLO DE VALENCIA", "¿INVENTÓ LA COCA-COLA?", "ELLOS DICEN QUE SÍ"],
    "cover_cast": [{"who": B, "x": 540, "gest": "explica"}],
    "hook": {"cam": [-2, 39.5, 2200], "drift": [0, 0, 1.12], "countries": ["es"], "pins": [pin(AIE, "AIELO DE MALFERIT", 0.3)],
             "media": [sc("frasco", "Aielo de Malferit")],
             "lines": [L("Un pueblo de Valencia dice que la Coca-Cola la inventaron ellos.", ["pueblo", "Valencia", "Coca-Cola", "ellos."])]},
    "stories": [
        story("que", "España", [-2, 39.5, 3000], ["es"], [pin(AIE, "AIELO DE MALFERIT")],
              [sc("frasco", "Nuez de Kola-Coca", text="Una destilería de 1880")],
              [L("Se llama Aielo de Malferit. Desde mil ochocientos ochenta tenía una destilería, con un jarabe llamado Kola-Coca.", ["Aielo", "1880", "destilería,", "Kola-Coca."], "Se llama Aielo de Malferit. Desde 1880 tenía una destilería, con un jarabe llamado Kola-Coca.", card=title("Un jarabe con ese nombre", "Fuente: Ara", "VALENCIA, 1880"))]),
        story("fil", "Estados Unidos", [-40, 38, 760], ["es", "us"], [pin(AIE, "AIELO"), pin(FIL, "FILADELFIA", 0.5)],
              [sc("lista", "Las fechas", who=B, titulo="LAS FECHAS", filas=[["1885: Filadelfia", .6], ["1886: Coca-Cola", 3.0]]), sc("frasco", "¿Casualidad?", at("fil2"), otra=1, duda=1)],
              [L("En mil ochocientos ochenta y cinco lo llevaron a una feria de Filadelfia, en Estados Unidos.", ["1885", "feria", "Filadelfia,", "Estados", "Unidos."], "En 1885 lo llevaron a una feria de Filadelfia, en Estados Unidos.", card=title("De viaje a Filadelfia", "Fuente: Ara", "1885")),
               L("Y al año siguiente, en Atlanta, nació la Coca-Cola.", ["año", "siguiente,", "Atlanta,", "Coca-Cola."])]),
        story("com", "España", [-2, 39.5, 3000], ["es"], [pin(AIE, "AIELO DE MALFERIT")],
              [sc("pergamino", "La marca", titulo="KOLA-COCA", sub="Marca registrada", flags=["es", "us"], sello="1953", sello_t=2.2)],
              [L("En mil novecientos cincuenta y tres, cuando la Coca-Cola llegó a España, la empresa fue al pueblo a por el nombre.", ["1953,", "llegó", "España,", "pueblo", "nombre."], "En 1953, cuando la Coca-Cola llegó a España, la empresa fue al pueblo a por el nombre.", card=title("Una visita al pueblo", "Fuente: El Debate", "1953"))]),
        story("pru", "España", [-2, 39.5, 3000], ["es"], [pin(AIE, "AIELO DE MALFERIT")],
              [sc("frasco", "Sin pruebas", otra=1, duda=1, text="Sin pruebas")],
              [L("¿Les copiaron la receta? Nadie lo ha podido probar.", ["copiaron", "receta?", "Nadie", "probar."], card=title("Nadie lo ha probado", "Fuente: El Debate", "LA RECETA"))]),
        story("q", "España", [-2, 39.5, 2200], ["es"], [pin(AIE, "AIELO DE MALFERIT")],
              [sc("frasco", "¿Tú qué crees?", otra=1, duda=1)],
              [L("¿Casualidad, o copia? Te leo en comentarios.", ["Casualidad,", "copia?", "comentarios."], card=title("¿Casualidad o copia?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🥤 Un pueblo de Valencia dice que la Coca-Cola la inventaron ellos.\n\n• En Aielo de Malferit hay una destilería de 1880 que hacía un jarabe llamado «Nuez de Kola-Coca»\n• En 1885 lo presentaron en Filadelfia. La Coca-Cola nació en Atlanta en 1886\n• Según la prensa, en 1953 la empresa americana visitó el pueblo para hacerse con el nombre\n• No hay ningún documento que pruebe que se copió la receta\n\n¿Casualidad o copia? 👇\n\nFuentes: Ara, El Debate, Aquí Medios de Comunicación. Caricaturas y animaciones: G24.\n#valencia #cocacola #aielodemalferit #curiosidades #g24",
}
