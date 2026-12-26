# «La plaza que es de dos países a la vez»
# Fuentes (26-12-2026, por el buscador): Wikipedia, Billiken
#  Plaza Internacional, Rivera (Uruguay) y Santana do Livramento (Brasil); inaugurada el 26-2-1943; sin barreras ni controles entre las dos ciudades; free shops en Rivera; el control está en un centro comercial (desde 2016)
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

RIV = [-55.55, -30.90]
U = "vecino_uy"
GUION = {
    "name": "extra_rivera",
    "cover_text": ["URUGUAY Y BRASIL", "UNA PLAZA", "DE DOS PAÍSES"],
    "cover_cast": [{"who": U, "x": 540, "gest": "saluda"}],
    "hook": {"cam": [-53, -28, 1300], "drift": [0, 0, 1.12], "countries": ["uy", "br"], "pins": [pin(RIV, "RIVERA", 0.3)],
             "media": [sc("plaza88", "Un paso y cambias de país")],
             "lines": [L("En esta plaza das un paso y cambias de país. Y nadie te pide el pasaporte.", ["plaza", "paso", "país.", "pasaporte."])]},
    "stories": [
        story("que", "Uruguay", [-53, -28, 1600], ["uy", "br"], [pin(RIV, "RIVERA")],
              [sc("plaza88", "Mitad y mitad", text="Desde 1943")],
              [L("Media plaza es de Uruguay y media de Brasil. Son dos ciudades pegadas, sin valla ni barrera.", ["Uruguay", "Brasil.", "dos", "ciudades", "barrera."], card=title("Mitad y mitad", "Fuente: Billiken", "RIVERA Y LIVRAMENTO"))]),
        story("vid", "Uruguay", [-53, -28, 1600], ["uy", "br"], [pin(RIV, "RIVERA")],
              [sc("lista", "Un día cualquiera", who=U, titulo="EN UN DÍA", filas=[["Duermo en Uruguay", .4], ["Como en Brasil", 1.4], ["Dos idiomas", 2.4]])],
              [L("Puedes vivir en un país y comer en el otro. Los brasileños cruzan para comprar sin impuestos.", ["vivir", "comer", "brasileños", "comprar", "impuestos."], card=title("La Frontera de la Paz", "Fuente: Wikipedia", "SIN CONTROLES"))]),
        story("adu", "Uruguay", [-53, -28, 1600], ["uy", "br"], [pin(RIV, "RIVERA")],
              [sc("pasaporte", "Si quieres seguir viaje", who=U, text="Un sello y a seguir")],
              [L("Solo hay que sellar si sigues de viaje. ¿Y dónde está la oficina? Dentro de un centro comercial.", ["sellar", "viaje.", "oficina?", "centro", "comercial."], card=title("La aduana, de compras", "Fuente: Wikipedia", "DESDE 2016"))]),
        story("q", "Uruguay", [-53, -28, 1300], ["uy", "br"], [pin(RIV, "RIVERA")],
              [sc("plaza88", "¿Vivirías ahí?")],
              [L("¿En qué lado vivirías tú? Te leo en comentarios.", ["lado", "vivirías", "comentarios."], card=title("¿Qué lado eliges?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🇺🇾🇧🇷 En esta plaza das un paso y cambias de país. Y nadie te pide el pasaporte.\n\n• Es la Plaza Internacional, entre Rivera (Uruguay) y Santana do Livramento (Brasil)\n• Se inauguró el 26 de febrero de 1943 y es mitad de cada país\n• Entre las dos ciudades no hay vallas ni controles\n• Si sigues de viaje sí tienes que sellar, y la oficina está en un centro comercial\n\n¿En qué lado vivirías tú? 👇\n\nFuentes: Wikipedia, Billiken. Caricaturas y animaciones: G24.\n#uruguay #brasil #fronteras #curiosidades #g24",
}
