# «El pueblo español que estuvo 172 años en guerra con Dinamarca»: Huéscar
# Fuentes (25-12-2026, por el buscador): El Debate, Muy Interesante, Escapada Rural, EcuRed
#  declaración 11-11-1809 (corregidor Juan de Murcia); militares españoles retenidos en Dinamarca; documento hallado por el archivero V. González Barberán; paz 11-11-1981
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

HUE, COP = [-2.54, 37.81], [12.57, 55.68]
GUION = {
    "name": "extra_huescar",
    "cover_text": ["UN PUEBLO DE GRANADA", "172 AÑOS EN GUERRA", "CON DINAMARCA"],
    "cover_cast": [{"who": "corregidor", "x": 310, "gest": "brazos"}, {"who": "embajador_dk", "x": 770, "gest": "duda"}],
    "hook": {"cam": [4.5, 48.6, 1700], "drift": [0, 0, 1.12], "countries": ["es", "dk"], "pins": [pin(HUE, "HUÉSCAR", 0.3), pin(COP, "DINAMARCA", 1.0)],
             "media": [sc("pleno", "Huéscar, Granada", who="corregidor", text="Huéscar, 1809")],
             "lines": [L("Un pueblo de Granada estuvo ciento setenta y dos años en guerra con Dinamarca. Y se les había olvidado.", ["Granada", "172", "Dinamarca.", "olvidado."], "Un pueblo de Granada estuvo 172 años en guerra con Dinamarca. Y se les había olvidado.")]},
    "stories": [
        story("nap", "Dinamarca", [7, 50.5, 1950], ["es", "dk", "fr"], [pin(COP, "DINAMARCA"), pin(HUE, "HUÉSCAR", at("nap2"))],
              [sc("velero", "El viaje al norte", flag="es", tierra=True), sc("pergamino", "Napoleón y sus aliados", at("nap2"), titulo="ALIANZA", sub="Francia y Dinamarca", flags=["fr", "dk"], sellos=[{"text": "CONTRA ESPAÑA", "t": 1.0}])],
              [L("En mil ochocientos ocho, miles de soldados españoles estaban destinados en Dinamarca.", ["1808,", "soldados", "Dinamarca."], "En 1808, miles de soldados españoles estaban destinados en Dinamarca.",
                 title("Miles de soldados, atrapados", "Fuentes: El Debate · Muy Interesante", "1808")),
               L("Cuando Napoleón invadió España, los daneses, que eran sus aliados, retuvieron a una parte.", ["Napoleón", "España,", "aliados,", "retuvieron"])]),
        story("dec", "Huéscar", [-2.5, 38.6, 3460], ["es"], [pin(HUE, "HUÉSCAR")],
              [sc("pleno", "El ayuntamiento", who="corregidor", titulo="GUERRA A DINAMARCA", sub="11 de noviembre de 1809", sello="APROBADO", sello_t=1.6), sc("duo", "Una guerra muy tranquila", at("dec2"), a="corregidor", b="embajador_dk", na="Huéscar", nb="Dinamarca", fondo="sol")],
              [L("Huéscar se enfadó. El ayuntamiento se reunió y le declaró la guerra a Dinamarca.", ["Huéscar", "guerra", "Dinamarca."], card=title("El pleno que declaró una guerra", "Fuentes: Muy Interesante · El Debate", "11 NOV 1809")),
               L("No hubo ni un tiro. Pasaron los años, y el papel se quedó en un cajón.", ["tiro.", "papel", "cajón."])],
              [who("corregidor", at("dec1", "ayuntamiento"), "El corregidor", "Huéscar, 1809", "der", "explica", at("dec2"))]),
        story("paz", "Huéscar", [4, 48.4, 1750], ["es", "dk"], [pin(HUE, "HUÉSCAR"), pin(COP, "DINAMARCA", at("paz2"))],
              [sc("lista", "El archivo municipal", who="archivero", titulo="ARCHIVO", filas=[["Actas de 1809", 0.8], ["Guerra a Dinamarca", 1.8], ["Paz: no aparece", 2.8]]), sc("pleno", "El día de la paz", at("paz2"), titulo="PAZ CON DINAMARCA", sub="11 de noviembre de 1981", sello="FIRMADO", sello_t=1.4, color=(30, 130, 70)), sc("duo", "La paz", at("paz2", "paz"), a="archivero", b="embajador_dk", na="Huéscar", nb="Dinamarca", fondo="sol")],
              [L("Hasta que un archivero lo encontró. ¡Seguían en guerra!", ["archivero", "guerra!"], card=title("Un papel olvidado en el archivo", "Fuentes: El Debate · Muy Interesante", "1981")),
               L("Y el once de noviembre de mil novecientos ochenta y uno firmaron la paz, con daneses y todo.", ["11", "1981", "paz,", "daneses"], "Y el 11 de noviembre de 1981 firmaron la paz, con daneses y todo.")],
              [who("archivero", at("paz1", "archivero"), "El archivero", "Huéscar, 1981", "der", "brazos", at("paz2"))]),
        story("q", "Huéscar", [-2.5, 40, 2770], ["es"], [pin(HUE, "HUÉSCAR")],
              [sc("pleno", "Huéscar, Granada", who="archivero", text="En paz desde 1981")],
              [L("¿A qué país le declararía la guerra tu pueblo? Te leo en comentarios.", ["guerra", "pueblo?", "comentarios."], card=title("¿Y tu pueblo, contra quién?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "⚔️ Un pueblo de Granada estuvo 172 años en guerra con Dinamarca. Y se les había olvidado.\n\n• Dinamarca, aliada de Napoleón, retuvo a soldados españoles\n• En 1809, el ayuntamiento de Huéscar le declaró la guerra\n• No hubo ni un tiro y el papel acabó en un cajón\n• La paz se firmó el 11 de noviembre de 1981\n\n¿A qué país le declararía la guerra tu pueblo? 👇\n\nFuentes: El Debate, Muy Interesante, Escapada Rural. Animaciones: G24.\n#huescar #granada #historia #curiosidades #g24",
}
