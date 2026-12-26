# «Hollywood construyó Pekín en un pueblo de Madrid»
# Fuentes (26-12-2026, por el buscador): Secuencias (UAM), Filmoteca de Catalunya, Film Madrid, Universidad de Sevilla, Carta de España
#  «55 días en Pekín»; Las Matas; rodaje desde el 2-7-1962; más de 100 edificios en el diseño; extras de los pueblos cercanos; luces del ejército español; Bronston; Palacio Real en «El capitán Jones»
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

MAT = [-3.9, 40.55]
B, A, F = "samuel_bronston", "ava_gardner", "franco_mayor"
GUION = {
    "name": "extra_pekin",
    "cover_text": ["LAS MATAS, MADRID, 1962", "PEKÍN", "ESTABA EN MADRID"],
    "cover_cast": [{"who": B, "x": 300, "gest": "explica"}, {"who": A, "x": 780, "gest": "saluda"}],
    "hook": {"cam": [-3.7, 40, 2000], "drift": [0, 0, 1.12], "countries": ["es"], "pins": [pin(MAT, "LAS MATAS", 0.3)],
             "media": [sc("pekin", "Las Matas, Madrid")],
             "lines": [L("Hollywood construyó Pekín en un pueblo de Madrid.", ["Hollywood", "Pekín", "pueblo", "Madrid."])]},
    "stories": [
        story("que", "España", [-3.7, 40, 3000], ["es"], [pin(MAT, "LAS MATAS")],
              [sc("pekin", "55 días en Pekín", who=A), sc("pekin", "Por detrás", at("que2"), detras=1, text="Más de 100 edificios")],
              [L("Fue en Las Matas, en mil novecientos sesenta y dos. Rodaban Cincuenta y cinco días en Pekín, con Ava Gardner.", ["Matas,", "1962.", "Pekín,", "Ava", "Gardner."], "Fue en Las Matas, en 1962. Rodaban 55 días en Pekín, con Ava Gardner.", card=title("55 días en Pekín", "Fuente: Secuencias (UAM)", "VERANO DE 1962")),
               L("Diseñaron más de cien edificios, con puertas y murallas. Todo decorado.", ["cien", "edificios,", "murallas.", "decorado."])]),
        story("ext", "España", [-3.7, 40, 3000], ["es"], [pin(MAT, "LAS MATAS")],
              [sc("pekin", "Los extras", text="Vecinos de los pueblos")],
              [L("Muchos chinos de la película eran vecinos de los pueblos de al lado. Y los focos los puso el Ejército.", ["chinos", "vecinos", "pueblos", "focos", "Ejército."], card=title("Vecinos disfrazados", "Fuente: Secuencias (UAM)", "LOS EXTRAS"))]),
        story("fra", "España", [-3.7, 40, 3000], ["es"], [pin([-3.7, 40.4], "MADRID")],
              [sc("duo", "El productor y Franco", a=B, b=F, na="Bronston", nb="Franco"), sc("lista", "¿Qué ganaba?", at("fra2"), who=F, titulo="PARA FRANCO", filas=[["Dólares", .3], ["Buena imagen", 1.0], ["Trabajo", 1.7]])],
              [L("El productor, Samuel Bronston, se llevaba bien con Franco. Rodó hasta en el Palacio Real.", ["Bronston,", "Franco.", "Palacio", "Real."], card=title("Le abrieron el Palacio Real", "Fuente: Universidad de Sevilla", "SAMUEL BRONSTON")),
               L("A Franco le venía bien: dólares, y buena imagen.", ["Franco", "dólares,", "imagen."])]),
        story("q", "España", [-3.7, 40, 2200], ["es"], [pin(MAT, "LAS MATAS")],
              [sc("pekin", "¿La has visto?")],
              [L("¿Has visto la película? Te leo en comentarios.", ["película?", "comentarios."], card=title("¿La has visto?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🎬 Hollywood construyó Pekín en un pueblo de Madrid.\n\n• En el verano de 1962 se rodó en Las Matas «55 días en Pekín», con Ava Gardner, Charlton Heston y David Niven\n• El decorado se diseñó con más de 100 edificios\n• Muchos extras eran vecinos de los pueblos cercanos, y las luces las puso el Ejército español\n• El productor, Samuel Bronston, tenía buena relación con el régimen: para otra película le dejaron rodar en el Palacio Real\n\n¿La has visto? 👇\n\nFuentes: revista Secuencias (UAM), Filmoteca de Catalunya, Universidad de Sevilla. Caricaturas y animaciones: G24.\n#cine #lasmatas #madrid #historiadeespaña #g24",
}
