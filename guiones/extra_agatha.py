# «La reina del misterio se escondió en Tenerife»: Agatha Christie, 1927
# Fuentes (26-12-2026, por el buscador): Universidad de La Laguna (RIULL), Lecturalia, Vozpópuli, eTenerife Holidays
#  Desaparición en dic-1926 (10-11 días según la fuente); Hotel Taoro, Puerto de la Cruz, febrero de 1927; «El enigmático señor Quin», con un relato ambientado allí
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

PC = [-16.55, 28.41]
A = "agatha_christie"
GUION = {
    "name": "extra_agatha",
    "cover_text": ["TENERIFE, 1927", "AGATHA CHRISTIE", "HUYÓ A CANARIAS"],
    "cover_cast": [{"who": A, "x": 540, "gest": "duda"}],
    "hook": {"cam": [-14, 31, 2100], "drift": [0, 0, 1.12], "countries": ["es"], "pins": [pin(PC, "TENERIFE", 0.3)],
             "media": [sc("teide100", "Puerto de la Cruz, 1927")],
             "lines": [L("Agatha Christie desapareció once días. Y dos meses después apareció en Tenerife.", ["Agatha", "Christie", "desapareció", "Tenerife."])]},
    "stories": [
        story("que", "Inglaterra", [-3, 50, 1900], ["gb"], [pin([-0.5, 51.3], "INGLATERRA")],
              [sc("periodico", "Diciembre de 1926", titulo="¿DÓNDE ESTÁ AGATHA?", tachar=0, sello="1926", sello_t=1.0), sc("atril", "Agatha Christie", at("que2"), who=A, fondo="liso")],
              [L("Era diciembre de mil novecientos veintiséis. La buscó media Inglaterra, y la hallaron en un hotel.", ["1926.", "media", "Inglaterra,", "hotel."], "Era diciembre de 1926. La buscó media Inglaterra, y la hallaron en un hotel.", card=title("La desaparición", "Fuente: Vozpópuli", "DICIEMBRE DE 1926")),
               L("Había muerto su madre, y su marido la dejaba.", ["madre,", "marido"])]),
        story("ten", "Tenerife", [-15.5, 29, 2900], ["es"], [pin(PC, "PUERTO DE LA CRUZ")],
              [sc("teide100", "El hotel", text="Febrero de 1927")],
              [L("Para recuperarse se fue a Canarias, al Puerto de la Cruz. Y allí se puso a escribir.", ["Canarias,", "Puerto", "Cruz.", "escribir."], card=title("Un hotel en el Puerto", "Fuente: Universidad de La Laguna", "FEBRERO DE 1927"))]),
        story("lib", "Tenerife", [-15.5, 29, 2900], ["es"], [pin(PC, "PUERTO DE LA CRUZ")],
              [sc("maquina100", "El libro", lineas=["El enigmático", "señor Quin", "«El hombre del mar»"])],
              [L("Terminó un libro, El enigmático señor Quin. Y uno de los cuentos pasa en una casa del pueblo.", ["enigmático", "señor", "Quin.", "cuentos", "pueblo."], card=title("Un cuento canario", "Fuentes: ULL · Lecturalia", "«EL HOMBRE DEL MAR»"))]),
        story("q", "Tenerife", [-14, 31, 2100], ["es"], [pin(PC, "TENERIFE")],
              [sc("teide100", "¿Tu favorita?")],
              [L("¿Cuál es tu novela favorita de Agatha? Te leo en comentarios.", ["novela", "favorita", "Agatha?", "comentarios."], card=title("¿Cuál es tu favorita?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🔎 Agatha Christie desapareció once días. Y dos meses después apareció en Tenerife.\n\n• En diciembre de 1926 la buscó media Inglaterra, hasta que la encontraron en un hotel\n• En febrero de 1927 viajó a Canarias y se alojó en el Hotel Taoro, en el Puerto de la Cruz\n• Allí trabajó en «El enigmático señor Quin»\n• Uno de sus relatos está inspirado en la finca de La Paz, en el mismo municipio\n\n¿Cuál es tu novela favorita? 👇\n\nFuentes: Universidad de La Laguna, Lecturalia, Vozpópuli. Caricaturas y animaciones: G24.\n#agathachristie #tenerife #canarias #libros #g24",
}
