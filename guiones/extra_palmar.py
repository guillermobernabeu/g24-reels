# «La iglesia que hizo santo a Franco»: El Palmar de Troya (Sevilla)
# Fuentes (26-12-2026, por el buscador): Público, Wikipedia, Atlas Obscura, World Religions and Spirituality Project
#  30-3-1968, cuatro niñas dicen ver a la Virgen; 6-8-1978, muere Pablo VI y Clemente Domínguez se proclama papa, Gregorio XVII; canoniza a Franco, José Antonio, Pelayo y Colón; Roma no lo reconoce
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

PT = [-5.8, 37.07]
C, F = "papa_palmar", "franco_mayor"
GUION = {
    "name": "extra_palmar",
    "cover_text": ["SEVILLA, 1978", "LA IGLESIA QUE HIZO", "SANTO A FRANCO"],
    "hook": {"cam": [-3.7, 40, 2100], "drift": [0, 0, 1.12], "countries": ["es"], "pins": [pin(PT, "EL PALMAR", 0.3)],
             "media": [sc("santo107", "El Palmar de Troya", who=F)],
             "lines": [L("Hay una iglesia en Sevilla donde Franco es santo.", ["iglesia", "Sevilla", "Franco", "santo."])]},
    "stories": [
        story("que", "Sevilla", [-3.7, 40, 2300], ["es"], [pin(PT, "EL PALMAR")],
              [sc("basilica107", "El Palmar de Troya", text="Provincia de Sevilla")],
              [L("Está en El Palmar de Troya. En mil novecientos sesenta y ocho, cuatro niñas dijeron que habían visto a la Virgen.", ["Palmar", "Troya.", "1968,", "niñas", "Virgen."], "Está en El Palmar de Troya. En 1968, cuatro niñas dijeron que habían visto a la Virgen.", card=title("Todo empezó en 1968", "Fuente: Atlas Obscura", "EL PALMAR DE TROYA"))]),
        story("pap", "Sevilla", [-3.7, 40, 2300], ["es"], [pin(PT, "EL PALMAR")],
              [sc("atril", "Clemente Domínguez", who=C, fondo="liso")],
              [L("Diez años después murió el papa de Roma. Y un vecino de Sevilla, Clemente Domínguez, dijo que el nuevo papa era él.", ["papa", "Clemente", "Domínguez,", "él."], card=title("«Gregorio XVII»", "Fuente: Wikipedia", "AGOSTO DE 1978"))]),
        story("san", "Sevilla", [-3.7, 40, 2300], ["es"], [pin(PT, "EL PALMAR")],
              [sc("lista", "Sus santos", who=C, titulo="SANTOS NUEVOS", filas=[["Franco", .7], ["Colón", 1.6], ["Don Pelayo", 2.4]])],
              [L("Y empezó a hacer santos. A Franco, a Colón y hasta a don Pelayo.", ["santos.", "Franco,", "Colón", "Pelayo."], card=title("Santos por su cuenta", "Fuente: WRSP", "LA IGLESIA PALMARIANA"))]),
        story("rom", "Roma", [4, 41, 1500], ["es", "va"], [pin(PT, "EL PALMAR"), pin([12.45, 41.9], "ROMA")],
              [sc("periodico", "Roma dice que no", titulo="NO ES SANTO", sello="ROMA", sello_t=1.0, tachar=0), sc("santo107", "En su fachada", at("rom2"), who=F)],
              [L("Para la Iglesia católica, nada de esto vale.", ["católica,", "nada", "vale."], card=title("Roma no lo reconoce", "Fuente: Wikipedia", "LA IGLESIA CATÓLICA")),
               L("Pero en su basílica hay un Franco de piedra con corona de santo.", ["basílica", "Franco", "piedra", "corona"])]),
        story("q", "Sevilla", [-3.7, 40, 2100], ["es"], [pin(PT, "EL PALMAR")],
              [sc("basilica107", "¿Lo sabías?")],
              [L("¿Conocías este sitio? Te leo en comentarios.", ["Conocías", "comentarios."], card=title("¿Conocías este sitio?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "⛪ Hay una iglesia en Sevilla donde Franco es santo.\n\n• En 1968, cuatro niñas dijeron haber visto a la Virgen en El Palmar de Troya\n• En agosto de 1978, al morir Pablo VI, Clemente Domínguez se proclamó papa con el nombre de Gregorio XVII\n• Declaró santos a Franco, José Antonio Primo de Rivera, Cristóbal Colón y don Pelayo, entre otros\n• La Iglesia católica no reconoce nada de esto. La basílica tiene una escultura de Franco con corona de santo\n\n¿Conocías este sitio? 👇\n\nFuentes: Público, Atlas Obscura, World Religions and Spirituality Project, Wikipedia. Caricaturas y animaciones: G24.\n#palmardetroya #franco #sevilla #historiadeespaña #curiosidades #g24",
}
