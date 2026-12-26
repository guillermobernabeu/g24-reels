# «Rusia le devolvió media isla a China»
# Fuentes (26-12-2026, por el buscador): China Daily, Jamestown Foundation, Trend, Wikipedia
#  Bolshói Ussuriiski / Heixiazi; ocupada por la URSS en 1929; acuerdo de 2004 (Putin) a medias, cerrado el 21-7-2008; mojones el 14-10-2008; frontera de unos 4.300 km; enfrente de Jabárovsk
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

ISL, JAB = [134.75, 48.37], [135.08, 48.48]
P = "vladimir_putin"
GUION = {
    "name": "extra_ussuri",
    "cover_text": ["RUSIA Y CHINA, 2008", "RUSIA DEVOLVIÓ", "MEDIA ISLA"],
    "cover_cast": [{"who": P, "x": 540, "gest": "duda"}],
    "hook": {"cam": [128, 44, 1300], "drift": [0, 0, 1.12], "countries": ["ru", "cn"], "pins": [pin(ISL, "LA ISLA", 0.3)],
             "media": [sc("isla81", "En la unión de dos ríos", parte=2.4)],
             "lines": [L("Rusia le devolvió territorio a China. Y fue Putin quien lo firmó.", ["Rusia", "devolvió", "China.", "Putin", "firmó."])]},
    "stories": [
        story("que", "Rusia", [128, 44, 1500], ["ru", "cn"], [pin(ISL, "LA ISLA")],
              [sc("isla81", "Frente a Jabárovsk", text="Toda soviética")],
              [L("Era una isla en un río, justo en la frontera. Los soviéticos la ocuparon en mil novecientos veintinueve.", ["isla", "río,", "frontera.", "soviéticos", "1929."], "Era una isla en un río, justo en la frontera. Los soviéticos la ocuparon en 1929.", card=title("Una isla en el río", "Fuente: Jamestown Foundation", "RÍO AMUR"))]),
        story("pel", "China", [128, 44, 1500], ["ru", "cn"], [pin(ISL, "LA ISLA")],
              [sc("atril", "Vladímir Putin", who=P, fondo="ru"), sc("pergamino", "El trato", at("pel2"), titulo="MITAD Y MITAD", sub="Frontera cerrada", flags=["ru", "cn"], sello="FIRMADO", sello_t=1.2)],
              [L("China la reclamó durante décadas. Tenían más de cuatro mil kilómetros de frontera, y no se ponían de acuerdo.", ["China", "décadas.", "4.000", "frontera,"], "China la reclamó durante décadas. Tenían más de 4.000 kilómetros de frontera, y no se ponían de acuerdo.", card=title("Décadas de pelea", "Fuente: Trend", "4.300 KM DE FRONTERA")),
               L("Al final la partieron por la mitad.", ["partieron", "mitad."])]),
        story("fin", "China", [128, 44, 1500], ["ru", "cn"], [pin(ISL, "LA ISLA")],
              [sc("isla81", "14 de octubre de 2008", parte=.8, text="Mitad para cada uno")],
              [L("En dos mil ocho pusieron los mojones. Un lado es Rusia, y el otro, China.", ["2008", "mojones.", "Rusia,", "China."], "En 2008 pusieron los mojones. Un lado es Rusia, y el otro, China.", card=title("Se acabó la pelea", "Fuente: China Daily", "2008"))]),
        story("q", "Rusia", [128, 44, 1300], ["ru", "cn"], [pin(ISL, "LA ISLA")],
              [sc("isla81", "¿Buen trato?", parte=.3)],
              [L("¿Tú crees que Putin lo haría hoy? Te leo en comentarios.", ["Putin", "hoy?", "comentarios."], card=title("¿Lo haría hoy?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🗺️ Rusia le devolvió territorio a China. Y fue Putin quien lo firmó.\n\n• Es la isla Bolshói Ussuriiski, que los chinos llaman Heixiazi\n• Está donde se juntan los ríos Amur y Ussuri, frente a la ciudad rusa de Jabárovsk\n• La Unión Soviética la ocupó en 1929, y China nunca lo aceptó\n• El acuerdo se firmó en 2004 y se cerró en 2008: mitad para cada uno\n\n¿Crees que Putin lo haría hoy? 👇\n\nFuentes: China Daily, Jamestown Foundation, Trend, Wikipedia. Caricaturas y animaciones: G24.\n#rusia #china #putin #fronteras #g24",
}
