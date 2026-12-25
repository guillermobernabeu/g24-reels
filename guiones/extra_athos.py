# «El sitio de Europa donde no entran mujeres»: Monte Athos
# Fuentes (25-12-2026, por el buscador): Universidad de Módena (Giulia Kakavas), Atlas Obscura, Slate
#  región autónoma de Grecia (art. 105 de la Constitución); 20 monasterios; tampoco hembras de animales, salvo aves; permiso propio («diamonitirion»), con calendario juliano; sigue vigente
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

ATH, ATE = [24.33, 40.16], [23.73, 37.98]
M, C = "monje", "conductora"
GUION = {
    "name": "extra_athos",
    "cover_text": ["MONTE ATHOS, GRECIA", "PROHIBIDO", "ENTRAR MUJERES"],
    "cover_cast": [{"who": M, "x": 300, "gest": "explica"}, {"who": C, "x": 780, "gest": "brazos"}],
    "hook": {"cam": [23.5, 37.8, 2700], "drift": [0, 0, 1.12], "countries": ["gr"], "pins": [pin(ATH, "MONTE ATHOS", 0.3)],
             "media": [sc("athos", "Monte Athos", stop=True)],
             "lines": [L("Hay un sitio en la Unión Europea donde las mujeres no pueden entrar. Ninguna.", ["Unión", "Europea", "mujeres", "Ninguna."])]},
    "stories": [
        story("mon", "Monte Athos", [23.8, 38.4, 3700], ["gr"], [pin(ATH, "MONTE ATHOS"), pin(ATE, "ATENAS", 0.5)],
              [sc("athos", "Al norte de Grecia"), sc("atril", "Los que mandan", at("mon2"), who=M, fondo="gr")],
              [L("Es el Monte Athos, en Grecia: un trozo de costa con veinte monasterios.", ["Monte", "Athos,", "Grecia:", "20"], "Es el Monte Athos, en Grecia: un trozo de costa con 20 monasterios.", card=title("Un monte con 20 monasterios", "Fuente: Atlas Obscura", "MONTE ATHOS")),
               L("Es de Grecia, pero lo gobiernan los monjes, con sus propias normas.", ["Grecia,", "monjes,", "normas."], card=title("Mandan los monjes", "Fuente: Constitución de Grecia", "AUTÓNOMO"))]),
        story("nor", "Monte Athos", [23.8, 38.4, 3500], ["gr"], [pin(ATH, "MONTE ATHOS")],
              [sc("athos", "Desde el barco", who=C), sc("lista", "Tampoco animales", at("nor2"), who=M, titulo="NO ENTRAN", filas=[["Vacas", .5], ["Ovejas", 1.1], ["Gallinas: sí", 2.6]])],
              [L("Y llevan más de mil años sin dejar pasar a mujeres.", ["1.000", "años", "mujeres."], "Y llevan más de 1.000 años sin dejar pasar a mujeres.", card=title("Más de mil años así", "Fuente: Universidad de Módena", "LA NORMA")),
               L("Tampoco a los animales hembra, menos las aves.", ["animales", "hembra,", "aves."], card=title("Ni vacas, ni ovejas", "Fuente: Universidad de Módena", "LA NORMA"))]),
        story("per", "Monte Athos", [23.8, 38.4, 3300], ["gr"], [pin(ATH, "MONTE ATHOS")],
              [sc("pergamino", "El permiso", titulo="PERMISO DE ENTRADA", sub="Firmado por los monjes", flags=["gr"], sellos=[{"text": "SOLO HOMBRES", "t": 2.0}])],
              [L("Los hombres sí pueden ir, pero con un permiso especial, firmado por los monasterios.", ["hombres", "permiso", "monasterios."], card=title("Un permiso como un visado", "Fuente: Atlas Obscura", "PERMISO"))]),
        story("q", "Grecia", [23.5, 37.8, 2700], ["gr"], [pin(ATH, "MONTE ATHOS")],
              [sc("athos", "¿Tradición o discriminación?", stop=True)],
              [L("¿Tradición o discriminación? Te leo en comentarios.", ["Tradición", "discriminación?", "comentarios."], card=title("¿Tradición o discriminación?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "⛔ Hay un sitio en la Unión Europea donde las mujeres no pueden entrar. Ninguna.\n\n• Es el Monte Athos, en Grecia: 20 monasterios gobernados por monjes, con sus propias normas\n• Tampoco entran animales hembra, menos las aves\n• Los hombres necesitan un permiso firmado por los monasterios\n\n¿Tradición o discriminación? 👇\n\nFuentes: Universidad de Módena, Atlas Obscura. Caricaturas y animaciones: G24.\n#grecia #monteathos #europa #curiosidades #g24",
}
