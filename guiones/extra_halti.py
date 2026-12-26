# «El país que quiso regalar una montaña»: Halti, entre Noruega y Finlandia
# Fuentes (26-12-2026, por el buscador): Gobierno de Noruega (carta del 14-10-2016), Eye on the Arctic, The Local, Smithsonian, IBTimes
#  Idea de Bjørn Geirr Harsson; mover la frontera unos 30-40 m; centenario de Finlandia en 2017; Solberg dijo que no, por la Constitución
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

HA = [21.27, 69.31]
E = "erna_solberg"
GUION = {
    "name": "extra_halti",
    "cover_text": ["NORUEGA, 2016", "UNA MONTAÑA", "DE REGALO"],
    "cover_cast": [{"who": E, "x": 540, "gest": "duda"}],
    "hook": {"cam": [20, 63, 1700], "drift": [0, 0, 1.12], "countries": ["no", "fi"], "pins": [pin(HA, "HALTI", 0.3)],
             "media": [sc("monte102", "El monte Halti", lazo=True)],
             "lines": [L("Un país quiso regalarle a su vecino una montaña por su cumpleaños.", ["país", "regalarle", "montaña", "cumpleaños."])]},
    "stories": [
        story("que", "Halti", [20, 63, 1800], ["no", "fi"], [pin(HA, "HALTI")],
              [sc("monte102", "La frontera, hoy", text="La cumbre está en Noruega")],
              [L("Finlandia cumplía cien años en dos mil diecisiete. Su punto más alto está en una ladera, y la cumbre es de Noruega.", ["Finlandia", "100", "2017.", "ladera,", "cumbre", "Noruega."], "Finlandia cumplía 100 años en 2017. Su punto más alto está en una ladera, y la cumbre es de Noruega.", card=title("La cumbre se quedó fuera", "Fuente: Smithsonian", "MONTE HALTI"))]),
        story("ide", "Halti", [20, 63, 1800], ["no", "fi"], [pin(HA, "HALTI")],
              [sc("monte102", "La idea del regalo", mueve=True, lazo=True, text="Unos 40 metros")],
              [L("Un noruego jubilado tuvo una idea: mover la frontera unos cuarenta metros y regalarles la cima.", ["jubilado", "idea:", "frontera", "40", "metros", "cima."], "Un noruego jubilado tuvo una idea: mover la frontera unos 40 metros y regalarles la cima.", card=title("Mover la frontera", "Fuente: IBTimes", "LA IDEA"))]),
        story("fin", "Oslo", [16, 62, 1800], ["no", "fi"], [pin([10.75, 59.91], "OSLO")],
              [sc("atril", "Erna Solberg", who=E, fondo="no")],
              [L("Pero la primera ministra dijo que no. La Constitución noruega no deja dar ni un trozo del país.", ["primera", "ministra", "no.", "Constitución", "trozo"], card=title("Noruega dice que no", "Fuente: Gobierno de Noruega", "OCTUBRE DE 2016"))]),
        story("q", "Halti", [20, 63, 1700], ["no", "fi"], [pin(HA, "HALTI")],
              [sc("monte102", "¿La regalarías?", lazo=True)],
              [L("¿Tú la habrías regalado? Te leo en comentarios.", ["regalado?", "comentarios."], card=title("¿Tú la regalarías?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🎁 Un país quiso regalarle a su vecino una montaña por su cumpleaños.\n\n• El punto más alto de Finlandia está en la ladera del Halti, pero la cumbre queda en Noruega\n• Un geodesta noruego jubilado propuso mover la frontera unos 40 metros por los 100 años de Finlandia\n• En octubre de 2016 la primera ministra, Erna Solberg, lo descartó por los problemas legales: la Constitución dice que el reino es indivisible\n\n¿Tú la habrías regalado? 👇\n\nFuentes: Gobierno de Noruega, Eye on the Arctic, Smithsonian, IBTimes. Caricaturas y animaciones: G24.\n#noruega #finlandia #fronteras #geografia #g24",
}
