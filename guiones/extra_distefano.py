# «El día que secuestraron a Di Stéfano»
# Fuentes (25-12-2026, por el buscador): BBC News Mundo (Teletica, 24-8-2020), El Observador (Uruguay), Marcial Pons (ficha del libro)
#  hotel Potomac de Caracas, madrugada del 24-8-1963; se hicieron pasar por policías; guerrilla FALN, buscaba publicidad; miles de policías buscándolo; liberado el 26-8 a las 14:45, ileso, embajada de España
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

CAR = [-66.9, 10.49]
D = "alfredo_di_stefano"
GUION = {
    "name": "extra_distefano",
    "cover_text": ["CARACAS, 1963", "SECUESTRARON", "A DI STÉFANO"],
    "cover_cast": [{"who": D, "x": 540, "gest": "duda"}],
    "hook": {"cam": [-68, 5, 2200], "drift": [0, 0, 1.12], "countries": ["ve"], "pins": [pin(CAR, "CARACAS", 0.3)],
             "media": [sc("caracas", "Madrugada del 24 de agosto", sale=1.8)],
             "lines": [L("A la estrella del Real Madrid la secuestraron en su hotel. Y no pidieron dinero.", ["estrella", "Real", "secuestraron", "dinero."])]},
    "stories": [
        story("hot", "Caracas", [-68, 5, 2700], ["ve"], [pin(CAR, "CARACAS")],
              [sc("atril", "Alfredo Di Stéfano", who=D, fondo="liso"), sc("caracas", "Hotel Potomac", at("hot2"), sale=2, text="Falsos policías")],
              [L("Era Alfredo Di Stéfano. El Madrid estaba de gira en Venezuela, en agosto del sesenta y tres.", ["Alfredo", "Di", "Stéfano.", "Venezuela,"], "Era Alfredo Di Stéfano. El Madrid estaba de gira en Venezuela, en agosto del 63.", card=title("De gira en Venezuela", "Fuente: BBC Mundo", "AGOSTO 1963")),
               L("De madrugada, unos hombres dijeron que eran policías y se lo llevaron.", ["madrugada,", "policías", "llevaron."])]),
        story("fal", "Venezuela", [-68, 5, 2400], ["ve"], [pin(CAR, "CARACAS")],
              [sc("periodico", "En todas las portadas", titulo="¿DÓNDE ESTÁ?", sello="SECUESTRADO", sello_t=1.6, tachar=False)],
              [L("Eran guerrilleros. Querían salir en todos los periódicos del mundo, y lo consiguieron.", ["guerrilleros.", "periódicos", "mundo,", "consiguieron."], card=title("Querían publicidad", "Fuente: BBC Mundo", "GUERRILLA FALN"))]),
        story("lib", "Caracas", [-68, 5, 2900], ["ve"], [pin(CAR, "CARACAS")],
              [sc("lista", "Casi tres días", who=D, titulo="EL SECUESTRO", filas=[["Sábado: se lo llevan", .3], ["Domingo: lo buscan", 1.3], ["Lunes: libre", 2.4]])],
              [L("Miles de policías lo buscaron. Y a los dos días lo soltaron, sin un rasguño.", ["Miles", "policías", "soltaron,", "rasguño."], card=title("Libre y sin un rasguño", "Fuente: El Observador", "26 AGOSTO 1963"))]),
        story("q", "Venezuela", [-68, 5, 2200], ["ve"], [pin(CAR, "CARACAS")],
              [sc("caracas", "¿Conocías la historia?", sale=1.4)],
              [L("¿Conocías esta historia? Te leo en comentarios.", ["Conocías", "historia?", "comentarios."], card=title("¿La conocías?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "⚽ A la estrella del Real Madrid la secuestraron en su hotel. Y no pidieron dinero.\n\n• Fue en Caracas, la madrugada del 24 de agosto de 1963, durante una gira\n• Se hicieron pasar por policías. Eran de la guerrilla FALN y buscaban publicidad\n• Miles de policías lo buscaron. Lo soltaron el lunes 26, ileso\n\n¿Conocías la historia? 👇\n\nFuentes: BBC Mundo, El Observador. Caricaturas y animaciones: G24.\n#distefano #realmadrid #futbol #historia #g24",
}
