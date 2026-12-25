# «El trozo de Reino Unido donde se paga en euros»: Akrotiri y Dhekelia
# Fuentes (25-12-2026, por el buscador): Wikipedia (Akrotiri and Dhekelia), Store norske leksikon (snl.no)
#  1960, independencia de Chipre; Reino Unido se quedó dos zonas, 254 km²; viven miles de chipriotas; se usa el euro; leyes propias
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

AKR, DHE, NIC = [32.97, 34.6], [33.73, 34.99], [33.37, 35.17]
GUION = {
    "name": "extra_chipre",
    "cover_text": ["CHIPRE", "ES REINO UNIDO", "Y SE PAGA EN EUROS"],
    "cover_cast": [{"who": "marino_uk", "x": 540, "gest": "saluda"}],
    "hook": {"cam": [33.2, 37, 2300], "drift": [0, 0, 1.12], "countries": ["cy"], "pins": [pin(AKR, "AKROTIRI", 0.3)],
             "media": [sc("chipre", "En la isla de Chipre")],
             "lines": [L("En este trozo del Reino Unido no se paga en libras. Se paga en euros.", ["Reino", "Unido", "libras.", "euros."])]},
    "stories": [
        story("ind", "Chipre", [33, 38, 2800], ["cy"], [pin(NIC, "NICOSIA")],
              [sc("pergamino", "Año 1960", titulo="INDEPENDENCIA", sub="Chipre, 1960", flags=["cy", "gb"], sellos=[{"text": "MENOS 2 TROZOS", "t": 2.2}]), sc("chipre", "Las dos bases", at("ind2"), text="254 kilómetros cuadrados")],
              [L("Chipre fue colonia británica hasta mil novecientos sesenta.", ["Chipre", "colonia", "1960."], "Chipre fue colonia británica hasta 1960.", card=title("Independientes, casi", "Fuente: Wikipedia", "1960")),
               L("Se hizo independiente, pero Londres se quedó con dos trozos para sus bases militares.", ["independiente,", "Londres", "dos", "bases"])]),
        story("viv", "Chipre", [33.2, 37.4, 3200], ["cy"], [pin(AKR, "AKROTIRI"), pin(DHE, "DHEKELIA")],
              [sc("lista", "Cómo es por dentro", who="marino_uk", titulo="LAS BASES", filas=[["Suelo británico", .3], ["Pueblos chipriotas", 1.6], ["Moneda: el euro", 3.2]])],
              [L("Y dentro de esas bases quedaron pueblos. Así que miles de chipriotas viven en suelo británico.", ["dentro", "pueblos.", "miles", "británico."], card=title("Vecinos en suelo británico", "Fuente: Wikipedia", "AKROTIRI Y DHEKELIA"))]),
        story("mil", "Chipre", [33.5, 36.5, 2000], ["cy"], [pin(AKR, "AKROTIRI")],
              [sc("chipre", "Mirando a Oriente Medio", text="Base de Akrotiri")],
              [L("¿Y para qué las quieren? Desde allí vigilan todo Oriente Medio.", ["para", "vigilan", "Oriente", "Medio."], card=title("Con vistas a Oriente Medio", "Fuente: Wikipedia", "BASES MILITARES"))]),
        story("q", "Chipre", [33.2, 37, 2300], ["cy"], [pin(AKR, "AKROTIRI"), pin(DHE, "DHEKELIA")],
              [sc("chipre", "¿De quién debería ser?")],
              [L("¿Deberían devolverlas a Chipre? Te leo en comentarios.", ["devolverlas", "Chipre?", "comentarios."], card=title("¿Deberían devolverlas?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🇨🇾 En este trozo del Reino Unido no se paga en libras. Se paga en euros.\n\n• Chipre se hizo independiente en 1960, pero Londres se quedó con dos zonas: Akrotiri y Dhekelia, 254 km²\n• Son suelo británico, y dentro viven miles de chipriotas\n• Desde allí el Reino Unido vigila Oriente Medio\n\n¿Deberían devolverlas? 👇\n\nFuentes: Wikipedia, Store norske leksikon. Caricaturas y animaciones: G24.\n#chipre #reinounido #fronteras #geografia #g24",
}
