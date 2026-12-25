# «Por qué movieron a Franco»: del Valle a Mingorrubio, 2019
# Fuentes (25-12-2026, por el buscador): El Independiente, The Objective, AP, BBC Mundo, Wikipedia (Valley of the Fallen)
#  enterrado el 23-11-1975; lo decidió el Gobierno interino con Juan Carlos y Arias Navarro, la familia dijo no tener preferencia; losa de 1.500 kg; el Supremo avaló el 24-9-2019; 24-10-2019, féretro a hombros de la familia y helicóptero a Mingorrubio (El Pardo); 63.061 € según el Gobierno
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

VAL, PAR = [-4.155, 40.642], [-3.79, 40.53]
GUION = {
    "name": "extra_exhumacion",
    "cover_text": ["24 DE OCTUBRE DE 2019", "FRANCO CAMBIA", "DE TUMBA"],
    "cover_cast": [{"who": "franco_mayor", "x": 310, "gest": "duda"}, {"who": "pedro_sanchez", "x": 770, "gest": "explica"}],
    "hook": {"cam": [-3.9, 40.4, 2600], "drift": [0, 0, 1.2], "countries": ["es"], "pins": [pin(VAL, "EL VALLE", 0.4)],
             "media": [sc("valle", "El Valle, 24 de octubre de 2019", heli=True)],
             "lines": [L("Franco pasó cuarenta y cuatro años en una tumba que, según dicen, él no eligió. Y salió de allí en helicóptero.", ["Franco", "44", "tumba", "helicóptero."], "Franco pasó 44 años en una tumba que, según dicen, él no eligió. Y salió de allí en helicóptero.")]},
    "stories": [
        story("ent", "Valle de los Caídos", [-4.1, 40.6, 4600], ["es"], [pin(VAL, "EL VALLE")],
              [sc("valle", "Valle de los Caídos", text="Noviembre de 1975"), sc("atril", "Juan Carlos, 1975", at("ent2"), who="juan_carlos", fondo="es")],
              [L("Cuando murió, en mil novecientos setenta y cinco, lo enterraron en el Valle de los Caídos.", ["murió,", "1975,", "Valle", "Caídos."], "Cuando murió, en 1975, lo enterraron en el Valle de los Caídos.",
                 title("Quién eligió la tumba de Franco", "Fuentes: Wikipedia · BBC Mundo", "NOV 1975")),
               L("Lo decidió el Gobierno, con Juan Carlos al frente. La familia dijo que le daba igual el sitio.", ["Gobierno,", "Juan", "Carlos", "igual"])],
              [who("juan_carlos", at("ent2", "Juan"), "Juan Carlos I", "Jefe del Estado en 1975", "der", "explica")]),
        story("pol", "Madrid", [-3.7, 40.4, 3000], ["es"], [],
              [sc("atril", "Pedro Sánchez, 2018", who="pedro_sanchez", fondo="es"), sc("pergamino", "El Tribunal Supremo", at("pol2"), titulo="TRIBUNAL SUPREMO", sub="Septiembre de 2019", flags=["es"], sellos=[{"text": "ADELANTE", "t": 1.6, "color": "verde"}])],
              [L("En dos mil dieciocho, Pedro Sánchez decidió sacarlo. Decía que un dictador no podía tener un monumento.", ["2018,", "Sánchez", "dictador", "monumento."], "En 2018, Pedro Sánchez decidió sacarlo. Decía que un dictador no podía tener un monumento.",
                 title("El Gobierno quiere sacarlo de allí", "Fuentes: BBC Mundo · El Independiente", "2018 – 2019")),
               L("Los nietos fueron a los tribunales, y perdieron.", ["nietos", "tribunales,", "perdieron."])],
              [who("pedro_sanchez", at("pol1", "Pedro"), "Pedro Sánchez", "Presidente del Gobierno", "der", "explica", at("pol2"))]),
        story("dia", "El Pardo, Madrid", [-3.95, 40.58, 5200], ["es"], [pin(VAL, "EL VALLE"), pin(PAR, "EL PARDO", 1.2)],
              [sc("valle", "El traslado", text="24 de octubre de 2019", heli=True), sc("periodico", "La factura", at("dia2"), titulo="63.000 EUROS", sello="FACTURA", tachar=False, sello_t=1.0)],
              [L("La losa pesaba tonelada y media. La familia sacó la caja a hombros y un helicóptero la llevó a El Pardo.", ["losa", "tonelada", "familia", "Pardo."], card=title("Del Valle a El Pardo en helicóptero", "Fuentes: AP · The Objective", "24 OCT 2019")),
               L("Según el Gobierno, costó unos sesenta y tres mil euros.", ["Gobierno,", "63.000", "euros."], "Según el Gobierno, costó unos 63.000 euros.")]),
        story("q", "España", [-3.7, 40.4, 2600], ["es"], [pin(PAR, "EL PARDO")],
              [sc("valle", "El Valle, hoy")],
              [L("¿Había que moverlo o dejarlo donde estaba? Te leo en comentarios.", ["moverlo", "dejarlo", "comentarios."], card=title("¿Moverlo o dejarlo?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🚁 Franco pasó 44 años en el Valle de los Caídos. Y salió de allí en helicóptero.\n\n• 1975: el Gobierno decide enterrarlo en el Valle; la familia no puso pegas\n• 2018: el Gobierno de Pedro Sánchez decide sacarlo\n• 2019: los nietos recurren y el Tribunal Supremo da el visto bueno\n• 24 de octubre de 2019: traslado a El Pardo. Costó unos 63.000 euros, según el Gobierno\n\n¿Había que moverlo o dejarlo? 👇\n\nFuentes: AP, BBC Mundo, El Independiente, The Objective, Wikipedia. Caricaturas y animaciones: G24.\n#franco #valledeloscaidos #historia #españa #g24",
}
