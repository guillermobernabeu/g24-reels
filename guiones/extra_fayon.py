# «El campanario que sale del agua»
# Fuentes (26-12-2026, por el buscador): La Comarca, esdiario, Turismo de Aragón
#  Fayón, Zaragoza; embalse de Ribarroja 1958-1967 (Enher); en noviembre de 1967 quedaban familias esperando la casa nueva; unos 1.700 vecinos, 750 al pueblo nuevo; asoma la torre
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

FAY = [0.34, 41.24]
V = "pensionista"
GUION = {
    "name": "extra_fayon",
    "cover_text": ["FAYÓN, ZARAGOZA, 1967", "UN PUEBLO ENTERO", "BAJO EL AGUA"],
    "cover_cast": [{"who": V, "x": 540, "gest": "duda"}],
    "hook": {"cam": [-3.7, 40, 2000], "drift": [0, 0, 1.12], "countries": ["es"], "pins": [pin(FAY, "FAYÓN", 0.3)],
             "media": [sc("torre71", "Fayón, Zaragoza")],
             "lines": [L("Este campanario sale del agua. Debajo hay un pueblo entero.", ["campanario", "agua.", "Debajo", "pueblo"])]},
    "stories": [
        story("que", "España", [-3.7, 40, 2900], ["es"], [pin(FAY, "FAYÓN")],
              [sc("torre71", "Noviembre de 1967", sube=1)],
              [L("Es Fayón, en Zaragoza. En mil novecientos sesenta y siete lo tapó un pantano.", ["Fayón,", "Zaragoza.", "1967", "pantano."], "Es Fayón, en Zaragoza. En 1967 lo tapó un pantano.", card=title("El pantano de Ribarroja", "Fuente: La Comarca", "1967"))]),
        story("esp", "España", [-3.7, 40, 2900], ["es"], [pin(FAY, "FAYÓN")],
              [sc("maletas", "La mudanza", destino="FAYÓN NUEVO"), sc("lista", "El pueblo se partió", at("esp2"), who=V, titulo="LOS VECINOS", filas=[["Eran unos 1.700", .3], ["Al nuevo: 750", 1.4], ["El resto, fuera", 2.4]])],
              [L("Cuando subió el agua, aún quedaban familias dentro. Su casa nueva no estaba terminada.", ["subió", "familias", "dentro.", "terminada."], card=title("Casas sin terminar", "Fuente: La Comarca", "AÚN HABÍA GENTE")),
               L("De unos mil setecientos vecinos, ni la mitad se fue al pueblo nuevo.", ["vecinos,", "mitad", "nuevo."], "De unos 1.700 vecinos, ni la mitad se fue al pueblo nuevo.")]),
        story("hoy", "España", [-3.7, 40, 2900], ["es"], [pin(FAY, "FAYÓN")],
              [sc("torre71", "Hoy", text="Solo asoma la torre")],
              [L("Hoy solo asoma la torre de la iglesia, en mitad del embalse.", ["asoma", "torre", "iglesia,", "embalse."], card=title("Solo queda la torre", "Fuente: Turismo de Aragón", "HOY"))]),
        story("q", "España", [-3.7, 40, 2200], ["es"], [pin(FAY, "FAYÓN")],
              [sc("torre71", "¿Conoces otro?")],
              [L("¿Conoces otro pueblo bajo el agua? Te leo en comentarios.", ["pueblo", "agua?", "comentarios."], card=title("¿Conoces otro?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "⛪ Este campanario sale del agua. Debajo hay un pueblo entero.\n\n• Fayón (Zaragoza) quedó bajo el embalse de Ribarroja en noviembre de 1967\n• Todavía quedaban familias que esperaban a que terminaran su casa nueva\n• De unos 1.700 vecinos, unos 750 se mudaron al pueblo nuevo\n• Hoy asoma la torre de la iglesia\n\n¿Conoces otro pueblo bajo el agua? 👇\n\nFuentes: La Comarca, Turismo de Aragón. Caricaturas y animaciones: G24.\n#fayon #zaragoza #aragon #pantanos #g24",
}
