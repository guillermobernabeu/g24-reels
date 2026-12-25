# «La última capital partida en dos»: Nicosia
# Fuentes (25-12-2026, por el buscador): Lonely Planet, NBC News, Wikipedia (Ledra Street)
#  Línea Verde trazada en 1963-64; 1974, invasión turca del norte; abril de 2008, se abre la calle Ledra; zona vigilada por la ONU
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

NIC = [33.36, 35.17]
O = "casco_azul"
GUION = {
    "name": "extra_nicosia",
    "cover_text": ["CHIPRE", "UNA CAPITAL", "PARTIDA EN DOS"],
    "cover_cast": [{"who": O, "x": 540, "gest": "explica"}],
    "hook": {"cam": [31, 33.5, 2900], "drift": [0, 0, 1.12], "countries": ["cy", "tr"], "pins": [pin(NIC, "NICOSIA", 0.3)],
             "media": [sc("nicosia", "Nicosia, Chipre")],
             "lines": [L("Berlín ya no tiene muro. Pero en Europa queda una capital partida en dos: Nicosia.", ["Berlín", "muro.", "capital", "2:", "Nicosia."], "Berlín ya no tiene muro. Pero en Europa queda una capital partida en 2: Nicosia.")]},
    "stories": [
        story("lin", "Chipre", [32.4, 33.6, 4600], ["cy", "tr"], [pin(NIC, "NICOSIA")],
              [sc("pergamino", "Una raya en el mapa", titulo="LÍNEA VERDE", sub="Nicosia, años 60", flags=["cy"], sellos=[{"text": "TEMPORAL", "t": 2.6}]), sc("garita", "Una isla, dos lados", at("lin2"), a="cy", b="tr", who="soldado_azul", who2="soldado_es", na="Sur", nb="Norte")],
              [L("En los años sesenta, griegos y turcos de la isla se enfrentaron y se trazó una línea para separarlos.", ["60,", "griegos", "turcos", "línea"], "En los años 60, griegos y turcos de la isla se enfrentaron y se trazó una línea para separarlos.", card=title("Una línea que iba a ser temporal", "Fuente: Lonely Planet", "AÑOS 60")),
               L("En mil novecientos setenta y cuatro, Turquía invadió el norte, y ahí se quedó.", ["1974,", "Turquía", "norte,", "quedó."], "En 1974, Turquía invadió el norte, y ahí se quedó.")]),
        story("cal", "Nicosia", [32.6, 33.9, 5200], ["cy"], [pin(NIC, "NICOSIA")],
              [sc("nicosia", "La calle principal"), sc("lista", "En medio, la ONU", at("cal2"), who=O, titulo="EN MEDIO", filas=[["Soldados de la ONU", .6], ["Casas vacías", 1.6], ["Nadie vive", 2.4]])],
              [L("La calle principal quedó cortada con un muro. A un lado, una bandera. Al otro, otra.", ["calle", "cortada", "muro.", "bandera."], card=title("Una calle con dos banderas", "Fuentes: Wikipedia · NBC News", "CALLE LEDRA")),
               L("En medio, una franja vacía que vigila la ONU.", ["medio,", "vacía", "ONU."])]),
        story("abr", "Nicosia", [32.4, 33.6, 4300], ["cy", "tr"], [pin(NIC, "NICOSIA")],
              [sc("nicosia", "Abril de 2008", abre=1.6), sc("nicosia", "Hoy", at("abr2"), abre=-3, text="Con el pasaporte")],
              [L("Pasaron treinta y cuatro años hasta que abrieron un paso, en dos mil ocho.", ["34", "años", "paso,", "2008."], "Pasaron 34 años hasta que abrieron un paso, en 2008.", card=title("Se abre la calle", "Fuente: NBC News", "ABR 2008")),
               L("Hoy cruzas andando, pero enseñando el pasaporte en mitad de la calle.", ["andando,", "pasaporte", "calle."])]),
        story("q", "Chipre", [31, 33.5, 2900], ["cy", "tr"], [pin(NIC, "NICOSIA")],
              [sc("nicosia", "Nicosia", abre=1.0)],
              [L("¿Sabías que quedaba una? Te leo en comentarios.", ["quedaba", "comentarios."], card=title("¿Lo sabías?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🇨🇾 Berlín ya no tiene muro. Pero en Europa queda una capital partida en dos: Nicosia, en Chipre.\n\n• En los años 60 se trazó una línea para separar a griegos y turcos de la isla\n• En 1974, Turquía invadió el norte\n• La calle principal estuvo cortada hasta 2008\n• En medio hay una franja vacía que vigila la ONU\n\n¿Lo sabías? 👇\n\nFuentes: Lonely Planet, NBC News, Wikipedia. Animaciones: G24.\n#chipre #nicosia #fronteras #geopolitica #g24",
}
