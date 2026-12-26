# «Dos rombos, y a la cama»
# Fuentes (26-12-2026, por el buscador): Revista de Educación (1965, Ministerio), Wikipedia (Familia Telerín)
#  un rombo: no apto para menores de 14; dos: menores de 18; luego la escala pasó a 13 y 16 para acercarla a la censura del cine; Familia Telerín, 1964
#  no se dan fechas de inicio ni de fin (no confirmadas)
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

MAD = [-3.7, 40.4]
C, X = "conductora", "censor"
GUION = {
    "name": "extra_rombos",
    "cover_text": ["LA TELE DE FRANCO", "DOS ROMBOS", "Y A LA CAMA"],
    "cover_cast": [{"who": X, "x": 540, "gest": "senala"}],
    "hook": {"cam": [-3.7, 40, 2000], "drift": [0, 0, 1.12], "countries": ["es"], "pins": [pin(MAD, "MADRID", 0.3)],
             "media": [sc("rombos", "España, años 60", n=2, cama=1)],
             "lines": [L("Si en la tele salían dos rombos, los niños se iban a la cama.", ["tele", "dos", "rombos,", "niños", "cama."])]},
    "stories": [
        story("uno", "España", [-3.7, 40, 3000], ["es"], [pin(MAD, "MADRID")],
              [sc("rombos", "Un rombo", n=1, edad="-14"), sc("rombos", "Dos rombos", at("uno2"), n=2, edad="-18")],
              [L("Era un aviso de la tele de Franco. Un rombo en la esquina: prohibido a menores de catorce.", ["aviso", "Franco.", "rombo", "esquina:", "catorce."], card=title("Un rombo, dos rombos", "Fuente: Revista de Educación, 1965", "TELEVISIÓN ESPAÑOLA")),
               L("Dos rombos: prohibido a menores de dieciocho.", ["Dos", "rombos:", "dieciocho."])]),
        story("cam", "España", [-3.7, 40, 3000], ["es"], [pin(MAD, "MADRID")],
              [sc("lista", "El cambio", who=X, titulo="NUEVAS EDADES", filas=[["Un rombo: 13 años", .5], ["Dos rombos: 16", 1.6], ["Como en el cine", 2.8]])],
              [L("Luego bajaron las edades, a trece y dieciséis. Querían la misma regla que en el cine.", ["bajaron", "trece", "dieciséis.", "cine."], card=title("Como en el cine", "Fuente: Revista de Educación, 1965", "LA NORMA CAMBIA"))]),
        story("tel", "España", [-3.7, 40, 3000], ["es"], [pin(MAD, "MADRID")],
              [sc("rombos", "Hora de dormir", n=0, cama=1, text="Familia Telerín, 1964")],
              [L("Y para que nadie protestara, unos dibujos mandaban a dormir a los niños: la Familia Telerín.", ["dibujos", "dormir", "niños:", "Familia", "Telerín."], card=title("Los que mandaban a dormir", "Fuente: Wikipedia", "1964"))]),
        story("q", "España", [-3.7, 40, 2200], ["es"], [pin(MAD, "MADRID")],
              [sc("rombos", "¿Te acuerdas?", n=2)],
              [L("¿A ti te mandaban a la cama? Te leo en comentarios.", ["cama?", "comentarios."], card=title("¿Te acuerdas?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "📺 Si en la tele salían dos rombos, los niños se iban a la cama.\n\n• Un rombo blanco en la esquina: no apto para menores de 14 años. Dos rombos: para menores de 18\n• Más tarde las edades bajaron a 13 y 16, para acercarse a la norma del cine\n• Desde 1964, los dibujos de la Familia Telerín avisaban a los pequeños de la hora de dormir\n\n¿A ti te mandaban a la cama? 👇\n\nFuentes: Revista de Educación (1965), Wikipedia. Caricaturas y animaciones: G24.\n#tele #rombos #nostalgia #historiadeespaña #g24",
}
