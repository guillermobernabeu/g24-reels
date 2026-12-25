# «La frontera más corta del mundo es española»: peñón de Vélez de la Gomera
# Fuentes (25-12-2026, por el buscador): elDiario.es, El Faro de Melilla, Dialnet, Lonely Planet, Wikipedia
#  istmo de unos 85 m (otras fuentes 80); unión en los años 30 (1930 o 1934; tormenta o terremoto, según la fuente: no se dice la causa); español desde 1564; solo militares
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, clip, im, pin, sc, story, title, who

VEL = [-4.301, 35.172]
GUION = {
    "name": "extra_frontera_corta",
    "cover_text": ["ESPAÑA Y MARRUECOS", "85 METROS", "LA FRONTERA MÁS CORTA"],
    "cover_cast": [{"who": "soldado_es", "x": 540, "gest": "brazos", "mouth": "o"}],
    "hook": {"cam": [-4.0, 36.2, 3000], "drift": [0, 0, 1.2], "countries": ["es", "ma"], "pins": [pin(VEL, "AQUÍ", 0.4)],
             "media": [sc("penon", "Peñón de Vélez de la Gomera", text="La frontera más corta")],
             "lines": [L("La frontera más corta del mundo mide unos ochenta y cinco metros. Y es de España.", ["85", "España."], "La frontera más corta del mundo mide unos 85 metros. Y es de España.")]},
    "stories": [
        story("don", "Costa de Marruecos", [-4.3, 35.4, 5200], ["es", "ma"], [pin(VEL, "PEÑÓN DE VÉLEZ")],
              [sc("penon", "Peñón de Vélez de la Gomera", soldado=True), sc("gomeras", "No es La Gomera", at("don2"))],
              [L("Está en el peñón de Vélez de la Gomera, una roca española pegada a la costa de Marruecos.", ["Vélez", "Gomera,", "Marruecos."], card=title("Una roca española en África", "Fuentes: elDiario.es · Dialnet")),
               L("Ojo, no tiene nada que ver con La Gomera, la isla canaria.", ["nada", "Gomera,"])]),
        story("ist", "Peñón de Vélez", [-4.3, 35.25, 7000], ["es", "ma"], [pin(VEL, "PEÑÓN DE VÉLEZ")],
              [sc("istmo", "Cómo nació la frontera"), sc("regla", "Comparada con un campo", at("ist2"))],
              [L("Antes era una isla. Pero en los años treinta, la arena tapó el canal y la unió a tierra.", ["isla.", "arena", "unió"], "Antes era una isla. Pero en los años 30, la arena tapó el canal y la unió a tierra.",
                 title("La arena convirtió la isla en frontera", "Fuentes: El Faro de Melilla · Dialnet", "AÑOS 30")),
               L("Así nació esta frontera, más corta que un campo de fútbol.", ["frontera,", "campo", "fútbol."])],
              [who("gendarme_ma", at("ist2"), None, None, "izq", "duda"), who("soldado_es", at("ist2", None, .25), None, None, "der", "saluda")]),
        story("his", "Desde 1564", [-4.2, 35.6, 4200], ["es", "ma"], [pin(VEL, "PEÑÓN DE VÉLEZ")],
              [im("velez1.jpg", "El peñón en un grabado antiguo"), sc("penon", "Desde 1564", at("his2"), galeon=True)],
              [L("España conquistó el peñón en mil quinientos sesenta y cuatro, con Felipe Segundo.", ["1564,", "Felipe", "II."], "España conquistó el peñón en 1564, con Felipe II.", title("Más de 460 años bajo bandera española", "Fuente: Dialnet", "1564")),
               L("Y no lo ha soltado desde entonces.", ["no", "soltado"])],
              [who("felipe_ii", at("his1", "Felipe"), "Felipe II", "Rey de España", "der", "senala")]),
        story("sol", "El peñón, hoy", [-4.3, 35.3, 6200], ["es", "ma"], [pin(VEL, "PEÑÓN DE VÉLEZ")],
              [sc("garita", "La frontera, hoy")],
              [L("Hoy allí solo hay militares españoles. No vive ningún vecino.", ["militares", "ningún"], card=title("Solo viven soldados", "Fuentes: elDiario.es · El Faro de Melilla", "HOY")),
               L("Y Marruecos dice que el peñón es suyo.", ["Marruecos", "suyo."])]),
        story("q", "Peñón de Vélez", [-4.3, 35.6, 4200], ["es", "ma"], [pin(VEL, "PEÑÓN DE VÉLEZ")],
              [sc("penon", "Una noche en el peñón", noche=True, text="¿Te quedarías un mes?")],
              [L("¿Aguantarías un mes viviendo allí? Te leo en comentarios.", ["mes", "comentarios."], card=title("¿Un mes en esta roca?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🇪🇸🇲🇦 La frontera más corta del mundo mide unos 85 metros. Y es de España.\n\n• Está en el peñón de Vélez de la Gomera, en la costa de Marruecos\n• Era una isla hasta los años 30, cuando la arena la unió a tierra\n• Es española desde 1564\n• Allí solo hay militares\n\n¿Aguantarías un mes viviendo allí? 👇\n\nFuentes: elDiario.es, El Faro de Melilla, Dialnet. Las cifras de la frontera varían entre 80 y 85 metros. Caricaturas y animaciones: G24. Grabado (Wikimedia Commons): @CRED@.\n#frontera #marruecos #españa #curiosidades #geografia #g24",
}
