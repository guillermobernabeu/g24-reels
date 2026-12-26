# «La frontera que es una raya de árboles cortados»
# Fuentes (26-12-2026, por el buscador): Wikipedia (International border vista), Atlas Obscura, Xataka
#  6 m de ancho; 2.171 km (DHS); mojones: más de 8.000; se desvían unos 90 m de media del paralelo 49; frontera total 8.891 km
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

MED = [-104.0, 49.0]
C = "conductora"
GUION = {
    "name": "extra_slash",
    "cover_text": ["CANADÁ – ESTADOS UNIDOS", "CORTAN ÁRBOLES", "PARA MARCAR LA FRONTERA"],
    "cover_cast": [{"who": C, "x": 540, "gest": "brazos"}],
    "hook": {"cam": [-100, 47, 760], "drift": [0, 0, 1.12], "countries": ["ca", "us"], "pins": [pin(MED, "LA RAYA", 0.3)],
             "media": [sc("slash64", "Desde el aire")],
             "lines": [L("Esta raya en el bosque no es una carretera. Es una frontera.", ["raya", "bosque", "carretera.", "frontera."])]},
    "stories": [
        story("que", "Norteamérica", [-100, 47, 800], ["ca", "us"], [pin(MED, "LA RAYA")],
              [sc("slash64", "Seis metros de ancho", text="Seis metros sin un árbol")],
              [L("Separa Canadá de Estados Unidos. Cortan los árboles, seis metros de ancho, para que se vea.", ["Canadá", "Estados", "Unidos.", "árboles,", "seis", "metros"], card=title("Una raya de seis metros", "Fuente: Atlas Obscura", "LLAMADA «EL TAJO»"))]),
        story("lar", "Norteamérica", [-100, 47, 800], ["ca", "us"], [pin(MED, "LA RAYA")],
              [sc("lista", "El tajo", who=C, titulo="LA RAYA", filas=[["Más de 2.000 km", .5], ["8.000 mojones", 2.6]])],
              [L("Mide más de dos mil kilómetros. Y hay ocho mil mojones puestos a mano.", ["2.000", "kilómetros.", "8.000", "mojones"], "Mide más de 2.000 kilómetros. Y hay 8.000 mojones puestos a mano.", card=title("Más de 2.000 km", "Fuente: Wikipedia", "HAY QUE PODARLA"))]),
        story("zig", "Norteamérica", [-100, 47, 800], ["ca", "us"], [pin(MED, "LA RAYA")],
              [sc("slash64", "¿Recta? No del todo", zig=1, text="Unos 90 metros de error"), sc("slash64", "Vista de cerca", at("zig2"), zig=1)],
              [L("Tenía que ser una línea recta. Pero la midieron en el siglo diecinueve, sin satélites.", ["recta.", "siglo", "XIX,", "satélites."], "Tenía que ser una línea recta. Pero la midieron en el siglo XIX, sin satélites.", card=title("Recta, pero torcida", "Fuente: Atlas Obscura", "EL PARALELO 49")),
               L("Así que va en zigzag. Se desvía unos noventa metros de media.", ["zigzag.", "90", "metros"], "Así que va en zigzag. Se desvía unos 90 metros de media.")]),
        story("q", "Norteamérica", [-100, 47, 760], ["ca", "us"], [pin(MED, "LA RAYA")],
              [sc("slash64", "¿Un pie en cada país?")],
              [L("¿Te harías la foto con un pie en cada país? Te leo en comentarios.", ["foto", "pie", "país?", "comentarios."], card=title("¿Un pie en cada lado?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🌲 Esta raya en el bosque no es una carretera. Es una frontera.\n\n• Canadá y Estados Unidos talan una franja de unos seis metros de ancho para que se vea la frontera\n• En total, la franja suma más de 2.000 kilómetros, y hay más de 8.000 mojones\n• Debía seguir en línea recta el paralelo 49, pero se midió en el siglo XIX. Se desvía unos 90 metros de media\n\n¿Te harías la foto? 👇\n\nFuentes: Atlas Obscura, Xataka, Wikipedia. Animaciones: G24.\n#canada #estadosunidos #fronteras #mapas #g24",
}
