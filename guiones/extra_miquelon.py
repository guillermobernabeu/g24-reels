# «El trozo de Francia que emborrachó a Estados Unidos»: San Pedro y Miquelón
# Fuentes (26-12-2026, por el buscador): Smithsonian Magazine, The Daily Beast, Atlas Obscura
#  Islas francesas junto a Terranova; Ley Seca 1920-1933; almacén de alcohol; vínculo con las redes de Al Capone; los vecinos dejan la pesca; ruina en 1933
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

SP = [-56.2, 46.8]
A = "al_capone"
GUION = {
    "name": "extra_miquelon",
    "cover_text": ["ATLÁNTICO, 1920", "LA ISLA FRANCESA", "DE AL CAPONE"],
    "cover_cast": [{"who": A, "x": 540, "gest": "brazos"}],
    "hook": {"cam": [-58, 45, 1300], "drift": [0, 0, 1.12], "countries": ["ca"], "pins": [pin(SP, "SAN PEDRO", 0.3)],
             "media": [sc("muelle108", "San Pedro y Miquelón")],
             "lines": [L("Hay un trozo de Francia pegado a Canadá. Y se hizo rico con el alcohol de los gánsteres.", ["Francia", "Canadá.", "rico", "gánsteres."])]},
    "stories": [
        story("que", "San Pedro y Miquelón", [-58, 45, 1500], ["ca"], [pin(SP, "SAN PEDRO")],
              [sc("muelle108", "Unas islas de pescadores", text="Francia en América")],
              [L("Se llama San Pedro y Miquelón. Son unas islas pequeñas, y vivían de pescar bacalao.", ["San", "Pedro", "Miquelón.", "bacalao."], card=title("Francia en América", "Fuente: Smithsonian Magazine", "SAN PEDRO Y MIQUELÓN"))]),
        story("ley", "Estados Unidos", [-70, 38, 900], ["us"], [pin(SP, "SAN PEDRO"), pin([-74, 40.7], "NUEVA YORK")],
              [sc("periodico", "Estados Unidos, 1920", titulo="PROHIBIDO BEBER", sello="LEY SECA", sello_t=1.0, tachar=0), sc("atril", "Al Capone", at("ley2"), who=A, fondo="liso")],
              [L("En mil novecientos veinte, Estados Unidos prohibió el alcohol.", ["1920,", "Estados", "Unidos", "alcohol."], "En 1920, Estados Unidos prohibió el alcohol.", card=title("La Ley Seca", "Fuente: Smithsonian Magazine", "ESTADOS UNIDOS, 1920")),
               L("Pero en las islas mandaba Francia. Allí era legal, y mafiosos como Al Capone lo sabían.", ["Francia.", "legal,", "Al", "Capone"])]),
        story("alm", "San Pedro y Miquelón", [-58, 45, 1500], ["ca"], [pin(SP, "SAN PEDRO")],
              [sc("muelle108", "El gran almacén", text="Whisky, vino y champán")],
              [L("Los pescadores dejaron las redes y se pusieron a descargar botellas.", ["pescadores", "redes", "botellas."], card=title("El almacén de la mafia", "Fuente: Atlas Obscura", "AÑOS VEINTE"))]),
        story("fin", "San Pedro y Miquelón", [-58, 45, 1500], ["ca"], [pin(SP, "SAN PEDRO")],
              [sc("linea78", "De ricos a pobres", hitos=[["1920", "Empieza la|Ley Seca", .3], ["Años 20", "Las islas|se forran", 1.1], ["1933", "Fin de la|Ley Seca", 2.0]], marca=2)],
              [L("En mil novecientos treinta y tres volvió a ser legal beber. Y las islas se arruinaron de golpe.", ["1933", "legal", "arruinaron"], "En 1933 volvió a ser legal beber. Y las islas se arruinaron de golpe.", card=title("Se acabó la fiesta", "Fuente: The Daily Beast", "AÑO 1933"))]),
        story("q", "San Pedro y Miquelón", [-58, 45, 1300], ["ca"], [pin(SP, "SAN PEDRO")],
              [sc("muelle108", "¿Lo sabías?")],
              [L("Hoy siguen siendo Francia. ¿Lo sabías? Te leo en comentarios.", ["Francia.", "sabías?", "comentarios."], card=title("¿Lo sabías?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🥃 Hay un trozo de Francia pegado a Canadá. Y se hizo rico con el alcohol de los gánsteres.\n\n• San Pedro y Miquelón son islas francesas junto a Terranova\n• Durante la Ley Seca de Estados Unidos (1920-1933) fueron un enorme almacén legal de alcohol\n• Muchos vecinos dejaron la pesca para descargar cajas. Las destilerías canadienses dependían de redes como la de Al Capone para venderlo\n• Al acabar la prohibición, en 1933, el negocio se hundió de un día para otro\n\n¿Lo sabías? 👇\n\nFuentes: Smithsonian Magazine, Atlas Obscura, The Daily Beast. Caricaturas y animaciones: G24.\n#francia #canada #alcapone #leyseca #curiosidades #g24",
}
