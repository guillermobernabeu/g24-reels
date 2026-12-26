# «La radio secreta de Estados Unidos en una playa de Girona»
# Fuentes (26-12-2026, por el buscador): Barcelona Secreta, Radio World, radioliberty.org, Surt de Casa
#  Radio Liberty, playa de Pals: 1959 – 25-5-2001; propaganda hacia la URSS; en la España de Franco; antenas derribadas con explosivos en marzo de 2006; hoy espacio natural
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

PALS, MOS = [3.19, 41.98], [37.62, 55.75]
F, E, S = "franco_mayor", "dwight_eisenhower", "iosif_stalin"
GUION = {
    "name": "extra_pals",
    "cover_text": ["PLAYA DE PALS, GIRONA", "LA RADIO DE EE. UU.", "QUE HABLABA A LA URSS"],
    "cover_cast": [{"who": F, "x": 300, "gest": "duda"}, {"who": E, "x": 780, "gest": "saluda"}],
    "hook": {"cam": [3, 41.5, 2400], "drift": [0, 0, 1.12], "countries": ["es"], "pins": [pin(PALS, "PALS", 0.3)],
             "media": [sc("antenas", "Playa de Pals, Girona", ondas=1)],
             "lines": [L("Desde esta playa de Girona, Estados Unidos le hablaba a los rusos.", ["playa", "Girona,", "Estados", "Unidos", "rusos."])]},
    "stories": [
        story("rad", "España", [20, 48, 750], ["es", "ru"], [pin(PALS, "PALS"), pin(MOS, "MOSCÚ", 0.5)],
              [sc("antenas", "Radio Liberty, 1959", ondas=1, text="Desde 1959"), sc("emisora", "Al otro lado", at("rad2"), ondas=1, dial="MOSCÚ", text="Noticias prohibidas")],
              [L("Se llamaba Radio Liberty. Eran unas antenas enormes, al lado de las sombrillas.", ["Radio", "Liberty.", "antenas", "sombrillas."], card=title("Antenas en la playa", "Fuente: Barcelona Secreta", "DESDE 1959")),
               L("Emitía en ruso, con noticias que allí estaban censuradas.", ["ruso,", "noticias", "censuradas."])]),
        story("fra", "España", [1, 41, 2600], ["es"], [pin(PALS, "PALS")],
              [sc("duo", "Los nuevos amigos", a=F, b=E, na="Franco", nb="Eisenhower"), sc("emisora", "Libertad, desde una dictadura", at("fra2"), ondas=1, dial="LIBERTY")],
              [L("Franco lo permitió. Era anticomunista, y quería llevarse bien con los americanos.", ["Franco", "permitió.", "anticomunista,", "americanos."], card=title("Con permiso de Franco", "Fuente: Surt de Casa", "GUERRA FRÍA")),
               L("Lo curioso es que hablaba de libertad, desde una dictadura.", ["curioso", "libertad,", "dictadura."])]),
        story("fin", "España", [1, 41, 2600], ["es"], [pin(PALS, "PALS")],
              [sc("antenas", "Marzo de 2006", caen=1, text="Derribadas en 2006")],
              [L("La apagaron en dos mil uno. Y cinco años después, volaron las antenas.", ["2001.", "volaron", "antenas."], "La apagaron en 2001. Y cinco años después, volaron las antenas.", card=title("Se acabó la radio", "Fuente: Radio World", "2001 – 2006"))]),
        story("q", "España", [3, 41.5, 2300], ["es"], [pin(PALS, "PALS")],
              [sc("antenas", "¿Las llegaste a ver?")],
              [L("¿Llegaste a ver las antenas? Te leo en comentarios.", ["ver", "antenas?", "comentarios."], card=title("¿Las viste?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "📻 Desde esta playa de Girona, Estados Unidos le hablaba a los rusos.\n\n• Radio Liberty emitió desde la playa de Pals entre 1959 y mayo de 2001, con programas para la Unión Soviética\n• Se instaló en plena dictadura de Franco, aliado de Estados Unidos en la Guerra Fría\n• Sus enormes antenas se volaron en marzo de 2006. Hoy la zona es parte de un parque natural\n\n¿Llegaste a verlas? 👇\n\nFuentes: Barcelona Secreta, Radio World, Surt de Casa. Caricaturas y animaciones: G24.\n#pals #costabrava #guerrafria #historiadeespaña #g24",
}
