# «La ley de vagos y maleantes»
# Fuentes (26-12-2026, por el buscador): Junta de Andalucía (Archivo Histórico de Málaga), Universidad de Cádiz, Wikipedia
#  ley de 4-8-1933, de la República, contra la vagancia, sin delito concreto; Franco la mantuvo y en 1954 añadió a los homosexuales; sustituida en 1970 por la de Peligrosidad; derogada en 1995
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

MAD = [-3.7, 40.4]
F, G = "franco_1940", "guardia_civil"
GUION = {
    "name": "extra_vagos",
    "cover_text": ["ESPAÑA, 1933 – 1970", "DETENIDO", "POR VAGO"],
    "cover_cast": [{"who": G, "x": 540, "gest": "explica"}],
    "hook": {"cam": [-3.7, 40, 2000], "drift": [0, 0, 1.12], "countries": ["es"], "pins": [pin(MAD, "MADRID", 0.3)],
             "media": [sc("banca82", "Ley de vagos y maleantes", guardia=2.0)],
             "lines": [L("En España te podían encerrar por vago. Y esa ley no la hizo Franco.", ["España", "encerrar", "vago.", "Franco."])]},
    "stories": [
        story("rep", "España", [-3.7, 40, 2900], ["es"], [pin(MAD, "MADRID")],
              [sc("pergamino", "Agosto de 1933", titulo="VAGOS Y MALEANTES", sub="Ley de la República", flags=["es"], sello="APROBADA", sello_t=2.2)],
              [L("La aprobó la República, en mil novecientos treinta y tres. No hacía falta un delito, bastaba con parecer peligroso.", ["República,", "1933.", "delito,", "parecer", "peligroso."], "La aprobó la República, en 1933. No hacía falta un delito, bastaba con parecer peligroso.", card=title("Sin delito", "Fuente: Archivo H. de Málaga", "1933"))]),
        story("fra", "España", [-3.7, 40, 2900], ["es"], [pin(MAD, "MADRID")],
              [sc("atril", "Franco", who=F, fondo="liso"), sc("lista", "Contra quién iba", at("fra2"), who=G, titulo="IBA CONTRA", filas=[["Vagabundos", .2], ["Gente sin trabajo", .8], ["Homosexuales", 1.5]])],
              [L("A Franco le vino muy bien, y la siguió usando.", ["Franco", "usando."], card=title("Franco la endureció", "Fuente: Universidad de Cádiz", "1954")),
               L("En mil novecientos cincuenta y cuatro metió también a los homosexuales.", ["1954", "homosexuales."], "En 1954 metió también a los homosexuales.")]),
        story("fin", "España", [-3.7, 40, 2900], ["es"], [pin(MAD, "MADRID")],
              [sc("linea78", "Cuánto duró", hitos=[[1933, "Vagos y|maleantes", .2], [1970, "Peligrosidad|social", .9], [1995, "Se acabó", 1.7]], marca=2)],
              [L("En mil novecientos setenta le cambiaron el nombre. Y no desapareció del todo hasta mil novecientos noventa y cinco.", ["1970", "nombre.", "1995."], "En 1970 le cambiaron el nombre. Y no desapareció del todo hasta 1995.", card=title("Hasta 1995", "Fuente: Universidad de Cádiz", "OTRO NOMBRE"))]),
        story("q", "España", [-3.7, 40, 2200], ["es"], [pin(MAD, "MADRID")],
              [sc("banca82", "¿Lo sabías?")],
              [L("¿Sabías que duró tanto? Te leo en comentarios.", ["duró", "tanto?", "comentarios."], card=title("¿Lo sabías?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🛑 En España te podían encerrar por vago. Y esa ley no la hizo Franco.\n\n• La ley de vagos y maleantes la aprobó la República en agosto de 1933\n• No castigaba un delito concreto, sino el parecer peligroso\n• Franco la siguió usando, y en 1954 incluyó a los homosexuales\n• En 1970 la cambió por la ley de peligrosidad social, que no desapareció del todo hasta 1995\n\n¿Lo sabías? 👇\n\nFuentes: Archivo Histórico de Málaga, Universidad de Cádiz, Wikipedia. Caricaturas y animaciones: G24.\n#historiadeespaña #franco #republica #curiosidades #g24",
}
