# «El río que movió la frontera»
# Fuentes (26-12-2026, por el buscador): National Park Service (Chamizal), Encyclopedia.com, México Desconocido
#  1864 inundación, el río se va al sur; arbitraje de 1911, EE. UU. lo rechaza; Kennedy acepta en 1963; entrega simbólica 1964 López Mateos y Johnson; canal de hormigón de 7 km
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

JUA = [-106.47, 31.75]
J, V = "lyndon_johnson", "pescador"
GUION = {
    "name": "extra_chamizal",
    "cover_text": ["MÉXICO Y ESTADOS UNIDOS", "UN RÍO MOVIÓ", "LA FRONTERA"],
    "cover_cast": [{"who": J, "x": 540, "gest": "duda"}],
    "hook": {"cam": [-104, 32, 3600], "drift": [0, 0, 1.1], "countries": ["us", "mx"], "pins": [pin(JUA, "EL CHAMIZAL", 0.3)],
             "media": [sc("cauce72", "Río Bravo, 1864", mueve=1)],
             "lines": [L("Un río se movió, y un trozo de México apareció en Estados Unidos.", ["río", "movió,", "México", "Estados", "Unidos."])]},
    "stories": [
        story("que", "México y Estados Unidos", [-104, 30, 4000], ["us", "mx"], [pin(JUA, "EL CHAMIZAL")],
              [sc("cauce72", "La frontera es el río", mueve=1, text="El Chamizal")],
              [L("La frontera es el río Bravo. En mil ochocientos sesenta y cuatro hubo una riada, y el agua cambió de camino.", ["río", "Bravo.", "1864", "riada,", "camino."], "La frontera es el río Bravo. En 1864 hubo una riada, y el agua cambió de camino.", card=title("La riada de 1864", "Fuente: National Park Service", "EL RÍO BRAVO"))]),
        story("pel", "México y Estados Unidos", [-104, 30, 4000], ["us", "mx"], [pin(JUA, "EL CHAMIZAL")],
              [sc("pergamino", "Los jueces, 1911", titulo="SENTENCIA", sub="Una parte para cada uno", flags=["mx", "us"], sello="RECHAZADA", sello_t=2.2)],
              [L("México lo reclamó cien años. Unos jueces le dieron parte de razón, y Estados Unidos dijo que no.", ["cien", "años.", "jueces", "razón,", "no."], card=title("Cien años de pelea", "Fuente: National Park Service", "ARBITRAJE DE 1911"))]),
        story("fin", "México y Estados Unidos", [-104, 30, 4000], ["us", "mx"], [pin(JUA, "EL CHAMIZAL")],
              [sc("atril", "Lyndon Johnson", who=J, fondo="us"), sc("cauce72", "Para que no se mueva más", at("fin2"), canal=1, text="Un canal de hormigón")],
              [L("En los años sesenta, Estados Unidos lo devolvió.", ["sesenta,", "devolvió."], card=title("Se lo devuelven", "Fuente: National Park Service", "1964")),
               L("Y metieron el río en un canal de hormigón, para que no se moviera nunca más.", ["río", "canal", "hormigón,", "nunca", "más."])]),
        story("q", "México y Estados Unidos", [-104, 30, 3600], ["us", "mx"], [pin(JUA, "EL CHAMIZAL")],
              [sc("cauce72", "¿De quién era?", mueve=1)],
              [L("Si el río se mueve, ¿se mueve el país? Te leo en comentarios.", ["mueve,", "país?", "comentarios."], card=title("¿Se mueve el país?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🌊 Un río se movió, y un trozo de México apareció en Estados Unidos.\n\n• Se llama El Chamizal y está entre Ciudad Juárez y El Paso\n• En 1864 una riada empujó el río Bravo hacia el sur\n• Un arbitraje lo repartió en 1911, y Estados Unidos lo rechazó\n• Kennedy aceptó devolver la mayor parte en 1963, y Johnson y López Mateos lo celebraron en la frontera en 1964\n• El río quedó encerrado en un canal de hormigón de unos 7 kilómetros\n\nSi el río se mueve, ¿se mueve el país? 👇\n\nFuentes: National Park Service, México Desconocido. Caricaturas y animaciones: G24.\n#mexico #estadosunidos #fronteras #curiosidades #g24",
}
