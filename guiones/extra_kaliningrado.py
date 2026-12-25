# «El trozo de Rusia que no toca Rusia»: Kaliningrado
# Fuentes (25-12-2026, por el buscador): Wikipedia, Encyclopedia.com, lex.dk
#  Königsberg fundada en 1255; tomada por la URSS el 9-4-1945; Potsdam; renombrada en 1946 por Kalinin; población alemana expulsada; región con 1,03 millones de hab. (2025, abnews y citypopulation); puerto que no se hiela
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

KAL, MOS, BER = [20.5, 54.71], [37.62, 55.75], [13.4, 52.5]
GUION = {
    "name": "extra_kaliningrado",
    "cover_text": ["KALININGRADO", "LA RUSIA", "QUE NO TOCA RUSIA"],
    "cover_cast": [{"who": "iosif_stalin", "x": 540, "gest": "explica"}],
    "hook": {"cam": [24, 54.5, 3910], "drift": [0, 0, 1.12], "countries": ["ru", "pl", "lt"], "pins": [pin(KAL, "KALININGRADO", 0.3)],
             "media": [sc("baltico", "Kaliningrado", text="Mar Báltico")],
             "lines": [L("Este trozo de Rusia no toca Rusia. Está metido entre Polonia y Lituania.", ["Rusia", "Rusia.", "Polonia", "Lituania."])]},
    "stories": [
        story("ale", "Königsberg", [18, 53.5, 3600], ["de", "pl", "lt", "ru"], [pin(KAL, "KÖNIGSBERG")],
              [sc("pergamino", "El nombre antiguo", titulo="KÖNIGSBERG", sub="Fundada en 1255", flags=["de"], sellos=[{"text": "ALEMANA", "t": 1.2}])],
              [L("Durante siglos fue una ciudad alemana. Se llamaba Königsberg.", ["alemana.", "Königsberg."], card=title("Antes era Königsberg", "Fuentes: Wikipedia · Encyclopedia.com", "HASTA 1945"))]),
        story("sta", "Kaliningrado", [26, 54.5, 3000], ["su"], [pin(KAL, "KÖNIGSBERG"), pin(MOS, "MOSCÚ", at("sta2"))],
              [sc("tanques", "Abril de 1945", text="Abril de 1945"), sc("atril", "Iósif Stalin", at("sta2"), who="iosif_stalin", fondo="su"), sc("barcos", "Un puerto sin hielo", at("sta2", "puerto"), flag="su")],
              [L("En mil novecientos cuarenta y cinco, al final de la guerra, la tomó el ejército soviético.", ["1945,", "guerra,", "soviético."], "En 1945, al final de la guerra, la tomó el ejército soviético.", title("Stalin se la queda", "Fuentes: Wikipedia · Encyclopedia.com", "1945")),
               L("Stalin la quiso para él. Buscaba un puerto que no se congelara en invierno.", ["Stalin", "puerto", "congelara", "invierno."])],
              [who("iosif_stalin", at("sta2", "Stalin"), "Iósif Stalin", "Líder de la Unión Soviética", "der", "explica")]),
        story("nom", "Kaliningrado", [22, 54.6, 4290], ["su"], [pin(KAL, "KALININGRADO")],
              [sc("estacion", "La estación", nombre="Kaliningrado"), ],
              [L("Echó a los alemanes, llevó a rusos, y le cambió el nombre. Kaliningrado.", ["alemanes,", "rusos,", "Kaliningrado."], card=title("Otra gente y otro nombre", "Fuente: Wikipedia", "1946"))]),
        story("hoy", "Kaliningrado", [23, 54.8, 4090], ["ru", "pl", "lt", "lv", "ee"], [pin(KAL, "KALININGRADO")],
              [sc("periodico", "Se rompe la Unión Soviética", titulo="SE ACABÓ LA URSS", sello="1991", tachar=False, sello_t=1.0), sc("baltico", "Rodeada de la OTAN", at("hoy2"), otan=True)],
              [L("En mil novecientos noventa y uno la Unión Soviética se rompió, y Kaliningrado se quedó sola.", ["1991", "Soviética", "Kaliningrado", "sola."], "En 1991 la Unión Soviética se rompió, y Kaliningrado se quedó sola.", title("Una isla rusa en tierra", "Fuentes: Wikipedia · lex.dk", "HOY")),
               L("Hoy vive allí un millón de personas, rodeadas de países de la OTAN.", ["1", "millón", "OTAN."], "Hoy vive allí 1 millón de personas, rodeadas de países de la OTAN.")]),
        story("q", "Kaliningrado", [24, 54, 3210], ["ru", "pl", "lt"], [pin(KAL, "KALININGRADO")],
              [sc("baltico", "Kaliningrado", text="Mar Báltico")],
              [L("¿Sabías que existía? Te leo en comentarios.", ["existía?", "comentarios."], card=title("¿Sabías que existía?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🗺️ Este trozo de Rusia no toca Rusia.\n\n• Kaliningrado está entre Polonia y Lituania\n• Fue una ciudad alemana durante siglos: Königsberg\n• Stalin se la quedó en 1945 porque quería un puerto sin hielo\n• Al romperse la Unión Soviética en 1991, se quedó separada del resto\n\n¿Sabías que existía? 👇\n\nFuentes: Wikipedia, Encyclopedia.com, lex.dk. Caricaturas y animaciones: G24.\n#kaliningrado #rusia #geografia #mapas #g24",
}
