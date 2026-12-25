# «El país que nació porque dos círculos no se tocaban»: el Estado Libre del Cuello de Botella, 1919-1923
# Fuentes (25-12-2026, por el buscador): Wikipedia, Big Think, Sonntagsblatt, KuLaDig
#  10-01-1919 a 25-02-1923; cabezas de puente de 30 km en Coblenza (EE. UU.) y Maguncia (Francia); capital Lorch; billetes propios; contrabando de vino; nunca reconocido
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

LOR, BER = [7.8, 50.04], [13.4, 52.52]
B = "burgues"
GUION = {
    "name": "extra_botella",
    "cover_text": ["ALEMANIA, 1919", "UN PAÍS POR", "UN ERROR DE COMPÁS"],
    "cover_cast": [{"who": B, "x": 540, "gest": "brazos"}],
    "hook": {"cam": [9.5, 49, 2700], "drift": [0, 0, 1.12], "countries": ["de"], "pins": [pin(LOR, "LORCH", 0.3)],
             "media": [sc("cuello", "Dos círculos en un mapa")],
             "lines": [L("Este país nació porque dos círculos dibujados en un mapa no llegaban a tocarse.", ["país", "2", "círculos", "mapa", "tocarse."], "Este país nació porque 2 círculos dibujados en un mapa no llegaban a tocarse.")]},
    "stories": [
        story("cir", "Alemania", [8.5, 49, 3600], ["de", "fr"], [pin(LOR, "LORCH")],
              [sc("pergamino", "Fin de la guerra", titulo="OCUPACIÓN DEL RIN", sub="Alemania, 1919", flags=["fr", "us", "gb"], sellos=[{"text": "30 KM", "t": 2.6}]), sc("cuello", "Un hueco en medio", at("cir2"), text="Año 1919")],
              [L("Alemania había perdido la primera guerra mundial, y los ganadores ocuparon trozos junto al río Rin.", ["Alemania", "guerra", "ocuparon", "Rin."], card=title("Alemania, ocupada", "Fuente: Wikipedia", "1919")),
               L("Los marcaron con círculos de treinta kilómetros. Pero entre dos de ellos quedó un hueco.", ["círculos", "30", "2", "hueco."], "Los marcaron con círculos de 30 kilómetros. Pero entre 2 de ellos quedó un hueco.", card=title("El hueco entre dos círculos", "Fuente: Big Think", "30 KM"))]),
        story("pai", "Lorch", [8.8, 49, 3800], ["de"], [pin(LOR, "LORCH")],
              [sc("atril", "El alcalde de Lorch", who=B, fondo="liso"), sc("carreta", "De noche, junto al Rin", at("pai2"), text="Contrabando")],
              [L("Los pueblos del hueco se quedaron aislados. Así que se declararon Estado libre del Cuello de Botella.", ["aislados.", "Estado", "libre", "Cuello", "Botella."], card=title("El Cuello de Botella", "Fuente: Sonntagsblatt", "ENERO 1919")),
               L("Tenían capital y billetes propios. Y vivían, en buena parte, del contrabando de vino.", ["capital", "billetes", "contrabando", "vino."], card=title("Billetes y contrabando", "Fuentes: Wikipedia · Sonntagsblatt", "LORCH"))]),
        story("fin", "Lorch", [8.8, 49, 3400], ["de"], [pin(LOR, "LORCH")],
              [sc("periodico", "Febrero de 1923", titulo="SE ACABÓ EL PAÍS", sello="1923", sello_t=1.8, tachar=False), sc("lista", "Hoy", at("fin2"), who="conductora", titulo="PARA TURISTAS", filas=[["Pasaporte", .3], ["Vino", .9], ["Y la historia", 1.5]])],
              [L("Duró cuatro años, hasta que entraron los franceses en mil novecientos veintitrés.", ["4", "años,", "franceses", "1923."], "Duró 4 años, hasta que entraron los franceses en 1923.", card=title("Duró cuatro años", "Fuente: Wikipedia", "1919 – 1923")),
               L("Hoy la zona lo usa para atraer turistas, con pasaporte y todo.", ["turistas,", "pasaporte"], card=title("Hoy es un reclamo turístico", "Fuente: Sonntagsblatt", "HOY"))]),
        story("q", "Lorch", [9.5, 49, 2700], ["de"], [pin(LOR, "LORCH")],
              [sc("cuello", "El Cuello de Botella")],
              [L("¿Conoces alguna frontera más absurda? Te leo en comentarios.", ["frontera", "absurda?", "comentarios."], card=title("¿Una frontera más absurda?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🍾 Este país nació porque dos círculos dibujados en un mapa no llegaban a tocarse.\n\n• En 1919, los ganadores de la guerra ocuparon zonas de 30 km junto al Rin\n• Entre dos de ellas quedó un hueco, y sus pueblos se declararon Estado Libre del Cuello de Botella\n• Tenían capital, billetes propios y mucho contrabando de vino. Nadie lo reconoció\n• Duró hasta 1923. Hoy atrae turistas con su propio pasaporte\n\n¿Conoces alguna frontera más absurda? 👇\n\nFuentes: Wikipedia, Big Think, Sonntagsblatt. Caricaturas y animaciones: G24.\n#alemania #fronteras #curiosidades #historia #g24",
}
