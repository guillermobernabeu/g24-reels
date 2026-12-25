# «El primero en irse de Europa no fue Reino Unido»: Groenlandia, 1985
# Fuentes (25-12-2026, por el buscador): Wikipedia, Bloomberg, Christian Science Monitor
#  entra en 1973 con Dinamarca con el 70 % en contra; referéndum 23-2-1982: 53,02 % fuera; salida el 1-2-1985; pesca
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

NUU, BRU = [-51.74, 64.18], [4.35, 50.85]
GUION = {
    "name": "extra_groenlandia",
    "cover_text": ["EL PRIMERO", "EN IRSE DE EUROPA", "NO FUE REINO UNIDO"],
    "cover_cast": [{"who": "yupik", "x": 540, "gest": "explica"}],
    "hook": {"cam": [-30, 60, 1150], "drift": [0, 0, 1.12], "countries": ["gl"], "pins": [pin(NUU, "GROENLANDIA", 0.4)],
             "media": [sc("cabana", "Groenlandia", flag="eu", flag2="gl", sin_arboles=True, cambia=2.0)],
             "lines": [L("El primero en irse de la Unión Europea no fue Reino Unido. Fue Groenlandia. Y por el pescado.", ["Unión", "Europea", "Reino", "Groenlandia.", "pescado."])]},
    "stories": [
        story("ent", "Groenlandia", [-32, 60, 1300], ["gl", "dk"], [pin(NUU, "NUUK")],
              [sc("cabana", "Entran sin querer", flag="gl", flag2="eu", sin_arboles=True, cambia=2.2, text="1973"), sc("periodico", "El referéndum de 1972", at("ent2"), titulo="GROENLANDIA VOTA NO", sello="7 DE CADA 10", sello_t=.8, tachar=False)],
              [L("En mil novecientos setenta y tres, Dinamarca entró en la Comunidad Europea. Y Groenlandia, que era suya, entró detrás.", ["1973,", "Dinamarca", "Groenlandia,"], "En 1973, Dinamarca entró en la Comunidad Europea. Y Groenlandia, que era suya, entró detrás.", title("Entra sin quererlo", "Fuente: Wikipedia", "1973")),
               L("Siete de cada diez groenlandeses habían votado que no.", ["7", "10", "no."], "7 de cada 10 groenlandeses habían votado que no.")]),
        story("pes", "Groenlandia", [-44, 66, 1900], ["gl"], [pin(NUU, "NUUK")],
              [sc("barcos", "Los barcos europeos", flag="eu"), sc("lista", "El referéndum de 1982", at("pes2"), who="yupik", titulo="¿NOS VAMOS?", filas=[["Sí: 53 %", 1.6], ["No: 47 %", 2.6]])],
              [L("El problema era el pescado. Los barcos europeos podían pescar en sus aguas.", ["pescado.", "barcos", "aguas."], card=title("La pelea era por la pesca", "Fuentes: Bloomberg · Wikipedia", "1982")),
               L("Así que votaron otra vez. El cincuenta y tres por ciento quiso marcharse.", ["votaron", "53 %", "marcharse."], "Así que votaron otra vez. El 53 % quiso marcharse.")]),
        story("sal", "Bruselas", [-25, 60, 1200], ["gl", "dk", "be"], [pin(NUU, "NUUK"), pin(BRU, "BRUSELAS", 0.5)],
              [sc("cabana", "Se marchan", flag="eu", flag2="gl", sin_arboles=True, cambia=1.6, text="1 de febrero de 1985")],
              [L("Se fueron en mil novecientos ochenta y cinco. Treinta y cinco años antes que los británicos.", ["1985.", "35", "británicos."], "Se fueron en 1985. 35 años antes que los británicos.", title("Fuera desde 1985", "Fuente: Wikipedia", "1 FEB 1985"))]),
        story("q", "Groenlandia", [-30, 60, 1150], ["gl"], [pin(NUU, "GROENLANDIA")],
              [sc("cabana", "Groenlandia", flag="gl", sin_arboles=True)],
              [L("¿Lo sabías? Te leo en comentarios.", ["sabías?", "comentarios."], card=title("¿Sabías que fue la primera?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🇬🇱 El primero en irse de Europa no fue Reino Unido. Fue Groenlandia.\n\n• Entró en 1973 arrastrada por Dinamarca, aunque 7 de cada 10 groenlandeses votaron que no\n• No querían barcos europeos pescando en sus aguas\n• En 1982 votaron irse: 53 % a favor\n• Salieron el 1 de febrero de 1985, 35 años antes que los británicos\n\n¿Lo sabías? 👇\n\nFuentes: Bloomberg, Wikipedia. Animaciones: G24.\n#groenlandia #unioneuropea #brexit #geopolitica #g24",
}
