# «El futbolín nació en un hospital de guerra»: Alejandro Finisterre, 1937
# Fuentes (26-12-2026, por el buscador): Real Federación Española de Fútbol (museo), Wikipedia, BioBioChile, El Cronista
#  Herido en la guerra; hospital en Montserrat (Hotel Colonia Puig); carpintero; patente en Barcelona en 1937; exilio en Francia, Ecuador, Guatemala y México
#  La invención del juego se discute: hubo patentes parecidas antes en otros países. Por eso se dice «el futbolín español»
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

MO = [1.84, 41.59]
A = "alejandro_finisterre"
GUION = {
    "name": "extra_futbolin",
    "cover_text": ["MONTSERRAT, 1937", "EL FUTBOLÍN", "NACIÓ EN LA GUERRA"],
    "cover_cast": [{"who": A, "x": 540, "gest": "saluda"}],
    "hook": {"cam": [-1.5, 40.5, 2100], "drift": [0, 0, 1.12], "countries": ["es"], "pins": [pin(MO, "MONTSERRAT", 0.3)],
             "media": [sc("futbolin103", "El futbolín", muletas=True)],
             "lines": [L("El futbolín español lo inventó un chaval herido en la Guerra Civil.", ["futbolín", "chaval", "herido", "Guerra", "Civil."])]},
    "stories": [
        story("que", "Montserrat", [-1.5, 40.5, 2300], ["es"], [pin(MO, "MONTSERRAT")],
              [sc("atril", "Alejandro Finisterre", who=A, fondo="liso"), sc("futbolin103", "La idea", at("que2"), muletas=True, text="Fútbol sin correr")],
              [L("Se llamaba Alejandro Finisterre, era gallego y lo llevaron a un hospital en Montserrat.", ["Alejandro", "Finisterre,", "gallego", "Montserrat."], card=title("Un poeta de Finisterre", "Fuente: RFEF", "AÑO 1937")),
               L("Allí muchos heridos ya no podían jugar al fútbol. Y él pensó: que jueguen en una mesa.", ["heridos", "fútbol.", "mesa."])]),
        story("pat", "Barcelona", [-1.5, 40.5, 2300], ["es"], [pin([2.17, 41.39], "BARCELONA")],
              [sc("futbolin103", "El primer futbolín", text="Patentado en 1937")],
              [L("Se lo montó un carpintero y lo patentó en Barcelona. Pero perdió la guerra y se fue al exilio.", ["carpintero", "patentó", "Barcelona.", "exilio."], card=title("Patente y exilio", "Fuente: Wikipedia", "BARCELONA, 1937"))]),
        story("ame", "América", [-88, 13, 1400], ["gt", "mx", "ec"], [pin([-90.5, 14.6], "GUATEMALA")],
              [sc("futbolin103", "Lejos de casa", text="Guatemala")],
              [L("Acabó vendiendo futbolines en América. Mientras, en España, el juego llenaba los bares.", ["vendiendo", "América.", "España,", "bares."], card=title("El inventor, al otro lado", "Fuente: Wikipedia", "EL EXILIO"))]),
        story("q", "España", [-1.5, 40.5, 2100], ["es"], [pin(MO, "MONTSERRAT")],
              [sc("futbolin103", "¿Delantera o portería?")],
              [L("¿Tú juegas delante o en la portería? Te leo en comentarios.", ["delante", "portería?", "comentarios."], card=title("¿Delante o portero?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "⚽ El futbolín español lo inventó un chaval herido en la Guerra Civil.\n\n• Alejandro Finisterre, poeta gallego, estaba ingresado en un hospital de Montserrat con otros heridos que ya no podían jugar al fútbol\n• Un carpintero le ayudó a construir el primero y lo patentó en Barcelona en 1937\n• Se exilió y vivió en Francia, Ecuador, Guatemala y México\n• En otros países hubo inventos parecidos antes, por eso se discute quién fue el primero del mundo\n\n¿Delante o portero? 👇\n\nFuentes: museo de la RFEF, Wikipedia. Caricaturas y animaciones: G24.\n#futbolin #guerracivil #inventos #historiadeespaña #g24",
}
