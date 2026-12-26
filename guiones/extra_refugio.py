# «El refugio que cambió de país sin moverse»
# Fuentes (26-12-2026, por el buscador): AFP (phys.org, Inquirer), Euronews, Swissinfo, CBS News
#  Testa Grigia, Rifugio Guide del Cervino; la frontera sigue la divisoria de aguas; el glaciar Teódulo mengua; dos tercios del refugio en terreno suizo; negociación 2018-2021; acuerdo de la comisión en 2023; Suiza lo aprueba en 2024
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

TES = [7.71, 45.93]
G = "granjero_it"
GUION = {
    "name": "extra_refugio",
    "cover_text": ["ITALIA Y SUIZA", "CAMBIÓ DE PAÍS", "SIN MOVERSE"],
    "cover_cast": [{"who": G, "x": 540, "gest": "duda"}],
    "hook": {"cam": [9, 45, 2200], "drift": [0, 0, 1.12], "countries": ["it", "ch"], "pins": [pin(TES, "TESTA GRIGIA", 0.3)],
             "media": [sc("refugio74", "Un refugio en los Alpes", mueve=1)],
             "lines": [L("Este refugio era italiano. Sin moverse del sitio, medio edificio acabó en Suiza.", ["refugio", "italiano.", "moverse", "Suiza."])]},
    "stories": [
        story("que", "Italia y Suiza", [9, 45, 2500], ["it", "ch"], [pin(TES, "TESTA GRIGIA")],
              [sc("refugio74", "La frontera", text="Manda el agua")],
              [L("En los Alpes, la frontera la marca el agua. Si el deshielo cae a un lado, es Italia. Si cae al otro, es Suiza.", ["frontera", "agua.", "Italia.", "Suiza."], card=title("La frontera es el agua", "Fuente: Swissinfo", "LOS ALPES"))]),
        story("der", "Italia y Suiza", [9, 45, 2500], ["it", "ch"], [pin(TES, "TESTA GRIGIA")],
              [sc("refugio74", "El glaciar se derrite", mueve=1, text="La raya se corre")],
              [L("Pero el glaciar se derrite, y la raya se ha ido moviendo.", ["glaciar", "derrite,", "raya", "moviendo."], card=title("El hielo se encoge", "Fuente: Euronews", "GLACIAR DEL TEÓDULO")),
               L("Pasó por debajo del refugio, y dos tercios quedaron en suelo suizo.", ["refugio,", "dos", "tercios", "suizo."])]),
        story("neg", "Italia y Suiza", [9, 45, 2500], ["it", "ch"], [pin(TES, "TESTA GRIGIA")],
              [sc("pergamino", "Comisión de fronteras", titulo="NUEVA FRONTERA", sub="Italia y Suiza", flags=["it", "ch"], sello="ACUERDO", sello_t=1.6)],
              [L("Los dos países tardaron años en ponerse de acuerdo para dibujarla otra vez.", ["países", "años", "acuerdo", "otra", "vez."], card=title("A dibujarla otra vez", "Fuente: CBS News", "2018 – 2023"))]),
        story("q", "Italia y Suiza", [9, 45, 2200], ["it", "ch"], [pin(TES, "TESTA GRIGIA")],
              [sc("refugio74", "¿Pizza o fondue?", mueve=1)],
              [L("¿Tú qué preferirías, dormir en Italia o en Suiza? Te leo en comentarios.", ["Italia", "Suiza?", "comentarios."], card=title("¿Italia o Suiza?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🏔️ Este refugio era italiano. Sin moverse del sitio, medio edificio acabó en Suiza.\n\n• Es el refugio Guide del Cervino, en Testa Grigia, entre Zermatt y Cervinia\n• La frontera sigue la línea que separa hacia dónde cae el agua del deshielo\n• El glaciar del Teódulo mengua y esa línea se ha movido\n• Dos tercios del edificio quedaron en suelo suizo\n• Las negociaciones empezaron en 2018 y la comisión conjunta pactó el cambio en 2023\n\n¿Dormirías en Italia o en Suiza? 👇\n\nFuentes: Swissinfo, Euronews, CBS News, AFP. Caricaturas y animaciones: G24.\n#suiza #italia #alpes #fronteras #g24",
}
