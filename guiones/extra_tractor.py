# «El agricultor que agrandó Bélgica con un tractor»
# Fuentes (26-12-2026, por el buscador): CBS News, Ara, Vice, Connexion France
#  Erquelinnes / Bousignies-sur-Roc; mayo de 2021; piedra de 1819, unos 150 kg; 2,29 m dentro de Francia; lo ven aficionados a la historia; la frontera legal no cambia; el dueño del terreno niega haberla movido
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

ERQ = [4.18, 50.3]
G = "granjero_au"
GUION = {
    "name": "extra_tractor",
    "cover_text": ["BÉLGICA Y FRANCIA, 2021", "MOVIÓ LA FRONTERA", "CON UN TRACTOR"],
    "cover_cast": [{"who": G, "x": 540, "gest": "duda"}],
    "hook": {"cam": [4, 48.5, 1900], "drift": [0, 0, 1.12], "countries": ["fr", "be"], "pins": [pin(ERQ, "ERQUELINNES", 0.3)],
             "media": [sc("campo71", "¿Quién ha movido esto?", mueve=1)],
             "lines": [L("Un agricultor apartó una piedra con el tractor. Y Francia se hizo más pequeña.", ["agricultor", "piedra", "tractor.", "Francia", "pequeña."])]},
    "stories": [
        story("que", "Bélgica y Francia", [4, 48.5, 2200], ["fr", "be"], [pin(ERQ, "ERQUELINNES")],
              [sc("campo71", "Un mojón de 1819", text="Llevaba 200 años ahí")],
              [L("La piedra marcaba la frontera entre Bélgica y Francia. Llevaba allí dos siglos.", ["frontera", "Bélgica", "Francia.", "siglos."], card=title("Una piedra de 1819", "Fuente: CBS News", "LA FRONTERA"))]),
        story("mov", "Bélgica y Francia", [4, 48.5, 2200], ["fr", "be"], [pin(ERQ, "ERQUELINNES")],
              [sc("campo71", "Mayo de 2021", mueve=1), sc("lista", "Quién se dio cuenta", at("mov2"), who="periodista_75", titulo="LA PISTA", filas=[["Un paseo", .3], ["Un mapa antiguo", 1.1], ["¡No cuadra!", 2.0]])],
              [L("Estorbaba, y acabó más de dos metros dentro de Francia.", ["Estorbaba,", "dos", "metros", "Francia."], card=title("2,29 metros", "Fuente: Ara", "MAYO DE 2021")),
               L("Lo descubrieron unos aficionados a la historia, que paseaban con mapas antiguos.", ["aficionados", "historia,", "mapas", "antiguos."])]),
        story("fin", "Bélgica y Francia", [4, 48.5, 2200], ["fr", "be"], [pin(ERQ, "ERQUELINNES")],
              [sc("duo", "Los dos lados", a="conductora", b=G, na="El pueblo", nb="El campo")],
              [L("No hubo guerra. Los alcaldes se lo tomaron a risa, y pidieron que volviera a su sitio.", ["guerra.", "alcaldes", "risa,", "sitio."], card=title("Entre risas", "Fuente: CBS News", "SIN GUERRA"))]),
        story("q", "Bélgica y Francia", [4, 48.5, 1900], ["fr", "be"], [pin(ERQ, "ERQUELINNES")],
              [sc("campo71", "¿Tú lo devolverías?", mueve=1)],
              [L("¿Tú la habrías devuelto? Te leo en comentarios.", ["devuelto?", "comentarios."], card=title("¿La devolverías?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🚜 Un agricultor apartó una piedra con el tractor. Y Francia se hizo más pequeña.\n\n• La piedra, de 1819, marcaba la frontera entre Bélgica y Francia, en Erquelinnes\n• En 2021 apareció 2,29 metros dentro de Francia: según la prensa, estorbaba al paso del tractor\n• Lo descubrieron unos aficionados a la historia con mapas antiguos\n• Sobre el papel la frontera no cambió. El dueño del terreno dijo que él no la había movido\n\n¿Tú la habrías devuelto? 👇\n\nFuentes: CBS News, Ara, Vice. Caricaturas y animaciones: G24.\n#belgica #francia #fronteras #curiosidades #g24",
}
