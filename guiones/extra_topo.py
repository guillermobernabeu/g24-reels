# «El alcalde que pasó 30 años escondido en su casa»: Manuel Cortés, Mijas
# Fuentes (25-12-2026, por el buscador): Ayuntamiento de Mijas (folleto), Wikipedia, FOTW, Equipo Nizkor
#  último alcalde republicano; vuelve de noche el 17-11-1939; su mujer, Juliana, y su hija María guardan el secreto; prescripción de los delitos de la guerra (1969); reaparece el 11-4-1969; murió en 1991; inspiró en parte La trinchera infinita
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

MIJ, MAD = [-4.64, 36.6], [-3.7, 40.42]
M, F = "manuel_cortes", "franco_mayor"
GUION = {
    "name": "extra_topo",
    "cover_text": ["MIJAS, MÁLAGA", "30 AÑOS ESCONDIDO", "EN SU PROPIA CASA"],
    "cover_cast": [{"who": M, "x": 540, "gest": "duda"}],
    "hook": {"cam": [-4.2, 38.6, 2500], "drift": [0, 0, 1.12], "countries": ["es"], "pins": [pin(MIJ, "MIJAS", 0.3)],
             "media": [sc("escondite", "Una casa de Mijas")],
             "lines": [L("Este hombre se escondió en su casa al acabar la guerra, y salió treinta años después.", ["escondió", "guerra,", "30", "después."], "Este hombre se escondió en su casa al acabar la guerra, y salió 30 años después.")]},
    "stories": [
        story("alc", "Mijas", [-4.2, 38.6, 3200], ["es"], [pin(MIJ, "MIJAS")],
              [sc("atril", "Manuel Cortés", who=M, fondo="liso"), sc("escondite", "Noviembre de 1939", at("alc2"), a=1939, b=1945)],
              [L("Manuel Cortés era el alcalde de Mijas, en Málaga, cuando empezó la guerra. Y era del bando que perdió.", ["Manuel", "Cortés", "Mijas,", "perdió."], card=title("El último alcalde republicano", "Fuente: Ayuntamiento de Mijas", "1936")),
               L("Volvió a casa una noche de mil novecientos treinta y nueve. Si lo encontraban, lo podían matar.", ["noche", "1939.", "encontraban,", "matar."], "Volvió a casa una noche de 1939. Si lo encontraban, lo podían matar.")]),
        story("sec", "Mijas", [-4.2, 38.6, 3500], ["es"], [pin(MIJ, "MIJAS")],
              [sc("escondite", "Año tras año", a=1945, b=1968), sc("lista", "El secreto", at("sec2"), who="conductora", titulo="LO SABÍAN", filas=[["Juliana, su mujer", .4], ["María, su hija", 1.3]])],
              [L("Vivió en un hueco de la pared y en un cuarto sin salir. Escuchaba la radio, bajito.", ["hueco", "pared", "radio,", "bajito."], card=title("Una vida detrás de la pared", "Fuente: Ayuntamiento de Mijas", "1939 – 1969")),
               L("Su mujer y su hija guardaron el secreto todos esos años. Ni los vecinos lo sabían.", ["mujer", "hija", "secreto", "vecinos"])]),
        story("sal", "España", [-3.9, 39, 2800], ["es"], [pin(MIJ, "MIJAS"), pin(MAD, "MADRID", .4)],
              [sc("pergamino", "El anuncio de 1969", titulo="PRESCRITOS", sub="Los delitos de la guerra", flags=["es"], sellos=[{"text": "1969", "t": 1.4}]), sc("escondite", "11 de abril de 1969", at("sal2"), sale=True, text="11 de abril de 1969")],
              [L("En mil novecientos sesenta y nueve oyó en la radio que el régimen perdonaba lo de la guerra.", ["1969", "radio", "perdonaba", "guerra."], "En 1969 oyó en la radio que el régimen perdonaba lo de la guerra.", card=title("Lo oyó por la radio", "Fuente: Wikipedia", "1969")),
               L("Y una mañana de abril, el alcalde salió a la calle.", ["abril,", "alcalde", "salió", "calle."], card=title("Vuelve a la calle", "Fuente: Ayuntamiento de Mijas", "11 ABR 1969"))]),
        story("q", "España", [-4.2, 38.6, 2500], ["es"], [pin(MIJ, "MIJAS")],
              [sc("escondite", "Treinta años")],
              [L("Hubo más como él: los llamaron topos. ¿Conocías esta historia? Te leo en comentarios.", ["más", "topos.", "historia?", "comentarios."], card=title("¿La conocías?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🕳️ Este hombre se escondió en su casa al acabar la guerra, y salió treinta años después.\n\n• Manuel Cortés fue el último alcalde republicano de Mijas (Málaga)\n• Volvió en secreto una noche de noviembre de 1939. Solo lo sabían su mujer, Juliana, y su hija, María\n• En 1969 el régimen dio por prescritos los delitos de la guerra, y el 11 de abril volvió a la calle\n• A los que vivieron así los llamaron «topos»\n\n¿Conocías su historia? 👇\n\nFuentes: Ayuntamiento de Mijas, Wikipedia. Caricaturas y animaciones: G24.\n#mijas #malaga #historiadeespaña #posguerra #g24",
}
