# «La isla que Estados Unidos se quedó por la caca de pájaro»
# Fuentes (26-12-2026, por el buscador): WorldAtlas, Wikipedia (Navassa Island, Guano Islands Act)
#  Ley del guano 1856; capitán Peter Duncan 19-sep-1857; Haití protesta; Buchanan 7-jul-1858; hoy la administra el servicio de fauna de EE. UU. y Haití la reclama
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

NV = [-75.02, 18.4]
B = "james_buchanan"
GUION = {
    "name": "extra_navassa",
    "cover_text": ["NAVASSA, CARIBE", "UNA ISLA POR LA", "CACA DE PÁJARO"],
    "cover_cast": [{"who": B, "x": 540, "gest": "explica"}],
    "hook": {"cam": [-75, 20, 1500], "drift": [0, 0, 1.12], "countries": ["ht"], "pins": [pin(NV, "NAVASSA", 0.3)],
             "media": [sc("guano94", "Un tesoro que cae del cielo")],
             "lines": [L("Estados Unidos se quedó con esta isla por la caca de los pájaros.", ["Estados", "Unidos", "isla", "caca", "pájaros."])]},
    "stories": [
        story("que", "Navassa", [-75, 20, 1700], ["ht"], [pin(NV, "NAVASSA"), pin([-72.33, 18.54], "HAITÍ", 1.4)],
              [sc("guano94", "Oro blanco", text="Guano"), at("que2", sc("lista", "La ley de 1856", who=B, titulo="LA LEY", filas=[["Isla vacía", .7], ["Con guano", 1.5], ["Es nuestra", 2.4]]))],
              [L("Se llama Navassa, y está al lado de Haití. Los excrementos se vendían como abono y valían un dineral.", ["Navassa,", "Haití.", "abono", "dineral."], card=title("El guano era oro", "Fuente: WorldAtlas", "SIGLO XIX")),
               L("Hasta hicieron una ley. Si un americano encontraba una isla vacía con guano, podía ser para su país.", ["ley.", "americano", "isla", "vacía", "guano,"])]),
        story("hai", "Navassa", [-75, 20, 1700], ["ht"], [pin(NV, "NAVASSA")],
              [sc("guano94", "Una isla, dos dueños", flags=["us", "ht"]), at("hai2", sc("atril", "El presidente Buchanan", who=B, fondo="us"))],
              [L("En mil ochocientos cincuenta y siete la reclamó un capitán. Haití protestó.", ["1857", "capitán.", "Haití", "protestó."], "En 1857 la reclamó un capitán. Haití protestó.", card=title("Haití dijo que no", "Fuente: Wikipedia", "1857 – 1858")),
               L("Y el presidente de Estados Unidos mandó defenderla por la fuerza.", ["presidente", "defenderla", "fuerza."])]),
        story("hoy", "Navassa", [-75, 20, 1700], ["ht"], [pin(NV, "NAVASSA")],
              [sc("guano94", "Hoy", flags=["us", "ht"], text="Cero habitantes")],
              [L("Hoy no vive nadie. Pero los dos países siguen diciendo que es suya.", ["nadie.", "dos", "países", "suya."], card=title("Y siguen igual", "Fuente: Wikipedia", "MÁS DE 160 AÑOS DESPUÉS"))]),
        story("q", "Navassa", [-75, 20, 1500], ["ht"], [pin(NV, "NAVASSA")],
              [sc("guano94", "¿De quién es?", flags=["us", "ht"])],
              [L("¿Para quién sería para ti? Te leo en comentarios.", ["quién", "ti?", "comentarios."], card=title("¿De quién es?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "💩 Estados Unidos se quedó con esta isla por la caca de los pájaros.\n\n• El guano era un abono carísimo en el siglo XIX\n• Una ley de 1856 permitía reclamar islas deshabitadas que lo tuvieran\n• En 1857 un capitán reclamó Navassa. Haití protestó, y en 1858 el presidente Buchanan ordenó defenderla\n• Hoy está vacía, la administra Estados Unidos y Haití la sigue reclamando\n\n¿Para quién sería para ti? 👇\n\nFuentes: WorldAtlas, Wikipedia. Caricaturas y animaciones: G24.\n#navassa #haiti #estadosunidos #fronteras #g24",
}
