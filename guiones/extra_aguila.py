# «El águila que siguió hasta 1981»
# Fuentes (26-12-2026, por el buscador): BOE (Ley 33/1981), Real Academia Matritense de Heráldica, La Moncloa
#  escudo con el águila de San Juan desde 1938, versión retocada en 1977 con Suárez; la Constitución no regula el escudo; Ley 33/1981 de 5 de octubre; tres años para cambiarlo; el águila viene de los Reyes Católicos
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

MAD = [-3.7, 40.4]
S, I = "adolfo_suarez", "isabel_catolica"
GUION = {
    "name": "extra_aguila",
    "cover_text": ["ESPAÑA, 1978", "LA CONSTITUCIÓN", "SALIÓ CON EL ÁGUILA"],
    "cover_cast": [{"who": S, "x": 540, "gest": "duda"}],
    "hook": {"cam": [-3.7, 40, 2000], "drift": [0, 0, 1.12], "countries": ["es"], "pins": [pin(MAD, "MADRID", 0.3)],
             "media": [sc("aguila75", "Diciembre de 1978")],
             "lines": [L("La Constitución se firmó con el águila en la portada. Y Franco llevaba tres años muerto.", ["Constitución", "águila", "portada.", "Franco", "tres"])]},
    "stories": [
        story("que", "España", [-3.7, 40, 2900], ["es"], [pin(MAD, "MADRID")],
              [sc("atril", "Isabel la Católica", who=I, fondo="es")],
              [L("Aquel escudo lo puso Franco en plena guerra. Aunque el águila la usaba ya Isabel la Católica.", ["escudo", "Franco", "águila", "Isabel", "Católica."], card=title("El águila de San Juan", "Fuente: Academia de Heráldica", "DESDE 1938"))]),
        story("sig", "España", [-3.7, 40, 2900], ["es"], [pin(MAD, "MADRID")],
              [sc("lista", "La Transición", who=S, titulo="CAMBIÓ TODO", filas=[["Hay elecciones", .3], ["Hay Constitución", 1.2], ["¿Y el escudo?", 2.2]])],
              [L("Con la democracia cambió casi todo. Pero la Constitución no decía nada del escudo, y ahí siguió.", ["democracia", "Constitución", "nada", "escudo,", "siguió."], card=title("Nadie lo cambió", "Fuente: La Moncloa", "1977 – 1981"))]),
        story("fin", "España", [-3.7, 40, 2900], ["es"], [pin(MAD, "MADRID")],
              [sc("aguila75", "Octubre de 1981", vuela=1.6, text="Escudo nuevo")],
              [L("El de ahora llegó en mil novecientos ochenta y uno, con una ley. Y dieron tres años para cambiarlo en todas partes.", ["1981,", "ley.", "tres", "años", "cambiarlo"], "El de ahora llegó en 1981, con una ley. Y dieron tres años para cambiarlo en todas partes.", card=title("Por fin, el actual", "Fuente: BOE", "LEY 33/1981"))]),
        story("q", "España", [-3.7, 40, 2200], ["es"], [pin(MAD, "MADRID")],
              [sc("aguila75", "¿Lo sabías?", vuela=2)],
              [L("¿Sabías que tardaron tanto? Te leo en comentarios.", ["tardaron", "tanto?", "comentarios."], card=title("¿Lo sabías?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🦅 La Constitución se firmó con el águila en la portada. Y Franco llevaba tres años muerto.\n\n• Franco adoptó ese escudo en 1938, en plena guerra\n• El águila de San Juan ya la usaba Isabel la Católica\n• En 1977 el Gobierno de Suárez lo retocó, pero mantuvo el águila\n• La Constitución describe la bandera, pero no el escudo\n• El actual llegó con la Ley 33/1981, de 5 de octubre, que dio tres años para cambiarlo\n\n¿Lo sabías? 👇\n\nFuentes: BOE, La Moncloa, Real Academia Matritense de Heráldica. Caricaturas y animaciones: G24.\n#constitucion #transicion #escudo #historiadeespaña #g24",
}
