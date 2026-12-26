# «Las vacaciones baratas de Franco»
# Fuentes (26-12-2026, por el buscador): Univ. Politécnica de Cartagena, Hispania (CSIC), Estudios Turísticos
#  Obra Sindical de Educación y Descanso; tres ciudades de vacaciones para trabajadores desde mediados de los cincuenta: Tarragona, Marbella y Perlora (Asturias); doble fin: ocio y adoctrinamiento; plaza por carta de solicitud
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

TAR, MAR, PER = [1.25, 41.12], [-4.88, 36.51], [-5.76, 43.58]
F, J = "giron_velasco", "joven_50"
GUION = {
    "name": "extra_vacaciones",
    "cover_text": ["ESPAÑA, AÑOS 50", "VACACIONES", "EN LA CIUDAD DE FRANCO"],
    "cover_cast": [{"who": J, "x": 540, "gest": "brazos"}],
    "hook": {"cam": [-3.7, 40, 2000], "drift": [0, 0, 1.12], "countries": ["es"], "pins": [pin(MAR, "MARBELLA", 0.3)],
             "media": [sc("chalets82", "Ciudad de vacaciones")],
             "lines": [L("Franco montó en Marbella un pueblo de vacaciones. Y era para obreros.", ["Franco", "Marbella", "vacaciones.", "obreros."])]},
    "stories": [
        story("que", "España", [-3.7, 40, 2900], ["es"], [pin(TAR, "TARRAGONA"), pin(MAR, "MARBELLA"), pin(PER, "PERLORA")],
              [sc("chalets82", "Casitas junto a la playa", text="Tarragona, Marbella y Perlora")],
              [L("Hizo tres: en Tarragona, en Marbella y en Asturias. Casitas al lado de la playa, con comedor, cine e iglesia.", ["tres:", "Tarragona,", "Asturias.", "playa,", "iglesia."], card=title("Tres pueblos de verano", "Fuente: Univ. Politécnica Cartagena", "AÑOS CINCUENTA"))]),
        story("como", "España", [-3.7, 40, 2900], ["es"], [pin(TAR, "TARRAGONA"), pin(MAR, "MARBELLA"), pin(PER, "PERLORA")],
              [sc("pergamino", "Una carta al sindicato", titulo="SOLICITUD DE PLAZA", sub="Una semana de playa", flags=["es"], sello="CONCEDIDA", sello_t=2.2)],
              [L("Escribías una carta al sindicato y, si te tocaba, te ibas con la familia por poco dinero.", ["carta", "sindicato", "familia", "poco"], card=title("Había que pedir plaza", "Fuente: Hispania, CSIC", "EDUCACIÓN Y DESCANSO"))]),
        story("por", "España", [-3.7, 40, 2900], ["es"], [pin(MAR, "MARBELLA")],
              [sc("lista", "La otra cara", who=F, titulo="LO QUE BUSCABAN", filas=[["Dar vacaciones", .3], ["Hacer propaganda", 1.3]])],
              [L("Pero no era solo un regalo. El régimen quería tener contentos a los obreros, y también controlados.", ["regalo.", "régimen", "contentos", "controlados."], card=title("Playa y propaganda", "Fuente: Univ. Politécnica Cartagena", "¿POR QUÉ?"))]),
        story("q", "España", [-3.7, 40, 2200], ["es"], [pin(MAR, "MARBELLA")],
              [sc("chalets82", "¿Fuiste alguna vez?")],
              [L("¿Alguien de tu familia veraneó allí? Te leo en comentarios.", ["familia", "allí?", "comentarios."], card=title("¿Alguien fue?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🏖️ Franco montó en Marbella un pueblo de vacaciones. Y era para obreros.\n\n• Las llamaron ciudades sindicales, y se hicieron desde mediados de los años 50\n• Hubo tres: Tarragona, Marbella y Perlora, en Asturias\n• Las llevaba la Obra Sindical de Educación y Descanso, y había que pedir plaza por carta\n• Daban descanso a los trabajadores, pero también servían de propaganda\n\n¿Alguien de tu familia veraneó allí? 👇\n\nFuentes: Universidad Politécnica de Cartagena, Hispania (CSIC). Caricaturas y animaciones: G24.\n#marbella #tarragona #perlora #historiadeespaña #g24",
}
