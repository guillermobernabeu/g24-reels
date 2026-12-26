# «La isla que se disputan Canadá y Estados Unidos»
# Fuentes (26-12-2026, por el buscador): CBC, Bangor Daily News, The World, Atlas Obscura, Global News
#  Machias Seal Island; faro británico de 1832, Canadá lo hereda en 1867; fareros allí por soberanía aunque es automático; zona gris de unas 280 millas cuadradas (725 km²); langosta; 1984, La Haya: la dejaron fuera
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

ISL = [-67.10, 44.50]
C = "conductora"
GUION = {
    "name": "extra_machias",
    "cover_text": ["CANADÁ – ESTADOS UNIDOS", "PELEAN POR UNA ISLA", "Y POR SUS LANGOSTAS"],
    "cover_cast": [{"who": C, "x": 540, "gest": "brazos"}],
    "hook": {"cam": [-74, 47, 1100], "drift": [0, 0, 1.15], "countries": ["ca", "us"], "pins": [pin(ISL, "LA ISLA", 0.3)],
             "media": [sc("faro", "Isla Machias Seal", barcos=1)],
             "lines": [L("Canadá y Estados Unidos llevan dos siglos peleando por esta isla. Tiene un faro y muchos pájaros.", ["Canadá", "Estados", "Unidos", "dos", "siglos", "isla.", "faro"])]},
    "stories": [
        story("far", "Canadá", [-72, 45, 1700], ["ca", "us"], [pin(ISL, "MACHIAS SEAL")],
              [sc("faro", "El faro, de 1832", text="Funciona solo")],
              [L("El faro funciona solo. Pero Canadá manda allí a dos personas a vivir, para que se note que es suyo.", ["faro", "solo.", "Canadá", "personas", "suyo."], card=title("Un faro para marcar", "Fuente: Atlas Obscura", "DESDE 1832"))]),
        story("lan", "Canadá", [-72, 45, 1700], ["ca", "us"], [pin(ISL, "MACHIAS SEAL")],
              [sc("faro", "La zona gris", barcos=1, text="Aquí pescan los dos")],
              [L("Lo que importa está debajo: langostas. En esas aguas pescan los dos países a la vez.", ["debajo:", "langostas.", "pescan", "dos", "vez."], card=title("La guerra de la langosta", "Fuente: CBC", "LA ZONA GRIS")),
               L("Y cada uno, con sus propias normas.", ["cada", "propias", "normas."])]),
        story("juz", "Canadá", [-72, 45, 1700], ["ca", "us"], [pin(ISL, "MACHIAS SEAL")],
              [sc("pergamino", "La Haya, 1984", titulo="TRIBUNAL DE LA HAYA", sub="Frontera marítima, 1984", flags=["ca", "us"], sello="FALTA LA ISLA", sello_t=2.2)],
              [L("En mil novecientos ochenta y cuatro un tribunal les repartió el mar. Pero ellos no preguntaron por la isla.", ["1984", "tribunal", "mar.", "no", "preguntaron", "isla."], "En 1984 un tribunal les repartió el mar. Pero ellos no preguntaron por la isla.", card=title("Nadie quiso preguntar", "Fuente: Bangor Daily News", "1984"))]),
        story("q", "Canadá", [-74, 47, 1200], ["ca", "us"], [pin(ISL, "LA ISLA")],
              [sc("faro", "¿De quién es?")],
              [L("¿A quién se la darías tú? Te leo en comentarios.", ["quién", "darías", "comentarios."], card=title("¿A quién se la das?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🦞 Canadá y Estados Unidos llevan dos siglos peleando por esta isla. Tiene un faro y muchos pájaros.\n\n• La isla Machias Seal está frente a Maine y Nuevo Brunswick. El faro es de 1832\n• Es automático, pero Canadá mantiene fareros allí para reforzar que es suya\n• Alrededor hay una «zona gris» donde pescan langosta los dos países\n• En 1984 el Tribunal de La Haya fijó su frontera marítima en la zona, pero los dos países dejaron la isla fuera del caso\n\n¿A quién se la darías? 👇\n\nFuentes: CBC, Bangor Daily News, Atlas Obscura, The World. Animaciones: G24.\n#canada #estadosunidos #fronteras #geografia #g24",
}
