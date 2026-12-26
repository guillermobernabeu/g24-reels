# «La Pirenaica nunca estuvo en los Pirineos»
# Fuentes (26-12-2026, por el buscador): Público, Universitat Autònoma de Barcelona (Balsebre y Fontova), Universidad de Alicante, El Salto
#  Radio España Independiente, del Partido Comunista; 22-7-1941 en Moscú; en Bucarest desde 1955; última emisión 14-7-1977, desde Madrid; 15.500 cartas conservadas
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

PIR, MOS, BUC, MAD = [0.7, 42.7], [37.62, 55.75], [26.1, 44.43], [-3.7, 40.42]
F, D = "franco_mayor", "dolores_ibarruri"
GUION = {
    "name": "extra_pirenaica",
    "cover_text": ["RADIO PIRENAICA", "LA RADIO PROHIBIDA", "NO ESTABA DONDE CREÍAN"],
    "cover_cast": [{"who": F, "x": 300, "gest": "duda"}, {"who": D, "x": 780, "gest": "saluda"}],
    "hook": {"cam": [-1, 41, 2200], "drift": [0, 0, 1.12], "countries": ["es"], "pins": [pin(PIR, "¿AQUÍ?", 0.3)],
             "media": [sc("emisora", "La Pirenaica", ondas=1, dial="PIRENAICA")],
             "lines": [L("Todos creían que esta radio contra Franco emitía desde los Pirineos. Era mentira.", ["radio", "Franco", "Pirineos.", "mentira."])]},
    "stories": [
        story("osc", "España", [-3.7, 39.6, 3000], ["es"], [pin(MAD, "ESPAÑA")],
              [sc("emisora", "A escondidas", tapa=1, ondas=1, text="Bajo una manta")],
              [L("Era la radio del Partido Comunista. Escucharla estaba prohibido, así que se ponía bajita.", ["Partido", "Comunista.", "prohibido,", "bajita."], card=title("La radio prohibida", "Fuente: El Salto", "DESDE 1941"))]),
        story("mos", "Rumanía", [20, 47, 900], ["es", "ru", "ro"], [pin(MOS, "MOSCÚ"), pin(BUC, "BUCAREST", 0.5)],
              [sc("atril", "Dolores Ibárruri", who=D, fondo="liso"), sc("lista", "El recorrido", at("mos2"), who=D, titulo="EMITÍA DESDE", filas=[["Moscú, 1941", .4], ["Bucarest, 1955", 1.3]])],
              [L("La montó Dolores Ibárruri, la Pasionaria. Y no estaba en ninguna montaña.", ["Dolores", "Ibárruri,", "Pasionaria.", "montaña."], card=title("Lejos de los Pirineos", "Fuente: Público", "MOSCÚ Y BUCAREST")),
               L("Estaba en Moscú, y después en Rumanía. A miles de kilómetros.", ["Moscú,", "Rumanía.", "miles", "kilómetros."])]),
        story("car", "Rumanía", [14, 45, 1000], ["es", "ro"], [pin(BUC, "BUCAREST")],
              [sc("emisora", "Las cartas", cartas=1, text="Más de 15.000 cartas"), sc("periodico", "Julio de 1977", at("car2"), titulo="VUELVEN LAS CORTES", sello="ÚLTIMA EMISIÓN", sello_t=1.6, tachar=False)],
              [L("La gente le mandaba cartas a escondidas. Se guardan más de quince mil.", ["cartas", "escondidas.", "15.000."], "La gente le mandaba cartas a escondidas. Se guardan más de 15.000.", card=title("Cartas a escondidas", "Fuente: UAB", "ARCHIVO DEL PCE")),
               L("La última emisión fue en mil novecientos setenta y siete. Y esa sí, desde Madrid.", ["última", "1977.", "Madrid."], "La última emisión fue en 1977. Y esa sí, desde Madrid.")]),
        story("q", "España", [-3.7, 39.6, 2400], ["es"], [pin(MAD, "ESPAÑA")],
              [sc("emisora", "¿En tu casa?", ondas=1, dial="PIRENAICA")],
              [L("¿La escuchaban en tu casa? Te leo en comentarios.", ["escuchaban", "casa?", "comentarios."], card=title("¿La escuchaban en casa?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "📻 Todos creían que esta radio contra Franco emitía desde los Pirineos. Era mentira.\n\n• Radio España Independiente, «la Pirenaica», era la emisora del Partido Comunista de España\n• Empezó en Moscú el 22 de julio de 1941 y en 1955 se fue a Bucarest (Rumanía)\n• Se conservan unas 15.500 cartas de oyentes\n• Se despidió el 14 de julio de 1977, retransmitiendo desde Madrid la apertura de las Cortes\n\n¿La escuchaban en tu casa? 👇\n\nFuentes: Público, El Salto, Universitat Autònoma de Barcelona. Caricaturas y animaciones: G24.\n#pirenaica #franco #radio #historiadeespaña #g24",
}
