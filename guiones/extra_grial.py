# «El nazi que buscó el Santo Grial en Montserrat»: Himmler en España, octubre de 1940
# Fuentes (25-12-2026, por el buscador): Wikipedia (Visit of Heinrich Himmler to Spain), Psicología y Mente, Barcelona Secreta, NZ Herald, memoria.cat
#  viaje del 19 al 24-10-1940; preparar el encuentro de Franco y Hitler y cooperación policial; 23-10 Montserrat; Andreu Ripol, único monje que hablaba alemán; el relato del Grial viene de su testimonio (libro de M. Rico Góngora)
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

MON, MAD = [1.84, 41.59], [-3.7, 40.42]
H, M, F = "heinrich_himmler", "monje_montserrat", "franco_1940"
GUION = {
    "name": "extra_grial",
    "cover_text": ["MONTSERRAT, 1940", "EL NAZI QUE VINO", "A POR EL SANTO GRIAL"],
    "cover_cast": [{"who": H, "x": 310, "gest": "explica"}, {"who": M, "x": 770, "gest": "duda"}],
    "hook": {"cam": [-1, 40, 2400], "drift": [0, 0, 1.12], "countries": ["es"], "pins": [pin(MON, "MONTSERRAT", 0.3)],
             "media": [sc("montserrat", "Montserrat, Barcelona", who=H, copa=True)],
             "lines": [L("Un jefe nazi vino a España y preguntó por el Santo Grial. No es una película.", ["nazi", "España", "Grial.", "película."])]},
    "stories": [
        story("qui", "España", [-1.6, 40, 3000], ["es"], [pin(MAD, "MADRID")],
              [sc("duo", "Octubre de 1940", a=H, b=F, na="Himmler", nb="Franco"), sc("lista", "A qué vino", at("qui2"), who=F, titulo="EL VIAJE", filas=[["Hablar de policía", .4], ["Preparar la cita", 1.4], ["Franco y Hitler", 2]])],
              [L("Era Heinrich Himmler, el jefe de las SS y uno de los grandes responsables del Holocausto.", ["Himmler,", "SS", "responsables", "Holocausto."], card=title("Himmler, en España", "Fuente: Wikipedia", "OCTUBRE 1940")),
               L("Vino a preparar la cita de Franco con Hitler.", ["cita", "Franco", "Hitler."])]),
        story("mon", "Montserrat", [-0.6, 39.9, 3200], ["es"], [pin(MON, "MONTSERRAT")],
              [sc("montserrat", "23 de octubre de 1940", text="23 de octubre de 1940"), sc("duo", "El único que hablaba alemán", at("mon2"), a=H, b=M, na="Himmler", nb="Andreu Ripol")],
              [L("Y un día subió al monasterio de Montserrat. El abad no quiso ni hacerse la foto con él.", ["subió", "Montserrat.", "abad", "foto"], card=title("El abad no quiso foto", "Fuente: Psicología y Mente", "23 OCT 1940")),
               L("Le atendió un monje joven, el único que hablaba alemán.", ["monje", "único", "alemán."])]),
        story("gri", "Montserrat", [-0.6, 39.9, 2900], ["es"], [pin(MON, "MONTSERRAT")],
              [sc("montserrat", "Lo que contó el monje", who=M, copa=True), sc("pergamino", "La respuesta", at("gri2"), titulo="SANTO GRIAL", sub="Archivo de Montserrat", flags=[], sellos=[{"text": "AQUÍ NO ESTÁ", "t": 1.2}])],
              [L("Según contó aquel monje, Himmler pidió los papeles sobre el Santo Grial.", ["monje,", "papeles", "Grial."], card=title("Lo contó el propio monje", "Fuente: NZ Herald", "EL TESTIMONIO")),
               L("Le dijeron que allí no estaba. Y se fue con las manos vacías.", ["no", "estaba.", "vacías."])]),
        story("q", "Montserrat", [-1, 40, 2400], ["es"], [pin(MON, "MONTSERRAT")],
              [sc("montserrat", "¿Conocías la historia?")],
              [L("¿Conocías esta historia? Te leo en comentarios.", ["Conocías", "historia?", "comentarios."], card=title("¿La conocías?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🏔️ Un jefe nazi vino a España y preguntó por el Santo Grial. No es una película.\n\n• Heinrich Himmler, jefe de las SS y uno de los grandes responsables del Holocausto, visitó España en octubre de 1940\n• Vino a hablar de policía y a preparar la cita entre Franco y Hitler\n• El 23 de octubre subió a Montserrat. Le atendió Andreu Ripol, el único monje que hablaba alemán\n• Según contó Ripol, pidió los papeles sobre el Grial, y le dijeron que allí no estaba\n\n¿Conocías esta historia? 👇\n\nFuentes: Wikipedia, NZ Herald, Psicología y Mente, Barcelona Secreta. Caricaturas y animaciones: G24.\n#montserrat #historia #segundaguerramundial #españa #g24",
}
