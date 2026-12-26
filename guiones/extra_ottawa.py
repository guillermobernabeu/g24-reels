# «La habitación que dejó de ser Canadá»
# Fuentes (26-12-2026, por el buscador): The Ottawa Hospital, CTV News, National Post
#  Margriet nace el 19-1-1943 en el Civic Hospital de Ottawa; Canadá declara la maternidad extraterritorial para que solo sea neerlandesa; 100.000 bulbos; tulipanes cada año
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

OTT = [-75.72, 45.39]
J = "juliana"
GUION = {
    "name": "extra_ottawa",
    "cover_text": ["OTTAWA, 1943", "UNA HABITACIÓN", "DEJÓ DE SER CANADÁ"],
    "cover_cast": [{"who": J, "x": 540, "gest": "saluda"}],
    "hook": {"cam": [-80, 45, 1500], "drift": [0, 0, 1.12], "countries": ["ca"], "pins": [pin(OTT, "OTTAWA", 0.3)],
             "media": [sc("cuna77", "Ottawa, 1943", raya=1)],
             "lines": [L("Canadá dejó de mandar en una habitación de hospital, para que naciera una princesa.", ["Canadá", "habitación", "hospital,", "naciera", "princesa."])]},
    "stories": [
        story("que", "Canadá", [-80, 45, 1700], ["ca"], [pin(OTT, "OTTAWA")],
              [sc("atril", "Juliana, la heredera", who=J, fondo="nl")],
              [L("Los nazis habían invadido Holanda. La heredera, Juliana, se refugió en Canadá, y se quedó embarazada.", ["nazis", "Holanda.", "Juliana,", "Canadá,", "embarazada."], card=title("Refugiada en Canadá", "Fuente: The Ottawa Hospital", "DESDE 1940"))]),
        story("pro", "Canadá", [-80, 45, 1700], ["ca"], [pin(OTT, "OTTAWA")],
              [sc("cuna77", "¿Canadiense u holandesa?"), sc("cuna77", "La solución", at("pro2"), raya=1, text="Aquí no manda Canadá")],
              [L("Si el bebé nacía allí, sería canadiense. La querían solo holandesa.", ["bebé", "canadiense.", "holandesa."], card=title("Un problema de papeles", "Fuente: CTV News", "ENERO DE 1943")),
               L("Así que Canadá decretó que la maternidad, por un tiempo, no era suya.", ["Canadá", "maternidad,", "tiempo,", "no", "suya."])]),
        story("tul", "Canadá", [-80, 45, 1700], ["ca"], [pin(OTT, "OTTAWA")],
              [sc("cuna77", "La princesa Margriet", tulipanes=1, text="100.000 tulipanes")],
              [L("Nació Margriet. Y al acabar la guerra, Holanda dio las gracias con cien mil bulbos de tulipán. Sigue mandando flores cada año.", ["Margriet.", "gracias", "100.000", "tulipán.", "año."], "Nació Margriet. Y al acabar la guerra, Holanda dio las gracias con 100.000 bulbos de tulipán. Sigue mandando flores cada año.", card=title("Gracias, con flores", "Fuente: The Ottawa Hospital", "CADA AÑO"))]),
        story("q", "Canadá", [-80, 45, 1500], ["ca"], [pin(OTT, "OTTAWA")],
              [sc("cuna77", "¿Lo sabías?", tulipanes=1)],
              [L("¿Conocías esta historia? Te leo en comentarios.", ["historia?", "comentarios."], card=title("¿La conocías?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🌷 Canadá dejó de mandar en una habitación de hospital para que naciera una princesa.\n\n• La familia real neerlandesa se refugió en Ottawa durante la ocupación nazi\n• Si la niña nacía en suelo canadiense, tendría también esa nacionalidad\n• Canadá declaró temporalmente la maternidad fuera de su jurisdicción\n• La princesa Margriet nació el 19 de enero de 1943\n• Países Bajos lo agradeció con 100.000 bulbos, y todavía envía tulipanes cada año\n\n¿Conocías esta historia? 👇\n\nFuentes: The Ottawa Hospital, CTV News, National Post. Caricaturas y animaciones: G24.\n#canada #holanda #tulipanes #curiosidades #g24",
}
