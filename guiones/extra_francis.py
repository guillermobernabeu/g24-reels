# «Elena Francis no existía»
# Fuentes (26-12-2026, por el buscador): Diari de Tarragona, PuroMarketing, Lecturalia (Balsebre y Fontova)
#  consultorio de radio, 1947-1984; personaje inventado por una empresa de cosmética; primera guionista Ángela Castells; equipo sobre todo de hombres de Falange; más de un millón de cartas halladas en 2005 en una masía de Cornellà
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

BCN = [2.17, 41.38]
E = "elena_francis"
GUION = {
    "name": "extra_francis",
    "cover_text": ["RADIO, 1947 – 1984", "ELENA FRANCIS", "NUNCA EXISTIÓ"],
    "cover_cast": [{"who": E, "x": 540, "gest": "explica"}],
    "hook": {"cam": [-1, 40, 2000], "drift": [0, 0, 1.12], "countries": ["es"], "pins": [pin(BCN, "BARCELONA", 0.3)],
             "media": [sc("radio90", "«Querida señora Francis»", dice="Querida|señora Francis")],
             "lines": [L("Media España le contaba sus secretos a Elena Francis. Y Elena Francis no existía.", ["secretos", "Elena", "Francis.", "existía."])]},
    "stories": [
        story("que", "España", [-1, 40, 2900], ["es"], [pin(BCN, "BARCELONA")],
              [sc("radio90", "Desde 1947", text="37 años en antena")],
              [L("Era un consultorio de radio. Las mujeres escribían sus penas, y una señora muy dulce les contestaba.", ["consultorio", "radio.", "mujeres", "dulce"], card=title("El consultorio de España", "Fuente: Diari de Tarragona", "1947 – 1984"))]),
        story("men", "España", [-1, 40, 2900], ["es"], [pin(BCN, "BARCELONA")],
              [sc("lista", "Quién era de verdad", who=E, titulo="LA SEÑORA", filas=[["Un anuncio", .4], ["Una actriz", 1.2], ["Guionistas", 2.0]]), sc("radio90", "El consejo de siempre", at("men2"), dice="Aguante,|querida")],
              [L("Era un personaje inventado para vender cremas. Y las respuestas las escribía un equipo, casi todo de hombres.", ["inventado", "cremas.", "equipo,", "hombres."], card=title("Se la inventó una marca", "Fuentes: PuroMarketing · Diari de Tarragona", "EL TRUCO")),
               L("El consejo era casi siempre el mismo: aguantar y callar.", ["consejo", "aguantar", "callar."])]),
        story("car", "España", [-1, 40, 2900], ["es"], [pin(BCN, "BARCELONA")],
              [sc("cartas90", "La masía de las cartas", text="Más de un millón")],
              [L("En dos mil cinco aparecieron en una masía más de un millón de cartas. La vida secreta de un país entero.", ["2005", "masía", "millón", "cartas.", "secreta"], "En 2005 aparecieron en una masía más de un millón de cartas. La vida secreta de un país entero.", card=title("Un millón de cartas", "Fuente: Diari de Tarragona", "AÑO 2005"))]),
        story("q", "España", [-1, 40, 2200], ["es"], [pin(BCN, "BARCELONA")],
              [sc("radio90", "¿La escuchaban en tu casa?")],
              [L("¿La escuchaban en tu casa? Te leo en comentarios.", ["escuchaban", "casa?", "comentarios."], card=title("¿La escuchabais?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "📻 Media España le contaba sus secretos a Elena Francis. Y Elena Francis no existía.\n\n• El consultorio se emitió entre 1947 y 1984\n• Era un personaje creado para anunciar productos de belleza\n• Su primera guionista fue Ángela Castells, y las respuestas las preparaba un equipo formado sobre todo por hombres\n• En 2005 aparecieron más de un millón de cartas en una masía de Cornellà\n\n¿La escuchaban en tu casa? 👇\n\nFuentes: Diari de Tarragona, PuroMarketing. Caricaturas y animaciones: G24.\n#elenafrancis #radio #historiadeespaña #franquismo #g24",
}
