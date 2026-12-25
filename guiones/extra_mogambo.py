# «La película que la censura convirtió en incesto»: Mogambo
# Fuentes (25-12-2026, por el buscador): SensaCine, Público, eCartelera, Perfil (Textum)
#  Mogambo (1953): el doblaje convirtió a un matrimonio en hermanos para tapar una infidelidad; se cortó una escena con una sola cama; según un autor citado por Público, la idea fue de la distribuidora y no de los censores
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

MAD, KEN = [-3.7, 40.42], [36.8, -1.3]
G, Z, M = "grace_kelly", "censor", "directivo_tv"
ROL = {"rotulos": ["MATRIMONIO", "HERMANOS"], "cast": [G, M]}
GUION = {
    "name": "extra_mogambo",
    "cover_text": ["LA CENSURA DE FRANCO", "METIÓ LA PATA", "HASTA EL FONDO"],
    "cover_cast": [{"who": G, "x": 300, "gest": "brazos"}, {"who": Z, "x": 780, "gest": "explica"}],
    "hook": {"cam": [-3.7, 39.6, 2400], "drift": [0, 0, 1.12], "countries": ["es"], "pins": [pin(MAD, "MADRID", 0.3)],
             "media": [sc("rollo", "La tijera", corta=2.2, **ROL)],
             "lines": [L("Para tapar una infidelidad en el cine, en la España de Franco se inventaron un incesto.", ["infidelidad", "España", "Franco", "incesto."])]},
    "stories": [
        story("pel", "Kenia", [18, 14, 1500], ["es", "ke"], [pin(KEN, "KENIA"), pin(MAD, "MADRID", 0.4)],
              [sc("cine", "Estreno", titulo="MOGAMBO", sub="1953"), sc("atril", "Grace Kelly", at("pel2"), who=G, fondo="liso")],
              [L("La película se llama Mogambo, es de mil novecientos cincuenta y tres y pasa en un safari en África.", ["Mogambo,", "1953", "África."], "La película se llama Mogambo, es de 1953 y pasa en un safari en África.", card=title("Un lío de amores en África", "Fuentes: SensaCine · eCartelera", "1953")),
               L("Grace Kelly hace de mujer casada que se enamora de otro.", ["Grace", "Kelly", "casada", "otro."])]),
        story("cen", "España", [-3.7, 39.4, 3100], ["es"], [pin(MAD, "MADRID")],
              [sc("pergamino", "El problema", titulo="ADULTERIO", sub="En la pantalla, no", flags=["es"], sellos=[{"text": "PROHIBIDO", "t": 1.2}]), sc("rollo", "La solución", at("cen2"), corta=1.8, **ROL)],
              [L("En España, eso no se podía ver.", ["España,", "no"], card=title("Una infidelidad, prohibida", "Fuentes: SensaCine · Público", "ESPAÑA")),
               L("Así que cambiaron las voces al doblarla: el marido ya no era su marido. Era su hermano.", ["voces", "marido.", "hermano."])],
              [who(Z, at("cen1"), "Un censor", "Años cincuenta", "der", "explica", until=at("cen2"))]),
        story("lio", "España", [-3.7, 39.4, 2900], ["es"], [pin(MAD, "MADRID")],
              [sc("duo", "Los «hermanos»", a=G, b=M, na="Hermana", nb="Hermano"), sc("cine", "La escena que falta", at("lio2"), titulo="CORTADO", sub="Una sola cama")],
              [L("El problema es que los dos hermanos se comportaban como una pareja.", ["hermanos", "pareja."], card=title("Peor el remedio", "Fuentes: SensaCine · eCartelera", "EN EL CINE")),
               L("Y hubo que cortar una escena en la que dormían en la misma cama.", ["cortar", "misma", "cama."])]),
        story("qui", "España", [-3.7, 39.4, 2700], ["es"], [pin(MAD, "MADRID")],
              [sc("duo", "¿De quién fue la idea?", a=Z, b="crupier", na="Censura", nb="Distribuidora")],
              [L("Unos dicen que fue idea de los censores. Otros, que de la distribuidora, para que la dejaran estrenar.", ["censores.", "distribuidora,", "estrenar."], card=title("¿De quién fue la idea?", "Fuente: Público", "SIN ACUERDO"))]),
        story("q", "España", [-3.7, 39.6, 2400], ["es"], [pin(MAD, "MADRID")],
              [sc("rollo", "Mogambo", corta=1.2, **ROL)],
              [L("¿Conoces otra película censurada? Te leo en comentarios.", ["película", "censurada?", "comentarios."], card=title("¿Conoces otra?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🎬 Para tapar una infidelidad en el cine, en la España de Franco se inventaron un incesto.\n\n• En Mogambo (1953), Grace Kelly hace de mujer casada que se enamora de otro\n• En el doblaje, su marido pasó a ser su hermano\n• Y hubo que cortar una escena en la que dormían en la misma cama\n• Unos culpan a los censores; otros, a la distribuidora\n\n¿Conoces otra película censurada? 👇\n\nFuentes: SensaCine, Público, eCartelera. Caricaturas y animaciones: G24.\n#mogambo #cine #franco #censura #g24",
}
