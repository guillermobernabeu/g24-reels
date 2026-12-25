# «El coche de seis ruedas que Hitler regaló a Franco»: Mercedes G4
# Fuentes (25-12-2026, por el buscador): El Debate, Diariomotor, Xataka, Wikipedia
#  1940; 57 unidades (Diariomotor); quedan tres: Sinsheim, Hollywood y El Pardo; restaurado en Alemania; las fechas de llegada bailan (enero o diciembre de 1940), por eso solo se dice el año
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

MAD, BER = [-3.7, 40.42], [13.4, 52.52]
F, H = "franco_1940", "adolf_hitler"
GUION = {
    "name": "extra_mercedes",
    "cover_text": ["MADRID, 1940", "EL COCHE", "QUE HITLER REGALÓ A FRANCO"],
    "cover_cast": [{"who": H, "x": 300, "gest": "explica"}, {"who": F, "x": 780, "gest": "duda"}],
    "hook": {"cam": [-3.5, 39.8, 2400], "drift": [0, 0, 1.12], "countries": ["es"], "pins": [pin(MAD, "MADRID", 0.3)],
             "media": [sc("seisruedas", "El regalo, 1940", lazo=True)],
             "lines": [L("Hitler le regaló a Franco un coche de seis ruedas. Y todavía lo tenemos.", ["Hitler", "Franco", "6", "ruedas.", "tenemos."], "Hitler le regaló a Franco un coche de 6 ruedas. Y todavía lo tenemos.")]},
    "stories": [
        story("reg", "Europa", [4, 45.5, 1800], ["es", "de"], [pin(MAD, "MADRID"), pin(BER, "BERLÍN", 0.4)],
              [sc("duo", "España y Alemania, 1940", a=H, b=F, na="HITLER", nb="FRANCO"), sc("seisruedas", "Mercedes G4", at("reg2"), who=F, text="Tres ejes y sin techo")],
              [L("Fue en mil novecientos cuarenta. Alemania quería a España de su lado en la guerra.", ["1940.", "Alemania", "España", "guerra."], "Fue en 1940. Alemania quería a España de su lado en la guerra.", card=title("Un regalo con intención", "Fuente: El Debate", "1940")),
               L("Era un Mercedes enorme, sin techo, pensado para ir por el campo y lucirse en los desfiles.", ["Mercedes", "campo", "desfiles."], card=title("Un Mercedes de seis ruedas", "Fuente: Diariomotor", "MERCEDES G4"))]),
        story("rar", "Madrid", [-3.7, 39.6, 2800], ["es"], [pin(MAD, "EL PARDO")],
              [sc("lista", "Dónde están", who="conductora", titulo="QUEDAN TRES", filas=[["Alemania", .6], ["Hollywood", 1.5], ["Madrid", 2.4]])],
              [L("Se hicieron muy pocos, menos de sesenta. Y hoy solo quedan tres en todo el mundo.", ["60.", "3", "mundo."], "Se hicieron muy pocos, menos de 60. Y hoy solo quedan 3 en todo el mundo.", card=title("Solo quedan tres", "Fuente: Diariomotor", "57 FABRICADOS"))]),
        story("hoy", "Madrid", [-3.7, 39.6, 2700], ["es"], [pin(MAD, "EL PARDO")],
              [sc("seisruedas", "El Pardo, Madrid", museo=True, text="Patrimonio Nacional")],
              [L("El de Franco está en un cuartel de El Pardo, en Madrid. Lo cuida la Guardia Real.", ["Franco", "Pardo,", "Guardia", "Real."], card=title("Lo guarda la Guardia Real", "Fuentes: Xataka · Wikipedia", "EL PARDO")),
               L("Es del Estado. Y Mercedes lo quiso recuperar.", ["Estado.", "Mercedes", "recuperar."], card=title("Mercedes lo quiso de vuelta", "Fuente: Xataka", "HOY"))]),
        story("q", "Madrid", [-3.5, 39.8, 2400], ["es"], [pin(MAD, "MADRID")],
              [sc("seisruedas", "Mercedes G4", museo=True)],
              [L("¿Tú lo enseñarías en un museo? Te leo en comentarios.", ["museo?", "comentarios."], card=title("¿Lo enseñarías?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🚗 Hitler le regaló a Franco un coche de seis ruedas. Y todavía lo tenemos.\n\n• Fue en 1940, cuando Alemania quería a España de su lado en la guerra\n• Es un Mercedes G4, enorme y sin techo. Se hicieron 57 y quedan tres\n• El de Franco está en un cuartel de El Pardo, a cargo de la Guardia Real\n\n¿Tú lo enseñarías en un museo? 👇\n\nFuentes: El Debate, Diariomotor, Xataka, Wikipedia. Caricaturas y animaciones: G24.\n#mercedes #coches #historiadeespaña #segundaguerramundial #g24",
}
