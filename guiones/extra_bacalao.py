# «La guerra que Islandia ganó con unas tijeras»: las guerras del bacalao
# Fuentes (25-12-2026, por el buscador): Wikipedia (Cod Wars), nat.is, The Archive, HK01
#  tres disputas entre 1958 y 1976; Islandia no tiene ejército; los guardacostas cortaban las redes; el Reino Unido mandó barcos de guerra; amenaza de cerrar la base de la OTAN de Keflavik; 1-6-1976 el Reino Unido acepta las 200 millas
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

REY, KEF = [-21.9, 64.15], [-22.6, 63.98]
GUION = {
    "name": "extra_bacalao",
    "cover_text": ["ISLANDIA CONTRA REINO UNIDO", "LA GUERRA", "DEL BACALAO"],
    "cover_cast": [{"who": "marinero_is", "x": 310, "gest": "brazos"}, {"who": "marino_uk", "x": 770, "gest": "duda"}],
    "hook": {"cam": [-12, 60, 1700], "drift": [0, 0, 1.2], "countries": ["is", "gb"], "pins": [],
             "media": [sc("redes", "La guerra del bacalao")],
             "lines": [L("Islandia no tiene ejército. Pero le ganó una guerra al Reino Unido por el bacalao.", ["Islandia", "ejército.", "Unido", "bacalao."])]},
    "stories": [
        story("por", "Islandia", [-18, 64, 2200], ["is", "gb"], [pin(REY, "REIKIAVIK")],
              [sc("duo", "La pelea", a="marinero_is", b="marino_uk", na="Islandia", nb="Reino Unido", fondo="mar")],
              [L("Los islandeses vivían de la pesca. Y los barcos británicos pescaban en su puerta.", ["pesca.", "británicos", "puerta."], card=title("Una pelea por el pescado", "Fuente: Wikipedia", "1958 – 1976"))]),
        story("mil", "Aguas de Islandia", [-18, 63.6, 1900], ["is", "gb"], [],
              [sc("pergamino", "La nueva norma", titulo="200 MILLAS", sub="Solo pesca Islandia", flags=["is"], sellos=[{"text": "PROHIBIDO", "t": 2.2}]), sc("redes", "Los guardacostas cortan las redes", at("mil2"), corta=1.8, text="Aguas de Islandia")],
              [L("En mil novecientos setenta y cinco, Islandia dijo que nadie más pescaba a menos de doscientas millas.", ["1975,", "Islandia", "200", "millas."], "En 1975, Islandia dijo que nadie más pescaba a menos de 200 millas.", title("Tijeras contra barcos de guerra", "Fuentes: nat.is · Wikipedia", "1975")),
               L("Y al que entraba, los guardacostas le cortaban las redes.", ["guardacostas", "cortaban", "redes."])]),
        story("gue", "Atlántico Norte", [-12, 61, 1700], ["is", "gb"], [],
              [sc("duo", "La respuesta británica", a="marino_uk", b="marinero_is", na="Reino Unido", nb="Islandia", fondo="mar")],
              [L("Londres mandó barcos de guerra. Hubo choques en alta mar durante meses.", ["Londres", "guerra.", "choques", "meses."], card=title("Londres manda la Marina", "Fuente: Wikipedia", "1975 – 1976"))]),
        story("ota", "Keflavik", [-21, 64, 3000], ["is"], [pin(KEF, "BASE DE KEFLAVIK")],
              [sc("pergamino", "La carta de Islandia", titulo="BASE DE KEFLAVIK", sub="La OTAN la necesitaba", flags=["is"], sellos=[{"text": "O CIERRO", "t": 1.8}])],
              [L("Entonces Islandia usó su mejor carta. Amenazó con cerrar la base de la OTAN en su isla.", ["Islandia", "carta.", "cerrar", "OTAN"], card=title("«O me ayudan, o cierro la base»", "Fuentes: Wikipedia · The Archive", "1976"))]),
        story("fin", "Islandia", [-15, 62, 1700], ["is", "gb"], [],
              [sc("periodico", "Junio de 1976", titulo="ISLANDIA GANA", sello="200 MILLAS", tachar=False, sello_t=1.2)],
              [L("Funcionó. En junio de mil novecientos setenta y seis, los británicos se rindieron.", ["Funcionó.", "1976,", "británicos", "rindieron."], "Funcionó. En junio de 1976, los británicos se rindieron.", title("El Reino Unido cede", "Fuentes: Wikipedia · HK01", "JUN 1976"))]),
        story("q", "Islandia", [-14, 61, 1800], ["is", "gb"], [],
              [sc("redes", "La guerra del bacalao")],
              [L("¿Conocías la guerra del bacalao? Te leo en comentarios.", ["bacalao?", "comentarios."], card=title("¿La conocías?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🐟 Islandia no tiene ejército. Y le ganó una guerra al Reino Unido por el bacalao.\n\n• Los barcos británicos pescaban en sus aguas\n• 1975: Islandia prohíbe pescar a menos de 200 millas y corta las redes a quien entra\n• Londres manda barcos de guerra\n• Islandia amenaza con cerrar la base de la OTAN\n• 1976: el Reino Unido cede\n\n¿La conocías? 👇\n\nFuentes: Wikipedia, nat.is, The Archive. Caricaturas y animaciones: G24.\n#islandia #reinounido #historia #curiosidades #geopolitica #g24",
}
