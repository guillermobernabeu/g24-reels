# «Franco y Hitler, cara a cara»: Hendaya, 23-10-1940
# Fuentes (25-12-2026, por el buscador): Cambridge/LSE (Preston), Armada (Revista General de Marina), El Orden Mundial, Wikipedia
#  Peticiones: Gibraltar, Marruecos francés, Orán, alimentos, combustible, armas. Protocolo secreto con fecha a elección de España. Frase de las muelas: según Ciano
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, clip, im, pin, sc, story, title, who

HEN, GIB, MAR = [-1.78, 43.35], [-5.35, 36.14], [-6.0, 33.2]
GUION = {
    "name": "extra_hendaya",
    "cover_text": ["23 DE OCTUBRE DE 1940", "FRANCO Y HITLER", "CARA A CARA"],
    "cover_cast": [{"who": "franco_1940", "x": 310, "gest": "explica"}, {"who": "adolf_hitler", "x": 770, "gest": "duda"}],
    "hook": {"cam": [-1.5, 43.6, 2400], "drift": [0, 0, 1.2], "countries": ["es", "fr"], "pins": [pin(HEN, "HENDAYA", 0.4)],
             "media": [sc("anden", "Estación de Hendaya", a="franco_1940", b="adolf_hitler")],
             "lines": [L("Este encuentro entre Franco y Hitler pudo meter a España en la Segunda Guerra Mundial.", ["Franco", "Hitler", "Guerra"])]},
    "stories": [
        story("est", "Hendaya, Francia", [-1.7, 43.4, 5200], ["es", "fr"], [pin(HEN, "HENDAYA")],
              [sc("estacion", "Estación de Hendaya, 1940")],
              [L("Se vieron en la estación de tren de Hendaya, al lado de Irún, en octubre de mil novecientos cuarenta.", ["tren", "Hendaya,", "1940."],
                 "Se vieron en la estación de tren de Hendaya, al lado de Irún, en octubre de 1940.", title("La cita en la estación de Hendaya", "Fuente: El Orden Mundial", "23 OCT 1940"))]),
        story("ped", "Lo que pidió Franco", [-5.0, 37.0, 2300], ["es", "ma"], [pin(GIB, "GIBRALTAR", at("ped2", "Gibraltar")), pin(MAR, "MARRUECOS", at("ped2", "Marruecos"))],
              [sc("duo", "La negociación", a="franco_1940", b="adolf_hitler", na="Franco", nb="Hitler", fondo="vagon"),
               sc("lista", "La lista de Franco", at("ped2"), who="franco_1940", titulo="FRANCO PIDE", filas=[["Gibraltar", .3], ["Marruecos francés", 1.0], ["Comida", 2.1], ["Gasolina", 2.7], ["Armas", 3.3]])],
              [L("Hitler quería a España en la guerra. Pero Franco puso un precio muy alto.", ["Hitler", "Franco", "precio"], card=title("El precio de Franco para ir a la guerra", "Fuentes: Preston (LSE) · Armada", "1940")),
               L("Pidió Gibraltar, el Marruecos francés, comida, gasolina y armas.", ["Gibraltar,", "Marruecos", "armas."])],
              [who("adolf_hitler", at("ped1", "Hitler"), "Adolf Hitler", "Dictador de Alemania", "der", "explica", at("ped2")), who("franco_1940", at("ped1", "Franco"), "Francisco Franco", "Dictador de España", "izq", "explica", at("ped2"))]),
        story("mue", "Hendaya", [2, 45.5, 1500], ["de", "it"], [],
              [sc("duo", "Hitler se lo cuenta a Mussolini", a="adolf_hitler", b="benito_mussolini", na="Hitler", nb="Mussolini", fondo="vagon"), sc("muelas", "Lo que contó Hitler", at("mue1", "prefería"))],
              [L("A Hitler le pareció demasiado. Días después le dijo a Mussolini que prefería que le sacaran tres o cuatro muelas antes que repetir aquella charla.", ["Hitler", "Mussolini", "3", "4", "muelas"],
                 "A Hitler le pareció demasiado. Días después le dijo a Mussolini que prefería que le sacaran 3 o 4 muelas antes que repetir aquella charla.", title("«Antes, que me saquen las muelas»", "Frase atribuida, según Ciano", "OCT 1940"))],
              [who("adolf_hitler", at("mue1", "Hitler"), "Adolf Hitler", "Dictador de Alemania", "izq", "duda"), who("benito_mussolini", at("mue1", "Mussolini"), "Benito Mussolini", "Dictador de Italia", "der", "explica")]),
        story("sec", "España", [-3.5, 40.5, 2600], ["es"], [],
              [sc("pergamino", "El protocolo secreto", titulo="PROTOCOLO SECRETO", sub="España, Alemania e Italia, 1940", flags=["es"], sellos=[{"text": "SIN FECHA", "t": 3.0}]),
               sc("duo", "La respuesta de Franco", at("sec2"), a="franco_1940", b="soldado_azul", na="Franco", nb="División Azul", fondo="nieve")],
              [L("Hubo un acuerdo secreto. Franco prometió entrar en la guerra, pero sin poner fecha.", ["secreto.", "prometió", "sin", "fecha."], card=title("Una promesa secreta y sin fecha", "Fuentes: El Orden Mundial · Wikipedia", "1940")),
               L("Y nunca entró. Eso sí, mandó voluntarios a luchar contra los rusos: la División Azul.", ["nunca", "voluntarios", "Azul."])],
              [who("franco_1940", at("sec1", "Franco"), "Francisco Franco", "Dictador de España", "der", "explica")]),
        story("q", "Hendaya", [-1.7, 43.4, 3800], ["es", "fr"], [pin(HEN, "HENDAYA")],
              [sc("anden", "Estación de Hendaya", a="franco_1940", b="adolf_hitler")],
              [L("¿Fue listo Franco o tuvo suerte? Los historiadores aún discuten. Te leo en comentarios.", ["listo", "suerte?", "comentarios."], card=title("¿Listo o con suerte?", "Fuente: Preston (LSE)"))], drift=(0, 0, .92)),
    ],
    "post": "🚂 23 de octubre de 1940: Franco y Hitler se ven en la estación de Hendaya.\n\n• Hitler quería a España en la guerra\n• Franco pidió Gibraltar, el Marruecos francés, comida, gasolina y armas\n• Hubo un acuerdo secreto, pero sin fecha\n• España no entró en la guerra, aunque envió la División Azul\n\n¿Fue listo o tuvo suerte? 👇\n\nFuentes: Paul Preston (LSE), Armada Española, El Orden Mundial. Caricaturas y animaciones: G24, con fin informativo. Foto (Wikimedia Commons): @CRED@.\n#historia #franco #hendaya #segundaguerramundial #españa #g24",
}
