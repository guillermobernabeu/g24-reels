# «El pueblo español que está dentro de Francia»: Llívia
# Fuentes (25-12-2026, por el buscador): Vozpópuli, Xataka, EcuRed, El Faro de Melilla, Amusing Planet, Wikipedia
#  Tratado de los Pirineos 1659: 33 pueblos a Francia; Llívia era villa (Carlos V, 1528); acuerdo de Llívia 12-11-1660; carretera de libre circulación (Bayona, 1866); guerra de los stops, años 70
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, clip, im, pin, sc, story, title, who

LLI = [1.98, 42.465]
GUION = {
    "name": "extra_llivia",
    "cover_text": ["ESPAÑA EN FRANCIA", "SE SALVÓ", "POR UNA PALABRA"],
    "cover_cast": [{"who": "felipe_iv", "x": 310, "gest": "explica"}, {"who": "luis_xiv", "x": 770, "gest": "duda"}],
    "hook": {"cam": [1.5, 42.6, 2600], "drift": [0, 0, 1.2], "countries": ["es", "fr"], "pins": [pin(LLI, "LLÍVIA", 0.4)],
             "media": [sc("enclave", "Llívia, en Girona")],
             "lines": [L("Este pueblo es de España, pero está rodeado de Francia por todas partes. Y todo por una palabra.", ["España,", "Francia", "palabra."])]},
    "stories": [
        story("don", "Llívia, Girona", [1.98, 42.5, 6500], ["es", "fr"], [pin(LLI, "LLÍVIA")],
              [sc("enclave", "Un trozo de España en Francia")],
              [L("Se llama Llívia y es de Girona. Allí viven unas mil quinientas personas.", ["Llívia", "Girona.", "1.500"], "Se llama Llívia y es de Girona. Allí viven unas 1.500 personas.",
                 title("Llívia, España dentro de Francia", "Fuentes: Wikipedia · EcuRed"))]),
        story("tra", "Los Pirineos", [1.5, 42.7, 3200], ["es", "fr"], [pin(LLI, "LLÍVIA")],
              [sc("reyes", "El tratado de 1659", a="felipe_iv", b="luis_xiv", na="Felipe IV", nb="Luis XIV"), sc("pergamino", "La letra pequeña", at("tra2"), titulo="33 PUEBLOS", sub="para Francia", flags=["es", "fr"], sellos=[{"text": "LLÍVIA NO", "t": 2.0}])],
              [L("En mil seiscientos cincuenta y nueve, Felipe Cuarto y Luis Catorce firmaron la paz.", ["1659,", "Felipe", "Luis", "paz."], "En 1659, Felipe IV y Luis XIV firmaron la paz.",
                 title("España entrega 33 pueblos", "Fuentes: Vozpópuli · EcuRed", "1659")),
               L("España tuvo que dar a Francia treinta y tres pueblos de la montaña.", ["Francia", "33", "pueblos"], "España tuvo que dar a Francia 33 pueblos de la montaña.")],
              [who("felipe_iv", at("tra1", "Felipe"), "Felipe IV", "Rey de España", "izq", "explica", at("tra2")), who("luis_xiv", at("tra1", "Luis"), "Luis XIV", "Rey de Francia", "der", "saluda", at("tra2"))]),
        story("vil", "Llívia", [1.98, 42.5, 6500], ["es", "fr"], [pin(LLI, "LLÍVIA")],
              [sc("pergamino", "El título de Llívia", titulo="VILLA DE LLÍVIA", sub="Título de Carlos V, 1528", flags=["es"], sellos=[{"text": "NO ES PUEBLO", "t": 1.8, "color": "verde"}])],
              [L("Pero Llívia no era un pueblo. Tenía título de villa. Así que España se la quedó.", ["Llívia", "pueblo.", "villa.", "quedó."], card=title("No era pueblo, era villa", "Fuentes: Vozpópuli · Xataka", "1660"))]),
        story("sto", "La carretera", [1.95, 42.47, 7500], ["es", "fr"], [pin(LLI, "LLÍVIA")],
              [sc("enclave", "La única carretera"), sc("senal", "La guerra de los stops", at("sto2"))],
              [L("Solo la une a España una carretera que cruza suelo francés.", ["une", "carretera", "francés."], card=title("La guerra de los stops", "Fuente: Xataka", "AÑOS 70")),
               L("En los años setenta, Francia puso allí señales de stop. Y los vecinos las arrancaban una y otra vez.", ["70,", "stop.", "arrancaban"], "En los años 70, Francia puso allí señales de stop. Y los vecinos las arrancaban una y otra vez.")]),
        story("q", "Llívia", [1.7, 42.6, 3600], ["es", "fr"], [pin(LLI, "LLÍVIA")],
              [sc("enclave", "Llívia, en Girona")],
              [L("¿Habías oído hablar de Llívia? Te leo en comentarios.", ["Llívia?", "comentarios."], card=title("¿La conocías?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🏔️ Llívia es un pueblo de Girona rodeado de Francia por todas partes. Y todo por una palabra.\n\n• 1659: España entrega a Francia 33 pueblos de los Pirineos\n• Llívia tenía título de villa, no de pueblo, y se quedó en España\n• Una carretera que cruza suelo francés la une al resto del país\n• En los 70, los vecinos arrancaban los stops que ponía Francia\n\n¿La conocías? 👇\n\nFuentes: Vozpópuli, Xataka, EcuRed. Caricaturas y animaciones: G24.\n#llivia #girona #francia #fronteras #curiosidades #g24",
}
