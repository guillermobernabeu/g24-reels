# «La guerra del whisky»: Canadá, Dinamarca y la isla de Hans
# Fuentes (25-12-2026, por el buscador): Euronews, National Geographic, The Drinks Business, Wikipedia
#  1984: bandera y whisky canadienses; el ministro danés pone la suya con una botella y la nota «Bienvenidos a la isla danesa»; 14-6-2022: se la reparten
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

HAN = [-66.46, 80.83]
GUION = {
    "name": "extra_whisky",
    "cover_text": ["CANADÁ Y DINAMARCA", "LA GUERRA", "DEL WHISKY"],
    "cover_cast": [{"who": "militar_ca", "x": 310, "gest": "brazos"}, {"who": "militar_dk", "x": 770, "gest": "saluda"}],
    "hook": {"cam": [-62, 72, 2400], "drift": [0, 0, 1.12], "countries": ["ca", "gl"], "pins": [pin(HAN, "ISLA DE HANS", 0.4)],
             "media": [sc("hans", "La isla de Hans", cambia=1.6)],
             "lines": [L("Canadá y Dinamarca se pelearon casi cuarenta años por una piedra. A botellazos. Pero de los buenos.", ["Canadá", "Dinamarca", "40", "piedra.", "botellazos."], "Canadá y Dinamarca se pelearon casi 40 años por una piedra. A botellazos. Pero de los buenos.")]},
    "stories": [
        story("isl", "Isla de Hans", [-62, 77, 3460], ["ca", "gl"], [pin(HAN, "ISLA DE HANS")],
              [sc("hans", "Una roca en el Ártico", text="No vive nadie")],
              [L("La isla de Hans mide poco más de un kilómetro, y está justo entre Canadá y Groenlandia, que es de Dinamarca.", ["Hans", "1", "Canadá", "Groenlandia,", "Dinamarca."], "La isla de Hans mide poco más de 1 kilómetro, y está justo entre Canadá y Groenlandia, que es de Dinamarca.",
                 title("Una roca justo en medio", "Fuentes: National Geographic · Euronews", "ÁRTICO"))]),
        story("bot", "Isla de Hans", [-64, 78, 3910], ["ca", "gl"], [pin(HAN, "ISLA DE HANS")],
              [sc("hans", "Canadá deja whisky"), sc("hans", "Dinamarca deja licor", at("bot2"), cambia=0.5), sc("duo", "Los dos bandos", at("bot3"), a="militar_ca", b="militar_dk", na="Canadá", nb="Dinamarca", fondo="nieve")],
              [L("En mil novecientos ochenta y cuatro, los canadienses pusieron su bandera y dejaron una botella de whisky.", ["1984,", "canadienses", "bandera", "whisky."], "En 1984, los canadienses pusieron su bandera y dejaron una botella de whisky.", title("Una botella por cada bandera", "Fuentes: National Geographic · Wikipedia", "1984")),
               L("Luego fue un ministro danés. Cambió la bandera, dejó su botella y una nota. Bienvenidos a la isla danesa.", ["ministro", "danés.", "botella", "nota.", "danesa."]),
               L("Y así durante años, por turnos.", ["años,", "turnos."])],
              [who("militar_ca", at("bot1", "canadienses"), "Los canadienses", "Isla de Hans", "der", "saluda", at("bot2")), who("embajador_dk", at("bot2", "ministro"), "El ministro danés", "Isla de Hans", "der", "explica", at("bot3"))]),
        story("paz", "Isla de Hans", [-62, 76, 3330], ["ca", "gl"], [pin(HAN, "ISLA DE HANS")],
              [sc("hans", "Mitad y mitad", mitad=True, text="14 de junio de 2022")],
              [L("En dos mil veintidós lo arreglaron. Media isla para cada uno. Y ahora Canadá tiene frontera por tierra con Dinamarca.", ["2022", "Media", "frontera", "Dinamarca."], "En 2022 lo arreglaron. Media isla para cada uno. Y ahora Canadá tiene frontera por tierra con Dinamarca.", title("Media isla para cada uno", "Fuentes: Euronews · The Drinks Business", "14 JUN 2022"))]),
        story("q", "Isla de Hans", [-72, 72, 2400], ["ca", "gl"], [pin(HAN, "ISLA DE HANS")],
              [sc("duo", "Los dos bandos", a="militar_ca", b="militar_dk", na="Canadá", nb="Dinamarca", fondo="nieve")],
              [L("¿Qué botella dejaría España? Te leo en comentarios.", ["botella", "España?", "comentarios."], card=title("¿Qué botella dejaría España?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🥃 Canadá y Dinamarca se pelearon casi 40 años por una piedra. A base de botellas.\n\n• La isla de Hans está entre Canadá y Groenlandia y no vive nadie\n• En 1984, los canadienses dejaron su bandera y una botella de whisky\n• Un ministro danés la cambió por la suya, con otra botella y una nota: «Bienvenidos a la isla danesa»\n• En 2022 se la repartieron: media para cada uno\n\n¿Qué botella dejaría España? 👇\n\nFuentes: National Geographic, Euronews, The Drinks Business. Animaciones: G24.\n#canada #dinamarca #groenlandia #curiosidades #g24",
}
