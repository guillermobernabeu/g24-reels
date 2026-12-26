# «El plan argentino para volar un barco inglés desde España»: Operación Algeciras, 1982
# Fuentes (26-12-2026, por el buscador): MercoPress (2004), Wikipedia (Operation Algeciras), Diario de Cuyo, Página/12, The National Interest
#  Almirante Jorge Anaya; buzos con minas magnéticas italianas; Máximo Nicoletti, exmontonero; cruzar a nado y volver antes del amanecer
#  La policía española los detuvo horas antes. Anaya lo admitió en un documental, 2004
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

AL, GI = [-5.45, 36.13], [-5.35, 36.14]
A = "jorge_anaya"
GUION = {
    "name": "extra_algeciras",
    "cover_text": ["ALGECIRAS, 1982", "BUZOS ARGENTINOS", "CONTRA GIBRALTAR"],
    "cover_cast": [{"who": A, "x": 540, "gest": "senala"}],
    "hook": {"cam": [-4.5, 38, 2300], "drift": [0, 0, 1.12], "countries": ["es"], "pins": [pin(GI, "GIBRALTAR", 0.3)],
             "media": [sc("buzos105", "El plan")],
             "lines": [L("Argentina planeó volar un barco inglés en Gibraltar. Y lo iba a hacer desde España.", ["Argentina", "barco", "Gibraltar.", "España."])]},
    "stories": [
        story("que", "Malvinas", [-52, -38, 1300], ["ar"], [pin([-59.5, -51.7], "MALVINAS")],
              [sc("atril", "Almirante Anaya", who=A, fondo="ar")],
              [L("Era mil novecientos ochenta y dos, en plena guerra de las Malvinas. Querían que Londres dejara barcos en Europa.", ["1982,", "Malvinas.", "Londres", "Europa."], "Era 1982, en plena guerra de las Malvinas. Querían que Londres dejara barcos en Europa.", card=title("La guerra, en Europa", "Fuente: Wikipedia", "GUERRA DE LAS MALVINAS"))]),
        story("pla", "Algeciras", [-4.5, 38, 2600], ["es"], [pin(AL, "ALGECIRAS")],
              [sc("lista", "La misión", who=A, titulo="EL PLAN", filas=[["Hacerse turistas", .5], ["Cruzar a nado", 2.2], ["Pegar las minas", 3.4]]), sc("buzos105", "De noche y a nado", at("pla2"), text="Bahía de Algeciras")],
              [L("Mandaron un comando a Algeciras. Uno de los buzos había sido guerrillero.", ["comando", "Algeciras.", "guerrillero."], card=title("Turistas con minas", "Fuente: Diario de Cuyo", "LA BAHÍA DE ALGECIRAS")),
               L("Iban a cruzar a nado y pegar unas minas al barco.", ["nado", "minas", "barco."])]),
        story("fin", "Algeciras", [-4.5, 38, 2600], ["es"], [pin(AL, "ALGECIRAS")],
              [sc("buzos105", "Horas antes", alto=True, text="Todos detenidos")],
              [L("Pero la policía española los detuvo unas horas antes. Y todo se llevó en silencio.", ["policía", "española", "horas", "silencio."], card=title("Pillados a tiempo", "Fuente: MercoPress", "HORAS ANTES DEL ATAQUE"))]),
        story("q", "Algeciras", [-4.5, 38, 2300], ["es"], [pin(AL, "ALGECIRAS")],
              [sc("buzos105", "¿Lo sabías?")],
              [L("¿Conocías este plan? Te leo en comentarios.", ["plan?", "comentarios."], card=title("¿Lo conocías?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🤿 Argentina planeó volar un barco inglés en Gibraltar. Y lo iba a hacer desde España.\n\n• Fue la Operación Algeciras, en 1982, durante la guerra de las Malvinas. La ordenó el almirante Jorge Anaya\n• La idea era que el Reino Unido tuviera que dejar barcos en aguas europeas\n• Los buzos debían cruzar la bahía a nado de noche y colocar minas magnéticas\n• La policía española los detuvo horas antes. Anaya lo reconoció años después en un documental\n\n¿Lo conocías? 👇\n\nFuentes: MercoPress, Diario de Cuyo, Wikipedia. Caricaturas y animaciones: G24.\n#malvinas #gibraltar #algeciras #historia #g24",
}
