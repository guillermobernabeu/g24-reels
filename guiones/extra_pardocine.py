# «El cine privado de Franco»
# Fuentes (26-12-2026, por el buscador): Filmhistoria (UB), eldiario.es, decine21 (libro de Caparrós y Crusells, Cátedra 2018)
#  unos 2.000 filmes en El Pardo, 1946-1975; dos sesiones por semana; 2.037 programas de mano; veía cine de Hollywood y James Bond; muchas prohibidas para el público
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

PAR = [-3.78, 40.52]
F, C = "franco_mayor", "censor"
GUION = {
    "name": "extra_pardocine",
    "cover_text": ["PALACIO DE EL PARDO", "2.000 PELÍCULAS", "SOLO PARA FRANCO"],
    "cover_cast": [{"who": F, "x": 540, "gest": "saluda"}],
    "hook": {"cam": [-3.7, 40, 2000], "drift": [0, 0, 1.12], "countries": ["es"], "pins": [pin(PAR, "EL PARDO", 0.3)],
             "media": [sc("sala64", "El Pardo", who=F)],
             "lines": [L("Franco censuraba el cine. Pero en casa tenía el suyo, y vio dos mil películas.", ["censuraba", "cine.", "casa", "2.000", "películas."], "Franco censuraba el cine. Pero en casa tenía el suyo, y vio 2.000 películas.")]},
    "stories": [
        story("que", "España", [-3.7, 40, 2900], ["es"], [pin(PAR, "EL PARDO")],
              [sc("sala64", "Dos tardes por semana", who=F, text="De 1946 a 1975"), sc("pergamino", "El programa de mano", at("que2"), titulo="PROGRAMA DE HOY", sub="Palacio de El Pardo", flags=["es"], sello="N.º 2.037", sello_t=1.2)],
              [L("Era en el palacio de El Pardo, dos tardes por semana, durante casi treinta años.", ["Pardo,", "dos", "tardes", "treinta", "años."], card=title("El cine de El Pardo", "Fuente: Filmhistoria (UB)", "DE 1946 A 1975")),
               L("Hasta imprimían un programa para cada sesión. Aún se guardan más de dos mil.", ["programa", "sesión.", "2.000."], "Hasta imprimían un programa para cada sesión. Aún se guardan más de 2.000.")]),
        story("cua", "España", [-3.7, 40, 2900], ["es"], [pin(PAR, "EL PARDO")],
              [sc("cine", "Sus favoritas", titulo="JAMES BOND", sub="Y mucho Hollywood"), sc("duo", "Una para cada uno", at("cua2"), a=F, b=C, na="Franco", nb="Censor")],
              [L("Le gustaba el cine americano. Vio casi todas las de James Bond de entonces.", ["americano.", "James", "Bond"], card=title("Franco veía a James Bond", "Fuente: decine21", "SUS GUSTOS")),
               L("Y vio películas que el resto de españoles no podía ver.", ["películas", "resto", "españoles", "no"])]),
        story("q", "España", [-3.7, 40, 2200], ["es"], [pin(PAR, "EL PARDO")],
              [sc("sala64", "Fin de la sesión", who=F)],
              [L("¿Qué película le habrías puesto tú? Te leo en comentarios.", ["película", "tú?", "comentarios."], card=title("¿Cuál le pondrías?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🍿 Franco censuraba el cine. Pero en casa tenía el suyo, y vio 2.000 películas.\n\n• Entre 1946 y 1975 hubo sesiones privadas en el palacio de El Pardo, dos tardes por semana\n• Se imprimía un programa de mano para cada una. Se conservan 2.037\n• Le gustaba el cine de Hollywood, y vio la mayoría de las de James Bond\n• Entre ellas hubo títulos que el público español no pudo ver\n\n¿Cuál le habrías puesto? 👇\n\nFuentes: Filmhistoria (Universidad de Barcelona), eldiario.es, y el libro «Las películas que vio Franco», de Caparrós y Crusells. Caricaturas y animaciones: G24.\n#franco #cine #jamesbond #historiadeespaña #g24",
}
