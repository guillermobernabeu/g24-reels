# «La isla de mañana y la isla de ayer»: las Diómedes
# Fuentes (25-12-2026, por el buscador): Xataka, Meteored, La Nación, Billiken
#  unos 3,8 km; línea de cambio de fecha; 21 h de diferencia; Mayor rusa (militares), Menor estadounidense (unas 80 personas); frontera cerrada en 1948; mar helado en invierno, cruzar es ilegal
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, clip, im, pin, sc, story, title, who

DIO = [-169.0, 65.77]
GUION = {
    "name": "extra_diomedes",
    "cover_text": ["RUSIA Y EE. UU.", "A 4 KILÓMETROS", "Y EN DÍAS DISTINTOS"],
    "cover_cast": [{"who": "yupik", "x": 540, "gest": "brazos", "mouth": "o"}],
    "hook": {"cam": [-168, 62, 1500], "drift": [0, 0, 1.25], "countries": ["ru", "us"], "pins": [pin(DIO, "AQUÍ", 0.4)],
             "media": [sc("diomedes", "Islas Diómedes", dias=[["RUSIA", "SÁBADO"], ["EE. UU.", "VIERNES"]])],
             "lines": [L("Desde esta isla ves la de enfrente, y allí ya es mañana.", ["isla", "mañana."])]},
    "stories": [
        story("don", "Estrecho de Bering", [-169, 65.2, 2800], ["ru", "us"], [pin(DIO, "ISLAS DIÓMEDES")],
              [sc("diomedes", "Islas Diómedes", dist="3,8 km")],
              [L("Son las islas Diómedes. Una es de Rusia y la otra de Estados Unidos.", ["Diómedes.", "Rusia", "Estados", "Unidos."], card=title("Rusia y Estados Unidos, frente a frente", "Fuentes: Xataka · La Nación")),
               L("Las separan menos de cuatro kilómetros.", ["4", "kilómetros."], "Las separan menos de 4 kilómetros.")]),
        story("hor", "La línea de la fecha", [-169, 63.5, 2000], ["ru", "us"], [pin(DIO, "ISLAS DIÓMEDES")],
              [sc("diomedes", "21 horas de diferencia", dias=[["MAÑANA", "SÁBADO"], ["AYER", "VIERNES"]])],
              [L("Pero entre las dos pasa la línea donde cambia el día. Por eso hay veintiuna horas de diferencia.", ["línea", "día.", "21", "horas"], "Pero entre las 2 pasa la línea donde cambia el día. Por eso hay 21 horas de diferencia.",
                 title("La isla de mañana y la isla de ayer", "Fuentes: Meteored · Xataka"))]),
        story("viv", "Diómedes Menor", [-168.9, 65.6, 3800], ["ru", "us"], [pin(DIO, "ISLAS DIÓMEDES")],
              [sc("diomedes", "Diómedes Menor, en invierno", hielo=True, who="yupik")],
              [L("En la americana viven unas ochenta personas. En la rusa solo hay militares.", ["80", "militares."], "En la americana viven unas 80 personas. En la rusa solo hay militares.",
                 title("Un pueblo mirando a Rusia", "Fuentes: La Nación · Meteored"))],
              [who("yupik", at("viv1", "ochenta"), "Vecino", "Diómedes Menor, Alaska", "der", "saluda")]),
        story("hie", "El mar se hiela", [-169, 65.2, 2900], ["ru", "us"], [pin(DIO, "ISLAS DIÓMEDES")],
              [sc("diomedes", "El mar helado", hielo=True, who="yupik"), sc("pergamino", "Paso cerrado", at("hie2"), titulo="FRONTERA", sub="Cerrada en 1948", flags=["ru", "us"], sellos=[{"text": "PROHIBIDO", "t": 1.0}])],
              [L("En invierno el mar se hiela y podrías ir andando de América a Rusia.", ["hiela", "andando", "Rusia."], card=title("De América a Rusia, a pie", "Fuentes: Xataka · Meteored", "INVIERNO")),
               L("Pero está prohibido. La frontera se cerró en mil novecientos cuarenta y ocho.", ["prohibido.", "1948."], "Pero está prohibido. La frontera se cerró en 1948.")]),
        story("q", "Islas Diómedes", [-168, 62, 1700], ["ru", "us"], [pin(DIO, "ISLAS DIÓMEDES")],
              [sc("diomedes", "Islas Diómedes", dias=[["MAÑANA", "SÁBADO"], ["AYER", "VIERNES"]])],
              [L("¿Celebrarías dos veces la Nochevieja? Te leo en comentarios.", ["2", "Nochevieja?", "comentarios."], "¿Celebrarías 2 veces la Nochevieja? Te leo en comentarios.", title("¿Dos Nocheviejas?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🗓️ Desde esta isla ves la de enfrente, y allí ya es mañana.\n\n• Son las islas Diómedes, entre Rusia y Alaska\n• Las separan menos de 4 kilómetros\n• Hay 21 horas de diferencia, porque entre ellas pasa la línea donde cambia el día\n• En invierno el mar se hiela, pero está prohibido cruzar\n\n¿Celebrarías dos veces la Nochevieja? 👇\n\nFuentes: Xataka, Meteored, La Nación. Caricaturas y animaciones: G24.\n#diomedes #rusia #estadosunidos #curiosidades #geografia #nochevieja #g24",
}
