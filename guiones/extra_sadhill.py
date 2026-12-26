# «El cementerio que construyó el ejército para una película»: Sad Hill, Burgos, 1966
# Fuentes (26-12-2026, por el buscador): Diario de León, El Independiente, Escapada Rural, No Film School, SlashFilm
#  Más de 5.000 tumbas vacías levantadas por soldados españoles; el puente estalla sin que rueden las cámaras y el ejército lo reconstruye; recuperado por la Asociación Sad Hill (2014)
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

SH = [-3.4, 41.99]
S, E = "sergio_leone", "soldado_es"
GUION = {
    "name": "extra_sadhill",
    "cover_text": ["BURGOS, 1966", "5.000 TUMBAS", "Y NINGÚN MUERTO"],
    "cover_cast": [{"who": S, "x": 540, "gest": "explica"}],
    "hook": {"cam": [-3.7, 40.6, 2100], "drift": [0, 0, 1.12], "countries": ["es"], "pins": [pin(SH, "SAD HILL", 0.3)],
             "media": [sc("sadhill108", "Sad Hill, Burgos", crece=True)],
             "lines": [L("En Burgos hay un cementerio con cinco mil tumbas. Y no hay nadie enterrado.", ["Burgos", "5000", "tumbas.", "nadie"], "En Burgos hay un cementerio con 5000 tumbas. Y no hay nadie enterrado.")]},
    "stories": [
        story("que", "Burgos", [-3.7, 40.6, 2300], ["es"], [pin(SH, "SAD HILL")],
              [sc("duo", "Verano de 1966", a=S, b=E, na="Sergio Leone", nb="El ejército")],
              [L("Es el decorado de El bueno, el feo y el malo. Y las tumbas las hicieron soldados del ejército de Franco.", ["bueno,", "feo", "malo.", "soldados", "Franco."], card=title("Soldados de decoradores", "Fuente: El Independiente", "RODAJE DE 1966"))]),
        story("pue", "Burgos", [-3.7, 40.6, 2300], ["es"], [pin(SH, "SAD HILL")],
              [sc("puente108", "El puente", text="¡Bum!"), sc("lista", "Otra vez", at("pue2"), who=E, titulo="EL PUENTE", filas=[["Construirlo", .4], ["¡Bum! Sin grabar", 1.4], ["Construirlo", 2.8]])],
              [L("También volaron un puente para la película. Pero alguien dio la orden antes de tiempo.", ["volaron", "puente", "orden", "antes"], card=title("Explotó sin cámaras", "Fuente: No Film School", "EL PUENTE DEL RÍO ARLANZA")),
               L("Ninguna cámara estaba grabando. Los soldados lo tuvieron que hacer otra vez.", ["Ninguna", "grabando.", "otra"])]),
        story("hoy", "Burgos", [-3.7, 40.6, 2300], ["es"], [pin(SH, "SAD HILL")],
              [sc("sadhill108", "Lo desenterraron", crece=True, text="Recuperado por los fans")],
              [L("Luego la hierba lo tapó todo. Hasta que unos fans lo desenterraron, tumba a tumba.", ["hierba", "fans", "desenterraron,", "tumba."], card=title("Lo salvaron los fans", "Fuente: Escapada Rural", "ASOCIACIÓN SAD HILL, 2014"))]),
        story("q", "Burgos", [-3.7, 40.6, 2100], ["es"], [pin(SH, "SAD HILL")],
              [sc("sadhill108", "Se puede visitar")],
              [L("Hoy se puede visitar gratis. ¿Irías? Te leo en comentarios.", ["gratis.", "Irías?", "comentarios."], card=title("¿Irías?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🤠 En Burgos hay un cementerio con 5.000 tumbas. Y no hay nadie enterrado.\n\n• Se llama Sad Hill y es el decorado final de «El bueno, el feo y el malo», rodada en 1966\n• Lo levantaron soldados del ejército español, puestos a disposición de Sergio Leone\n• También construyeron un puente que estalló antes de tiempo, sin cámaras rodando. Los soldados lo rehicieron para repetir la toma\n• La Asociación Cultural Sad Hill, creada en 2014, recuperó el lugar. La visita es gratuita\n\n¿Irías? 👇\n\nFuentes: Diario de León, El Independiente, Escapada Rural, No Film School. Caricaturas y animaciones: G24.\n#sadhill #burgos #clinteastwood #cine #historiadeespaña #g24",
}
