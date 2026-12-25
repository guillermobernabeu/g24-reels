# «La frontera cerrada desde 1994»: Marruecos y Argelia
# Fuentes (25-12-2026, por el buscador): Arab News (AFP), Africanews, El Faro de Melilla (EFE), Assahifa, Bladi
#  1994: atentado en un hotel de Marrakech, Marruecos acusa y pone visado, Argelia cierra; 2021: Argelia rompe relaciones; en 2026 solo se abre para casos puntuales
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

RAB, ARG, OUJ, MAR = [-6.84, 34.02], [3.06, 36.75], [-1.91, 34.68], [-7.99, 31.63]
G = "gendarme_ma"
GUION = {
    "name": "extra_argelia",
    "cover_text": ["MARRUECOS Y ARGELIA", "LA FRONTERA", "CERRADA DESDE 1994"],
    "cover_cast": [{"who": G, "x": 540, "gest": "explica"}],
    "hook": {"cam": [-1, 31, 1700], "drift": [0, 0, 1.12], "countries": ["ma", "dz"], "pins": [pin(RAB, "RABAT", 0.3), pin(ARG, "ARGEL", 0.5)],
             "media": [sc("nicosia", "Sin paso", a="ma", b="dz")],
             "lines": [L("Marruecos y Argelia son vecinos, y llevan más de treinta años con la frontera cerrada.", ["Marruecos", "Argelia", "vecinos,", "30", "frontera", "cerrada."], "Marruecos y Argelia son vecinos, y llevan más de 30 años con la frontera cerrada.")]},
    "stories": [
        story("por", "Marrakech, 1994", [-2, 31, 1900], ["ma", "dz"], [pin(MAR, "MARRAKECH"), pin(ARG, "ARGEL", 0.4)],
              [sc("periodico", "Agosto de 1994", titulo="ATENTADO EN MARRAKECH", sello="1994", tachar=False), sc("garita", "Un portazo", at("por2"), a="ma", b="dz", who=G, who2="soldado_es", na="Marruecos", nb="Argelia")],
              [L("En mil novecientos noventa y cuatro hubo un atentado en Marrakech, y Marruecos señaló a Argelia.", ["1994", "atentado", "Marrakech,", "Argelia."], "En 1994 hubo un atentado en Marrakech, y Marruecos señaló a Argelia.", card=title("Un atentado y un portazo", "Fuentes: Arab News · AFP", "1994")),
               L("Empezó a pedirles visado. Y Argelia contestó cerrando la frontera.", ["visado.", "Argelia", "cerrando"])]),
        story("fam", "Oujda, Marruecos", [-1, 32.4, 2900], ["ma", "dz"], [pin(OUJ, "OUJDA")],
              [sc("nicosia", "A pocos kilómetros", a="ma", b="dz", text="Familias partidas"), sc("lista", "Para verse", at("fam2"), who="conductora", titulo="PARA VERSE", filas=[["No hay paso", .5], ["Ni vuelos directos", 1.3], ["Un rodeo enorme", 2.2]])],
              [L("Hay hermanos que viven a pocos kilómetros y llevan media vida sin verse.", ["hermanos", "kilómetros", "vida", "verse."], card=title("Familias a los dos lados", "Fuentes: Arab News · El Faro de Melilla", "OUJDA")),
               L("Para visitar al vecino, hay que dar la vuelta por otro país.", ["vecino,", "vuelta", "otro", "país."])]),
        story("hoy", "Magreb", [-1, 31, 2000], ["ma", "dz"], [pin(RAB, "RABAT"), pin(ARG, "ARGEL", 0.3)],
              [sc("pergamino", "Ni se hablan", titulo="RELACIONES ROTAS", sub="Argelia, 2021", flags=["dz", "ma"], sellos=[{"text": "ROTAS", "t": 1.8}]), sc("nicosia", "Solo casos contados", at("hoy2"), a="ma", b="dz")],
              [L("En dos mil veintiuno, Argelia rompió relaciones del todo.", ["2021,", "Argelia", "rompió"], "En 2021, Argelia rompió relaciones del todo.", card=title("Cada vez más lejos", "Fuentes: Bladi · Assahifa", "2021 – 2026")),
               L("Hoy solo abren un rato, para devolver a migrantes. Y vuelven a cerrar.", ["rato,", "migrantes.", "cerrar."])]),
        story("q", "Magreb", [-1, 31, 1700], ["ma", "dz"], [pin(OUJ, "LA FRONTERA")],
              [sc("nicosia", "Sin paso", a="ma", b="dz")],
              [L("¿Crees que la abrirán algún día? Te leo en comentarios.", ["abrirán", "día?", "comentarios."], card=title("¿La abrirán algún día?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🇲🇦🇩🇿 Marruecos y Argelia son vecinos, y llevan más de 30 años con la frontera cerrada.\n\n• En 1994 hubo un atentado en Marrakech, Marruecos señaló a Argelia y le pidió visado\n• Argelia contestó cerrando la frontera\n• Hay hermanos que viven a pocos kilómetros y llevan media vida sin verse\n• En 2021, Argelia rompió relaciones del todo\n\n¿Crees que la abrirán algún día? 👇\n\nFuentes: Arab News (AFP), El Faro de Melilla, Bladi, Assahifa. Animaciones: G24.\n#marruecos #argelia #fronteras #geopolitica #g24",
}
