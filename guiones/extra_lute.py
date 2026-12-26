# «El Lute: del tren en marcha a la carrera de Derecho»
# Fuentes (26-12-2026, por el buscador): UPI (20-6-1981), Wikipedia, IMDb
#  Eleuterio Sánchez; condena a muerte por un atraco con un muerto (él lo negó; UPI: disparó un cómplice); Franco conmuta a 30 años; salta de un tren, cruza un lago, huye en moto, 12 días; se escapa de El Puerto en 1971; 1973 detenido; aprende a leer en la cárcel, Derecho; indulto en junio de 1981; Boney M., «El Lute», 1979
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

MAD, PTO = [-3.7, 40.42], [-6.23, 36.6]
P, F = "eleuterio_sanchez", "franco_mayor"
GUION = {
    "name": "extra_lute",
    "cover_text": ["EL LUTE", "SALTÓ DE UN TREN", "EN MARCHA"],
    "cover_cast": [{"who": P, "x": 540, "gest": "brazos"}],
    "hook": {"cam": [-3.7, 39.4, 2400], "drift": [0, 0, 1.12], "countries": ["es"], "pins": [pin(MAD, "ESPAÑA", 0.3)],
             "media": [sc("fuga", "El Lute", who=P, salta=1)],
             "lines": [L("Este hombre saltó de un tren en marcha. Y acabó estudiando Derecho.", ["saltó", "tren", "marcha.", "Derecho."])]},
    "stories": [
        story("con", "España", [-3.7, 39.4, 3000], ["es"], [pin(MAD, "MADRID")],
              [sc("atril", "Eleuterio Sánchez", who=P, fondo="liso"), sc("duo", "La pena, conmutada", at("con2"), a=F, b=P, na="Franco", nb="El Lute")],
              [L("Era el Lute. No sabía leer, y lo condenaron a muerte por un atraco con un muerto.", ["Lute.", "leer,", "muerte", "atraco"], card=title("Condenado a muerte", "Fuente: UPI, 1981", "AÑOS 60")),
               L("Él siempre dijo que no disparó. Franco le cambió la pena por treinta años.", ["no", "disparó.", "Franco", "treinta", "años."])]),
        story("fug", "España", [-3.7, 39.2, 3000], ["es"], [pin(PTO, "EL PUERTO DE SANTA MARÍA")],
              [sc("fuga", "La primera fuga", who=P, moto=1, text="12 días huyendo"), sc("periodico", "1971", at("fug2"), titulo="SE FUGA EL LUTE", sello="OTRA VEZ", sello_t=1.6, tachar=False)],
              [L("Saltó del tren, cruzó un lago a nado y se fue en moto. Lo pillaron a los doce días.", ["tren,", "lago", "nado", "moto.", "doce", "días."], card=title("La gran fuga", "Fuente: UPI, 1981", "PRIMERA FUGA")),
               L("Y se volvió a escapar, de una cárcel de la que no salía nadie.", ["escapar,", "cárcel", "nadie."])]),
        story("lib", "España", [-3.7, 39.4, 3000], ["es"], [pin(MAD, "MADRID")],
              [sc("lista", "En la cárcel", who=P, titulo="DENTRO", filas=[["Aprendió a leer", .4], ["Estudió Derecho", 1.4], ["Escribió libros", 2.4]]), sc("pergamino", "Junio de 1981", at("lib2"), titulo="INDULTO", sub="Junio de 1981", flags=["es"], sello="LIBRE", sello_t=1.2)],
              [L("Dentro aprendió a leer, estudió Derecho y escribió libros.", ["leer,", "Derecho", "libros."], card=title("De no leer a Derecho", "Fuente: Wikipedia", "EN PRISIÓN")),
               L("Lo indultaron en mil novecientos ochenta y uno. Y hasta Boney M le hizo una canción.", ["indultaron", "1981.", "Boney", "canción."], "Lo indultaron en 1981. Y hasta Boney M. le hizo una canción.")]),
        story("q", "España", [-3.7, 39.4, 2400], ["es"], [pin(MAD, "ESPAÑA")],
              [sc("atril", "¿Conocías su historia?", who=P, fondo="liso")],
              [L("¿Te sonaba su historia? Te leo en comentarios.", ["historia?", "comentarios."], card=title("¿Te sonaba?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🚂 Este hombre saltó de un tren en marcha. Y acabó estudiando Derecho.\n\n• Eleuterio Sánchez, «el Lute», fue condenado a muerte por un atraco en el que murió una persona. Él siempre negó haber disparado. Franco conmutó la pena por 30 años de cárcel\n• Se fugó saltando de un tren y lo detuvieron 12 días después. En 1971 se escapó del penal de El Puerto de Santa María\n• En prisión aprendió a leer, estudió Derecho y escribió sus memorias\n• Lo indultaron en junio de 1981. Boney M. le dedicó una canción en 1979\n\n¿Te sonaba su historia? 👇\n\nFuentes: UPI (1981), Wikipedia. Caricaturas y animaciones: G24.\n#ellute #historiadeespaña #franco #curiosidades #g24",
}
