# «A la cárcel por una dedicatoria»
# Fuentes (26-12-2026, por el buscador): Lecturalia, Vozpópuli, Out of the Wings, Artcena
#  Fernando Arrabal; 21-7-1967, hotel de La Manga (Murcia), a la una de la madrugada; dedicatoria considerada blasfema; Carabanchel; le apoyan Beckett, Cela, Octavio Paz, Arthur Miller; liberado
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

MUR, MAD = [-0.73, 37.65], [-3.74, 40.38]
A, G = "fernando_arrabal", "guardia_civil"
GUION = {
    "name": "extra_arrabal",
    "cover_text": ["ESPAÑA, 1967", "A LA CÁRCEL", "POR UNA DEDICATORIA"],
    "cover_cast": [{"who": A, "x": 540, "gest": "duda"}],
    "hook": {"cam": [-3, 39.5, 2000], "drift": [0, 0, 1.12], "countries": ["es"], "pins": [pin(MUR, "LA MANGA", 0.3)],
             "media": [sc("firma77", "Verano de 1967", tacha=2.4)],
             "lines": [L("A este escritor lo metieron en la cárcel por lo que puso al firmar un libro.", ["escritor", "cárcel", "firmar", "libro."])]},
    "stories": [
        story("que", "España", [-3, 39.5, 2900], ["es"], [pin(MUR, "LA MANGA")],
              [sc("atril", "Fernando Arrabal", who=A, fondo="liso"), sc("firma77", "La dedicatoria", at("que2"), tacha=2.2, text="Blasfemia, dijeron")],
              [L("Era Fernando Arrabal. Vivía en París y volvió de visita a España.", ["Fernando", "Arrabal.", "París", "España."], card=title("De visita en España", "Fuente: Out of the Wings", "FERNANDO ARRABAL")),
               L("Un lector le pidió una firma, y él escribió una burrada contra Dios y la patria.", ["firma,", "burrada", "Dios", "patria."])]),
        story("det", "España", [-3, 39.5, 2900], ["es"], [pin(MUR, "LA MANGA")],
              [sc("duo", "La una de la madrugada", a=G, b=A, na="Policía", nb="Arrabal")],
              [L("Media docena de policías lo sacó de su hotel, a la una de la madrugada.", ["policías", "hotel,", "una", "madrugada."], card=title("De madrugada", "Fuente: Lecturalia", "21 DE JULIO DE 1967"))]),
        story("apo", "España", [-3, 39.5, 2900], ["es"], [pin(MAD, "MADRID")],
              [sc("lista", "Cartas desde fuera", who=A, titulo="LE APOYAN", filas=[["Samuel Beckett", .4], ["Arthur Miller", 1.2], ["Octavio Paz", 2.0]])],
              [L("El lío dio la vuelta al mundo. Escritores famosos pidieron que lo soltaran, y al final salió libre.", ["mundo.", "Escritores", "famosos", "soltaran,", "libre."], card=title("El mundo escribe", "Fuente: Lecturalia", "EL JUICIO"))]),
        story("q", "España", [-3, 39.5, 2200], ["es"], [pin(MAD, "MADRID")],
              [sc("firma77", "¿Lo sabías?", tacha=1.6)],
              [L("¿Conocías esta historia? Te leo en comentarios.", ["historia?", "comentarios."], card=title("¿La conocías?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🖊️ A este escritor lo metieron en la cárcel por lo que puso al firmar un libro.\n\n• Fernando Arrabal, dramaturgo, vivía en París y visitó España en el verano de 1967\n• Una dedicatoria se consideró blasfema e insultante para la patria\n• Lo detuvieron el 21 de julio, de madrugada, en un hotel de La Manga\n• Beckett, Arthur Miller, Octavio Paz o Cela salieron en su defensa\n• Acabó en libertad\n\n¿Conocías esta historia? 👇\n\nFuentes: Lecturalia, Out of the Wings, Artcena. Caricaturas y animaciones: G24.\n#arrabal #censura #franco #historiadeespaña #g24",
}
