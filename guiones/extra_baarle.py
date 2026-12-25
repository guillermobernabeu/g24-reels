# «El pueblo donde tu puerta decide tu país»: Baarle
# Fuentes (25-12-2026, por el buscador): Wikipedia (Baarle-Hertog, Baarle-Nassau), Atlas Obscura, Big Think, VRT News, NBC News
#  22 enclaves belgas y 7 contraenclaves neerlandeses; tratados medievales entre los señores de Breda y los duques de Brabante; la dirección la decide la puerta principal; Zeeman partida; en 2020 los no esenciales cerraban en Bélgica y abrían en Países Bajos; en la I Guerra Mundial Alemania no pudo ocuparlos sin cruzar Países Bajos
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title

BAA = [4.93, 51.44]
GUION = {
    "name": "extra_baarle",
    "cover_text": ["UN PUEBLO, DOS PAÍSES", "TU PUERTA", "DECIDE TU PAÍS"],
    "hook": {"cam": [4.9, 51.6, 2600], "drift": [0, 0, 1.2], "countries": ["be", "nl"], "pins": [pin(BAA, "BAARLE", 0.4)],
             "media": [sc("raya", "Una casa, dos países", mueve=True)],
             "lines": [L("En este pueblo, la frontera pasa por dentro de las casas. Y tu país depende de dónde esté tu puerta.", ["frontera", "casas.", "país", "puerta."])]},
    "stories": [
        story("don", "Baarle", [4.93, 51.4, 4200], ["be", "nl"], [pin(BAA, "BAARLE")],
              [sc("parches", "Croquis de Baarle", text="22 trozos belgas"), sc("raya", "La frontera, en la acera", at("don2"), text="La raya está en el suelo")],
              [L("Se llama Baarle. Está en Países Bajos, pero dentro hay veintidós trozos de Bélgica.", ["Baarle.", "Bajos,", "22", "Bélgica."], "Se llama Baarle. Está en Países Bajos, pero dentro hay 22 trozos de Bélgica.",
                 title("22 trozos de Bélgica en Países Bajos", "Fuentes: Wikipedia · Atlas Obscura")),
               L("Y dentro de esos trozos hay otros siete que vuelven a ser de Países Bajos.", ["dentro", "7", "Bajos."], "Y dentro de esos trozos hay otros 7 que vuelven a ser de Países Bajos.")]),
        story("his", "Baarle", [4.9, 51.3, 3400], ["be", "nl"], [pin(BAA, "BAARLE")],
              [sc("pergamino", "Los pactos medievales", titulo="REPARTO DE TIERRAS", sub="Breda y Brabante, Edad Media", flags=["nl", "be"], sellos=[{"text": "A TROZOS", "t": 2.2}])],
              [L("La culpa es de dos nobles de la Edad Media, que se repartieron las tierras campo a campo.", ["nobles", "Media,", "campo"], card=title("Un reparto de la Edad Media", "Fuente: Big Think"))]),
        story("pue", "Baarle", [4.93, 51.4, 4600], ["be", "nl"], [pin(BAA, "BAARLE")],
              [sc("raya", "La regla de la puerta", mueve=True, text="Manda la puerta")],
              [L("Si la raya parte tu casa, manda la puerta principal. Donde esté la puerta, pagas los impuestos.", ["raya", "puerta", "impuestos."], card=title("Manda la puerta de la calle", "Fuentes: Wikipedia · Atlas Obscura"))]),
        story("vir", "Baarle", [4.93, 51.3, 3800], ["be", "nl"], [pin(BAA, "BAARLE")],
              [sc("tienda", "Una tienda, dos leyes", text="Dos países, dos leyes")],
              [L("En la pandemia fue un lío. En el lado belga las tiendas de ropa cerraban, y en el otro seguían abiertas.", ["pandemia", "belga", "cerraban,", "abiertas."], card=title("La pandemia, a dos velocidades", "Fuentes: VRT · NBC News", "MAR 2020"))]),
        story("gue", "Bélgica", [4.8, 51.1, 2600], ["be", "nl", "de"], [pin(BAA, "BAARLE")],
              [sc("parches", "La isla belga", text="Sin ocupar")],
              [L("Y en la Primera Guerra Mundial, Alemania no pudo ocupar estos trozos de Bélgica. Tenía que cruzar un país neutral.", ["Primera", "Alemania", "Bélgica.", "neutral."], card=title("El trozo que Alemania no ocupó", "Fuente: Wikipedia", "1914 – 1918"))]),
        story("q", "Baarle", [4.9, 51.6, 2600], ["be", "nl"], [pin(BAA, "BAARLE")],
              [sc("raya", "Una casa, dos países", mueve=True)],
              [L("Y tú, ¿en qué lado pondrías la puerta? Te leo en comentarios.", ["lado", "puerta?", "comentarios."], card=title("¿En qué lado pondrías la puerta?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🚪 En Baarle, la frontera pasa por dentro de las casas. Y tu país depende de dónde esté tu puerta.\n\n• 22 trozos de Bélgica dentro de Países Bajos\n• Y dentro de ellos, 7 trozos que vuelven a ser de Países Bajos\n• Viene de un reparto de tierras de la Edad Media\n• En la pandemia, un lado cerraba y el otro no\n\n¿En qué lado pondrías la puerta? 👇\n\nFuentes: Wikipedia, Atlas Obscura, Big Think, VRT, NBC News. Animaciones: G24.\n#baarle #fronteras #belgica #paisesbajos #curiosidades #g24",
}
