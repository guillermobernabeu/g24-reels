# «Moscú estaba en un barrio de Madrid»
# Fuentes (26-12-2026, por el buscador): El Debate, EFE (vía Acento), The Olive Press
#  «Doctor Zhivago»; Canillas; 18 meses y 800 personas; La Internacional de noche, llegó la policía (recuerdo de Geraldine Chaplin); nieve de polvo de mármol; Soria; diciembre 1964 - octubre 1965
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

MAD, SOR = [-3.64, 40.46], [-2.47, 41.76]
O, G, V = "omar_sharif", "guardia_civil", "chulapo"
GUION = {
    "name": "extra_zhivago",
    "cover_text": ["MADRID, 1965", "MOSCÚ ESTABA", "EN UN BARRIO DE MADRID"],
    "cover_cast": [{"who": O, "x": 540, "gest": "explica"}],
    "hook": {"cam": [-3.7, 40, 2000], "drift": [0, 0, 1.12], "countries": ["es"], "pins": [pin(MAD, "MADRID", 0.3)],
             "media": [sc("moscu68", "¿Moscú?")],
             "lines": [L("Esto no es Moscú. Es un barrio de Madrid, en plena dictadura de Franco.", ["Moscú.", "barrio", "Madrid,", "Franco."])]},
    "stories": [
        story("que", "España", [-3.7, 40, 2900], ["es"], [pin(MAD, "CANILLAS")],
              [sc("moscu68", "Doctor Zhivago", who=O), sc("moscu68", "Por detrás", at("que2"), detras=1, text="Todo era decorado")],
              [L("Rodaban Doctor Zhivago, la historia de un médico en la Revolución rusa.", ["Doctor", "Zhivago,", "médico", "rusa."], card=title("Moscú, en Canillas", "Fuente: El Debate", "MADRID, 1965")),
               L("Ochocientas personas levantaron las calles en el barrio de Canillas.", ["800", "calles", "Canillas."], "800 personas levantaron las calles en el barrio de Canillas.")]),
        story("int", "España", [-3.7, 40, 2900], ["es"], [pin(MAD, "CANILLAS")],
              [sc("moscu68", "De madrugada", who=V, gest="brazos", text="La Internacional"), sc("duo", "¿Qué pasa aquí?", at("int2"), a=G, b=O, na="Policía", nb="Es una película")],
              [L("Una noche, los extras cantaron La Internacional, el himno comunista. Prohibidísimo en España.", ["noche,", "extras", "Internacional,", "comunista.", "Prohibidísimo"], card=title("El himno prohibido", "Fuente: El Debate", "DE MADRUGADA")),
               L("Y apareció la policía. Hubo que explicarles que era una película.", ["policía.", "explicarles", "película."])]),
        story("nie", "España", [-3.7, 40, 2900], ["es"], [pin(SOR, "SORIA")],
              [sc("lista", "Nieve de mentira", who=O, titulo="LA NIEVE", filas=[["Polvo de mármol", .4], ["Cera", 1.4], ["Y mucho calor", 2.2]])],
              [L("Siberia era Soria. Y gran parte de la nieve, polvo de mármol.", ["Siberia", "Soria.", "nieve,", "mármol."], card=title("Siberia, en Soria", "Fuente: The Olive Press", "NIEVE DE MENTIRA"))]),
        story("q", "España", [-3.7, 40, 2200], ["es"], [pin(MAD, "MADRID")],
              [sc("moscu68", "¿La has visto?")],
              [L("¿Sabías que era Madrid? Te leo en comentarios.", ["Madrid?", "comentarios."], card=title("¿Lo sabías?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "❄️ Esto no es Moscú. Es un barrio de Madrid, en plena dictadura de Franco.\n\n• «Doctor Zhivago» se rodó en España entre finales de 1964 y 1965\n• Las calles de Moscú se levantaron en Canillas, con el trabajo de unas 800 personas\n• Los extras cantaron de noche «La Internacional» y, según recuerda Geraldine Chaplin, apareció la policía\n• Muchas escenas de Siberia son de Soria, y buena parte de la nieve era polvo de mármol\n\n¿Lo sabías? 👇\n\nFuentes: El Debate, EFE, The Olive Press. Caricaturas y animaciones: G24.\n#cine #madrid #soria #franco #g24",
}
