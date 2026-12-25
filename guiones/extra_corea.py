# «Partieron Corea con un mapa de revista»: paralelo 38, 1945
# Fuentes (25-12-2026, por el buscador): Wikipedia (Division of Korea, Dean Rusk, Charles H. Bonesteel III), Springer
#  noche del 10-8-1945; mapa de National Geographic; sin expertos en Corea; los soviéticos aceptan; Rusk dijo después que habría elegido otra línea
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

SEU, PYO, WAS = [126.98, 37.57], [125.75, 39.03], [-77.04, 38.9]
GUION = {
    "name": "extra_corea",
    "cover_text": ["COREA, 1945", "PARTIDA EN DOS", "CON UN MAPA DE REVISTA"],
    "cover_cast": [{"who": "dean_rusk", "x": 540, "gest": "senala"}],
    "hook": {"cam": [127.5, 38, 4300], "drift": [0, 0, 1.12], "countries": ["kp", "kr"], "pins": [pin(PYO, "COREA DEL NORTE", 0.3), pin(SEU, "COREA DEL SUR", 0.8)],
             "media": [sc("corea", "La raya de Corea", raya=1.0)],
             "lines": [L("Corea está partida en dos porque dos militares trazaron una raya en un mapa de revista.", ["Corea", "2", "raya", "revista."], "Corea está partida en 2 porque 2 militares trazaron una raya en un mapa de revista.")]},
    "stories": [
        story("jap", "Corea", [129, 38, 5200], ["kp", "kr", "jp"], [pin(SEU, "SEÚL")],
              [sc("periodico", "Agosto de 1945", titulo="JAPÓN SE RINDE", sello="1945", tachar=False, sello_t=1.0), sc("atril", "Iósif Stalin", at("jap2"), who="iosif_stalin", fondo="su")],
              [L("Agosto de mil novecientos cuarenta y cinco. Japón, que ocupaba Corea, está a punto de rendirse.", ["1945.", "Japón,", "Corea,", "rendirse."], "Agosto de 1945. Japón, que ocupaba Corea, está a punto de rendirse.", title("Los soviéticos llegan primero", "Fuente: Wikipedia", "AGO 1945")),
               L("El ejército de Stalin ya entra por el norte. Estados Unidos quiere su parte.", ["Stalin", "norte.", "Estados", "Unidos"])],
              [who("iosif_stalin", at("jap2", "Stalin"), "Iósif Stalin", "Líder de la Unión Soviética", "der", "explica")]),
        story("map", "Washington", [127.5, 38.2, 4000], ["kp", "kr"], [pin(SEU, "SEÚL")],
              [sc("atril", "El coronel Dean Rusk", who="dean_rusk", fondo="us"), sc("corea", "El paralelo 38", at("map2"), who="dean_rusk", raya=1.4)],
              [L("Esa noche, dos oficiales, Dean Rusk y Charles Bonesteel, reciben el encargo a toda prisa.", ["2", "Rusk", "Bonesteel,", "prisa."], "Esa noche, 2 oficiales, Dean Rusk y Charles Bonesteel, reciben el encargo a toda prisa.", title("Una raya sin preguntar a nadie", "Fuentes: Wikipedia · Springer", "10 AGO 1945")),
               L("No hay ningún experto en Corea. Miran un mapa del National Geographic y cortan por el paralelo treinta y ocho.", ["experto", "Corea.", "mapa", "38."], "No hay ningún experto en Corea. Miran un mapa del National Geographic y cortan por el paralelo 38.")],
              [who("dean_rusk", at("map1", "Dean"), "Dean Rusk", "Oficial de EE. UU.", "der", "explica", at("map2"))]),
        story("hoy", "Corea", [127.5, 38, 3800], ["kp", "kr"], [pin(PYO, "PIONYANG"), pin(SEU, "SEÚL")],
              [sc("tanques", "La guerra de Corea", text="1950 – 1953"), sc("pergamino", "El alto el fuego", at("hoy2"), titulo="ALTO EL FUEGO", sub="Julio de 1953", flags=["kp", "kr"], sellos=[{"text": "SIN PAZ", "t": 1.4}])],
              [L("Iba a ser algo provisional. Cinco años después, el Norte invadió el Sur.", ["provisional.", "5", "Norte", "Sur."], "Iba a ser algo provisional. 5 años después, el Norte invadió el Sur.", title("La raya sigue ahí", "Fuente: Wikipedia", "1950 – HOY")),
               L("Hoy la frontera sigue muy cerca de aquella raya. Y nunca firmaron la paz.", ["frontera", "raya.", "paz."])]),
        story("q", "Corea", [127.5, 38, 4400], ["kp", "kr"], [],
              [sc("corea", "La raya de Corea", raya=0.4)],
              [L("¿Se volverán a unir algún día? Te leo en comentarios.", ["unir", "día?", "comentarios."], card=title("¿Se volverán a unir?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🇰🇷🇰🇵 Corea está partida en dos porque dos militares trazaron una raya en un mapa de revista.\n\n• Agosto de 1945: Japón se rinde y los soviéticos entran por el norte\n• Dos oficiales de EE. UU. reciben el encargo a toda prisa, sin ningún experto en Corea\n• Cortan por el paralelo 38 en un mapa del National Geographic\n• Cinco años después empezó la guerra. Nunca se firmó la paz\n\n¿Se volverán a unir? 👇\n\nFuentes: Wikipedia, Springer. Caricaturas y animaciones: G24.\n#corea #historia #mapas #geopolitica #g24",
}
