# «El país con un búnker para cada vecino»: Suiza
# Fuentes (25-12-2026, por el buscador): Swissinfo, BBC Mundo (La Prensa, Acento), Escudo Digital
#  ley de 1963; ~370.000 refugios; más plazas que habitantes; 1 m² por persona; a 30 minutos andando como mucho
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

BER = [7.45, 46.95]
SUI = "soldado_suizo"
GUION = {
    "name": "extra_bunkeres",
    "cover_text": ["SUIZA", "UN BÚNKER", "PARA CADA VECINO"],
    "cover_cast": [{"who": SUI, "x": 540, "gest": "explica"}],
    "hook": {"cam": [8.2, 47.5, 4300], "drift": [0, 0, 1.12], "countries": ["ch"], "pins": [pin(BER, "SUIZA", 0.3)],
             "media": [sc("refugio", "Debajo de la casa", text="Suiza")],
             "lines": [L("Si mañana cae una bomba nuclear, hay un país con sitio para todos bajo tierra. Suiza.", ["bomba", "nuclear,", "todos", "Suiza."])]},
    "stories": [
        story("ley", "Berna", [8.2, 47.2, 5400], ["ch"], [pin(BER, "BERNA")],
              [sc("pergamino", "La ley de los búnkeres", titulo="LEY DE 1963", sub="Una plaza para cada persona", flags=["ch"], sellos=[{"text": "OBLIGATORIO", "t": 1.8}]), sc("refugio", "Un sitio por persona", at("ley2"), text="1 metro cuadrado cada uno")],
              [L("Desde mil novecientos sesenta y tres, la ley suiza le guarda a cada persona una plaza en un refugio.", ["1963,", "ley", "plaza", "refugio."], "Desde 1963, la ley suiza le guarda a cada persona una plaza en un refugio.", title("Una plaza para cada persona", "Fuentes: Swissinfo · BBC Mundo", "LEY DE 1963")),
               L("Un metro cuadrado por cabeza. Y a menos de media hora andando de tu casa.", ["1", "metro", "media", "hora", "casa."], "1 metro cuadrado por cabeza. Y a menos de media hora andando de tu casa.")],
              [who(SUI, at("ley1", "suiza"), "Suiza", "Neutral, pero preparada", "der", "explica", at("ley2"))]),
        story("num", "Suiza", [8.2, 47.2, 6000], ["ch"], [],
              [sc("lista", "Los búnkeres suizos", who=SUI, titulo="SUIZA", filas=[["Unos 370.000 refugios", 0.5], ["8,8 millones de vecinos", 2.0], ["Y sobran plazas", 3.6]])],
              [L("Tiene unos trescientos setenta mil búnkeres. Hay más plazas que habitantes.", ["370.000", "búnkeres.", "plazas", "habitantes."], "Tiene unos 370.000 búnkeres. Hay más plazas que habitantes.", title("Sobran plazas", "Fuente: BBC Mundo", "HOY"))]),
        story("uso", "Suiza", [8.2, 47, 4700], ["ch"], [],
              [sc("refugio", "Mientras tanto, de trastero", gente=False, text="Mientras tanto, de trastero")],
              [L("Y mientras no hay guerra, muchos los usan de trastero o para guardar el vino.", ["guerra,", "trastero", "vino."], card=title("De búnker a trastero", "Fuente: BBC Mundo", "SUIZA"))]),
        story("q", "Suiza", [8.2, 47.5, 4000], ["ch"], [],
              [sc("refugio", "Debajo de la casa", text="¿Y tú?")],
              [L("¿Tú dónde te meterías? Te leo en comentarios.", ["dónde", "comentarios."], card=title("¿Dónde te meterías tú?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "🇨🇭 Si mañana cae una bomba nuclear, hay un país con sitio para todos bajo tierra.\n\n• Desde 1963, la ley suiza garantiza a cada persona una plaza en un refugio\n• 1 metro cuadrado por cabeza, a menos de media hora andando de casa\n• Hay unos 370.000 búnkeres y más plazas que habitantes\n• Mientras tanto, muchos los usan de trastero\n\n¿Tú dónde te meterías? 👇\n\nFuentes: Swissinfo, BBC Mundo. Animaciones: G24.\n#suiza #bunker #geopolitica #curiosidades #g24",
}
