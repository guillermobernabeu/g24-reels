# «Franco quería ser marino»
# Fuentes (26-12-2026, por el buscador): Wikipedia (Francisco Franco)
#  la Escuela Naval no admitió alumnos de 1906 a 1913; ingresa en la Academia de Infantería de Toledo en 1907; termina en 1910; familia de marinos en Ferrol
import os, sys
sys.path.insert(0, os.getcwd())
from g24historia import L, at, pin, sc, story, title, who

FER, TOL = [-8.24, 43.48], [-4.02, 39.86]
N, F = "franco_1907", "franco_1940"
GUION = {
    "name": "extra_marino",
    "cover_text": ["FERROL, 1907", "FRANCO QUERÍA", "SER MARINO"],
    "cover_cast": [{"who": N, "x": 540, "gest": "duda"}],
    "hook": {"cam": [-4.5, 41, 2400], "drift": [0, 0, 1.12], "countries": ["es"], "pins": [pin(FER, "FERROL", 0.3)],
             "media": [sc("naval67", "Escuela Naval", who=N, cierra=1.6)],
             "lines": [L("Franco no quería ser militar de tierra. Quería ser marino. Pero le cerraron la puerta.", ["Franco", "tierra.", "marino.", "cerraron", "puerta."])]},
    "stories": [
        story("que", "España", [-4.5, 41, 2700], ["es"], [pin(FER, "FERROL")],
              [sc("atril", "Francisco, 14 años", who=N, fondo="liso")],
              [L("Nació en Ferrol, en una familia de la Marina. Lo normal era seguir el camino.", ["Ferrol,", "familia", "Marina.", "camino."], card=title("Una familia de mar", "Fuente: Wikipedia", "FERROL"))]),
        story("cie", "España", [-4.5, 41, 2700], ["es"], [pin(FER, "FERROL")],
              [sc("naval67", "De 1906 a 1913", cierra=1.2, text="No entra nadie nuevo")],
              [L("Pero España acababa de perder sus barcos y sus colonias. La escuela naval no cogía a nadie.", ["perder", "barcos", "colonias.", "nadie."], card=title("Escuela cerrada", "Fuente: Wikipedia", "DE 1906 A 1913"))]),
        story("tol", "España", [-4.5, 41, 2700], ["es"], [pin(FER, "FERROL"), pin(TOL, "TOLEDO")],
              [sc("pergamino", "Plan B", titulo="INFANTERÍA", sub="Academia de Toledo, 1907", flags=["es"], sello="ADMITIDO", sello_t=1.2), sc("duo", "Treinta años después", at("tol2"), a=N, b=F, na="1907", nb="1940")],
              [L("Así que en mil novecientos siete, con catorce años, se fue a Toledo. A la Infantería.", ["1907,", "14", "Toledo.", "Infantería."], "Así que en 1907, con 14 años, se fue a Toledo. A la Infantería.", card=title("El plan B", "Fuente: Wikipedia", "TOLEDO, 1907")),
               L("De ahí a Marruecos. Y de Marruecos, a la guerra civil.", ["Marruecos.", "guerra", "civil."])]),
        story("q", "España", [-3.7, 40, 2200], ["es"], [pin(FER, "FERROL")],
              [sc("naval67", "¿Y si hubiera estado abierta?", who=N)],
              [L("¿Y si aquella puerta hubiera estado abierta? Te leo en comentarios.", ["puerta", "abierta?", "comentarios."], card=title("¿Y si…?", "G24"))], drift=(0, 0, .92)),
    ],
    "post": "⚓ Franco no quería ser militar de tierra. Quería ser marino. Pero le cerraron la puerta.\n\n• Nació en Ferrol, en una familia ligada a la Marina\n• Tras la derrota de 1898, la Escuela Naval no admitió alumnos nuevos entre 1906 y 1913\n• En 1907, con 14 años, entró en la Academia de Infantería de Toledo\n• De allí pasó a Marruecos, donde hizo carrera\n\n¿Y si aquella puerta hubiera estado abierta? 👇\n\nFuente: Wikipedia (Francisco Franco). Caricaturas y animaciones: G24.\n#franco #ferrol #marina #historiadeespaña #g24",
}
