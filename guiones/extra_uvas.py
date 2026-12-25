# «Las 12 uvas empezaron como una burla a los ricos» (para el 30-31 de diciembre)
# Fuentes (25-12-2026, por el buscador): Público, Directo al Paladar, The Diplomat, Cronista, Infobae
#  versión de 1882 (chulapos en la Puerta del Sol): la más contada, no la única; prensa de 1894-1897 dice que viene de Francia; anuncio de «uvas de la suerte» 29-12-1898; excedente de Alicante en 1909
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

MAD, ALI = [-3.70, 40.42], [-0.75, 38.35]
GUION = {
    "name": "extra_uvas",
    "cover_text": ["NOCHEVIEJA", "LAS 12 UVAS", "ERAN UNA BURLA"],
    "cover_cast": [{"who": "chulapo", "x": 310, "gest": "brazos"}, {"who": "burgues", "x": 770, "gest": "duda"}],
    "hook": {"cam": [-3.7, 41.5, 6000], "drift": [0, 0, 1.15], "countries": ["es"], "pins": [pin(MAD, "PUERTA DEL SOL", 0.4)],
             "media": [sc("uvas", "Las doce uvas", cuenta=True)],
             "lines": [L("Las doce uvas de Nochevieja empezaron como una burla a los ricos.", ["12", "uvas", "Nochevieja", "burla", "ricos."], "Las 12 uvas de Nochevieja empezaron como una burla a los ricos.")]},
    "stories": [
        story("ric", "Madrid", [-2, 43.5, 6800], ["es", "fr"], [pin(MAD, "MADRID")],
              [sc("uvas", "La moda de París", who="burgues", text="Uvas y champán"), sc("reloj", "La Puerta del Sol", at("ric2"), who="chulapo", text="Madrid, 1882")],
              [L("A finales del siglo diecinueve, los ricos de Madrid copiaban a los franceses. Cenaban con uvas y champán.", ["XIX,", "ricos", "franceses.", "champán."], "A finales del siglo XIX, los ricos de Madrid copiaban a los franceses. Cenaban con uvas y champán.",
                 title("Una moda que vino de Francia", "Fuentes: Público · Directo al Paladar", "HACIA 1882")),
               L("La gente de la calle no tenía champán. Pero se fue a la Puerta del Sol, a comer uvas con las campanadas y reírse de ellos.", ["calle", "Puerta", "Sol,", "campanadas", "reírse"])],
              [who("burgues", at("ric1", "ricos"), "Los ricos de Madrid", "Siglo XIX", "der", "explica", at("ric2")), who("chulapo", at("ric2", "calle"), "La gente de la calle", "Siglo XIX", "der", "brazos")]),
        story("pre", "Madrid", [-3.7, 41.2, 5200], ["es"], [pin(MAD, "MADRID")],
              [sc("periodico", "La prensa de 1898", titulo="UVAS DE LA SUERTE", sello="29 DIC 1898", tachar=False, sello_t=1.2)],
              [L("Es la versión más contada. Y en mil ochocientos noventa y ocho ya había anuncios de las uvas de la suerte.", ["versión", "1898", "uvas", "suerte."], "Es la versión más contada. Y en 1898 ya había anuncios de las uvas de la suerte.", title("El anuncio de 1898", "Fuente: Directo al Paladar", "29 DIC 1898"))]),
        story("ali", "Alicante", [-1.5, 39.6, 4600], ["es"], [pin(ALI, "ALICANTE")],
              [sc("duo", "Los agricultores", a="granjero_it", b="chulapo", na="Alicante", nb="Madrid", fondo="sol"), sc("uvas", "De doce en doce", at("ali1", "vendieron"), cuenta=True, text="Una por campanada")],
              [L("En mil novecientos nueve, en Alicante sobraban uvas. Las vendieron de doce en doce, y la costumbre llegó a toda España.", ["1909,", "Alicante", "12", "España."], "En 1909, en Alicante sobraban uvas. Las vendieron de 12 en 12, y la costumbre llegó a toda España.",
                 title("Alicante las llevó a toda España", "Fuentes: Infobae · Directo al Paladar", "1909"))]),
        story("q", "Madrid", [-3.7, 42, 6200], ["es"], [pin(MAD, "PUERTA DEL SOL")],
              [sc("reloj", "La Puerta del Sol", text="Feliz año")],
              [L("¿Con pepitas o sin pepitas? Te leo en comentarios.", ["pepitas", "pepitas?", "comentarios."], card=title("¿Con pepitas o sin pepitas?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🍇 Las 12 uvas de Nochevieja empezaron como una burla a los ricos.\n\n• A finales del siglo XIX, los ricos de Madrid cenaban con uvas y champán, a la francesa\n• La gente se fue a la Puerta del Sol a comer uvas con las campanadas para reírse de ellos (es la versión más contada)\n• En 1898 ya se anunciaban las uvas de la suerte\n• En 1909, los agricultores de Alicante las llevaron a toda España\n\n¿Con pepitas o sin pepitas? 👇\n\nFuentes: Público, Directo al Paladar, Infobae. Animaciones: G24.\n#nochevieja #uvas #puertadelsol #historia #g24",
}
